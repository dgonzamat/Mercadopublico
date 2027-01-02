#!/usr/bin/env node
/**
 * Auditor permanente — corre antes de cada build (prebuild hook).
 *
 * Verifica que la copy editorial y los datos del corpus sigan consistentes
 * con la source-of-truth (data/cases/*.json + STATS derivado del corpus).
 *
 * SALIDA:
 *   - exit 0  → todo OK o solo WARNINGs
 *   - exit 1  → al menos un ERROR (corta el build en CI)
 *
 * USO:
 *   node scripts/audit-consistency.mjs           # full audit
 *   node scripts/audit-consistency.mjs --warn    # nunca exit ≠ 0
 *
 * REGLAS:
 *   E3  Conteos hardcoded (78/77/79 etc.) en /app y /components deben
 *       coincidir con STATS calculado del corpus.
 *   E7  Spanglish: los campos ES-first de casos (name, summary) no deben
 *       contener inglés descriptivo — el inglés vive en *_en. Heurística
 *       curada con exenciones para nombres propios y texto entre comillas.
 *   E7b (WARN) Spanglish en PROSA (whatHappened/whyMatters/evidence): detecta
 *       una racha de inglés sin traducir por densidad verbal, robusta a nombres
 *       propios y citas. Cubre el hueco de E7 (que solo ve name/summary).
 *   E9  (WARN) Cobertura investigador↔caso: marca los investigadores de
 *       researchers.json sin mención (por nombre/apellido) en ningún caso.
 *       Heurística por substring, conservadora (ver nota en la regla).
 *   E10 (ERROR) Completitud bilingüe de prosa: campos ES con su par *_en.
 *   E13 (WARN) Estándar editorial: descripción narrativa ≥ ~1 página A4.
 *   E14 (WARN) Taxonomía huérfana: patrones de patterns.json que ningún caso
 *       referencia (vía case.patterns) — candidatos a enlazar o retirar.
 *   E15 (ERROR) JSON-LD prohibido: ningún `@type: "Event"` en app/ (.ts/.tsx),
 *       lib/ ni components/ (Google aplica el validador de eventos comerciales;
 *       usar Article + contentLocation). Absorbió a E18c (nov 2026).
 *   E16 (WARN) Presupuesto SSG: nº de client components ("use client") bajo un
 *       techo — protege el "zero JS shipped" del proyecto (crecimiento visible).
 *   E17 (WARN) Visor de documentos: cada asset same-origin embebido
 *       (documents[].src / primaryDocument.url bajo /pursue/) debe existir en
 *       web/public/ — si falta, el iframe/img queda roto. Backlog medible de
 *       subida que se pone en verde al subir los binarios.
 *   E17c (WARN) Inversa de E17: archivos de web/public/pursue/ que ningún
 *       caso, actor ni página referencia (peso muerto del presupuesto E38).
 *   E20 (ERROR) Visor de documentos · bucket Supabase: todo documento cuyo
 *       `src` apunta al bucket Storage `pursue` debe tener su objeto listado
 *       en data/pursue-bucket-manifest.json (verificación offline; la sonda
 *       viva diaria mantiene el manifiesto contra storage.objects).
 *   E19 (ERROR) Guardrails del módulo de tracking (contador de visitas):
 *       dedup de 24 h presente en el beacon, filtro de datacenter sin
 *       bloquear el egress de iCloud Private Relay, /visitantes fuera del
 *       conteo de pageviews, y migraciones 0005/0006 presentes como registro
 *       reproducible de lo aplicado en Supabase.
 *   E24 (ERROR) Coherencia entre las dos vistas del modelo: ambas sobre los
 *       INCIDENTES (corpusPosteriors; los documentos son evidencia, no sucesos, y
 *       no entran en ningún agregado — decisión del dueño, sep 2026), conservando
 *       «Indeterminado». /calidad = valor esperado (fraccional); home +
 *       /probabilidades + /cases = conteo modal navegable (argmax, entero). Cada
 *       vista rotula su método, la home remite a /calidad, y las cuatro usan
 *       corpusPosteriors con keepIndet — si una vuelve a sumar documentos, los
 *       denominadores divergen.
 *   E43c (ERROR) Críptidos: probability = no_catalogada + extraterrestre +
 *       interdimensional + indet (las reglas del modelo MECE y los totales
 *       usan `uapCases`; las de prosa, roles, lugar y E63, el corpus entero).
 *   M2  (ERROR) mundanoType obligatorio con masa mundano ≥ 15 %. La antigua
 *       M1 (posterior presente, 6 claves, suma 1) vive en validate-schema.mjs.
 *
 * Retiradas en nov 2026 (limpieza de sondas aprobada por el dueño): E4, E11
 * (→ validate-schema), E12 (cubierta por E52), E18c (→ E15), E28, E30, E37
 * (→ validate-schema, claves desconocidas) y E49 (→ enum de category).
 */

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { MARKERS, SINCERE, SLOP, FORMULA_REVIEWED, unquote } from "./lib/prose-markers.mjs";
import { caseRefNounFindings } from "./lib/case-ref-noun.mjs";
import { longParagraphs, MAX_PARAGRAPH } from "./lib/long-paragraphs.mjs";
import { noteFindings } from "./lib/note-hygiene.mjs";
import { flagMatches } from "./lib/flag.mjs";
import { isDrawing, isRecreation, MAX_RECREATION_KB } from "./lib/recreation.mjs";
import { hasMap, missingMap, SIN_MAPA } from "./lib/region-map.mjs";
import { logProbeHits, ruleOf } from "./lib/probe-log.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const root = path.join(__dirname, "..");

// ─── 2. CARGA CORPUS ─────────────────────────────────────────────────────

const casesDir = path.join(root, "data", "cases");
const caseFileNames = fs
  .readdirSync(casesDir)
  .filter((f) => f.endsWith(".json"));
const cases = caseFileNames.map((f) =>
  JSON.parse(fs.readFileSync(path.join(casesDir, f), "utf-8")),
);

// Texto crudo concatenado de todos los expedientes — lo usa RULE E9 para el
// cruce investigador↔caso por nombre (búsqueda de substring conservadora).
const caseCorpusText = caseFileNames
  .map((f) => fs.readFileSync(path.join(casesDir, f), "utf-8"))
  .join("\n");

const researchers = JSON.parse(
  fs.readFileSync(path.join(root, "data", "researchers.json"), "utf-8"),
);

const readJsonList = (file, key) => {
  const data = JSON.parse(fs.readFileSync(path.join(root, "data", file), "utf-8"));
  return Array.isArray(data) ? data : data[key] || [];
};
const patternList = readJsonList("patterns.json", "patterns");
const frameworkList = readJsonList("frameworks.json", "frameworks");

// Críptidos (25 nov 2026, decisión del dueño): colección aparte con su propio
// modelo (`posteriorCripto`) y fuera de todo total UAP. `cases` sigue siendo
// el corpus entero —las reglas de prosa, roles, lugar, fuentes y E63 valen
// para los dos—; las reglas atadas al modelo MECE o a los totales del sitio
// usan `uapCases`.
const isCryptid = (c) => c.category === "cryptid";
const uapCases = cases.filter((c) => !isCryptid(c));
const cryptidCases = cases.filter(isCryptid);

const STATS = {
  cases: uapCases.length,
  countries: new Set(uapCases.map((c) => c.country)).size,
  tierS: uapCases.filter((c) => c.tier === "S").length,
  tierA: uapCases.filter((c) => c.tier === "A").length,
  tierB: uapCases.filter((c) => c.tier === "B").length,
  years: Math.max(...uapCases.map((c) => c.year_start)) - 1947,
  researchers: researchers.length,
  patterns: patternList.length,
  frameworks: frameworkList.length,
};

// ─── 5. SCAN UTILITIES ───────────────────────────────────────────────────

function walk(dir, exts) {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...walk(full, exts));
    else if (exts.some((ext) => e.name.endsWith(ext))) out.push(full);
  }
  return out;
}

const findings = [];
function record(level, file, line, msg) {
  findings.push({ level, file: path.relative(root, file), line, msg });
}

const tsxFiles = walk(path.join(root, "app"), [".tsx"]);

// ─── 7. RULE E3: hardcoded counts in /app + /components ──────────────────

const CANONICAL_COUNTS = new Map([
  [STATS.cases, "STATS.cases"],
  [STATS.countries, "STATS.countries"],
  [STATS.years, "STATS.years"],
  [STATS.tierS, "STATS.tierS"],
  [STATS.tierA, "STATS.tierA"],
  [STATS.tierB, "STATS.tierB"],
  [STATS.patterns, "STATS.patterns"],
  [STATS.researchers, "STATS.researchers"],
  [STATS.frameworks, "STATS.frameworks"],
]);

// Drift detection (±5) solo para los conteos grandes: el ±5 de cuentas
// chicas (patterns 18, frameworks 11) colisiona con números comunes y daría
// falsos positivos. Esas se cazan por match exacto, no por drift.
const DRIFT_BASES = [
  STATS.cases,
  STATS.countries,
  STATS.years,
  STATS.tierS,
  STATS.tierA,
  STATS.tierB,
];
const DRIFT_NUMBERS = new Set();
for (const c of DRIFT_BASES) {
  for (let d = -5; d <= 5; d++) if (d !== 0) DRIFT_NUMBERS.add(c + d);
}
// Don't confuse small numbers (1-10) with stats drift
for (let n = 1; n <= 12; n++) DRIFT_NUMBERS.delete(n);

const sourceFiles = [
  ...tsxFiles,
  ...walk(path.join(root, "components"), [".tsx"]),
];
for (const file of sourceFiles) {
  const lines = fs.readFileSync(file, "utf-8").split("\n");
  lines.forEach((line, i) => {
    const lineNo = i + 1;
    // Skip metadata / className / opacity / hex
    if (/className=|tracking-|opacity|min-h-\[|max-w-|#[0-9a-fA-F]{3,8}/.test(line)) return;
    // Skip Vallée 1975 prediction line (date arithmetic, not corpus stat)
    if (/Vallée|Vallee|1975/.test(line)) return;
    // Look for "<number> casos|cases|países|countries|años|years"
    const ctxRe = /\b(\d{2,3})\s+(casos|cases|países|countries|años|years|patrones|patterns|investigadores|researchers|marcos|frameworks)\b/g;
    let m;
    while ((m = ctxRe.exec(line)) !== null) {
      const n = Number(m[1]);
      // Allowed if it matches a canonical value AND uses STATS interpolation
      if (line.includes("STATS.")) continue;
      if (CANONICAL_COUNTS.has(n)) {
        record("WARN", file, lineNo, `hardcoded "${n} ${m[2]}" matches a STATS value — should use \${STATS.*} for drift-resistance`);
      } else if (DRIFT_NUMBERS.has(n)) {
        record("ERROR", file, lineNo, `hardcoded "${n} ${m[2]}" is close to a STATS value but doesn't match — likely drift (current STATS=${JSON.stringify(STATS)})`);
      }
    }
  });
}

// ─── 9c. RULE E9: researcher ↔ case association coverage ─────────────────
//
// Mide lo mismo que muestra el sitio: el perfil lista solo los casos del mapa
// curado `RESEARCHER_CASES` (lib/researcherCases.ts). Hasta nov 2026 la regla
// contaba menciones del nombre o del apellido en el texto de los casos, y daba
// 139/139 mientras 23 perfiles no mostraban ningún caso (Grusch y Coulthart
// con la lista vacía; «Nell» contaba por aparecer dentro de otras palabras).
// Un actor cuenta como vinculado si el mapa le da ≥1 caso que existe, o si
// embebe documentos propios (los que respaldan al actor y no a un incidente).
// Los que una ficha nombra con su nombre completo sin estar en el mapa se
// listan aparte como candidatos a enlazar (WARN, no ERROR).
const researcherCasesSrc = fs.readFileSync(path.join(root, "lib", "researcherCases.ts"), "utf8");
const researcherCasesBody = researcherCasesSrc.slice(
  researcherCasesSrc.indexOf("RESEARCHER_CASES"),
  researcherCasesSrc.indexOf("export function"),
);
const curatedCases = {};
for (const m of researcherCasesBody.matchAll(/(?:"([^"]+)"|([A-Za-z][\w-]*))\s*:\s*\[([^\]]*)\]/g)) {
  curatedCases[m[1] || m[2]] = [...m[3].matchAll(/"([^"]+)"/g)].map((x) => x[1]);
}
const caseIdSet = new Set(caseFileNames.map((f) => f.replace(/\.json$/, "")));
// Actores que una ficha nombra solo de pasada: revisado y decidido no enlazar.
const MENCION_SIN_PAPEL = {
  "matthew-brown": "borland-langley-triangle-2012 y nuccetelli-vandenberg-2003 solo cuentan la organización que cofundó en 2026 (20 nov 2026)",
};
const orphanResearchers = [];
const unlinkedMentioned = [];
for (const r of researchers) {
  const curated = (curatedCases[r.id] ?? []).filter((id) => caseIdSet.has(id));
  const linked = curated.length > 0 || (r.documents?.length ?? 0) > 0;
  if (!linked) orphanResearchers.push(r.id);
  const full = (r.name || "").trim();
  if (!curated.length && !MENCION_SIN_PAPEL[r.id] && full.length >= 4 && caseCorpusText.includes(full)) unlinkedMentioned.push(r.id);
}
const linkedCount = researchers.length - orphanResearchers.length;
if (orphanResearchers.length > 0) {
  record(
    "WARN",
    path.join(root, "data", "researchers.json"),
    0,
    `${orphanResearchers.length}/${researchers.length} investigadores sin casos en RESEARCHER_CASES ni documentos propios (su perfil no lleva a nada): ${orphanResearchers.join(", ")}`,
  );
}
if (unlinkedMentioned.length > 0) {
  record(
    "WARN",
    path.join(root, "lib", "researcherCases.ts"),
    0,
    `${unlinkedMentioned.length} investigadores que una ficha nombra con su nombre completo no tienen casos en RESEARCHER_CASES: ${unlinkedMentioned.join(", ")} — enlazar si su papel en la ficha es real`,
  );
}

// ─── 9b. RULE E7: Spanglish in ES-facing case fields ─────────────────────
//
// `name` y `summary` son los campos ES-first que renderiza /cases. Inglés
// descriptivo ahí es drift editorial (el inglés vive en name_en/summary_en).
// Heurística conservadora: lista curada de palabras inglesas comunes en
// títulos UAP que casi nunca aparecen en prosa española. Se exime el texto
// entre comillas (títulos citados) y los nombres propios canónicos.

const SPANGLISH_RE =
  /\b(crash|lights|wave|shutdown|files|hearing|leaked|streaks|highway|island|wartime|rhetoric|summaries|saucer|nests?|weaponized|weaponizada|sighting|witness(es)?|burns?|recovery|the|of|with|from)\b/i;

const SPANGLISH_PROPER_OK = [
  "Phoenix Lights",          // nombre canónico global del evento
  "Ariel School",            // ídem
  "Skinwalker Ranch",        // ídem
  "Hudson Valley",           // topónimo
  "Lake Huron",              // topónimo
  "East Coast",              // topónimo en nombre de caso ya establecido
  "Mystery Drones",          // etiqueta mediática canónica
  "Blue Book",
  "Estimate of the Situation", // título de documento
  "Special Report",            // título de documento (Battelle)
  "Ministry of Supply",        // institución
  "Bombing Trials Unit",       // institución
  "National Press Club",
  "Operation Animal Mutilation", // título de informe
  "Joint Defence Facility",      // institución
  "Eyre Highway",                // topónimo (carretera)
  "University of Queensland",    // institución
  "Department of War",           // institución US (DoD renombrado 2026)
  "National Archives of Australia", // archivo nacional australiano (Turner Report)
  "Task Force on the Declassification of Federal Secrets", // sub-órgano House Oversight (Burlison)
  "Flying Saucer Working Party", // primer estudio oficial del MoD británico (1950)
];

function stripQuotedAndProper(s) {
  let t = s.replace(/'[^']*'|"[^"]*"|«[^»]*»|‘[^’]*’/g, "");
  for (const k of SPANGLISH_PROPER_OK) t = t.split(k).join("");
  return t;
}

for (const c of cases) {
  for (const field of ["name", "summary"]) {
    const v = c[field];
    if (!v) continue;
    const m = stripQuotedAndProper(v).match(SPANGLISH_RE);
    if (m) {
      record(
        "ERROR",
        path.join(casesDir, c.id + ".json"),
        0,
        `E7 spanglish: campo ES "${field}" contiene "${m[0]}" (case ${c.id}) — mover el inglés a ${field}_en o citar entre comillas`,
      );
    }
  }
}

// ─── 9b-bis. RULE E7b: Spanglish in ES-facing PROSE fields (WARN) ────────
//
// E7 solo cubría `name`/`summary` (cortos, alta visibilidad → ERROR). El grueso
// del texto vive en `whatHappened`/`whyMatters`/`evidence`, y ahí puede colarse
// un párrafo en inglés SIN traducir (p. ej. pegar el charter de un documento tal
// cual). La lista-negra de palabras de E7 no sirve para prosa: daría falsos
// positivos con cada título de documento y nombre de institución en inglés.
//
// Detector por RACHA + densidad verbal, robusto a nombres propios y citas:
//   1. Se eximen las citas (comillas simples con apóstrofos internos tolerados,
//      dobles, guillemets) y los nombres propios canónicos.
//   2. Racha = tokens consecutivos que NO son stopword española ni llevan tilde/ñ.
//      En español no se encadenan ~10 palabras sin `de/la/que/en/y/por/el`; en
//      inglés sí. Los nombres propios de instituciones ("Office of the Director
//      of National Intelligence") forman rachas, así que además exigimos…
//   3. …≥4 palabras VERBALES/CONECTORAS (is/was/will/that/to/and/which/by…, pero
//      NO of/the/in) dentro de la racha — presentes en FRASES inglesas, ausentes
//      en listas de nombres propios. Eso separa prosa inglesa real de una lista
//      de agencias/fuentes.
// WARN agregado (mismo patrón que E13): no rompe el build, deja backlog medible.
// Heurística conservadora (como E9): 0 falsos positivos sobre el corpus actual y
// dispara con inglés inyectado — puede promoverse a ERROR si se prueba estable.

const E7B_ES_STOP = new Set(
  "de la el que en y a los se del las un por con no una su para es al lo como mas o este esta fue son entre sobre cuando ya le ha han sus pero sin tras desde hasta fueron era eran dos tres muy tambien donde segun solo ni cada ese esa esos esas estos estas aquel dentro ante bajo hacia durante mientras porque aunque cuyo cuya les nos me te si asi aqui alli ahi otro otra otros otras todo toda todos todas poco mucho gran primer primera cabo vez anos ano".split(
    " ",
  ),
);
// Verbos/auxiliares/conectores ingleses. Excluye a propósito of/the/in/on/at/an:
// esos aparecen en nombres propios de instituciones y no distinguen prosa.
const E7B_VERB_CONN = new Set(
  "is was were are be been being will would shall can could may might must has have had do does did that which who whose and or but to by from with as for not into than then when where while because however although therefore this these those their its it they we also".split(
    " ",
  ),
);
const E7B_RUN_MIN = 10;
const E7B_VERB_MIN = 4;

function e7bStrip(s) {
  // Comillas simples tolerando apóstrofos internos (member's), dobles, guillemets.
  let t = s.replace(
    /'(?:[^']|'(?=[A-Za-z]))*'|"[^"]*"|«[^»]*»|“[^”]*”|‘[^’]*’/g,
    " ",
  );
  for (const k of SPANGLISH_PROPER_OK) t = t.split(k).join(" ");
  return t;
}
function e7bSuspect(text) {
  const toks = e7bStrip(text).match(/[a-záéíóúñü]+/gi) || [];
  let run = [];
  let best = [];
  for (const raw of toks) {
    const w = raw.toLowerCase();
    if (E7B_ES_STOP.has(w) || /[áéíóúñ]/.test(w)) {
      if (run.length > best.length) best = run;
      run = [];
    } else {
      run.push(w);
    }
  }
  if (run.length > best.length) best = run;
  const verbs = best.filter((w) => E7B_VERB_CONN.has(w)).length;
  return best.length >= E7B_RUN_MIN && verbs >= E7B_VERB_MIN;
}

const e7bHits = [];
for (const c of cases) {
  const fields = [
    ["whatHappened", c.whatHappened],
    ["whyMatters", c.whyMatters],
  ];
  if (Array.isArray(c.evidence))
    c.evidence.forEach((e, i) => fields.push([`evidence[${i}]`, e]));
  for (const [f, v] of fields) {
    if (typeof v === "string" && v && e7bSuspect(v)) {
      e7bHits.push(`${c.id}·${f}`);
    }
  }
}
if (e7bHits.length > 0) {
  record(
    "WARN",
    casesDir,
    0,
    `E7b spanglish en prosa: ${e7bHits.length} campo(s) ES con una racha de ` +
      `inglés sin traducir (≥${E7B_RUN_MIN} palabras, ≥${E7B_VERB_MIN} verbales). ` +
      `Traducir al campo o citar entre comillas. Campos: ${e7bHits.join(", ")}`,
  );
}

// ─── 9c. RULE E10: prose bilingual completeness (ERROR) ──────────────────
//
// Calidad como patrón del audit: si un campo de prosa ES-first existe, su
// traducción _en es obligatoria — el toggle de idioma renderiza ambos, y un
// _en ausente deja al lector inglés con texto en español. summary/whatHappened/
// whyMatters son strings; evidence es array. (sources se exime: suele ser
// URLs/nombres propios neutrales.)

// (summary_en lo exige validate-schema.mjs, que corre antes en el prebuild.)
const PROSE_PAIRS = [
  ["whatHappened", "whatHappened_en"],
  ["whyMatters", "whyMatters_en"],
];
for (const c of cases) {
  const file = path.join(casesDir, c.id + ".json");
  for (const [es, en] of PROSE_PAIRS) {
    if (c[es] && !c[en]) {
      record("ERROR", file, 0, `E10 i18n: campo ES "${es}" sin traducción "${en}" (case ${c.id}) — la prosa debe ser bilingüe`);
    }
  }
  if (Array.isArray(c.evidence) && c.evidence.length && (!Array.isArray(c.evidence_en) || !c.evidence_en.length)) {
    record("ERROR", file, 0, `E10 i18n: "evidence" sin "evidence_en" (case ${c.id}) — la lista de evidencia debe ser bilingüe`);
  }
}

// ─── 9f. RULE E13: description ≥ 1 page (editorial standard, WARN) ────────
//
// Línea editorial (jun 2026): la DESCRIPCIÓN narrativa de cada caso
// —whatHappened + whyMatters— debe alcanzar ~1 página A4 (~550 palabras /
// ~3.500 caracteres) en español. evidence/sources aportan pero NO cuentan
// para la página: el estándar mide prosa, no listas. Se mide el cuerpo ES
// (E10 ya garantiza que el _en exista y sea bilingüe). WARN agregado —no
// ERROR— porque el backlog se expande con investigación caso por caso, no
// rellenando; el conteo deja el progreso medible (mismo patrón que E9).
//
// El expediente entero (incl. evidence/sources) no debe quedar exento: un
// caso con narrativa corta pero listas largas SIGUE bajo el estándar, porque
// la página es prosa. Por eso el umbral aplica solo a whatHappened+whyMatters.

const PAGE_MIN_BODY = 3500;
// Fichas cortas por falta de fuentes alcanzables, con la búsqueda agotada
// registrada en docs/registros.md («Fichas cortas · búsqueda agotada»). Mismo
// principio que VISUAL_CERRADO_POR_LICENCIA (E21): separar «no lo tenemos» de
// «no se puede tener», porque un aviso que pide algo imposible acaba
// silenciado. Decisión del dueño, 31 oct 2026. El guard de abajo avisa si una
// ficha exenta llega al estándar o deja de existir, para que la lista no
// esconda progreso.
const LONGITUD_CERRADA = new Set(["orcas-island-1994", "pacific-blue-triangle-2023"]);
const shortBodies = [];
for (const id of LONGITUD_CERRADA) {
  const c = cases.find((x) => x.id === id);
  const len = c ? ((c.whatHappened || "") + "\n\n" + (c.whyMatters || "")).trim().length : 0;
  if (!c || len >= PAGE_MIN_BODY)
    record("WARN", casesDir, 0, `E13 exención: ${id} ${c ? "ya alcanza el estándar" : "ya no existe"}; sácala de LONGITUD_CERRADA.`);
}
for (const c of cases) {
  const bodyLen = ((c.whatHappened || "") + "\n\n" + (c.whyMatters || "")).trim().length;
  if (bodyLen < PAGE_MIN_BODY && !LONGITUD_CERRADA.has(c.id)) {
    shortBodies.push({ id: c.id, tier: c.tier || "?", len: bodyLen });
  }
}
if (shortBodies.length > 0) {
  const byTier = { S: 0, A: 0, B: 0 };
  for (const s of shortBodies) byTier[s.tier] = (byTier[s.tier] || 0) + 1;
  const shortest = [...shortBodies]
    .sort((a, b) => a.len - b.len)
    .slice(0, 12)
    .map((s) => `${s.id}(${s.tier},${s.len})`)
    .join(", ");
  record(
    "WARN",
    casesDir,
    0,
    `E13 longitud: ${shortBodies.length}/${cases.length} casos bajo ~1 página ` +
      `(whatHappened+whyMatters <${PAGE_MIN_BODY} chars ES). Backlog por tier: ` +
      `S×${byTier.S} A×${byTier.A} B×${byTier.B}. Expandir con investigación, ` +
      `prioridad S→A→B. Más cortos: ${shortest}`,
  );
}

// ─── 9f-bis. RULE E21: cobertura de visual (PDF/imagen) por caso (WARN) ───
//
// Estándar (jul 2026): todo caso debería embeber al menos UN asset visual
// —un documento en el visor (`documents[]`), un documento primario
// (`primaryDocument`) o un destacado (`featuredDoc`)— para que el detalle no
// sea solo prosa. Un caso "tiene visual" si cualquiera de esas tres vías
// aporta un PDF o una imagen. WARN agregado —no ERROR— porque conseguir el
// asset exige investigación/hosting caso por caso (war.gov bloquea el embed
// de terceros: hay que rehostear en `/pursue` o el bucket Supabase; ver la
// sección del visor en CLAUDE.md); el conteo deja el progreso medible y
// prioriza Tier S→A→B, mismo patrón que E13.

// Un dibujo de UAP Codex (`<id>-esquema.*` o la recreación `<id>-recreacion.webp`;
// `isDrawing`, scripts/lib/recreation.mjs) no cuenta: no es material del caso y no debe esconder el hueco.
const hasVisualAsset = (c) =>
  (Array.isArray(c.documents) && c.documents.some((d) => d.type !== "link" && !isDrawing(d))) ||
  (c.primaryDocument && (c.primaryDocument.url || c.primaryDocument.href)) ||
  (c.featuredDoc && c.featuredDoc.url);

// Casos cuyo hueco de visual está CERRADO POR LICENCIA, no por falta de
// búsqueda: `docs/registros.md` documenta el barrido agotado (Commons +
// archive.org + Openverse/Flickr) caso por caso. Sin esta distinción, E21
// repetía en cada build un backlog con ~9 entradas sobre las que nadie puede
// actuar, y una sonda que pide todos los días algo imposible se acaba
// silenciando igual que una incorrecta — la lección que ya costó las 82 issues
// del gate de link rot, aquí en la capa de medición en vez de la de aviso.
// Mismo patrón que NOT_DEAD en check-links.mjs: separar «no lo tenemos» de
// «no se puede tener». (sep 2026)
const VISUAL_CERRADO_POR_LICENCIA = {
  "epsom-hotel-retreat-1965": "los recortes de 1965 y el croquis de Panorama tienen derechos, y las fotos en color no se conocen publicadas (docs/registros.md, tanda Eberhart 10, 2 ene 2027)",
  "wonthaggi-1963": "los recortes de The Express tienen derechos y no se conoce foto de la bola (docs/registros.md, tanda Eberhart 10, 2 ene 2027)",
  "darling-downs-1969": "el recorte del Mirror tiene derechos y no se conoce foto del globo (docs/registros.md, tanda Eberhart 10, 2 ene 2027)",
  "haiti-pan-am-440-1980": "la única fuente es International UFO Reporter, con derechos (docs/registros.md, tanda Eberhart 10, 2 ene 2027)",
  "groendal-1978": "las fotos y el plano de la marca son de MUFON UFO Journal, con derechos (docs/registros.md, tanda Eberhart 10, 2 ene 2027)",
  "silverton-bronkhorstspruit-1965": "el dibujo y la foto de la mancha son de Die Vaderland y FSR, con derechos (docs/registros.md, tanda Eberhart 10, 2 ene 2027)",
  "rosmead-1972": "las fotos de la cancha son de Rapport y FSR, con derechos (docs/registros.md, tanda Eberhart 10, 2 ene 2027)",
  "essen-1943": "el relato está en revistas de BUFORA y del ACUFO, con derechos; no se conoce foto del objeto (docs/registros.md, Alemania, Escandinavia y Portugal, 2 ene 2027)",
  "gesten-1957": "el dibujo y el relato están en revistas con derechos; no se conoce foto del objeto (docs/registros.md, Alemania, Escandinavia y Portugal, 2 ene 2027)",
  "matosinhos-1965": "las fuentes son prensa y revistas con derechos; no se conoce foto del objeto (docs/registros.md, Alemania, Escandinavia y Portugal, 2 ene 2027)",
  "backsjon-1999": "las fotos de la búsqueda y los dibujos de los testigos son de UFO-Sverige o de prensa, con derechos (docs/registros.md, Alemania, Escandinavia y Portugal, 2 ene 2027)",
  "nemuro-radar-1978": "la única fuente es una nota de IUR, con derechos y sin imagen; no se conoce foto de la pantalla (docs/registros.md, Asia y Yemen, 2 ene 2027)",
  "korat-1954": "el relato está en un boletín privado de 1955, sin licencia comprobada y sin imagen (docs/registros.md, Asia y Yemen, 2 ene 2027)",
  "al-mukalla-1974": "la única fuente es la traducción de FSR, con derechos; no se conoce foto del lugar ni de las huellas (docs/registros.md, Asia y Yemen, 2 ene 2027)",
  "burkes-flat-1966": "los recortes y croquis tienen derechos; no se conoce foto libre de las luces ni de la huella (docs/registros.md, Australia y China, 2 ene 2027)",
  "ca933-mongolia-interior-1985": "no se conoce foto del anillo; solo hay noticias y un libro con derechos (docs/registros.md, Australia y China, 2 ene 2027)",
  "barbados-1984": "el cable solo se conoce transcrito, sin facsímil (docs/registros.md, tanda 47, 2 ene 2027)",
  "la-paz-illimani-1973": "la página de Skylook tiene derechos y no se conoce foto del suceso (docs/registros.md, tanda 47, 2 ene 2027)",
  "lago-qarun-1977": "la página de International UFO Reporter tiene derechos y no se conoce foto del suceso (docs/registros.md, tanda 47, 2 ene 2027)",
  "chortiatis-1981": "no se conoce foto libre de las luces ni facsímil de los diarios griegos (docs/registros.md, tanda 47, 2 ene 2027)",
  "maiquetia-1976": "el recorte de Mayoría solo está en un servicio de recortes con derechos (docs/registros.md, tanda 47, 2 ene 2027)",
  "goose-bay-2016": "la bitácora militar está en la web de CTV, con derechos, y el registro civil es texto sin imagen (docs/registros.md, tanda 48, 2 ene 2027)",
  "columbia-britanica-2016": "la bitácora militar está en la web de Motherboard, con derechos, y el registro civil es texto sin imagen (docs/registros.md, tanda 48, 2 ene 2027)",
  "lago-ontario-2016": "no se conoce foto del objeto (docs/registros.md, tanda 48, 2 ene 2027)",
  "fort-macleod-1956": "la diapositiva de Childerhose tiene derechos (docs/registros.md, tanda 48, 2 ene 2027)",
  "thunder-bay-737-1987": "no se conoce foto de la pantalla (docs/registros.md, tanda 48, 2 ene 2027)",
  "leicestershire-1978": "las fotos y la película son de particulares y los recortes tienen derechos (docs/registros.md, tanda 48, 2 ene 2027)",
  "girdle-ness-thrift-1963": "no se conoce foto libre del Thrift ni de la búsqueda (docs/registros.md, tanda 48, 2 ene 2027)",
  "silpho-1957": "las fotos del objeto y de los restos tienen derechos (docs/registros.md, tanda 48, 2 ene 2027)",
  "punta-medanos-1963": "el informe naval solo se conoce como texto extraído y no hay foto del objeto (docs/registros.md, tanda 49, 2 ene 2027)",
  "chascomus-teletransportacion-1968": "el afiche y las revistas de 1968 tienen derechos y el suceso no existió (docs/registros.md, tanda 49, 2 ene 2027)",
  "villa-carlos-paz-1968": "los dibujos de Flying Saucer Review tienen derechos; no se conoce foto (docs/registros.md, tanda 49, 2 ene 2027)",
  "duas-pontes-1962": "las páginas de la SBEDV y de Flying Saucer Review tienen derechos; no se conoce foto libre (docs/registros.md, tanda 49, 2 ene 2027)",
  "duque-de-caxias-1966": "solo se conoce el texto de Fontes en el boletín de la APRO, con derechos (docs/registros.md, tanda 49, 2 ene 2027)",
  "pratinha-sacramento-1971": "las dos noticias solo están en revistas con derechos; no se conoce foto (docs/registros.md, tanda 49, 2 ene 2027)",
  "changping-1980": "la foto de 1980 solo circula en copias de revistas, con derechos (docs/registros.md, Australia y China, 2 ene 2027)",
  "perth-1980": "el parte y los recortes están en la web de un investigador, con derechos; no se conoce foto de los discos (docs/registros.md, tanda 44, 1 ene 2027)",
  "caselle-1973": "la foto de prensa y los croquis de Gente y Stampa Sera tienen derechos; no se conoce foto libre de la luz (docs/registros.md, tanda 44, 1 ene 2027)",
  "san-petersburgo-1995": "los dibujos de los testigos están en IUR, con derechos (docs/registros.md, tanda 44, 1 ene 2027)",
  "bogota-hk1273-1977": "solo hay prensa de 1977 y revistas con derechos, sin foto de la luz (docs/registros.md, tanda 44, 1 ene 2027)",
  "jacinto-arauz-1962": "no se conoce foto de las luces ni de las huellas (docs/registros.md, tanda 45, 2 ene 2027)",
  "roosevelt-rio-1956": "las cartas de 1992 y el recorte del Register-Star tienen derechos (docs/registros.md, tanda 46, 2 ene 2027)",
  "paraiba-do-sul-1954": "no se conoce imagen del suceso ni facsímil de la prensa de Río (docs/registros.md, tanda 46, 2 ene 2027)",
  "sao-sebastiao-1956": "las fotos de Guimarães y los boletines de la SBEDV tienen derechos (docs/registros.md, tanda 46, 2 ene 2027)",
  "naviero-1967": "el dibujo de la Flying Saucer Review tiene derechos (docs/registros.md, tanda 46, 2 ene 2027)",
  "paracuru-1960": "no se conoce imagen del suceso; los boletines tienen derechos (docs/registros.md, tanda 46, 2 ene 2027)",
  "via-anchieta-1961": "no se conoce imagen del suceso; los boletines tienen derechos (docs/registros.md, tanda 46, 2 ene 2027)",
  "cheliabinsk-l29-1989": "los dibujos de Haines en IUR tienen derechos (docs/registros.md, tanda 46, 2 ene 2027)",
  "konantsevo-1989": "los dibujos de los niños, en Vokrug Sveta y la Flying Saucer Review, tienen derechos (docs/registros.md, tanda 46, 2 ene 2027)",
  "checoslovaquia-aerodromo-1959": "no se conoce imagen del suceso; la revista y su traducción tienen derechos (docs/registros.md, Europa y Turquía, 2 ene 2027)",
  "lisboa-tap-1976": "los dibujos de los pilotos tienen derechos (docs/registros.md, Europa y Turquía, 2 ene 2027)",
  "maastricht-swissair-1977": "no se conoce imagen del suceso (docs/registros.md, Europa y Turquía, 2 ene 2027)",
  "elmas-1977": "las fotos de prensa de los pilotos tienen derechos y no se conoce foto del círculo (docs/registros.md, Europa y Turquía, 2 ene 2027)",
  "san-benedetto-1978": "las fotos y el dibujo del Notiziario UFO tienen derechos y no se conoce foto libre de las luces (docs/registros.md, Europa y Turquía, 2 ene 2027)",
  "moscu-1980": "no se conoce foto de la media luna; los dibujos publicados tienen derechos (docs/registros.md, tanda 46, 2 ene 2027)",
  "kadori-1954": "no se conoce imagen del suceso ni facsímil libre de la noticia (docs/registros.md, tanda 45, 2 ene 2027)",
  "shillong-1967": "no se conoce imagen del suceso ni facsímil libre de la noticia (docs/registros.md, tanda 45, 2 ene 2027)",
  "calama-f5-1978": "no se ha publicado foto; los recortes de EFE y APRO tienen derechos (docs/registros.md, tanda 44, 1 ene 2027)",
  "santiago-1985": "las imágenes de televisión, la foto de Cerro Calán y el mapa de MUFON tienen derechos (docs/registros.md, tanda 44, 1 ene 2027)",
  "islas-virgenes-ra-ii-1970": "no se conoce foto de la luz; las de la expedición tienen derechos (docs/registros.md, tanda 42, 1 ene 2027)",
  "malvinas-falkland-avion-1961": "el expediente es texto sin fotos y el archivo no deja copiarlo desde aquí (docs/registros.md, tanda 42, 1 ene 2027)",
  "aland-bola-fuego-1946": "no se conoce foto; el diario francés y la revista tienen derechos (docs/registros.md, tanda 42, 1 ene 2027)",
  "gibraltar-drones-2025": "no se ha publicado imagen del dron; las fotos de prensa tienen derechos (docs/registros.md, tanda 42, 1 ene 2027)",
  "monstruo-saint-pierre-1935": "ni el boletín ni el diario traen imagen del animal (docs/registros.md, tanda 42, 1 ene 2027)",
  "autillo-mosquito-island-2007": "el informe no trae foto de las egagrópilas (docs/registros.md, tanda 42, 1 ene 2027)",
  // Tanda 34, África occidental y central, 1 ene 2027 (detalle en docs/registros.md); las recreaciones no cuentan:
  "tessalit-1951": "el único dibujo es la portada de Lumières dans la nuit, con derechos; no se conoce foto ni parte de vuelo de 1951",
  "yaunde-1954": "solo quedan despachos de prensa de octubre de 1954, con derechos, y revistas ufológicas sin dibujo del caso; Commons solo tiene vistas de la ciudad",
  "niamey-1968": "la única fuente es una página de Lumières dans la nuit, con derechos y sin dibujo; Commons solo tiene vistas de la ciudad",
  "concorde-eclipse-1973": "la foto es del CNRS y de agencia, con derechos, igual que los recortes de prensa de 1974; Commons no tiene nada del vuelo del eclipse",
  "lome-1974": "el único dibujo es el de Flying Saucer Review, con derechos; Commons solo tiene playas de Togo",
  "gambo-1983": "no hubo foto ni muestra; los croquis de Burnham, BBC Wildlife y Shuker y las fotos de la expedición de 2006 tienen derechos",
  "gaza-ofek-13-2023": "no hay copia libre del video ni del lanzamiento (docs/registros.md, tanda 40, 1 ene 2027)",
  "sukhumi-2008": "Interfax no trae imagen y en la foto de celular solo salió un punto (docs/registros.md, tanda 40, 1 ene 2027)",
  "tiraspol-1990": "la grabación de Saidakov no aparece y el libro no trae imágenes (docs/registros.md, tanda 40, 1 ene 2027)",
  "tskhinvali-1989": "la crónica de Respublika no trae imagen del suceso (docs/registros.md, tanda 40, 1 ene 2027)",
  "vatican-cross-1954": "no se conoce foto; los montajes y dibujos publicados tienen derechos (docs/registros.md, tanda 40, 1 ene 2027)",
  "bestia-dowa-malaui-2003": "sin foto libre del animal ni de la búsqueda; las de prensa tienen derechos (1 ene 2027)",
  "juba-globo-loon-2020": "la nota de Eye Radio no muestra los objetos y no hay foto libre de los globos sobre Juba (1 ene 2027)",
  "leribe-lesoto-1995": "los papeles falsos se publicaron en revistas sin licencia libre (1 ene 2027)",
  "saladare-asmara-1970": "las fotos del médico están en The Edge of Reality (1975), con derechos (1 ene 2027)",
  "sheila-hayter-yibuti-1951": "no hay foto del suceso y el libro de Hayter (1959) tiene derechos (1 ene 2027)",
  "touni-minwi-mauricio-1994": "no se conoce ninguna imagen del personaje; la prensa de 1994 tiene derechos (1 ene 2027)",
  "balakan-kaptar-1959": "Merezhinski no tomó la foto y las publicaciones de Porshnev no traen imagen del suceso (1 ene 2027)",
  "barein-1979": "el dibujo de UFO-Nyt (1980) tiene derechos (1 ene 2027)",
  "catar-1988": "ninguna de las notas de prensa halladas lleva foto (1 ene 2027)",
  "dubai-1978": "la foto de Salimeen solo se conoce por Arab Times, CENAP y UFO-Nyt, con derechos (1 ene 2027)",
  "jafr-al-ghad-2010": "la portada de Al Ghad tiene derechos (1 ene 2027)",
  "mary-1990": "relato sin imagen; el artículo de 1991 no se ha hallado (1 ene 2027)",
  "pamir-hombre-nieves-1957": "Pronin no tomó foto; las actas de la Academia se citan por Ilyina (2015), con derechos (1 ene 2027)",
  "shaitan-mazar-1991": "la grabación de la expedición de 1998 no se halló con licencia libre (1 ene 2027)",
  "singapur-bennet-1956": "la foto salió en la prensa de Singapur y no se ha hallado; las revistas de 1956 solo la describen (1 ene 2027)",
  "petite-ile-reunion-1975": "los dibujos y mapas son de Lumières dans la nuit, con derechos; el GEIPAN no respondió (1 ene 2027)",
  "sarramea-1957": "las revistas que lo cuentan tienen derechos y no se conocen fotos de las huellas (1 ene 2027)",
  "norte-de-china-1982": "los dibujos de los testigos están en revistas y libros chinos con derechos (docs/registros.md, 1 ene 2027)",
  "mongolia-delta-2010": "la foto de prensa tiene derechos y las de la Fuerza Aérea de EE. UU. no abren desde la nube (docs/registros.md, 1 ene 2027)",
  "conyers-san-cristobal-2023": "la policía no publicó fotos del objeto ni de lo recogido (1 ene 2027)",
  "santa-lucia-la-cosa-1994": "las fotos del gusano son de Walt Stearns, con derechos (1 ene 2027)",
  "mauren-ufo-2017": "la imagen es del Volksblatt, con derechos sin aclarar (1 ene 2027)",
  "monaco-1954": "la noticia de Le Patriote salió sin dibujo ni foto y solo se conoce por transcripción (1 ene 2027)",
  "san-marino-2017": "las fotos de Balella y Tomasella son de una revista con derechos (1 ene 2027)",
  "buena-vista-serpiente-marina-1935": "la revista no publicó imagen del animal; la ficha enlaza la carta (tanda 38, 1 ene 2027)",
  "segond-monstruo-lanchas-1957": "nadie vio al animal y la revista no publicó imagen; la página tiene derechos (tanda 38, 1 ene 2027)",
  "funafuti-amanecer-1997": "un solo informe escrito, sin fotos ni dibujos (tanda 38, 1 ene 2027)",
  "sakteng-pelo-2022": "no se conoce foto publicada del pelo; las del viaje (Live Science, BBC) tienen derechos (tanda 38, 1 ene 2027)",
  "mondulkiri-drones-2023": "el único video es de Fresh News, con derechos (tanda 38, 1 ene 2027)",
  "beira-1988": "foto del suceso no se conoce: el comandante dijo que nadie tenía cámara; el libro y el boletín de Hind y el mapa de Stratocat tienen derechos (1 ene 2027)",
  "hewaheta-1971": "solo hay dibujos en revistas con derechos (APRO, Skylook, Just Cause) (1 ene 2027)",
  "kudahuvadhoo-2014": "no se conoce una foto del avión; las imágenes de prensa son de la isla y tienen derechos (1 ene 2027)",
  "soumankoi-2024": "las fotos del aparato son de vecinos y prensa, republicadas por StratoCat sin licencia libre (1 ene 2027)",
  "tobago-cays-2011": "las fotos de la Guardia Costera salieron en iWitness News y Searchlight sin licencia libre (1 ene 2027)",
  "arun-huellas-yeti-1972": "la única foto hallada es la de McNeely en Oryx (Cambridge), con derechos (22 dic 2026)",
  "bluff-creek-huellas-1958": "la foto de Crew con el molde (Humboldt Times) y las de las huellas tienen derechos; barrido del 24 dic 2026",
  "bodmin-bestia-1995": "el informe del MAFF lleva logotipo y escudo excluidos de la licencia abierta, su figura 3 usa fotos con derechos y las del cráneo son de prensa (23 dic 2026)",
  "champ-mansi-1977": "la foto es de Sandra Mansi, con derechos, igual que las revistas que la analizan (24 dic 2026)",
  "colchane-chupacabras-2020": "las fotos de los animales son de prensa chilena, con derechos (22 dic 2026)",
  "cuero-chupacabras-2007": "las fotos del ejemplar son de prensa, de la universidad o de particulares, sin licencia abierta (22 dic 2026)",
  "dinagat-globster-2017": "las fotos son de vecinos (Facebook) y de prensa filipina, con derechos; Commons solo devuelve las de Trunko, otro caso (1 ene 2027)",
  "kting-voar-1994": "las fotos de los cuernos tienen derechos y Commons solo tiene una estatua (31 dic 2026)",
  "la-chimba-chupacabras-2008": "las fotos son de prensa chilena, con derechos (22 dic 2026)",
  "loro-nocturno-1990": "las fotos y radiografías del ejemplar son del Museo Australiano, con derechos; Commons solo tiene láminas antiguas de la especie y mapas (1 ene 2027)",
  "marozi-1931": "no se halló imagen libre de la piel del museo de Londres, y la lámina de The Spotted Lion (1937) no tiene estatus comprobado (24 dic 2026)",
  "menlung-huellas-shipton-1951": "la foto de Shipton tiene derechos en el Reino Unido hasta 2048 y Commons la borró el 5 dic 2026; se enlaza el Alpine Journal",
  "moa-craigieburn-1993": "la foto de Freaney tiene derechos; Commons sin resultados (1 ene 2027)",
  "mokele-mbembe-agnagna-1983": "no se conoce foto del animal y las imágenes de la expedición salieron en Cryptozoology, con derechos; Commons sin resultados (1 ene 2027)",
  "ness-foto-cirujano-1934": "la autoría que declara Commons contradice al hijo de Wetherell, así que los derechos no están claros (24 dic 2026)",
  "ness-policia-1938": "la carta de Fraser es del archivo escocés, que solo permite uso educativo (21 dic 2026)",
  "pangboche-dedo-yeti-2011": "las fotos del dedo son del museo y de prensa, con derechos; la de la mano en Commons (LIFE, 1961) se declara de dominio público por falta de renovación, sin prueba de ello (1 ene 2027)",
  "puerto-rico-chupacabras-1995": "solo aparecieron fotos de prensa o de particulares, sin licencia abierta (22 dic 2026)",
  "ri-nueva-irlanda-1985": "las fotos del animal salieron en Cryptozoology, con derechos; Commons sin resultados (1 ene 2027)",
  "sirena-enjuin-2023": "las fotos y tomografías son de la Universidad de Artes y Ciencias de Kurashiki, con derechos; Commons sin resultados (1 ene 2027)",
  "tilacino-naarding-1982": "no se conoce foto del avistamiento y las imágenes de Australian Natural History (1984) tienen derechos; Commons sin resultados (1 ene 2027)",
  "oregon-f15-2017": "las grabaciones y el radar de la FAA solo se hallaron en los videos de The War Zone, con derechos; archive.org sin resultados; Commons solo mostró fotos genéricas del 142.º Ala, que no son del suceso; Commons y Openverse no respondieron por límite de consultas (31 dic 2026)",
  "san-jose-valderas-1967": "las fotos salieron en la prensa y en el libro de Ribera y Farriols, con derechos; la copia de Commons figura como dominio público solo por «autor anónimo (1967)», motivo insuficiente; archive.org solo tiene Magonia 47, con derechos; Openverse no respondió por límite de consultas (31 dic 2026)",
  "alto-nanay-pelacaras-2023": "las fotos y videos son de RPP, Infonoti y vecinos, con derechos y con menores a la vista; el acta policial no se conoce publicada; Commons y Openverse no respondieron por límite de consultas (31 dic 2026)",
  "hombre-mono-delhi-2001": "los retratos policiales y las fotos de 2001 son de prensa india y agencias, con derechos; archive.org seco; Commons y Openverse no respondieron por límite de consultas (31 dic 2026)",
  "georgia-bigfoot-2008": "las fotos son de prensa y de los promotores, con derechos; archive.org solo tiene audio de radio; el archivo de Commons DeadBigfoot.jpg ya no existe; Openverse no respondió por límite de consultas (31 dic 2026)",
  "loveland-frogman-1972": "el recorte de The Cincinnati Post (1972) y el dibujo de los policías tienen derechos; Commons solo tiene una impresión artística, que no es del suceso; Openverse no respondió por límite de consultas (31 dic 2026)",
  "enfield-monstruo-1973": "la prensa de 1973 (AP, Reading Eagle) tiene derechos; no se conoce parte policial publicado; Commons sin resultados para «Enfield Monster»; Openverse no respondió por límite de consultas (31 dic 2026)",
  "big-muddy-murphysboro-1973": "los partes y las fotos de las marcas son de la policía de Murphysboro, sin licencia declarada y con datos de particulares y menores; dibujos de testigos y prensa con derechos; Commons sin resultados; Openverse no respondió por límite de consultas (31 dic 2026)",
  "dover-demon-1977": "los dibujos de los testigos y la prensa tienen derechos; Commons solo tiene una recreación de un usuario (2023), que no es del suceso; Openverse no respondió por límite de consultas (31 dic 2026)",
  "lake-worth-monstruo-1969": "la foto de Allen Plaster (1969) y las del Fort Worth Star-Telegram tienen derechos; archive.org sin prensa de 1969 sobre el caso; Commons sin resultados para «Greer Island» y «Fort Worth Nature Center», y con límite de consultas para «Lake Worth Monster»; Openverse no dio resultados válidos (31 dic 2026)",
  "hombre-lagarto-scape-ore-1988": "las fotos y dibujos de 1988 son de prensa (The State, USA Today, Sumter Item), con derechos; el expediente del sheriff no se conoce publicado; Commons sin resultados del caso (31 dic 2026)",
  "santo-domingo-los-rios-1978": "las únicas imágenes conocidas son las de Stendek 38 (1979) y las revistas que lo copiaron, con derechos; no se conoce foto, parte oficial ni prensa del suceso; archive.org seco; Commons y Openverse no respondieron por límite de consultas (29 dic 2026)",
  "lehi-pat-roach-1973": "los tres dibujos de Roach y las fotos de 1975 son de los libros y el blog de Randle, con derechos; el parte policial no se ha publicado; archive.org y la hemeroteca digital de Utah secos; Commons y Openverse no respondieron por límite de consultas (26 dic 2026)",
  "uruguay-luces-starlink-2026": "las fotos y videos de los vecinos son de prensa y redes, sin licencia libre; el resumen de la Fuerza Aérea solo se conoce por la prensa; Commons sin resultados (26 dic 2026)",
  "jenglot-2009": "las figuras del artículo son © Penerbit USM («For permission, please email»), sin licencia libre, y no muestran los jenglots enteros; las fotos de prensa y blogs no tienen licencia; Commons y Openverse sin resultados (22 dic 2026)",
  "bulawayo-1985": "la única fuente es el boletín de BUFORA n.º 21 (1986), con derechos; no se conoce documento oficial publicado de la Fuerza Aérea de Zimbabue ni hemeroteca accesible de The Herald o The Chronicle; archive.org seco",
  "colombia-globo-2023": "la FAC solo publicó un comunicado de texto con su escudo y su sitio prohíbe la reproducción; el Pentágono no difundió imagen del globo sobre Latinoamérica; DVIDS, Commons y archive.org secos",
  "ariel-school-1994": "artefactos con copyright (dibujos, footage BBC 1994); sin contextual libre no engañosa",
  "bosque-chile-2010": "Commons seco; sin imagen libre del incidente",
  "byelokoroviche-1982": "Commons seco; sin imagen libre del incidente",
  "delphos-ring-1971": "Commons seco; sin imagen libre del incidente",
  "val-johnson-1979": "solo una reconstrucción amateur y un doc CIA ajeno — ambos engañosos",
  // Barrido de oct 2026 (Commons + archive.org + Openverse, detalle en docs/registros.md):
  "bledsoe-cape-fear-2007": "testimonio personal; solo fotos y entrevistas con copyright; barrido seco",
  "china-spiral-1981": "fotos de la prensa china de 1981 con copyright; barrido seco",
  "dr-x-1968": "testigo anónimo; solo Flying Saucer Review (copyright) y un vídeo de un canal privado",
  "friendship-island-chile-1984": "contactados sin documento; solo prensa y TV con copyright; barrido seco",
  "pampa-soledad-1974": "contactados; prensa chilena con copyright; barrido seco",
  "schirmer-ashland-1967": "Informe Condon de licencia dudosa; el «Herbert Schirmer» de Commons es un homónimo alemán",
  "haynesville-1966": "Informe Condon de licencia dudosa (tarjeta de enlace por decisión del dueño); Blue Book en archive.org no tiene el caso de dic 1966 (el «Hayesville La» es otro, de sep 1966); Commons seco",
  "vilas-boas-1957": "la foto de Commons es de un homónimo; Flying Saucer Review con copyright; textos de archive.org sin licencia",
  // Barrido del 14 nov 2026 (detalle en docs/registros.md):
  "haderslev-maarup-1970": "solo UFO-Nyt de SUFOI (copyright); Commons seco",
  "ingolstadt-1979": "solo MUFON-CES y el libro de Ludwiger (copyright); Commons seco",
  "langenargen-1977": "informe de MUFON-CES y libro de Ludwiger (copyright); Commons seco",
  "nagora-steiermark-1971": "las fotos de Nagora tienen copyright; Commons seco",
  "omdurman-2015": "solo prensa; no se publicaron fotos de los restos ni datos del radar; Commons seco con «Wadi Seidna»",
  "vaddo-1956": "la foto de la pieza sale de UFO-Sverige y Nordic UFO Newsletter (copyright); Commons seco",
  // Ficha nueva del 16 nov 2026 (detalle en docs/registros.md):
  // Ficha nueva del 17 nov 2026 (detalle en docs/registros.md):
  // Ficha nueva del 24 nov 2026 (detalle en docs/registros.md):
  // Ficha nueva del 25 nov 2026 (detalle en docs/registros.md):
  // Ficha nueva del 25 nov 2026 (detalle en docs/registros.md):
  // Ficha nueva del 26 nov 2026 (detalle en docs/registros.md):
  "tecolutla-monstruo-casitas-1969": "las fotos de 1969 son de Bernardo Villa en los Anales del IB-UNAM, que no declaran licencia; Commons y archive.org sin resultados del caso; las fotos CC BY-SA del cráneo del museo de Tecolutla (Commons/Openverse) no tienen procedencia documentada: ninguna fuente liga ese cráneo al ejemplar de 1969",
  "sinaloa-onza-1986": "las fotos del ejemplar (ISC Newsletter 1986, Dratch et al. 1996) son © International Society of Cryptozoology y los ítems de archive.org no traen licencia; Commons solo da pumas genéricos y Openverse dio error",
  "hoeven-van-den-broeke-2018": "las fotos de Van den Broeke son «All rights reserved» (BLT prohíbe reproducirlas) y los videos de Gazecki en Vimeo no tienen licencia; Commons solo tiene fotos de contexto de la Palingstraat y retratos, sin registro del suceso",
  "buga-esfera-2025": "los videos son del canal de YouTube de Germany Company y de Maussan Televisión, sin licencia; no se conoce publicación original en X de su autor ni video de una institución",
  "metepec-ser-2007": "las imágenes del ser son de Maussan y del documental de Channel 4 (Wild Dream Films), con copyright; Commons y Openverse sin resultados del caso, archive.org solo material ajeno o sin licencia",
  "ness-nessiteras-1975": "las fotos de 1972 y 1975 son de la Academy of Applied Science y las revistas que las publicaron (Nature, Technology Review, Science News, Skeptical Inquirer) tienen copyright; las dos copias de Commons están subidas como obra propia por un tercero y no se admiten",
  "arteaga-hombre-pajaro-2021": "la foto de La Prensa de Coahuila y el video de Vanguardia tienen derechos del medio; sin comunicado oficial con imagen; Commons solo trae fotos de usuarios del pueblo y archive.org nada del suceso",
  "plains-huellas-2003": "el único documento es un artículo del Clark Fork Valley Press con fotos de sus autores (copyright), que el Servicio Forestal publicó en su sala FOIA; va como enlace; Commons y archive.org secos, Openverse dio 429",
  "momias-lima-peritaje-2024": "las fotos del Ministerio de Cultura en gob.pe no declaran licencia y gob.pe no publica condiciones de reutilización; Andina, EFE, AP y la prensa tienen copyright; Commons solo trae momias antiguas de la cultura Nazca",
  // Ficha nueva del 4 dic 2026 (detalle en docs/registros.md):
  "villers-luxeuil-2019": "el informe de encuesta y los cuestionarios del GEIPAN son © CNES y su aviso legal solo permite la copia privada o educativa (van como enlace); Commons solo tiene fotos del pueblo de 2016, y archive.org y Openverse no dan nada del suceso",
  // Ficha nueva del 1 dic 2026 (detalle en docs/registros.md):
  "nalchik-1989": "el único documento es la traducción por fax del informe soviético, en un PDF de KLAS-TV sin licencia, sin los dibujos 1 a 3 que cita; Commons, archive.org y Openverse no tienen nada del suceso",
  // Ficha nueva del 30 nov 2026 (detalle en docs/registros.md):
  "leon-nicaragua-chupacabras-2000": "las fotos del esqueleto y de la finca son de La Prensa y de la televisión nicaragüense, con derechos del medio; Commons solo trae paisajes y mapas de Malpaisillo, Openverse tres fotos del pueblo sin relación con el caso y archive.org solo un libro en préstamo",
  "ubate-chupacabras-2015": "las fotos de las notas son de cortesía, de un veterinario o de blogs, y la de Blu Radio es de AFP; el video de la CAR no está localizado; Commons solo trae fotos de contexto de Sutatausa, y Openverse y archive.org no dan nada del suceso",
  // Ficha nueva del 29 nov 2026 (detalle en docs/registros.md):
  "colbun-2010": "la grabación es de Meganoticias (Mega) y de Nippon Television Network, con copyright; solo circula en copias de YouTube y del blog Ufologia sin licencia; los fotogramas de AION en La Voz del Norte ya no cargan; Commons y archive.org sin nada del suceso",
  // Ficha nueva del 18 nov 2026 (detalle en docs/registros.md):
  "las-vegas-patio-2023": "los videos de la LVMPD están en YouTube, sin licencia y fuera de los reproductores del visor; los datos de la AMS prohíben redistribuir; Commons y archive.org secos",
  // Serie de abducciones, barrido del 19 nov 2026 (detalle en docs/registros.md):
  "andreasson-ashburnham-1967": "sin documento oficial; libro de Fowler y dibujos de Betty con copyright; Blue Book de ene 1967 en Massachusetts es otro caso (Westover); Openverse, que indexa Commons, solo da fotos del pueblo",
  "moody-alamogordo-1975": "sin documento oficial (posterior a Blue Book); los boletines de APRO llevan aviso de copyright de 1975-1976; la búsqueda en Commons y Openverse no da nada",
  "cergy-pontoise-1979": "la nota técnica n.º 6 del GEPAN es © CNES (va como enlace); prensa y BUFORA con copyright; Openverse seco y Wikipedia sin imágenes del caso",
  "aveley-1974": "investigación civil sin expediente del MoD en The National Archives; Flying Saucer Review con copyright; Openverse seco y Wikipedia sin imágenes del caso",
  // Decisión del dueño del 19 nov 2026 (D1): los extractos de licencia dudosa pasan a enlace (detalle en docs/registros.md):
  "aalborg-haesum-1976": "el archivo OVNI del FTK danés se publicó sin licencia declarada y la ley danesa (art. 9) no consta que cubra cuestionarios militares internos; queda como enlace al espejo de UFOScans",
  // Ficha nueva del 23 nov 2026 (detalle en docs/registros.md):
  "plesetsk-medusa-2026": "los videos de la «medusa» son de particulares y prensa con copyright; el video del Ministerio de Defensa (solo el despegue) está en Telegram sin licencia y mil.ru no responde; Commons y archive.org secos",
  "hong-kong-2010": "las fotos de la cámara de Cheung Chau son del Observatorio de Hong Kong, que solo autoriza reproducirlas con fines no comerciales y previa aceptación de sus condiciones; quedan como enlace; Commons y archive.org secos",
  "angren-starlink-2025": "el clip de Angren es de suscriptores de Kun.uz, publicado por el diario con su logotipo y sin licencia; Uzbekcosmos no publicó imagen; Commons y archive.org secos",
  // Ficha nueva del 24 nov 2026 (detalle en docs/registros.md):
  "soroca-globo-2023": "ni el Ministerio de Defensa rumano ni la Autoridad Aeronáutica Civil moldava publicaron imagen del objeto; el video que circuló no tiene autor ni licencia; Commons y archive.org secos",
  // Ficha nueva del 3 dic 2026 (detalle en docs/registros.md):
  "sabah-medusa-larga-marcha-2026": "los videos de Kota Kinabalu son de particulares en Threads y X, sin licencia; MYSA solo publicó en Facebook y mysa.gov.my no responde; la foto de la Armada filipina es de otro lugar y su licencia no está declarada; la foto del despegue es de CGTN (CMG) con copyright; Commons y archive.org secos",
  // Ficha nueva del 3 dic 2026 (detalle en docs/registros.md):
  "tivat-dubrovnik-1975": "el único documento es el boletín de APRO, con derechos; no se conoce foto de la luz ni la cinta de la torre (1 ene 2027)",
  "guadalupe-1959": "la carta de Gascon solo consta en el boletín de la SAF y en LDLN 57, con derechos; no hay foto de las luces (1 ene 2027)",
  "kourou-1977": "la web del GEIPAN no respondió (503) y del caso solo se conoce el resumen; nadie fotografió la luz ni la cometa (1 ene 2027)",
  "philipsburg-1990": "relato de un solo testigo, sin foto ni documento; la página que lo publicó tiene derechos (1 ene 2027)",
  "san-martin-2023": "los videos y fotos del halo son de particulares y de prensa, con derechos (1 ene 2027)",
  "zuiyo-maru-1977": "las cinco fotos y el dibujo de Michihiko Yano son de la tripulación y de la compañía Taiyo, sin licencia; el volumen de 1978 no está digitalizado y la figura de Tamura (1979) es de la revista Kagaku to Seibutsu, sin licencia libre; Commons, Openverse y archive.org sin nada del suceso con licencia",
  // Ficha nueva del 4 dic 2026 (detalle en docs/registros.md):
  "bluff-creek-patterson-gimlin-1967": "la película es de Patterson, que la registró en 1967, y sus derechos se disputaron después; los fotogramas de Commons están propuestos para borrado (12 nov 2026) por dudas sobre el dominio público, los ítems de archive.org no tienen licencia verificable y la foto del molde es del Museo Estatal de Arizona, sin licencia; Openverse dio 429",
  // Ficha nueva del 18 dic 2026 (detalle en docs/registros.md):
  "faridpur-objeto-derribado-2026": "el mensaje de la ISPR es solo texto y las obras del Gobierno de Bangladés tienen derechos; las fotos de los restos y de Charkumari son de Prothom Alo y otros diarios, con copyright; isprbd.mil.bd no responde; Commons y archive.org secos",
  // Fichas nuevas del 1 ene 2027 (detalle en docs/registros.md):
  "seman-2007": "los relatos no mencionan foto ni parte de servicio; no se conoce la noticia original de 2007",
  "andorra-enclar-1967": "el único artículo (Flying Saucer Review 13-6, 1967) no lleva fotos ni dibujos y tiene derechos",
  "logoisk-2006": "el único intento de foto salió negro; las imágenes y los planos de Ufokom tienen derechos",
  "gornji-lajici-2007": "las fotos de las piedras son de prensa, con derechos; no se conoce informe de análisis",
  "luxemburgo-1986": "no se conoce foto del paso; los dibujos y el mapa de Sauval (Ciel et Terre, 1986) y los diarios tienen derechos",
  "karbinci-2012": "el video es de Mentor Saiti (YouTube), sin licencia libre, y las demás imágenes son de prensa y de la empresa",
  "xemxija-1989": "la foto salió en The Times (Malta) y en Hyphen (1991), con derechos; el negativo se lo llevó el turista",
  // Ficha nueva del 18 dic 2026 (detalle en docs/registros.md):
  "delta-dl500-oklahoma-2026": "no hay imagen de las luces: el audio del control aéreo es de FlightDeck y Flightdrama, sin licencia, sobre una animación del avión; ni Delta ni la FAA publicaron nada; Commons solo tiene fotos del avión en otros vuelos (contexto) y archive.org está seco",
};

// Guard: la exención no puede volverse un desván. Si un caso exento consiguió
// visual (o desapareció), su entrada quedó rancia y hay que sacarla del mapa
// —si no, la lista esconde progreso real y se pudre como se pudrió la
// recomendación de `nationalarchives.gov.uk`—.
const idsVivos = new Set(cases.map((c) => c.id));
for (const [id, motivo] of Object.entries(VISUAL_CERRADO_POR_LICENCIA)) {
  if (!idsVivos.has(id)) {
    record("WARN", casesDir, 0, `E21 exención rancia: «${id}» está en VISUAL_CERRADO_POR_LICENCIA pero el caso ya no existe. Sacarlo del mapa.`);
  } else if (hasVisualAsset(cases.find((c) => c.id === id))) {
    record("WARN", casesDir, 0, `E21 exención rancia: «${id}» ya tiene visual pero sigue exento por «${motivo}». Sacarlo del mapa para que el backlog no esconda el progreso.`);
  }
}

const noVisual = cases.filter((c) => !hasVisualAsset(c));
const accionables = noVisual.filter((c) => !VISUAL_CERRADO_POR_LICENCIA[c.id]);
const cerrados = noVisual.length - accionables.length;
if (accionables.length > 0) {
  const byTier = { S: 0, A: 0, B: 0 };
  for (const c of accionables) byTier[c.tier] = (byTier[c.tier] || 0) + 1;
  const sampleS = accionables
    .filter((c) => c.tier === "S")
    .slice(0, 12)
    .map((c) => `${c.id}`)
    .join(", ");
  record(
    "WARN",
    casesDir,
    0,
    `E21 visual: ${accionables.length}/${cases.length} casos sin PDF ni imagen y ACCIONABLES ` +
      `(ni documents[] ni primaryDocument ni featuredDoc), más ${cerrados} cerrados por licencia ` +
      `según docs/registros.md. Backlog accionable por tier: ` +
      `S×${byTier.S} A×${byTier.A} B×${byTier.B}. Rehostear en /pursue o el ` +
      `bucket (war.gov bloquea el embed), prioridad S→A→B. Tier S pendientes: ${sampleS || "—"}`,
  );
}

// ─── 9f1. RULE E64: forma de los perfiles de actores (ERROR) ──────────────
//
// Los perfiles no pasaban por ninguna sonda de prosa, y el de Burlison llegó a
// tener las credenciales en inglés en la página española, títulos de documento
// de 370 a 473 caracteres (el visor los muestra enteros, como un párrafo) y
// comillas simples rectas, que estaban en 48 de 141 resúmenes (dic 2026,
// decisión del dueño). Vigila tres cosas: credenciales ES idénticas a las EN,
// comillas simples rectas de apertura en credenciales y resúmenes, y títulos
// de documento de más de 200 caracteres (el detalle va en `description`).
{
  const TITULO_MAX = 200;
  const comillaSimple = /(?<![\w'])'[A-Za-zÀ-ÿ0-9]/;
  const fallos = [];
  for (const r of researchers) {
    if (r.credentials && r.credentials === r.credentials_en)
      fallos.push(`${r.id}: credentials (ES) igual a credentials_en`);
    for (const k of ["credentials", "credentials_en", "bio_short", "bio_short_en"])
      if (r[k] && comillaSimple.test(r[k])) fallos.push(`${r.id}: comilla simple recta en ${k}`);
    for (const d of r.documents ?? [])
      for (const k of ["title", "title_en"])
        if (d[k] && d[k].length > TITULO_MAX)
          fallos.push(`${r.id}: ${k} de documento con ${d[k].length} caracteres`);
  }
  if (fallos.length)
    record(
      "ERROR",
      path.join(root, "data", "researchers.json"),
      0,
      `E64 perfiles de actores: ${fallos.length} fallo(s) de forma: ${fallos.slice(0, 8).join("; ")}. Credenciales en español en el campo ES, comillas «» (ES) o "" (EN) y títulos de documento de ${TITULO_MAX} caracteres o menos, con el detalle en description.`,
    );
}

// ─── 9f2. RULE E63: proceso de las fichas nuevas (ERROR) ──────────────────
//
// Dos pasos de /nuevo-caso dependían de que alguien se acordara, y los dos
// fallaron en la serie de abducciones de nov 2026 (análisis de la
// orquestación): (a) el registro de hallazgos del verificador
// (docs/hallazgos-verificacion.md) solo existe si se anota, y nada lo
// comprobaba; (b) E21 es WARN, y la serie llevó su backlog accionable de 0 a 6
// con todos los checks en verde. Desde el num 529 (la primera ficha del
// registro) toda ficha debe tener al menos una fila en el registro, aunque sea
// «sin hallazgos»; desde el 535 (la primera creada después de esta regla),
// un visual embebido o una exención en VISUAL_CERRADO_POR_LICENCIA con su
// barrido en docs/registros.md. Las seis de la serie quedaron resueltas el 19 nov 2026:
// dos con documento embebido y cuatro exentas.
{
  const LEDGER_DESDE_NUM = 529;
  const VISUAL_DESDE_NUM = 535;
  const ledgerPath = path.join(root, "..", "docs", "hallazgos-verificacion.md");
  if (!fs.existsSync(ledgerPath)) {
    record("ERROR", "docs/hallazgos-verificacion.md", 0, "E63 el registro de hallazgos no existe: la regla está ciega, no verde.");
  } else {
    const ledger = fs.readFileSync(ledgerPath, "utf-8");
    const enRegistro = new Set([...ledger.matchAll(/^\|\s*([a-z0-9-]+)\s*\|/gm)].map((m) => m[1]));
    const sinFila = cases.filter((c) => c.num >= LEDGER_DESDE_NUM && !enRegistro.has(c.id)).map((c) => c.id);
    if (sinFila.length)
      record("ERROR", casesDir, 0, `E63 fichas nuevas sin fila en docs/hallazgos-verificacion.md: ${sinFila.join(", ")}. Anota los hallazgos del verificador y del lector (paso 5c de /nuevo-caso), o una fila «sin hallazgos».`);
  }
  const sinVisual = cases.filter((c) => c.num >= VISUAL_DESDE_NUM && !hasVisualAsset(c) && !(c.id in VISUAL_CERRADO_POR_LICENCIA)).map((c) => c.id);
  if (sinVisual.length)
    record("ERROR", casesDir, 0, `E63 fichas nuevas sin visual: ${sinVisual.join(", ")}. Embebe un documento o imagen de la fuente, o anota el barrido agotado en docs/registros.md y la exención en VISUAL_CERRADO_POR_LICENCIA.`);
}

// ─── 9g. RULE M2 + agregado MECE (posterior) ──────────────────────────────
//
// Modelo MECE (lib/meceModel.ts): cada caso reparte el 100% sobre 6 narrativas
// mutuamente excluyentes. La presencia, las 6 claves y la suma (antigua M1) las
// valida validate-schema.mjs desde nov 2026; aquí queda lo que no está allí:
//   M2 · si la masa mundano_natural ≥ 15%, el caso DEBE declarar `mundanoType`
//        (misid|natural|fraude): la vista expandida abre esa masa por sub-tipo
//        y sin el campo cae en "misid" por default (misclasificación silenciosa).
//   + el agregado Σ esperado que imprime el resumen.
const MECE_CLASSES_AUDIT = [
  "mundano_natural", "humana_clasificada", "adversaria", "nohumano_encubierto", "nohumano_abierto", "indet",
];
let mecePosteriorCount = 0;
const meceAgg = Object.fromEntries(MECE_CLASSES_AUDIT.map((k) => [k, 0]));
for (const c of uapCases) {
  const file = path.join(casesDir, c.id + ".json");
  const p = c.posterior;
  // Forma inválida: la reporta validate-schema.mjs (corre antes en el prebuild).
  if (!p || MECE_CLASSES_AUDIT.some((k) => typeof p[k] !== "number")) continue;
  const total = MECE_CLASSES_AUDIT.reduce((acc, k) => acc + p[k], 0);
  // M2 · clasificación forzada sin default silencioso: si un caso tiene masa
  // mundano_natural significativa (≥15%), en la vista expandida esa masa se
  // abre en misid/natural/fraude según `mundanoType`. Sin el campo, el código
  // cae en "misid" por defecto (lib/meceModel.ts) → misclasificación silenciosa.
  // Se exige declararlo explícitamente.
  const MUNDANO_TYPES = ["misid", "natural", "fraude", "instrumento", "psicosocial", "sin_propuesta", "folclore"];
  if (total > 0 && p.mundano_natural / total >= 0.15 && !MUNDANO_TYPES.includes(c.mundanoType)) {
    record(
      "ERROR",
      file,
      0,
      `M2: "${c.id}" tiene mundano_natural=${(p.mundano_natural / total).toFixed(2)} pero sin mundanoType (caería en "misid" por default) — declarar ${MUNDANO_TYPES.join("|")}`,
    );
  }
  mecePosteriorCount++;
  for (const k of MECE_CLASSES_AUDIT) meceAgg[k] += p[k];
}

// ─── 9h. RULE E14: orphan taxonomy — patterns sin caso (WARN) ────────────
//
// Un patrón vive en patterns.json y se referencia desde case.patterns. Un
// patrón que ningún caso usa es taxonomía muerta: o falta enlazarlo a casos
// que lo ejemplifican, o sobra. WARN agregado (mismo patrón que E9/E13). Los
// frameworks NO se referencian a nivel de caso, así que esta regla solo aplica
// a patterns (la integridad referencial de los ids usados la cubre el schema).

const usedPatterns = new Set();
for (const c of cases) for (const p of c.patterns || []) usedPatterns.add(p);
const orphanPatterns = patternList
  .map((p) => p.id || p.slug)
  .filter((id) => id && !usedPatterns.has(id));
if (orphanPatterns.length > 0) {
  record(
    "WARN",
    path.join(root, "data", "patterns.json"),
    0,
    `E14 taxonomía: ${orphanPatterns.length}/${patternList.length} patrones sin ningún caso que los use: ${orphanPatterns.join(", ")} — enlazar a casos que los ejemplifiquen o retirar`,
  );
}

// ─── 9i. RULE E15: JSON-LD prohibido — @type "Event" (ERROR) ─────────────
//
// Anti-pattern documentado (CLAUDE.md): Google aplica el validador de eventos
// comerciales a `Event` y exige organizer/performer/offers. Los casos usan
// Article + contentLocation:Place. Esta regla rompe el build si reaparece un
// JSON-LD `@type: "Event"` en cualquier .ts/.tsx de app/ y lib/ o .tsx de
// components/ (no caza addEventListener ni tipos de React: exige el par
// `@type … "Event"` propio del JSON-LD). Absorbió a la antigua E18c, que
// repetía la misma sonda sobre app/**/*.ts.

const EVENT_LD_RE = /["']?@type["']?\s*:\s*["']Event["']/;
const ldScanFiles = [
  ...walk(path.join(root, "app"), [".tsx", ".ts"]),
  ...walk(path.join(root, "components"), [".tsx"]),
  ...walk(path.join(root, "lib"), [".ts", ".tsx"]),
];
for (const file of ldScanFiles) {
  const lines = fs.readFileSync(file, "utf-8").split("\n");
  lines.forEach((line, i) => {
    if (EVENT_LD_RE.test(line)) {
      record(
        "ERROR",
        file,
        i + 1,
        `E15 JSON-LD: '@type: "Event"' prohibido (Google exige organizer/performer/offers) — usar Article + contentLocation:Place`,
      );
    }
  });
}

// ─── 9j. RULE E16: presupuesto SSG — client components (WARN) ────────────
//
// El proyecto prioriza server components (zero JS shipped). Cada "use client"
// envía JS al cliente. No se prohíben (el explorador BI los necesita), pero se
// vigila el total contra un techo para que el crecimiento sea visible y
// deliberado, no por goteo. WARN, no ERROR.

const CLIENT_BUDGET = 46; // 46 desde el 17 nov 2026: SupportButton (medición de intención de apoyo)
const CLIENT_DIRECTIVE = /^\s*["']use client["']/;
const clientScanFiles = [
  ...walk(path.join(root, "app"), [".tsx", ".ts"]),
  ...walk(path.join(root, "components"), [".tsx", ".ts"]),
];
const clientComponents = clientScanFiles.filter((f) =>
  CLIENT_DIRECTIVE.test(fs.readFileSync(f, "utf-8")),
);
if (clientComponents.length > CLIENT_BUDGET) {
  record(
    "WARN",
    path.join(root, "components"),
    0,
    `E16 SSG: ${clientComponents.length} client components (techo ${CLIENT_BUDGET}) — revisar si alguno puede ser server component; subir el techo solo si el crecimiento es deliberado`,
  );
}

// ─── 9j-bis. RULE E18: guardrails de anti-patterns (enforce lo documentado) ─
//
// Promueve anti-patterns de `## Anti-patterns conocidos` (CLAUDE.md) de
// "desaconsejado" a "rompe el build": una violación es ERROR en CI en vez de
// depender de que alguien recuerde la regla. Sondas deterministas y baratas
// (lectura + regex), sin node_modules. La cuarta candidata —clases Tailwind
// dinámicas— se deja como doc: chequearla sin falsos positivos (comentarios,
// strings) es frágil, así que no se blinda.

// 18a — lib/data.ts no debe importar fs (lo bundlea WorldMap.tsx, client → webpack falla)
const dataTsPath = path.join(root, "lib", "data.ts");
if (fs.existsSync(dataTsPath)) {
  const src = fs.readFileSync(dataTsPath, "utf-8");
  if (/\bfrom\s+["']node:fs["']|\bfrom\s+["']fs["']|require\(\s*["']fs["']\s*\)/.test(src)) {
    record("ERROR", dataTsPath, 0, "E18a: lib/data.ts importa fs — lo bundlea un client component (WorldMap.tsx) y webpack falla. Cargar datos vía JSON import, no fs.");
  }
}

// 18b — sin `node:` scheme en imports del código bundleado por Next (app/components/lib).
// scripts/ SÍ usa node: legítimamente (no lo bundlea Next) y queda excluido.
const NODE_SCHEME = /\bfrom\s+["']node:/;
for (const f of [
  ...walk(path.join(root, "app"), [".tsx", ".ts"]),
  ...walk(path.join(root, "components"), [".tsx", ".ts"]),
  ...walk(path.join(root, "lib"), [".tsx", ".ts"]),
]) {
  fs.readFileSync(f, "utf-8").split("\n").forEach((ln, i) => {
    if (NODE_SCHEME.test(ln) && !ln.trimStart().startsWith("//")) {
      record("ERROR", f, i + 1, `E18b: import con \`node:\` scheme (${ln.trim()}) — Next no lo resuelve en el bundle. Usar el especificador sin prefijo (fs, path…).`);
    }
  });
}

// 18d — la superficie del explorer (BI cliente) no debe importar el corpus
// completo. `lib/data` y `lib/meceModel` (que hace `import { cases } from
// "./data"`) arrastran los ~4 MB de cases.json; embutirlos en el chunk del
// laboratorio es el anti-pattern del LCP (CLAUDE.md). El explorer debe usar el
// slim `lib/dataClient` (permitido) y, para etiquetas MECE, `lib/meceClasses`
// (data-free). Blinda el diseño del PR #636. La `["']` de cierre tras el
// especificador evita falsos positivos con `dataClient`/`meceClasses`.
const CORPUS_IMPORT = /\b(?:import|export)\b[^\n]*\bfrom\s+["'](?:@\/lib\/|\.\.?\/)(data|meceModel)["']/;
for (const f of [
  ...walk(path.join(root, "lib", "explorer"), [".ts", ".tsx"]),
  ...walk(path.join(root, "components", "explorer"), [".ts", ".tsx"]),
]) {
  fs.readFileSync(f, "utf-8").split("\n").forEach((ln, i) => {
    const m = ln.match(CORPUS_IMPORT);
    if (m && !ln.trimStart().startsWith("//")) {
      record("ERROR", f, i + 1, `E18d: ${path.relative(root, f)} importa lib/${m[1]} — el explorer es alcanzable por un client component; esto embutiría el corpus completo en el chunk del laboratorio (LCP killer). Usa lib/dataClient (slim) o lib/meceClasses (data-free).`);
    }
  });
}

// 18d-bis — `lib/meceClasses.ts` debe permanecer DATA-FREE (importar solo tipos)
// para que el explorer cliente lo consuma sin arrastrar el corpus. Es la válvula
// del PR #636: si alguien le agrega un import de datos, el blindaje 18d se rompe
// en silencio. Permitido: `./types` / `@/lib/types` (y cualquier `import type`).
const meceClassesPath = path.join(root, "lib", "meceClasses.ts");
if (fs.existsSync(meceClassesPath)) {
  fs.readFileSync(meceClassesPath, "utf-8").split("\n").forEach((ln, i) => {
    const t = ln.trimStart();
    if (!/^(import|export)\b/.test(t)) return; // ignora comentarios/JSDoc y prosa
    if (/^import\s+type\b/.test(t)) return; // los type-only imports se borran en build
    const imp = t.match(/\bfrom\s+["']([^"']+)["']/);
    if (imp && !/^(\.\/types|@\/lib\/types)$/.test(imp[1])) {
      record("ERROR", meceClassesPath, i + 1, `E18d: lib/meceClasses.ts importa valores de "${imp[1]}" — debe quedar data-free (solo tipos) para que el explorer cliente lo use sin arrastrar lib/data (anti-pattern del LCP). Mueve la lógica con dependencias de datos a lib/meceModel.`);
    }
  });
}

// ─── 9j-ter. RULE E19: guardrails del módulo de tracking (ERROR) ────────────
//
// Blinda las lecciones del blindaje anti-bot del contador (jul 2026, PRs
// #577/#578) contra regresiones. Sondas deterministas (lectura + regex), sin
// node_modules ni red — verifican el CÓDIGO cliente y el registro de
// migraciones; la salud del gate server-side (Supabase) no es verificable en
// build y se vigila con la sonda viva (Routine diaria de la sesión).
{
  const beaconPath = path.join(root, "components", "VisitorBeacon.tsx");
  if (!fs.existsSync(beaconPath)) {
    record("ERROR", beaconPath, 0, "E19: components/VisitorBeacon.tsx no existe — el contador de visitas perdió su beacon.");
  } else {
    const beacon = fs.readFileSync(beaconPath, "utf-8");

    // 19a — dedup de 24 h por dispositivo. Sin él, el contador vuelve a medir
    // sesiones (sessionStorage) en vez de ~visitantes únicos diarios.
    if (!/VISIT_TTL_MS/.test(beacon) || !/localStorage\.setItem\(VISIT_AT_KEY/.test(beacon)) {
      record("ERROR", beaconPath, 0, "E19a: el beacon perdió el dedup de visita de 24 h (VISIT_TTL_MS / VISIT_AT_KEY en localStorage) — sin él vuelve a contar sesiones, no visitantes.");
    }

    // 19b — el filtro de datacenter NO debe bloquear cloudflare/fastly/akamai:
    // son el egress de iCloud Private Relay y VPNs de consumidor (Safaris
    // humanos reales). La lección vive como comentario; esto la hace mecánica.
    const hostingRe = beacon.match(/const HOSTING_RE\s*=\s*\/([^/]+)\//);
    if (!hostingRe) {
      record("ERROR", beaconPath, 0, "E19b: el beacon perdió HOSTING_RE (filtro de IP de datacenter) — era la defensa contra crawlers con Chrome real (patrón Singapur, jul 2026).");
    } else if (/cloudflare|fastly|akamai/i.test(hostingRe[1])) {
      record("ERROR", beaconPath, 0, "E19b: HOSTING_RE bloquea cloudflare/fastly/akamai — es el egress de iCloud Private Relay (humanos reales con Safari). Quitarlos del patrón.");
    }

    // 19c — /visitantes fuera del conteo de pageviews (el panel se
    // auto-inflaba: era la #2 en pageviews con puro ruido interno).
    if (!/UNTRACKED_PATHS\s*=\s*new Set\(\[[^\]]*"\/visitantes"/.test(beacon)) {
      record("ERROR", beaconPath, 0, 'E19c: "/visitantes" no está en UNTRACKED_PATHS del beacon — el panel de stats vuelve a contarse a sí mismo.');
    }
  }

  // 19d — registro reproducible: las migraciones aplicadas vía MCP deben
  // existir como archivo en supabase/migrations/ (si se pierden, el estado de
  // la base ya no es reconstruible desde el repo).
  const migDir = path.join(root, "supabase", "migrations");
  for (const prefix of ["0005", "0006"]) {
    const found = fs.existsSync(migDir) && fs.readdirSync(migDir).some((f) => f.startsWith(prefix) && f.endsWith(".sql") && fs.statSync(path.join(migDir, f)).size > 0);
    if (!found) {
      record("ERROR", migDir, 0, `E19d: falta la migración ${prefix}_*.sql en supabase/migrations/ — es el registro reproducible del gate anti-bot aplicado en Supabase.`);
    }
  }
}

// ─── 9k. RULE E17: visor de documentos — assets same-origin en disco (WARN) ─
//
// El visor inline (UAPCase.documents[] + primaryDocument) embebe documentos
// auto-hospedados bajo web/public/pursue/ (same-origin, porque war.gov bloquea
// el framing). Un `src`/`url` same-origin que apunta a un archivo inexistente
// renderiza un iframe/img roto. Esta regla cruza cada referencia local contra
// el disco y reporta las que faltan en un WARN agregado: hace medible el
// backlog de subida (mismo patrón que E9/E13) y se pone en verde al subir los
// binarios. Las URLs externas (http/https, p. ej. Commons) se eximen: su
// disponibilidad no es verificable en build.
const publicDir = path.join(root, "public");
// Los actores también embeben documentos (Researcher.documents, oct 2026).
const docHosts = [...cases, ...researchers];
const docAssetRefs = []; // {caseId, ref}
for (const c of docHosts) {
  for (const d of c.documents || []) {
    if (typeof d.src === "string" && d.src.startsWith("/")) docAssetRefs.push({ caseId: c.id, ref: d.src });
  }
  const pdUrl = c.primaryDocument && c.primaryDocument.url;
  if (typeof pdUrl === "string" && pdUrl.startsWith("/")) docAssetRefs.push({ caseId: c.id, ref: pdUrl });
}
const missingAssets = docAssetRefs.filter(
  ({ ref }) => !fs.existsSync(path.join(publicDir, ref)),
);
const presentAssets = docAssetRefs.length - missingAssets.length;
if (missingAssets.length > 0) {
  const list = missingAssets.map((m) => `${m.ref} (${m.caseId})`).join(", ");
  record(
    "WARN",
    publicDir,
    0,
    `E17 visor: ${missingAssets.length}/${docAssetRefs.length} assets de documento same-origin no existen aún en web/public/ — el visor queda roto hasta subirlos: ${list}`,
  );
}

// ─── 9k-ter. RULE E17c: archivos de /pursue que nada usa (WARN) ────────────
//
// La inversa de E17. Al retirar fichas-documento (oct 2026) quedaron en
// web/public/pursue/ 105 archivos que ningún caso, actor ni página referencia
// (146 MB), y el presupuesto de GitHub Pages (E38) pasó del 75 %. Cuenta como
// referencia solo lo que usa el sitio: los datos y el código (data/, lib/, app/,
// components/). Una mención en docs/ no publica nada. WARN, no ERROR: un archivo
// puede esperar a que su ficha lo embeba, pero así no se acumula en silencio.
{
  const pursueDir = path.join(publicDir, "pursue");
  if (fs.existsSync(pursueDir)) {
    const SITE_SRC = ["data", "lib", "app", "components"];
    const GENERATED = /^(cases|posts|cases-client|atlas-points)\.json$|search-index/;
    const texts = [];
    const walkSrc = (dir) => {
      for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
        const p = path.join(dir, e.name);
        if (e.isDirectory()) walkSrc(p);
        else if (/\.(json|ts|tsx|mjs|js)$/.test(e.name) && !GENERATED.test(e.name)) texts.push(fs.readFileSync(p, "utf8"));
      }
    };
    for (const d of SITE_SRC) if (fs.existsSync(path.join(root, d))) walkSrc(path.join(root, d));
    const siteText = texts.join("\n");
    const unused = fs
      .readdirSync(pursueDir)
      .filter((f) => fs.statSync(path.join(pursueDir, f)).isFile())
      .filter((f) => !siteText.includes(f) && !siteText.includes(encodeURIComponent(f)));
    if (unused.length > 0) {
      const mb = (unused.reduce((a, f) => a + fs.statSync(path.join(pursueDir, f)).size, 0) / 1e6).toFixed(1);
      const shown = unused.slice(0, 8).join(", ");
      record(
        "WARN",
        pursueDir,
        0,
        `E17c /pursue sin uso: ${unused.length} archivos (${mb} MB) que ningún caso, actor ni página referencia — embeber donde respalden algo o borrar: ${shown}${unused.length > 8 ? ", …" : ""}`,
      );
    }
  }
}

// ─── 9k-bis. RULE E17b: peso de los assets same-origin del visor ───────────
//
// Guardrail que nació de un incidente (jul 2026): las imágenes de contexto se
// commitearon a resolución original de Commons —canary-islands pesaba 31 MB, por
// encima del límite de 30 MB de /pursue, y varias >15 MB—; cargaban tan lento que
// la página se veía en blanco ("no hay nada"). Se reescalaron a máx 2000px con
// sharp (386MB→29MB). Esta sonda impide la recurrencia: ERROR si un asset supera
// el límite duro de 30 MB (rompe el embed same-origin), WARN si supera 5 MB
// (higiene de peso de página — reescalar con sharp a ~2000px q82 antes de subir).
//
// Alcance: SOLO imágenes (<img> inline). Los PDF se eximen a propósito: se
// renderizan en un visor cliente paginado (react-pdf, lazy) donde el peso no es el
// mismo asesino de LCP, y un facsímil escaneado (p. ej. un expediente FBI de 60MB)
// es legítimamente grande; "reescalar a 2000px" es consejo específico de imagen.
const HARD_MAX = 30 * 1024 * 1024;
const SOFT_MAX = 5 * 1024 * 1024;
const IMG_RE = /\.(jpe?g|png|webp|gif)$/i;
for (const { caseId, ref } of docAssetRefs) {
  if (!IMG_RE.test(ref)) continue; // PDFs exentos (ver nota)
  const abs = path.join(publicDir, ref);
  if (!fs.existsSync(abs)) continue; // ya lo cubre E17
  const bytes = fs.statSync(abs).size;
  const mb = (bytes / 1048576).toFixed(1);
  if (bytes > HARD_MAX) {
    record("ERROR", abs, 0, `E17b peso: la imagen ${ref} (${caseId}) pesa ${mb}MB, sobre el límite de 30MB del embed same-origin /pursue. Reescalar con sharp a máx 2000px.`);
  } else if (bytes > SOFT_MAX) {
    record("WARN", abs, 0, `E17b peso: la imagen ${ref} (${caseId}) pesa ${mb}MB (>5MB) — reescalar con sharp a máx 2000px q82 para no penalizar el LCP.`);
  }
}

// ─── 9l. RULE E20: visor de documentos — objetos del bucket Supabase (ERROR) ─
//
// Hermana de E17 para el OTRO origen embebible del visor: el bucket Supabase
// Storage `pursue` (archivos 30-50 MB / partes de los grandes que GitHub no
// aloja; `src` = .../storage/v1/object/public/pursue/<name>). E17 solo cruza
// los assets same-origin contra el disco; los del bucket no son verificables
// en build (la allowlist bloquea supabase.co). Por eso el bucket lleva un
// MANIFIESTO commiteado (data/pursue-bucket-manifest.json) que E20 cruza
// OFFLINE: todo documento que referencia el bucket debe tener su objeto en el
// manifiesto — si no, el visor queda roto (subida olvidada o typo en el src).
// La sonda viva diaria (Routine CCR) mantiene el manifiesto honesto contra
// storage.objects; E20 lo convierte en un gate de build determinista. ERROR
// (no WARN) porque un bucket-src sin objeto es un visor roto seguro, no un
// backlog. Los `part1of6` etc. son partes legítimas de un PDF grande partido.
const SUPA_PURSUE_PREFIX =
  "https://hgbvdqckoosxesixhepr.supabase.co/storage/v1/object/public/pursue/";
const bucketManifestPath = path.join(root, "data", "pursue-bucket-manifest.json");
const bucketRefs = []; // {caseId, name}
for (const c of docHosts) {
  for (const d of c.documents || []) {
    if (typeof d.src === "string" && d.src.startsWith(SUPA_PURSUE_PREFIX)) {
      bucketRefs.push({ caseId: c.id, name: d.src.slice(SUPA_PURSUE_PREFIX.length) });
    }
  }
  const pdUrl = c.primaryDocument && c.primaryDocument.url;
  if (typeof pdUrl === "string" && pdUrl.startsWith(SUPA_PURSUE_PREFIX)) {
    bucketRefs.push({ caseId: c.id, name: pdUrl.slice(SUPA_PURSUE_PREFIX.length) });
  }
}
if (bucketRefs.length > 0) {
  if (!fs.existsSync(bucketManifestPath)) {
    record("ERROR", bucketManifestPath, 0, `E20 visor: ${bucketRefs.length} documentos referencian el bucket Supabase pero falta data/pursue-bucket-manifest.json — no se puede verificar que los objetos existan. Regenerar con: select name from storage.objects where bucket_id='pursue'.`);
  } else {
    let manifest;
    try {
      manifest = new Set(JSON.parse(fs.readFileSync(bucketManifestPath, "utf-8")).objects || []);
    } catch {
      manifest = null;
      record("ERROR", bucketManifestPath, 0, "E20 visor: pursue-bucket-manifest.json ilegible o sin campo `objects` (array).");
    }
    if (manifest) {
      const missingInBucket = bucketRefs.filter((r) => !manifest.has(r.name));
      if (missingInBucket.length > 0) {
        const list = missingInBucket.map((m) => `${m.name} (${m.caseId})`).join(", ");
        record("ERROR", bucketManifestPath, 0, `E20 visor: ${missingInBucket.length}/${bucketRefs.length} documentos referencian objetos que NO están en el bucket Supabase (visor roto) — subir el archivo o corregir el src: ${list}`);
      }
    }
  }
}

// ─── 9m. RULE E22: archivos basura en data/cases/ (ERROR) ────────────────
//
// Anti-pattern documentado (CLAUDE.md): un archivo de prueba/temporal en
// data/cases/ lo recoge readdirSync (validate-schema, build-cases, el conteo),
// inflando el número y pudiendo romper el build — un `_test.json` reportó 317
// en vez de 316. Se blinda de "desaconsejado" a "rompe el build": cualquier
// basename con un token de basura como palabra suelta es ERROR, nunca debe
// llegar a main. Solo tokens INEQUÍVOCOS (test/tmp/temp/copy/bak/backup/draft/
// wip/prueba/borrador + sufijos `~` y `(n)`); se excluyen new/old/final porque
// aparecen en slugs reales (new-zealand-airships, papua-new-guinea) → 0 falsos
// positivos verificados sobre el corpus.
const JUNK_RE = /(^|[-_])(test|tmp|temp|copy|bak|backup|draft|wip|prueba|borrador)([-_]|$)|~$|\(\d+\)$/i;
const junkCaseFiles = fs
  .readdirSync(casesDir)
  .filter((f) => f.endsWith(".json"))
  .filter((f) => JUNK_RE.test(f.replace(/\.json$/, "")));
if (junkCaseFiles.length > 0) {
  record(
    "ERROR",
    casesDir,
    0,
    `E22 basura: ${junkCaseFiles.length} archivo(s) con nombre de prueba/temporal en data/cases/ (inflan el conteo y pueden romper el build) — borrarlos antes de commitear: ${junkCaseFiles.join(", ")}`,
  );
}

// ─── 9n. RULE E23: integridad del espejo /es (ERROR) ─────────────────────
//
// El árbol español /es/ reutiliza los componentes ES y localiza los links con
// el set MIRRORED de components/LocaleLink.tsx. Invariante: MIRRORED (menos la
// home "") debe corresponder 1:1 con los directorios app/es/<seccion>/ con
// page.tsx. Si driftan —una sección en MIRRORED sin página /es (sus links → 404)
// o una página /es fuera de MIRRORED (sus links de contenido no se localizan y
// se fugan a la raíz (inglés))— la navegación inglesa se rompe en silencio. Barato y
// determinista (lectura + regex), sin node_modules. ERROR.
const localeLinkPath = path.join(root, "components", "LocaleLink.tsx");
const esDir = path.join(root, "app", "es");
if (fs.existsSync(localeLinkPath) && fs.existsSync(esDir)) {
  const llSrc = fs.readFileSync(localeLinkPath, "utf-8");
  const m = llSrc.match(/const MIRRORED = new Set\(\[([\s\S]*?)\]\)/);
  if (!m) {
    record(
      "ERROR",
      localeLinkPath,
      0,
      "E23 i18n: no se pudo parsear el set MIRRORED en LocaleLink.tsx — la sonda del espejo /es no puede verificar la integridad.",
    );
  } else {
    const mirrored = new Set(
      [...m[1].matchAll(/"([^"]*)"/g)].map((x) => x[1]).filter((s) => s !== ""),
    );
    const esSections = fs
      .readdirSync(esDir, { withFileTypes: true })
      .filter(
        (d) => d.isDirectory() && fs.existsSync(path.join(esDir, d.name, "page.tsx")),
      )
      .map((d) => d.name);
    const esSet = new Set(esSections);
    const inMirroredNoPage = [...mirrored].filter((s) => !esSet.has(s));
    const pageNotMirrored = esSections.filter((s) => !mirrored.has(s));
    if (inMirroredNoPage.length > 0) {
      record(
        "ERROR",
        localeLinkPath,
        0,
        `E23 i18n: secciones en MIRRORED sin página app/es/<seccion>/page.tsx (sus links → /es/… → 404): ${inMirroredNoPage.join(", ")}`,
      );
    }
    if (pageNotMirrored.length > 0) {
      record(
        "ERROR",
        esDir,
        0,
        `E23 i18n: páginas app/es/<seccion>/ ausentes de MIRRORED en LocaleLink.tsx (sus links de contenido no se localizan, se fugan a la raíz (inglés)): ${pageNotMirrored.join(", ")}`,
      );
    }
  }
}

// ─── 9o. RULE E24: coherencia entre las dos vistas del modelo (ERROR) ──────
//
// El corpus se presenta con DOS estimadores del MISMO conjunto (los INCIDENTES;
// los casos-documento son evidencia, no sucesos, y quedan fuera de todo agregado
// desde sep 2026), y si no declaran su método se leen como contradictorios (jul
// 2026, reportado por el usuario). Ambas vistas conservan «Indeterminado» como
// narrativa propia (no como un tipo de caso aparte):
//   · vista COMPARABLE (valor esperado Eⱼ=ΣP, fraccional): app/calidad/page.tsx.
//   · conteo MODAL navegable (argmax, entero, listable en /cases):
//     components/HypothesesSnapshot.tsx + /probabilidades + /cases.
// Esta sonda evita la regresión: (a) /calidad agrega sobre los incidentes
// (corpusPosteriors, sin documentos) y rotula su método; (b) la home se rotula
// argmax y remite a /calidad; (c) las vistas navegables usan el mismo conjunto
// con keepIndet. Estructural (grep): se exige `corpusPosteriors`. (La mitad que
// prohibía `documentPosteriors` se retiró en nov 2026: ya no hay fichas-documento
// que pudieran volver al agregado; E49 se retiró con ellas.)
{
  const calidadPath = path.join(root, "app", "calidad", "page.tsx");
  const snapshotPath = path.join(root, "components", "HypothesesSnapshot.tsx");
  const probPath = path.join(root, "app", "probabilidades", "page.tsx");
  const casesPath = path.join(root, "app", "cases", "page.tsx");
  const calidad = fs.existsSync(calidadPath) ? fs.readFileSync(calidadPath, "utf-8") : "";
  const snapshot = fs.existsSync(snapshotPath) ? fs.readFileSync(snapshotPath, "utf-8") : "";
  const prob = fs.existsSync(probPath) ? fs.readFileSync(probPath, "utf-8") : "";
  const casesSrc = fs.existsSync(casesPath) ? fs.readFileSync(casesPath, "utf-8") : "";
  // (a) /calidad agrega sobre los INCIDENTES (corpusPosteriors), mismo conjunto
  //     que las vistas navegables; los documentos no entran.
  if (calidad && !/corpusPosteriors/.test(calidad)) {
    record("ERROR", calidadPath, 0, "E24 modelo: el agregado MECE de /calidad debe sumar los incidentes (corpusPosteriors) — mismo conjunto que la home, /probabilidades y /cases, o los denominadores divergen. Ver CLAUDE.md · modelo MECE.");
  }
  // (a bis) /calidad declara su método (valor esperado).
  if (calidad && !/[Vv]alor esperado|Expected value/.test(calidad)) {
    record("ERROR", calidadPath, 0, "E24 modelo: /calidad no rotula su método (valor esperado Eⱼ=ΣP). Sin rótulo, su reparto se lee como contradictorio con el conteo modal de la home.");
  }
  // (b) la home se rotula como conteo modal y remite a /calidad. El rótulo se
  //     exige en lenguaje llano («cuenta una vez» / «counts once»): antes la regla
  //     pedía la palabra «argmax», y eso obligaba a publicar jerga (oct 2026).
  if (snapshot && !(/cuenta una vez/.test(snapshot) && /counts once/.test(snapshot))) {
    record("ERROR", snapshotPath, 0, "E24 modelo: HypothesesSnapshot (donut de la home) no se rotula como conteo modal («cada incidente cuenta una vez, en su explicación más probable», ES y EN). Debe declararlo para no leerse como contradictorio con /calidad.");
  }
  // La explicación de las dos vistas vive en una sola página, la de metodología
  // (decisión del dueño, oct 2026): la home enlaza ahí, no a /calidad.
  if (snapshot && !/\/about#non-exclusive/.test(snapshot)) {
    record("ERROR", snapshotPath, 0, "E24 modelo: el donut de la home no enlaza a la metodología (/about#non-exclusive), donde se explican las dos formas de contar. Sin ese puente, la home y /calidad se leen como contradictorias.");
  }
  // (c) las vistas NAVEGABLES clasifican los incidentes (corpusPosteriors, sin
  //     documentos) conservando «Indeterminado» (keepIndet). Si una vuelve a sumar
  //     documentos o deja de conservar el indeterminado, los denominadores divergen.
  for (const [src, p, name] of [[snapshot, snapshotPath, "HypothesesSnapshot"], [prob, probPath, "/probabilidades"], [casesSrc, casesPath, "/cases"]]) {
    if (src && !/corpusPosteriors/.test(src)) {
      record("ERROR", p, 0, `E24 modelo: ${name} debe clasificar los incidentes (corpusPosteriors) — igual que /calidad, o el denominador diverge.`);
    }
    if (src && !/keepIndet/.test(src)) {
      record("ERROR", p, 0, `E24 modelo: ${name} no conserva «Indeterminado» (falta keepIndet) — sin él la masa indeterminada se reparte a la fuerza y los documentos sin lean caen en una hipótesis equivocada. Debe usar keepIndet para que «Indeterminado» sea una narrativa navegable.`);
    }
  }
}

// ─── 9p. RULE E25: referencias cruzadas entre casos en la prosa ───────────
//
// La prosa enlaza otros casos con el markup `[[slug]]` (lo renderiza
// lib/caseRefs.tsx). Tres invariantes: (a) todo `[[slug]]` debe resolver a un
// caso existente —un slug roto sería un enlace a 404— (ERROR); (b) no debe
// reaparecer la vieja forma numérica estricta "(caso N)"/"(case N)" (ERROR): el
// "N" era el `num` al escribir y driftaba al renumerar (desfase no constante), de
// modo que un enlace por número apuntaba al caso equivocado; (c) las formas
// SUELTAS "caso N"/"case N" fuera de "(caso N)" (p. ej. "corpus case 8", "see
// case 146", "(9 jun 2026, caso 138)") son WARN: la migración de #654 solo cazó la
// forma estricta y estas se colaron —una incluso migrada al caso equivocado
// (jul 2026, hallada navegando dentro de los casos)—. Se eximen las refs EXTERNAS
// legítimas (el informe Condon/University of Colorado numera sus casos "Case
// 2/5/34"; hay cites a archivos "case 149, Australian National Archives A13693")
// por contexto, para no marcar falsos positivos. Barato y determinista.
{
  // Un id retirado con alias (lib/caseAliases.ts) sigue resolviendo: caseRefs
  // enlaza directo al destino (un caso, un actor o una entrega de PURSUE).
  const aliasSrc = fs.readFileSync(path.join(root, "lib/caseAliases.ts"), "utf8");
  const aliasIds = [...aliasSrc.matchAll(/^\s*"([a-z0-9-]+)":\s*"/gm)].map((m) => m[1]);
  // El destino de cada alias debe existir: un caso, un actor o una entrega.
  const researcherIds = new Set(JSON.parse(fs.readFileSync(path.join(root, "data/researchers.json"), "utf8")).map((r) => r.id));
  const releases = new Set(cases.flatMap((c) => c.pursueReleases ?? []).map((n) => String(n).padStart(2, "0")));
  for (const [, from, to] of aliasSrc.matchAll(/^\s*"([a-z0-9-]+)":\s*"([^"]+)"/gm)) {
    const ok = to.startsWith("/researchers/") ? researcherIds.has(to.slice(13))
      : to.startsWith("/releases/") ? releases.has(to.slice(10))
      : to === "/releases" ? releases.size > 0
      // Una ficha que pasó a la colección de críptidos (el Mothman, 26 nov 2026).
      : to.startsWith("/cryptids/") ? cases.some((c) => c.category === "cryptid" && c.id === to.slice(10))
      // Un críptido que pasó a la parte UAP (Van den Broeke, 28 nov 2026; CRYPTID_ALIASES).
      : to.startsWith("/cases/") ? cases.some((c) => c.category !== "cryptid" && c.id === to.slice(7))
      : !to.startsWith("/") && cases.some((c) => c.id === to);
    if (!ok) record("ERROR", path.join(root, "lib/caseAliases.ts"), 0, `E25 alias: «${from}» redirige a «${to}», que no existe (enlace a 404).`);
  }
  const validIds = new Set([...cases.map((c) => c.id), ...aliasIds]);
  const PROSE = ["summary", "summary_en", "whatHappened", "whatHappened_en", "whyMatters", "whyMatters_en", "evidence", "evidence_en"];
  const SLUG_REF = /\[\[([a-z0-9-]+)\]\]/g;
  const STRICT_REF = /\((?:caso|case)\s+\d+\)/gi;
  const LOOSE_REF = /(?:caso|case)\s+\d+/gi;
  const EXTERNAL_CTX = /Condon|Committee|Comit[ée]|Archives|Archivo Nacional|A13693|A136|University of Colorado|Universidad de Colorado|Final Report|Informe Final/i;
  for (const c of cases) {
    const brokenSlugs = new Set();
    const rawRefs = new Set();
    let strictHits = 0;
    let looseHits = 0;
    for (const k of PROSE) {
      const vals = Array.isArray(c[k]) ? c[k] : [c[k]];
      for (const v of vals) {
        if (typeof v !== "string") continue;
        for (const m of v.matchAll(SLUG_REF)) if (!validIds.has(m[1])) brokenSlugs.add(m[1]);
        // Lo que lib/caseRefs.tsx no interpreta ([[slug|texto]], mayúsculas) sale crudo en la página.
        for (const m of v.matchAll(/\[\[[^\]]*\]\]/g)) if (!/^\[\[[a-z0-9-]+\]\]$/.test(m[0])) rawRefs.add(m[0]);
        strictHits += (v.match(STRICT_REF) || []).length;
        for (const m of v.matchAll(LOOSE_REF)) {
          const isStrict = v[m.index - 1] === "(" && v[m.index + m[0].length] === ")";
          if (isStrict) continue; // ya lo cuenta strictHits (ERROR)
          const ctx = v.slice(Math.max(0, m.index - 45), m.index + m[0].length + 45);
          if (EXTERNAL_CTX.test(ctx)) continue; // ref externa legítima (Condon, archivo)
          looseHits++;
        }
      }
    }
    if (brokenSlugs.size > 0) {
      record("ERROR", path.join(casesDir, `${c.id}.json`), 0, `E25 xref: ${brokenSlugs.size} referencia(s) [[slug]] a un caso inexistente (enlace a 404): ${[...brokenSlugs].join(", ")}. Corregir el slug o crear el caso.`);
    }
    if (rawRefs.size > 0) {
      record("ERROR", path.join(casesDir, `${c.id}.json`), 0, `E25 xref: ${[...rawRefs].join(", ")} sale crudo en la página: el detalle solo interpreta [[slug]].`);
    }
    if (strictHits > 0) {
      record("ERROR", path.join(casesDir, `${c.id}.json`), 0, `E25 xref: ${strictHits} referencia(s) numérica(s) estricta(s) "(caso N)"/"(case N)" — forma frágil que driftea al renumerar. Migrar a "[[slug]]" (ver lib/caseRefs.tsx).`);
    }
    if (looseHits > 0) {
      record("WARN", path.join(casesDir, `${c.id}.json`), 0, `E25 xref: ${looseHits} referencia(s) suelta(s) "caso N"/"case N" (fuera de "(caso N)" y sin contexto externo) — posible cross-ref interno sin migrar a [[slug]]. Si apunta a un caso del corpus, migrar; si es externa (Condon, archivo), añade su patrón a EXTERNAL_CTX.`);
    }
  }
}

// ─── 9q. RULE E26: notas de fuente sin traducir (WARN agregado) ───────────
//
// El sitio es inglés-primario, pero muchas fuentes tienen `note` (ES) sin su par
// `note_en`, así que el detalle de caso muestra ESPAÑOL en el sitio EN (render
// `note_en ?? note` en app/cases/[slug]/page.tsx, la sección Fuentes). WARN
// agregado con backlog por tier (mismo patrón que E13/E21): el drift queda
// medible, se traduce por tandas (Tier S→A→B) y no crece en silencio. No es
// ERROR —es contenido, no rompe el build—; cualquier fuente NUEVA con nota debería
// nacer con `note_en`.
{
  const byTier = { S: 0, A: 0, B: 0 };
  let total = 0;
  for (const c of cases)
    for (const s of c.sources || [])
      if (s.note && !s.note_en) { total++; byTier[c.tier] = (byTier[c.tier] || 0) + 1; }
  if (total > 0) {
    record("WARN", casesDir, 0, `E26 i18n fuentes: ${total} nota(s) de fuente con \`note\` (ES) sin \`note_en\` → el detalle de caso muestra español en el sitio EN. Backlog por tier: S×${byTier.S} A×${byTier.A} B×${byTier.B}. Traducir por tandas (S→A→B).`);
  }
  // Perfiles de actores (nov 2026): /researchers/[slug] renderiza
  // `note_en ?? note` igual que los casos, y E26 no los miraba (la nota de VASCO
  // en villarroel salía en español). Su backlog llegó a 0, así que aquí es ERROR:
  // toda fuente nueva de un actor nace con su par.
  for (const r of researchers)
    for (const s of r.sources || [])
      if (s.note && !s.note_en)
        record("ERROR", path.join(root, "data", "researchers.json"), 0, `E26 i18n fuentes de actor: «${r.id}» tiene una fuente con \`note\` sin \`note_en\` (${s.name}) → /researchers/${r.id}/ la muestra en español en el sitio EN.`);
  // Pies de atribución del visor (nov 2026): `source` de cada documento se
  // mostraba crudo en la ruta inglesa (361 en español). El visor usa
  // `source_en ?? source`; aquí se cuentan los que parecen español y no tienen
  // par. El detector es léxico (palabras de atribución en español, no tildes:
  // «Attaché» o «études» son nombres propios) y no mira el nombre de archivo de
  // Commons, que es literal. WARN porque una palabra suelta puede fallar.
  const ES_SOURCE = /(^|[^\p{L}])(vía|Fuente|Archivos?|Biblioteca|Fuerza|Departamento|Mando|Armada|Ejército|entrega|transferid[oa]|Proyecto|copia|escaneo|págs?\.|n\.º|del|de la|de los|de las)(?![\p{L}])/u;
  const sinArchivo = (s) => s.replace(/^.*\.(jpe?g|png|tiff?|svg|webp|gif)\s*·\s*Wikimedia Commons$/i, "Wikimedia Commons");
  const pendientes = [];
  for (const x of [...cases, ...researchers])
    for (const d of [...(x.documents || []), x.primaryDocument, x.featuredDoc].filter(Boolean))
      if (d.source && !d.source_en && ES_SOURCE.test(sinArchivo(d.source))) pendientes.push(x.id);
  if (pendientes.length)
    record("WARN", casesDir, 0, `E26 i18n pies de documento: ${pendientes.length} \`source\` en español sin \`source_en\` → el visor lo muestra en español en el sitio EN (${[...new Set(pendientes)].slice(0, 8).join(", ")}${new Set(pendientes).size > 8 ? "…" : ""}).`);
}

// ─── 9r. RULE E27: completitud del sitemap (ERROR) ───────────────────────
//
// Toda ruta pública (sin RequireAuth) con `app/<seccion>/page.tsx` debe estar
// en el array `staticRoutes` de `app/sitemap.ts` O declararse `noindex`. El
// array está hardcodeado a propósito (fija changeFrequency/priority por ruta),
// así que una página nueva con canonical propio queda fuera del sitemap y Google
// solo la descubre por enlaces internos (pasó con /calidad, /cobertura #647 y
// /visitantes). Excluidos correctamente: rutas dinámicas ([slug]/[letter]/...),
// el espejo /es (lo cubre el hreflang del <head>), las gated (RequireAuth) y las
// noindex (login /acceso). Guardrail nominado en CLAUDE.md.
{
  const appDir = path.join(root, "app");
  const sitemapSrc = fs.readFileSync(path.join(appDir, "sitemap.ts"), "utf-8");
  const arr = sitemapSrc.match(/const staticRoutes = \[([\s\S]*?)\]\.map/);
  const staticSet = new Set();
  if (arr)
    for (const s of arr[1].matchAll(/["']([^"']+)["']/g)) staticSet.add(s[1]);

  const pageFiles = tsxFiles.filter((f) => path.basename(f) === "page.tsx");
  for (const file of pageFiles) {
    const rel = path.relative(appDir, path.dirname(file)).replace(/\\/g, "/");
    if (rel === "es" || rel.startsWith("es/")) continue; // espejo → hreflang
    if (rel.includes("[")) continue; // ruta dinámica
    const route = rel === "" ? "/" : `/${rel}/`;
    const src = fs.readFileSync(file, "utf-8");
    if (/RequireAuth/.test(src)) continue; // gated
    if (/robots\s*:\s*\{[^}]*index\s*:\s*false/.test(src)) continue; // noindex
    if (!staticSet.has(route))
      record(
        "ERROR",
        file,
        0,
        `E27 sitemap: la ruta pública ${route} no está en \`staticRoutes\` de app/sitemap.ts (ni es gated/noindex) → queda fuera del sitemap y Google solo la descubre por enlaces internos. Añádela al array, o márcala \`robots: { index: false }\` si no debe indexarse.`,
      );
  }
}

// ─── 9r-bis. RULE E31: reciprocidad del hreflang EN↔/es (ERROR) ──────────
//
// Google solo honra una anotación hreflang si es RECÍPROCA: si `/es/x/` apunta
// a `/x/` pero `/x/` no devuelve el apuntador, descarta el par. Y un hreflang
// hacia una URL que no existe (404) invalida el cluster entero. Las páginas
// `/es` siempre pasan por `esMeta` (que emite `hreflangFor` por construcción),
// así que la mitad que driftea es SIEMPRE la raíz inglesa — donde el `languages`
// se escribe a mano. Dos direcciones del mismo invariante:
//   · espejo existe pero la EN no declara `languages` → anotación unidireccional
//     (pasó con /releases/[release]/, jul 2026: 4 páginas ignoradas por Google).
//   · la EN declara `languages` sin espejo → hreflang a un 404
//     (pasó con /calidad/, jul 2026: apuntaba a /es/calidad/, inexistente).
// E23 vigila MIRRORED ↔ directorios /es (la navegación) y E27 la completitud del
// sitemap; ninguna mira la metadata, así que esta clase era invisible. Cubre
// rutas dinámicas —el drift ocurrió justo en una— comparando el path con
// segmentos `[...]` intactos contra su gemelo bajo app/es/.
{
  const appDir = path.join(root, "app");
  for (const file of tsxFiles.filter((f) => path.basename(f) === "page.tsx")) {
    const rel = path.relative(appDir, path.dirname(file)).replace(/\\/g, "/");
    if (rel === "es" || rel.startsWith("es/")) continue; // el espejo usa esMeta
    const src = fs.readFileSync(file, "utf-8");
    if (/robots\s*:\s*\{[^}]*index\s*:\s*false/.test(src)) continue; // noindex
    const route = rel === "" ? "/" : `/${rel}/`;
    const mirror = path.join(appDir, "es", rel, "page.tsx");
    const hasMirror = fs.existsSync(mirror);
    const declares = /hreflangFor\s*\(/.test(src) || /languages\s*:/.test(src);
    if (hasMirror && !declares)
      record(
        "ERROR",
        file,
        0,
        `E31 hreflang: ${route} tiene espejo (app/es/${rel}/page.tsx) pero no declara \`alternates.languages\` → la anotación es unidireccional (solo /es apunta a la raíz) y Google la ignora. Añade \`languages: hreflangFor("${route}")\`.`,
      );
    if (!hasMirror && declares)
      record(
        "ERROR",
        file,
        0,
        `E31 hreflang: ${route} declara \`alternates.languages\` pero NO existe app/es/${rel}/page.tsx → el hreflang \`es\` apunta a un 404 y Google descarta el cluster. Quita \`languages\` (ruta bilingüe en una sola URL) o crea el espejo.`,
      );
  }
}

// ─── 9r-ter. RULE E32: metadata de sección vía pageMeta (ERROR) ──────────
//
// Next NO hace deep-merge de `openGraph`: una ruta que declara su metadata a
// mano (solo `title`/`description`/`alternates`) HEREDA el `openGraph` global de
// `app/layout.tsx`, que apunta a la home. Resultado: compartir esa página emite
// la card de la home —`og:url` = "/" y el copy genérico del sitio—. `pageMeta`
// existe exactamente para evitarlo (og/twitter auto-referenciales), pero es
// opt-in, así que una ruta nueva se escribe a mano y el leak entra en silencio:
// jul 2026 se encontraron CUATRO así en el deploy vivo (/atlas, /fuentes,
// /contact, /visitantes, todas con og:url = https://uapcodex.org/). Esa misma
// superficie escrita a mano es la que se saltó la revisión de idioma y dejó
// títulos en español en el sitio inglés-primario. Excepciones legítimas: la home
// (el openGraph del layout YA se auto-referencia en "/"), las gated y las
// noindex. El espejo /es usa `esMeta`, que envuelve `pageMeta`.
{
  const appDir = path.join(root, "app");
  for (const file of tsxFiles.filter((f) => path.basename(f) === "page.tsx")) {
    const rel = path.relative(appDir, path.dirname(file)).replace(/\\/g, "/");
    if (rel === "" || rel === "es" || rel.startsWith("es/")) continue;
    if (rel.includes("[")) continue; // dinámicas: su metadata se arma por caso
    const src = fs.readFileSync(file, "utf-8");
    if (/robots\s*:\s*\{[^}]*index\s*:\s*false/.test(src)) continue; // noindex
    if (/RequireAuth/.test(src)) continue; // gated
    if (!/\bpageMeta\s*\(/.test(src))
      record(
        "ERROR",
        file,
        0,
        `E32 metadata: /${rel}/ arma su metadata a mano en vez de con \`pageMeta\` → hereda el \`openGraph\` de la home (og:url "/" y copy genérico), así que su card social apunta a la raíz. Envuélvela en \`pageMeta({ title, description, path: "/${rel}/" })\`.`,
      );
  }
}

// E32b (nov 2026): `seoTitle`/`seoDescription` están en ESPAÑOL y solo los
// lee la ruta /es/. /researchers/[slug] los servía en la ruta inglesa (siete
// perfiles con <title> en español), el mismo bug que antes tuvo /cases/[slug].
{
  for (const rel of ["cases/[slug]/page.tsx", "researchers/[slug]/page.tsx", "blog/[slug]/page.tsx"]) {
    const file = path.join(root, "app", rel);
    if (!fs.existsSync(file)) continue;
    const src = fs.readFileSync(file, "utf-8").replace(/\/\/.*$/gm, "");
    if (/\.\s*seo(Title|Description)\b(?!_en)/.test(src))
      record("ERROR", file, 0, `E32b metadata: la ruta inglesa /${rel.replace("/page.tsx", "")}/ lee \`seoTitle\`/\`seoDescription\` (español) → el <title> o la descripción salen en español en el sitio EN. Usa el par \`_en\` o el nombre; el campo ES va en app/es/.`);
  }
}

// ─── 9r-quater. RULE E33: JSON-LD consume pares bilingües crudos (ERROR) ──
//
// Tercera aparición del mismo anti-pattern: un campo del corpus que TIENE par
// `_en` consumido crudo, así que la superficie inglesa publica español. Ya se
// corrigió en el render (#659/#660) y en `generateMetadata`; los **datos
// estructurados** eran la superficie que nadie miraba — `/cases/<id>/`, la ruta
// INGLESA, publicaba a los rich results `headline`/`description` en español
// (327 casos), y `casesCollectionJsonLd` un `name: "Casos UAP institucionales"`
// (jul 2026). Google muestra ese texto en el resultado, así que el costo es el
// mismo que el del `seoTitle` ES documentado en CLAUDE.md.
//
// La sonda es deliberadamente estrecha para no dar falsos positivos: solo mira
// `lib/jsonld.ts`, solo las variables de entidad (`c`/`r`/`p`) y solo los campos
// que REALMENTE tienen par en el schema. `r.name` queda fuera a propósito (los
// nombres propios no se traducen: 0/91 researchers tienen `name_en`), igual que
// `s.name` de las citas. Una línea está sana si menciona `locale` — el ternario
// que elige idioma— o si ya lee la variante `_en`.
{
  const PAIRED = {
    c: ["name", "summary", "country_name"], // UAPCase
    r: ["bio_short", "bio"], //               Researcher (name NO: nombre propio)
    p: ["title", "summary"], //               Post
  };
  const jsonldPath = path.join(root, "lib", "jsonld.ts");
  if (fs.existsSync(jsonldPath)) {
    const lines = fs.readFileSync(jsonldPath, "utf-8").split("\n");
    for (const [varName, fields] of Object.entries(PAIRED)) {
      const re = new RegExp(`\\b${varName}\\.(${fields.join("|")})\\b(?!_en)`);
      lines.forEach((line, i) => {
        if (line.trim().startsWith("//") || line.trim().startsWith("*")) return;
        const m = line.match(re);
        if (!m) return;
        if (/\blocale\b/.test(line)) return; // elige idioma explícitamente
        if (/countryEn\s*\(/.test(line)) return; // helper de locale equivalente
        record(
          "ERROR",
          jsonldPath,
          i + 1,
          `E33 JSON-LD: \`${varName}.${m[1]}\` se consume crudo y tiene par bilingüe (\`${m[1]}_en\`) → la ruta INGLESA publica español a los rich results. Elige con el locale: \`locale === "es" ? ${varName}.${m[1]} : ${varName}.${m[1]}_en ?? ${varName}.${m[1]}\`.`,
        );
      });
    }
  }
}

// ─── 9r-quinquies. RULE E34: caso `incident` que derivó a agregador (ERROR) ─
//
// Un `incident` responde "qué pasó ESA vez" y su `posterior` responde "qué era
// ESE objeto" — por eso entra a la partición MECE del corpus con peso 1
// (`meceModel.ts` solo excluye los `document`). Si un caso acumula documentos
// de teatros distintos ya no describe un evento sino una COLECCIÓN, y ese
// posterior promedia objetos que no tienen nada que ver entre sí: deja de ser
// un juicio y pasa a ser un borrón que además mueve los porcentajes de
// /probabilidades.
//
// Pasó una vez y por deriva silenciosa (`dow-centcom-2020`, jul-ago 2026): el
// caso nació con alcance estrecho —Golfo Pérsico, 2020-2024— y cuando PURSUE
// Release 01 soltó ~40 partes de CENTCOM + INDOPACOM + EUCOM se colgaron ahí
// porque era el contenedor más cercano que ya existía (adjuntar es barato;
// crear casos es caro). El contenido creció hasta 18 teatros y 2016-2025; el
// `name`, `location`, los años y el `category` se quedaron congelados en el
// alcance viejo. Su propio summary lo confesaba —"abarca AHORA … varios
// teatros"— y ninguna regla lo veía, porque las ~34 sondas verifican schema,
// sumas, enlaces e idioma, pero NINGUNA compara los documentos de un caso
// contra el alcance que el caso declara. Entonces se reclasificó a `document`;
// desde oct 2026 no hay fichas-documento, así que la salida es partirlo.
//
// La presión que lo causó sigue intacta con cada release nueva, así que la
// lección se mecaniza. Es ERROR y no WARN porque el caso sano es trivial: al
// escribir agosto 2026, 0 de los 343 casos lo violan (todo `incident` tiene
// documentos de un solo teatro), así que un rojo aquí siempre es una deriva
// real, no ruido acumulado. El umbral es ≥3 teatros distintos, no ≥2: un
// evento genuino puede tocar dos tokens vecinos legítimamente (el Golfo de
// Omán está en Medio Oriente; "Brazil"/"Bahia" son el mismo lugar), y el caso
// que motivó la regla tenía 18 — el margen es enorme, así que la holgura no
// cuesta cobertura.
const THEATER_TOKENS = [
  "arabian-gulf", "arabian-sea", "persian-gulf", "strait-of-hormuz", "gulf-of-aden",
  "east-china-sea", "south-china-sea", "yellow-sea", "mediterranean",
  "syria", "iraq", "iran", "greece", "japan", "djibouti", "united-arab-emirates",
  "kuwait", "indopacom", "afghanistan", "kabul", "kazakhstan",
];
const MAX_THEATERS_PER_INCIDENT = 2; // ≥3 dispara

for (const c of cases) {
  const docs = Array.isArray(c.documents) ? c.documents : [];
  if (docs.length === 0) continue;
  const theaters = new Set();
  for (const d of docs) {
    const blob = `${d.src ?? ""} ${d.title ?? ""} ${d.title_en ?? ""}`
      .toLowerCase()
      .replace(/\s+/g, "-");
    for (const t of THEATER_TOKENS) if (blob.includes(t)) theaters.add(t);
  }
  if (theaters.size > MAX_THEATERS_PER_INCIDENT) {
    record(
      "ERROR",
      path.join(root, "data", "cases", `${c.id}.json`),
      0,
      `E34 alcance: el caso \`${c.id}\` es \`category:"${c.category}"\` pero sus ${docs.length} documentos abarcan ${theaters.size} teatros distintos (${[...theaters].sort().join(", ")}) — ya no es un evento sino una colección, y su \`posterior\` estaría promediando objetos sin relación mientras entra a la partición MECE con peso 1. Pártelo en casos por incidente, uno por teatro (los documentos ya no tienen ficha propia: no hay categoría «documento» a la que mandarlo).`,
    );
  }
}

const linkBaselinePath = path.join(root, "data", "link-health-baseline.json");

// ─── 9s. RULE E29: ninguna URL de Wayback congelada como rota (ERROR) ────
// Una URL de `web.archive.org` en el corpus SIEMPRE es fruto de un arreglo
// deliberado de link rot. Si además figura como rota en la línea base, el
// arreglo falló y se congeló: la cita quedó tan muerta como antes, pero
// ahora contada como deuda conocida y por tanto invisible. Es ERROR, no
// WARN — a diferencia de las 38 heredadas, esta rotura la introdujimos
// nosotros y se corrige regenerando el reemplazo, no investigando.

if (fs.existsSync(linkBaselinePath)) {
  try {
    const baseline = JSON.parse(fs.readFileSync(linkBaselinePath, "utf-8"));
    const frozenArchive = Object.keys(baseline.dead || {}).filter((u) =>
      /web\.archive\.org/.test(u),
    );
    if (frozenArchive.length) {
      record(
        "ERROR",
        linkBaselinePath,
        0,
        `E29 link rot: ${frozenArchive.length} URL(s) de web.archive.org congeladas como rotas — un reapuntado a Wayback que no responde deja la cita igual de muerta, pero contada como deuda conocida. Regenerar el snapshot con \`npm run wayback\` (verify() descarta los que no responden), no congelarlo: ${frozenArchive.slice(0, 3).join(", ")}${frozenArchive.length > 3 ? "…" : ""}`,
      );
    }
  } catch {
    /* ilegible → el propio gate de check-links.mjs lo rechaza (exit 2) */
  }
}

// ─── 9t. RULE E35: todo país del corpus tiene región (ERROR) ─────────────
//
// `COUNTRY_REGION` (lib/regions.ts) se escribe a mano porque la agrupación es
// editorial —Rusia y Eurasia en Asia, el Caribe hispano en Latinoamérica—, y
// ese es justo el motivo por el que se queda atrás: al crear un caso nadie se
// acuerda de ir a tocar el mapa. El fallo es SILENCIOSO en las dos direcciones
// que importan. `regionOf` devuelve undefined, el wrapper del caso emite
// `data-region="otro"`, y "otro" NO existe como opción del filtro: la regla de
// globals.css oculta todo `[data-region]` que no calce con la región activa, así
// que esos casos se vuelven inalcanzables en cuanto alguien filtra. Y los
// conteos que el filtro anuncia se quedan cortos sin avisar.
//
// Medido en sep 2026, antes de cerrarlo: 28 casos de 16 países sin mapear
// (Grecia 3, Irak 4, la URSS 6, Rumanía, Ucrania, Omán, Siria, Tanzania…). El
// filtro ofrecía «Europe · 64» cuando los casos europeos reales eran 69.
// Nada lo detectaba: ni el schema (el país es un string libre) ni /cobertura
// (agrupa por país crudo, así que se ve honesta mientras el filtro no lo está).
// Lectura + regex, sin node_modules (el audit es node-plain y no puede importar
// el módulo TS). Si el archivo o la tabla cambian de forma, la regla lo dice en
// vez de callarse: un mapa vacío sería un falso verde perfecto.
const regionsPath = path.join(root, "lib", "regions.ts");
if (fs.existsSync(regionsPath)) {
  const regionsSrc = fs.readFileSync(regionsPath, "utf-8");
  const table = regionsSrc.match(/COUNTRY_REGION[^=]*=\s*\{([\s\S]*?)\n\};/);
  const mapped = new Set(
    table ? [...table[1].matchAll(/\b([A-Z]{2})\s*:\s*"[a-z-]+"/g)].map((m) => m[1]) : [],
  );
  if (mapped.size === 0) {
    record(
      "ERROR",
      "lib/regions.ts",
      0,
      "E35 región: no se pudo leer COUNTRY_REGION (¿cambió el formato de la tabla?). La sonda no puede verificar la cobertura de países y estaría dando un verde falso.",
    );
  }
  const missing = new Map();
  for (const c of cases) {
    if (!c.country || mapped.size === 0 || mapped.has(c.country)) continue;
    if (!missing.has(c.country)) missing.set(c.country, []);
    missing.get(c.country).push(c.id);
  }
  for (const [code, ids] of missing) {
    record(
      "ERROR",
      "lib/regions.ts",
      0,
      `E35 región: el país "${code}" (${ids.length} caso(s): ${ids.slice(0, 3).join(", ")}${ids.length > 3 ? "…" : ""}) no está en COUNTRY_REGION → \`regionOf\` devuelve undefined, el caso se emite como \`data-region="otro"\` y queda fuera del filtro por región, que además anuncia un conteo corto. Añádelo a la región que corresponda en lib/regions.ts.`,
    );
  }
}

// ─── 9u. RULE E36: toda era de /cases tiene su regla CSS (ERROR) ─────────
//
// El filtro por era es CSS puro: `CasesFilter` pone `data-era-filter` en el
// contenedor y globals.css oculta los `[data-era]` que no calzan. Son DOS
// listas a mano —el array ERAS de app/cases/page.tsx y el bloque de selectores—
// que tienen que coincidir, y el fallo de que driftan es mudo en la dirección
// peor: si una era existe en ERAS pero no en el CSS, la opción aparece en el
// desplegable y al elegirla NO PASA NADA. El usuario cree que filtró.
//
// Es la misma familia que E35 (países sin región): una tabla escrita a mano que
// el contenido deja atrás. Se añadió al crear el bucket de antecedentes
// (`start: 0`) en sep 2026, que hasta entonces no existía y dejaba los ~17 casos
// anteriores a 1946 fuera de toda sección: el filtro contaba 389 y la página
// renderizaba 372.
{
  const casesPageFile = path.join(root, "app", "cases", "page.tsx");
  const cssFile = path.join(root, "app", "globals.css");
  if (fs.existsSync(casesPageFile) && fs.existsSync(cssFile)) {
    const pageSrc = fs.readFileSync(casesPageFile, "utf-8");
    const cssSrc = fs.readFileSync(cssFile, "utf-8");
    const erasBlock = pageSrc.match(/const ERAS[^=]*=\s*\[([\s\S]*?)\n\];/);
    const eraKeys = erasBlock
      ? [...erasBlock[1].matchAll(/(?:^|\n)\s*start:\s*(-?\d+)/g)].map((m) => m[1])
      : [];
    const cssKeys = new Set(
      [...cssSrc.matchAll(/\[data-era-filter="(-?\d+)"\]/g)].map((m) => m[1]),
    );
    if (eraKeys.length === 0) {
      record(
        "ERROR",
        "app/cases/page.tsx",
        0,
        "E36 eras: no se pudo leer el array ERAS (¿cambió el formato?). La sonda no puede verificar que cada era tenga su regla CSS y estaría dando un verde falso.",
      );
    }
    for (const k of eraKeys) {
      if (!cssKeys.has(k))
        record(
          "ERROR",
          "app/globals.css",
          0,
          `E36 eras: la era \`start: ${k}\` existe en ERAS (app/cases/page.tsx) pero no tiene regla \`[data-era-filter="${k}"]\` en globals.css → la opción aparece en el filtro y al elegirla no oculta nada. Añade el selector al bloque de filtros facetados.`,
        );
    }
    for (const k of cssKeys) {
      if (!eraKeys.includes(k))
        record(
          "ERROR",
          "app/globals.css",
          0,
          `E36 eras: globals.css tiene una regla \`[data-era-filter="${k}"]\` para una era que ya no existe en ERAS → selector muerto. Quítalo o restaura la era.`,
        );
    }
  }
}

// ─── 9v. RULE E38: presupuesto de almacenamiento (WARN / ERROR) ──────────
//
// Los dos destinos de los documentos primarios tienen techo duro y nadie los
// vigilaba:
//
//   · `public/` viaja al sitio publicado, y GitHub Pages documenta un máximo de
//     1 GB. El nuestro ya lo pasa contando las páginas y se sigue publicando
//     (dic 2026), así que aquí solo se avisa.
//   · el bucket Supabase `pursue` vive en el plan free: 1 GB de almacenamiento
//     y 50 MB por objeto. Al llenarse, la subida falla y el documento se queda
//     sin alojar — pero ningún gate lo notaría hasta intentarlo.
//
// Los dos son directorios de solo-crecer: los assets son el corpus, no se
// borran. Por eso el umbral de aviso está en el 75% y no en el 95%: a esa
// altura todavía hay margen para decidir (extracto en vez de documento
// completo, o texto en vez de escaneo); el ERROR del 95% queda solo para el bucket.
//
// El bucket no se puede medir desde aquí —el build no alcanza supabase.co por
// la allowlist, que es la razón de que exista el manifiesto— así que E38 lee
// el bloque `totals` de data/pursue-bucket-manifest.json. Si falta, la sonda
// lo DICE en vez de callar: un presupuesto que no se puede medir no es un
// presupuesto verde. (sep 2026)
{
  const BUDGET_CAP = 1_000_000_000; // 1 GB, la lectura estricta del tope de Pages y del plan free
  const WARN_AT = 0.75;
  const ERROR_AT = 0.95;
  const SUPA_FILE_CAP = 52_428_800; // 50 MiB por objeto en el plan free — MiB, no MB: con el tope decimal
                                    // un objeto de 49,65 MiB daba ERROR falso y rompía el build (cazado al
                                    // correr la sonda recién escrita, sep 2026)
  const mb = (n) => `${(n / 1e6).toFixed(1)} MB`;
  const pct = (n) => `${((100 * n) / BUDGET_CAP).toFixed(1)}%`;

  // ── public/ → sitio publicado en GitHub Pages
  const publicDir = path.join(root, "public");
  if (fs.existsSync(publicDir)) {
    let bytes = 0;
    let count = 0;
    let largest = { name: "", size: 0 };
    const stack = [publicDir];
    while (stack.length) {
      const dir = stack.pop();
      for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
        const full = path.join(dir, entry.name);
        if (entry.isDirectory()) stack.push(full);
        else if (entry.isFile()) {
          const size = fs.statSync(full).size;
          bytes += size;
          count += 1;
          if (size > largest.size) largest = { name: path.relative(publicDir, full), size };
        }
      }
    }
    const detail =
      `${mb(bytes)} en ${count} ficheros (${pct(bytes)} del gigabyte que GitHub Pages admite por sitio publicado). ` +
      `El mayor es ${largest.name} con ${mb(largest.size)}` +
      (largest.size > SUPA_FILE_CAP
        ? ` — por encima de los 50 MB del bucket, así que ese no tiene escapatoria: no se puede mover.`
        : `.`) +
      ` Y esto es un SUELO: el sitio construido suma además el HTML y los chunks.`;
    // Solo avisa: el tope propio del 95 % (950 MB) frenaba la publicación de fichas y
    // el dueño lo quitó el 31 dic 2026. El gigabyte es de GitHub, no nuestro.
    if (bytes >= BUDGET_CAP * WARN_AT)
      record("WARN", "public", 0, `E38 presupuesto: public/ ocupa ${detail} Es un directorio de solo-crecer: antes de sumar otro documento entero, considera un extracto de las páginas que la ficha cita.`);
  }

  // ── bucket Supabase `pursue` → medido offline vía el manifiesto
  const manifestPath = path.join(root, "data", "pursue-bucket-manifest.json");
  if (fs.existsSync(manifestPath)) {
    let manifest = null;
    try {
      manifest = JSON.parse(fs.readFileSync(manifestPath, "utf-8"));
    } catch {
      /* E20 ya reporta el manifiesto ilegible */
    }
    if (manifest) {
      const t = manifest.totals;
      if (!t || typeof t.bytes !== "number") {
        record(
          "WARN",
          "data/pursue-bucket-manifest.json",
          0,
          "E38 presupuesto: el manifiesto no trae bloque `totals` con `bytes`, así que el ocupado del bucket no se puede medir offline y esta sonda NO está verde, está ciega. Regenerar con: select count(*), sum((metadata->>'size')::bigint), max((metadata->>'size')::bigint) from storage.objects where bucket_id='pursue'.",
        );
      } else {
        const detail =
          `${mb(t.bytes)} en ${t.count ?? "?"} objetos (${pct(t.bytes)} del gigabyte del plan free), medido el ${t.measured_at ?? "?"}`;
        if (t.bytes >= BUDGET_CAP * ERROR_AT)
          record("ERROR", "data/pursue-bucket-manifest.json", 0, `E38 presupuesto: el bucket \`pursue\` ocupa ${detail}. La próxima subida va a fallar; hace falta subir de plan o dejar de alojar documentos completos ahí.`);
        else if (t.bytes >= BUDGET_CAP * WARN_AT)
          record("WARN", "data/pursue-bucket-manifest.json", 0, `E38 presupuesto: el bucket \`pursue\` ocupa ${detail}. Es la vía de escape para lo que no cabe en /pursue, y se está quedando sin sitio.`);
        if (typeof t.largest_bytes === "number" && t.largest_bytes > SUPA_FILE_CAP)
          record("WARN", "data/pursue-bucket-manifest.json", 0, `E38 presupuesto: el manifiesto declara un objeto de ${mb(t.largest_bytes)}, por encima de los 50 MiB que esta sonda asume como tope por fichero del plan free. Si el objeto existe, subió: o el dato está mal, o el tope no es el que la regla supone — revísalo antes de fiarte del margen.`);
      }
    }
  }
}

// ─── 9w. RULE E65: tope por fichero en /pursue (ERROR) ───────────────────
//
// E38 avisa cuando el sitio se acerca al gigabyte de GitHub Pages, pero no frena
// lo que lo llena: el 4 dic 2026 public/ estaba al 83 % y crecía unos 50 MB por
// semana, casi todo PDF enteros de PURSUE. Fase 2 del plan de almacenamiento
// (decisión del dueño, 4 dic 2026): un fichero nuevo de /pursue de más de 5 MB
// es ERROR. Se sube el extracto de las páginas que la ficha cita, con el
// documento entero en `fallbackUrl` (espejo de archive.org); si de verdad hace
// falta entero, se recomprime con tools/bucket-regray/regray_pursue.py o va al
// bucket. Los que ya pasaban de 5 MB ese día quedan en la lista: la regla mira
// hacia adelante. Una entrada que baja del tope o desaparece se avisa, para que
// la lista no esconda espacio ganado.
{
  const TOPE = 5_000_000;
  const PREVIOS_A_LA_REGLA = new Set([
    "255_413270_ufos_and_defense_what_should_we_prepare_for.pdf",
    "65_hs1-834228961_62-hq-83894_serial_130.pdf",
    "65_hs1-834228961_62-hq-83894_serial_164.pdf",
    "CIA-UAP-D025-Proposal_to_Consider_Psychological_Warfare_Implications_of_UFO_Related_Issues-1952.pdf",
    "DOW-UAP-D017_General_Correspondence_Of_Sandia.pdf",
    "DOW-UAP-D084_USArmy-Flying-Saucer-Study_1949.pdf",
    "DOW-UAP-D087_US-AirForce_Analysis-of-Flying-Objects-in-the-US_1-100.pdf",
    "DOW-UAP-D088_US-AirForce_Analysis-of-Flying-Objects-in-the-US_101-172.pdf",
    "DOW-UAP-D111_aawsap-solicitation-original-order-2008.pdf",
    "FBI-UAP-D012_Newark-Field-Office_1952-1967.pdf",
    "FBI-UAP-D013_WA-UFO-Investigation_1952-1960.pdf",
    "NASA-UAP-D015_Astronaut-Scientific-Debriefings_1962-1963.pdf",
    "NASA-UAP-D016_Preliminary-Gemini-4-Crew-Debriefing_Part1_1965.pdf",
    "NASA-UAP-D017_Preliminary-Gemini-4-Crew-Debriefing_Part2_1965.pdf",
    "NASA-UAP-D018_Gemini-4_Experiment-Debriefing_1967.pdf",
    "NASA-UAP-D019_Gemini-5-Technical-Debriefing_Part1_1965.pdf",
    "NASA-UAP-D020_Gemini-5-Technical-Debriefing_Part2_1965.pdf",
    "NASA-UAP-D021_Gemini-7-Technical-Debriefing_1965.pdf",
    "NASA-UAP-Independent-Study-Team-Final-Report-2023.pdf",
    "NASA-UAP-D022_Gemini-9-Debriefing_1966.pdf",
    "USG-UAP-D001_Congress-WhiteHouse-UFO-Correspondence_1998.pdf",
  ]);
  const dir = path.join(root, "public", "pursue");
  if (fs.existsSync(dir)) {
    const nuevos = [];
    const sobran = [];
    const presentes = new Set(fs.readdirSync(dir));
    for (const f of presentes) {
      const size = fs.statSync(path.join(dir, f)).size;
      if (size > TOPE && !PREVIOS_A_LA_REGLA.has(f)) nuevos.push(`${f} (${(size / 1e6).toFixed(1)} MB)`);
      if (size <= TOPE && PREVIOS_A_LA_REGLA.has(f)) sobran.push(f);
    }
    for (const f of PREVIOS_A_LA_REGLA) if (!presentes.has(f)) sobran.push(f);
    if (nuevos.length)
      record("ERROR", "public/pursue", 0, `E65 tope por fichero: ${nuevos.length} fichero(s) de /pursue pasan de 5 MB: ${nuevos.join("; ")}. Sube el extracto de las páginas que la ficha cita (documento entero en fallbackUrl), recomprime con tools/bucket-regray/regray_pursue.py o llévalo al bucket.`);
    if (sobran.length)
      record("WARN", "public/pursue", 0, `E65 tope por fichero: ${sobran.length} entrada(s) de PREVIOS_A_LA_REGLA ya no pasan de 5 MB o no existen: ${sobran.join("; ")}. Sácalas de la lista.`);
  }
}

// ─── 9x. RULE E39: toda release presente en los datos tiene copy propio ──
//
// `LABELS` (app/releases/page.tsx) y `RELEASE_META` (app/releases/[release]/
// page.tsx) son diccionarios escritos a mano, pero el CONJUNTO de releases se
// deriva de `pursueReleases`. Esa asimetría falla en silencio: cuando llegó la
// sexta entrega, su tarjeta cayó al fallback y mostró «Release 06» donde las
// demás resumen qué aportaron — nadie se enteró hasta que el dueño miró la
// página en el móvil (sep 2026). El copy editorial se escribe a mano a
// propósito (no se puede derivar un resumen), así que lo que se mecaniza no es
// el texto sino su PRESENCIA.
{
  const releasesEnDatos = new Set();
  for (const c of cases) for (const n of c.pursueReleases ?? []) releasesEnDatos.add(n);

  const leer = (rel) => {
    try { return fs.readFileSync(path.join(root, rel), "utf-8"); } catch { return null; }
  };
  const fuentes = [
    ["app/releases/page.tsx", "LABELS", leer("app/releases/page.tsx")],
    ["app/releases/[release]/page.tsx", "RELEASE_META", leer("app/releases/[release]/page.tsx")],
  ];
  for (const [file, dict, src] of fuentes) {
    if (src === null) {
      record("ERROR", file, 0, `E39 releases: no se pudo leer el archivo que define ${dict} — la sonda está ciega, no verde.`);
      continue;
    }
    const cuerpo = src.slice(src.indexOf(dict));
    for (const n of [...releasesEnDatos].sort((a, b) => a - b)) {
      if (!new RegExp(`^\\s*${n}:\\s*\\{`, "m").test(cuerpo)) {
        record("ERROR", file, 0,
          `E39 releases: la release ${n} existe en el corpus (campo pursueReleases) pero no tiene entrada en ${dict}; su tarjeta cae al fallback genérico «Release ${String(n).padStart(2, "0")}».`);
      }
    }
  }

  // La recencia se deriva; que no vuelva a escribirse a mano en el copy.
  for (const [file, , src] of fuentes) {
    if (!src) continue;
    const m = src.match(/"[^"]*(?:entrega más reciente|most recent drop)[^"]*"/);
    if (m) {
      record("ERROR", file, 0,
        `E39 releases: la recencia está escrita a mano en el copy (${m[0].slice(0, 60)}…). Se deriva de Math.max(RELEASES) — un rótulo fijo driftea en cuanto sale la siguiente entrega, que es justo lo que pasó con la quinta.`);
    }
  }
}

// ─── 9y. RULE E40: el índice de búsqueda sirve español en la ruta inglesa ─
//
// CUARTA superficie de la clase "campo con par bilingüe consumido crudo".
// E33 vigila lib/jsonld.ts; el render y la metadata tienen sus propias
// reglas; `public/search-index.json` se escapaba de las cuatro, y el
// desplegable de búsqueda mostraba «Estados Unidos» o
// «Investigadores científicos» a un lector inglés — y además NO casaba al
// teclear "United States", porque el subtítulo también se indexa (sep 2026).
//
// El índice es artefacto gitignored generado por build-search-index.mjs, que
// en `prebuild` corre ANTES que esta auditoría: cuando existe, está fresco.
// Si falta (clon limpio), la sonda lo DICE en vez de dar verde.
{
  const idxPath = path.join(root, "public", "search-index.json");
  if (!fs.existsSync(idxPath)) {
    record("WARN", "public/search-index.json", 0,
      "E40 búsqueda: el índice no existe, así que la localización del buscador NO está verificada — esta sonda está ciega, no verde. Se genera con `node scripts/build-search-index.mjs`.");
  } else {
    let idx = null;
    try { idx = JSON.parse(fs.readFileSync(idxPath, "utf-8")); } catch {}
    if (!Array.isArray(idx) || idx.length === 0) {
      record("ERROR", "public/search-index.json", 0, "E40 búsqueda: el índice existe pero no es un array con entradas.");
    } else {
      // `subtitle_en` es universal: todas las entradas pintan subtítulo.
      const sinSub = idx.filter((e) => !e.subtitle_en);
      if (sinSub.length) {
        const tipos = [...new Set(sinSub.map((e) => e.type))].join(", ");
        record("ERROR", "public/search-index.json", 0,
          `E40 búsqueda: ${sinSub.length} entradas sin \`subtitle_en\` (tipos: ${tipos}). El buscador pinta el subtítulo español en la raíz inglesa y no casa al teclear en inglés.`);
      }
      // `name_en` sólo donde el nombre SE TRADUCE. Quedan fuera a propósito:
      // researcher (nombres propios) y case (48 tienen el `name` ya en inglés
      // y por eso no llevan par en el dato — no es un hueco).
      // (`pattern` salió en nov 2026: la taxonomía no tiene página pública y el
      // índice ya no la lista.)
      for (const t of ["framework", "page", "post"]) {
        const faltan = idx.filter((e) => e.type === t && !e.name_en);
        if (faltan.length) {
          record("ERROR", "public/search-index.json", 0,
            `E40 búsqueda: ${faltan.length} entradas de tipo \`${t}\` sin \`name_en\`, y ese tipo sí tiene par en los datos.`);
        }
      }
    }
  }
}

// ─── 9z. RULE E41: Tier S/A sostenido solo por fuentes secundarias ───────
//
// Las fichas armadas desde relatos secundarios inflan el misterio frente al
// registro: de 25 fichas S/A contrastadas con fuentes primarias en sep 2026,
// 23 exageraban (testigos inventados, maniobras y cifras que el documento no
// trae, veredictos oficiales mal citados) y ninguna erraba hacia lo prosaico.
// Las 12 que solo citaban Wikipedia/UFO Evidence y similares fallaron las 12.
// La sonda no puede juzgar si una URL es primaria, pero sí detectar el caso
// extremo: ninguna fuente con URL fuera de la lista de agregadores. WARN, no
// ERROR: el remedio es investigar, no silenciar. Ver CLAUDE.md, anti-pattern
// de Blue Book.
{
  const SECONDARY = /wikipedia\.org|wikidisc|grokipedia|handwiki|ufoevidence\.org|ufocasebook|thinkaboutit|weirdnj|ufoinsight|uapglobe|namu\.wiki/i;
  const flagged = [];
  for (const c of cases) {
    if (c.tier !== "S" && c.tier !== "A") continue;
    const urls = (c.sources || []).map((s) => s.url).filter(Boolean);
    if (!urls.some((u) => !SECONDARY.test(u))) flagged.push(`${c.id} (${c.tier})`);
  }
  if (flagged.length > 0) {
    record("WARN", casesDir, 0, `E41 fuentes: ${flagged.length} caso(s) Tier S/A sin ninguna fuente enlazada fuera de agregadores secundarios (Wikipedia, UFO Evidence…): ${flagged.join(", ")}. Contrastar con la fuente primaria antes de confiar en cifras, testigos o veredictos oficiales.`);
  }
}

// ─── 9za. RULE E42: clasificación sin evidencia primaria leída ────────────
//
// El posterior y la probabilidad son juicios que el redactor escribe a mano; el
// código solo los agrega. Si se escriben desde un resumen secundario, el sesgo
// es sistemático: en sep 2026, 23 de 25 fichas contrastadas con su fuente
// primaria exageraban el misterio. Regla: clasificar después de leer la
// evidencia, y dejar constancia en `evidenceReviewed`. WARN agregado por tier
// (mismo patrón que E13/E21/E26): el backlog queda medible y no crece.
{
  const byTier = { S: 0, A: 0, B: 0 };
  let pending = 0, reviewed = 0;
  for (const c of cases) {
    if (!c.posterior && !c.posteriorCripto) continue;
    if (c.evidenceReviewed) { reviewed++; continue; }
    pending++; byTier[c.tier] = (byTier[c.tier] || 0) + 1;
  }
  if (pending > 0) {
    record("WARN", casesDir, 0, `E42 clasificación: ${pending} caso(s) con posterior sin \`evidenceReviewed\` (${reviewed} ya contrastados con su fuente primaria). Backlog por tier: S×${byTier.S} A×${byTier.A} B×${byTier.B}. La probabilidad y el posterior se asignan después de leer la evidencia primaria, no un resumen.`);
  }
}

// ─── 9za2. RULE E44: clase prosaica sin su porqué ─────────────────────────
//
// El detalle de cada caso muestra su clase prosaica (qué fue más plausiblemente)
// y el porqué: la frase de la fuente que la fija (`classBasis`). Sin ella, el
// lector ve una clase que parece deducida (decisión del dueño, 29 sep 2026).
// WARN agregado por tier, mismo patrón que E42: el backlog queda medible.
{
  const byTier = { S: 0, A: 0, B: 0 };
  let pending = 0, done = 0;
  for (const c of cases) {
    if (!c.posterior || !c.mundanoType) continue;
    if (c.classBasis) { done++; continue; }
    pending++; byTier[c.tier] = (byTier[c.tier] || 0) + 1;
  }
  if (pending > 0) {
    record("WARN", casesDir, 0, `E44 clase sin porqué: ${pending} caso(s) con clase prosaica sin \`classBasis\` (${done} ya la citan). Backlog por tier: S×${byTier.S} A×${byTier.A} B×${byTier.B}. La clase se muestra con la frase de la fuente que la fija.`);
  }
}

// ─── 9za3. RULE E45: números retirados registrados ──────────────────────
//
// `num` es un identificador estable: al fusionar o borrar una ficha su número
// se retira y nunca se reasigna. El registro de retirados vivía solo en la
// prosa de docs/registros.md y se pudrió: listaba 2 y había 16, porque catorce
// fusiones y borrados nunca se anotaron (oct 2026). Sin el registro, «max(num)
// − nº de fichas» deja de ser una comprobación. La lista legible por máquina es
// data/retired-nums.json; esta regla exige que todo num ausente entre 1 y
// max(num) figure en ella, y que ningún num listado como retirado esté vivo.
// (Los num duplicados ya los rechaza validate-schema.mjs.)
{
  const retiredPath = path.join(root, "data", "retired-nums.json");
  if (!fs.existsSync(retiredPath)) {
    record("ERROR", retiredPath, 0, "E45 números retirados: falta data/retired-nums.json; la regla está ciega.");
  } else {
    const retired = JSON.parse(fs.readFileSync(retiredPath, "utf-8")).retired || {};
    const retiredNums = new Set(Object.keys(retired).map(Number));
    const liveNums = new Set(cases.map((c) => c.num));
    const maxNum = Math.max(...liveNums);
    const unregistered = [];
    for (let n = 1; n <= maxNum; n++) {
      if (!liveNums.has(n) && !retiredNums.has(n)) unregistered.push(n);
    }
    const reused = [...retiredNums].filter((n) => liveNums.has(n));
    if (unregistered.length > 0) {
      record("ERROR", retiredPath, 0, `E45 números retirados: ${unregistered.join(", ")} falta(n) en el corpus y no figura(n) en data/retired-nums.json. Al fusionar o borrar una ficha, anota su num ahí (y en docs/registros.md).`);
    }
    if (reused.length > 0) {
      record("ERROR", retiredPath, 0, `E45 números retirados: ${reused.join(", ")} figura(n) como retirado(s) pero una ficha viva lo usa. Un num retirado no se reasigna: renumera la ficha nueva o saca el número de la lista si fue un error.`);
    }
  }
}

// ─── 9za4. RULE E46: morfologías ausentes coherentes con el corpus ──────
//
// /entities separa las formas «presentes» de las «ausentes» por el flag
// `present` de data/entity-morphology.json, y la descripción de una ausente
// afirma «sin caso propio en el corpus». El flag se escribe a mano: si una
// ficha nueva etiqueta una forma ausente, la página la sigue listando como
// ausente con un texto que ya es falso; y una presente sin casos sale con
// «0 casos». Esta regla exige que `present` coincida con el uso real.
{
  const morphPath = path.join(root, "data", "entity-morphology.json");
  const morphs = JSON.parse(fs.readFileSync(morphPath, "utf-8"));
  const used = new Set(cases.flatMap((c) => c.entityMorphology ?? []));
  for (const m of morphs) {
    if (m.present && !used.has(m.slug)) {
      record("ERROR", morphPath, 0, `E46 morfologías: «${m.slug}» figura como presente y ninguna ficha la usa. Márcala present:false con su porqué, o etiqueta el caso.`);
    }
    if (!m.present && used.has(m.slug)) {
      record("ERROR", morphPath, 0, `E46 morfologías: «${m.slug}» figura como ausente pero una ficha la usa. Pásala a present:true y reescribe la descripción («sin caso propio» ya no es cierto).`);
    }
  }
}

// ─── 9za5. RULE E47: notas internas y rankings del corpus en la prosa ───
//
// Un barrido de texto generado (oct 2026) encontró, publicadas en la prosa de
// los casos, tareas del redactor («lo que el corpus debe seguir…»), bitácoras
// de corrección («una versión anterior de esta ficha contaba…») y rankings
// dentro del propio archivo («el primer caso del corpus en Sudán», «la mejor
// evidencia fotográfica del corpus»). Las dos primeras son notas internas que
// el lector toma por análisis; los rankings son conteos disfrazados que se
// vuelven falsos al entrar un caso nuevo. Se reescribieron ~150 frases; esta
// regla impide que vuelvan. Las citas entre comillas quedan fuera.
// También el código entre comillas invertidas (`8l`, `nohumano_encubierto`,
// slugs): la prosa no lo interpreta y el lector veía nombres de campos y slugs
// crudos en 17 fichas (oct 2026). Y la prosa que describe el reparto («el
// posterior carga sobre…», «la masa en…»): caduca en cuanto cambia el número
// (22 fichas reescritas, oct 2026).
// El léxico de hipérbole («fascinante», «unprecedented»…) no se mecaniza como
// error: sus usos restantes son citas, nombres propios o afirmaciones
// atribuidas, y se reporta como NOTE para revisión. Las fichas ya revisadas
// (oct 2026: citas de Condon, Dash, el embajador en Marruecos y AARO, un hecho
// histórico y el blog «Enigmatic Ideas») salen del conteo para que la nota solo
// hable de usos nuevos; si una de ellas pierde todos sus usos, el guard lo dice.
const HYPE_REVIEWED = new Set(["lakenheath-bentwaters-1956", "morocco-gendarmerie-1976", "mosul-orb-2016", "tinley-park-lights-2004"]);
{
  const NOTE_RE = /\b(?:el|este) corpus (?:debe|debería|deberá|necesita|tiene que)\b|\bthe corpus (?:must|should|needs)\b|versión anterior de (?:esta|este) (?:ficha|caso)|(?:la|una) ficha anterior|esta misma ficha|versiones anteriores|earlier versions? of this|previous version of this|this same record/i;
  const RANK_RE = /\bprimer[oa]? (?:[\p{L}\p{N}'’-]+ ){0,4}(?:del|en el) corpus\b|corpus's first\b|\bfirst (?:[\p{L}\p{N}'’-]+ ){0,3}(?:case|file) in the corpus\b|\b(?:más|menos) [\p{L}\p{N}'’-]+(?: [\p{L}\p{N}'’-]+){0,3} (?:del|de todo el|en todo el) corpus\b|\bmejor(?:es)? [\p{L}\p{N}'’-]+(?: [\p{L}\p{N}'’-]+){0,3} del corpus\b|corpus's (?:most|least|best|strongest|weakest|clearest|largest|only|anchor)\b|\b(?:most|best|strongest|weakest|largest|longest|shortest|clearest|cleanest|oldest)\b(?: [\p{L}\p{N}'’-]+){0,4} in the (?:entire )?corpus\b|\bcaso ancla del corpus\b|\bancla a [\p{L}\p{N}'’-]+ en el corpus\b|\banchors [\p{L}\p{N}'’-]+ in the corpus\b/iu;
  const PROB_RE = /\b(?:el|su) posterior (?:carga|refleja|reparte|del caso|es casi|se reparte)|\b(?:the|its) posterior\b|calibraci[oó]n del posterior|posterior calibration|\bla masa (?:en|dominante)\b|\bthe (?:dominant |main )?mass on\b/i;
  const HYPE_RE = /\b(?:fascinante|intrigante|enigmátic[oa]s?|desconcertante|sin precedentes|fascinating|intriguing|enigmatic|baffling|unprecedented)\b/gi;
  const stripQuotes = (t) => t.replace(/«[^»]*»|“[^”]*”|"[^"]*"|(?<!\w)'[^']{2,200}'(?!\w)/g, "");
  const PROSE = ["summary", "whatHappened", "whyMatters", "evidence"];
  let hype = 0;
  const hypeReviewedSeen = new Set();
  for (const c of cases) {
    const file = path.join("data", "cases", `${c.id}.json`);
    for (const [k, v] of Object.entries(c)) {
      if (!PROSE.includes(k.replace(/_en$/, ""))) continue;
      for (const s of Array.isArray(v) ? v : [v]) {
        if (typeof s !== "string") continue;
        const code = s.match(/`[^`\n]+`/);
        if (code) record("ERROR", file, 0, `E47 código en ${k}: ${code[0]}. La prosa no interpreta comillas invertidas y el lector ve el nombre del campo o el slug: usa [[slug]] para enlazar un caso, el id del patrón sin comillas (8q) o la etiqueta de la clase.`);
        const t = stripQuotes(s);
        const note = t.match(NOTE_RE);
        if (note) record("ERROR", file, 0, `E47 nota interna en ${k}: «${note[0]}». Es una tarea o una bitácora del redactor, no análisis: reescribe la frase como hecho («queda por ver si…») o bórrala.`);
        const prob = t.match(PROB_RE);
        if (prob) record("ERROR", file, 0, `E47 reparto descrito en la prosa en ${k}: «${prob[0]}». El reparto es un número derivado y el texto caduca en cuanto cambia: explica la evidencia, no la masa de cada narrativa.`);
        const rank = t.match(RANK_RE);
        if (rank) record("ERROR", file, 0, `E47 ranking dentro del corpus en ${k}: «${rank[0]}». Es un conteo disfrazado que caduca al entrar un caso nuevo: describe el caso por sí mismo.`);
        const n = (t.match(HYPE_RE) ?? []).length;
        if (HYPE_REVIEWED.has(c.id)) { if (n) hypeReviewedSeen.add(c.id); }
        else hype += n;
      }
    }
  }
  for (const id of HYPE_REVIEWED) if (!hypeReviewedSeen.has(id)) record("WARN", path.join("data", "cases"), 0, `E47 léxico: ${id} figura como revisada en HYPE_REVIEWED pero ya no tiene usos (o no existe): sácala de la lista.`);
  if (hype > 0) record("NOTE", path.join("data", "cases"), 0, `E47 léxico: ${hype} usos de hipérbole fuera de comillas (fascinante, enigmático, unprecedented…). Revisa que sean afirmaciones atribuidas o nombres propios.`);
}

// ─── 9za6. RULE E48: la fuente de la clase prosaica está citada ─────────
//
// `classBasis.url` es el documento que fija la clase prosaica de la ficha, así
// que el lector debe encontrarlo entre las fuentes. En oct 2026, 92 fichas
// enlazaban ahí un documento ausente de su lista de fuentes (la mitad, el
// informe anual de la AARO usado como tasa base). Cuenta como citado si está en
// `sources`, en el visor (`documents`/`primaryDocument`/`featuredDoc`) o si es
// la copia /pursue/ de un documento citado con el mismo nombre de fichero.
{
  for (const c of cases) {
    const u = c.classBasis?.url;
    if (!u) continue;
    const fd = c.featuredDoc;
    const cited = [
      ...(c.sources ?? []).map((s) => s.url),
      ...(c.documents ?? []).map((d) => d.src),
      c.primaryDocument?.url,
      typeof fd === "string" ? fd : fd?.url,
    ].filter(Boolean);
    const base = (x) => x.split(/[?#]/)[0].split("/").pop();
    const ok = cited.includes(u) || (u.startsWith("/pursue/") && cited.some((x) => base(x) === base(u)));
    if (!ok) record("ERROR", path.join("data", "cases", `${c.id}.json`), 0, `E48 classBasis.url no figura entre las fuentes de la ficha: ${u}. Añádelo a sources (es el documento que fija la clase) o corrige la URL.`);
  }
}

// ─── 9zb. RULE E43: la probabilidad se deriva del reparto ────────────────
//
// Cada incidente llevaba dos números escritos por separado —la «probabilidad»
// (cuán sin explicar sigue) y el reparto de explicaciones— y nada obligaba a
// que cuadraran: SETKA marcaba 90 con un 50 % mundano, el globo chino 95 siendo
// un objeto identificado. Desde sep 2026 la probabilidad NO se escribe a mano:
// es la parte del reparto que ninguna causa conocida explica,
// indet + nohumano_encubierto + nohumano_abierto, redondeada. ERROR si difiere.
{
  const bad = [];
  for (const c of cases) {
    if (!c.posterior) continue;
    const p = c.posterior;
    const tot = Object.values(p).reduce((a, b) => a + b, 0);
    const derived = Math.round((100 * (p.indet + p.nohumano_encubierto + p.nohumano_abierto)) / tot);
    if (c.probability !== derived) bad.push(`${c.id} (${c.probability}≠${derived})`);
  }
  if (bad.length) {
    record("ERROR", casesDir, 0, `E43 probabilidad: ${bad.length} caso(s) con \`probability\` distinta de la derivada del posterior (indet + no humano): ${bad.slice(0, 8).join(", ")}${bad.length > 8 ? "…" : ""}. No se escribe a mano: recalcúlala desde el reparto.`);
  }
}

// ─── 9zb-bis. RULE E43c: la cifra «sin explicar» de un críptido ──────────
//
// Mismo principio que E43 con el modelo de los críptidos (25 nov 2026,
// decisión del dueño): `probability` es la parte que ninguna causa ordinaria
// ni el fraude explican, no_catalogada + extraterrestre + interdimensional +
// indet, redondeada con Math.round. ERROR si difiere. Excepción (25 nov 2026,
// decisión del dueño): con `speciesDescribed: true` (el críptido resultó ser un
// animal real) no_catalogada no suma. La forma de posteriorCripto la valida
// validate-schema.mjs.
{
  const bad = [];
  for (const c of cryptidCases) {
    const p = c.posteriorCripto;
    if (!p || typeof p !== "object") continue;
    const tot = Object.values(p).reduce((a, b) => a + b, 0);
    // Si la especie ya está descrita (speciesDescribed), no_catalogada no suma.
    const noCat = c.speciesDescribed === true ? 0 : p.no_catalogada;
    const derived = Math.round((100 * (noCat + p.extraterrestre + p.interdimensional + p.indet)) / tot);
    if (c.probability !== derived) bad.push(`${c.id} (${c.probability}≠${derived})`);
  }
  if (bad.length) {
    record("ERROR", casesDir, 0, `E43c probabilidad de críptido: ${bad.length} ficha(s) con \`probability\` distinta de la derivada de posteriorCripto (no_catalogada + extraterrestre + interdimensional + indet): ${bad.join(", ")}. No se escribe a mano.`);
  }
}

// ─── 9zc. RULE E50: todo country_name tiene traducción al inglés ─────────
//
// `countryEn` (lib/i18n-geo.ts) devuelve el valor tal cual si no está en el
// mapa, así que un país sin entrada se ve en español en el sitio inglés sin que
// nada falle: el 16 oct 2026 eran 60 casos (Filipinas, Siria, Omán, todas las
// «ubicación exacta no revelada»…). ERROR si un country_name no está en el mapa.
{
  const src = fs.readFileSync(path.join(root, "lib", "i18n-geo.ts"), "utf8");
  const keys = new Set([...src.matchAll(/^\s*(?:"([^"]+)"|([^\s:"]+)):\s*"/gm)].map((m) => m[1] || m[2]));
  const miss = [...new Set(cases.map((c) => c.country_name).filter((n) => n && !keys.has(n)))];
  if (miss.length) {
    record("ERROR", path.join("lib", "i18n-geo.ts"), 0, `E50 país sin traducción: ${miss.length} country_name sin entrada en COUNTRY_EN (se verían en español en el sitio inglés): ${miss.slice(0, 6).join(" · ")}${miss.length > 6 ? "…" : ""}. Añádelos al mapa.`);
  }
}

// ─── 9zd. RULE E51: ninguna cifra del sitio vale 0 ───────────────────────
//
// Las cifras de STATS (data/site-stats.json, generado por build-cases.mjs) se
// imprimen en la portada y en /cases. Cuando las fichas-documento se integraron
// en los visores (15 oct 2026), `documents` seguía contando fichas con
// category "document" y quedó en 0: la portada dijo «Y 0 documentos oficiales»
// durante cuatro días sin que nada avisara. Una cifra que cae a 0 es casi
// siempre una derivación que perdió su fuente, no un corpus vacío.
{
  const p = path.join(root, "data", "site-stats.json");
  if (!fs.existsSync(p)) {
    record("WARN", path.join("data", "site-stats.json"), 0, "E51 cifras del sitio: data/site-stats.json no existe (corre build-cases.mjs antes); la regla está ciega.");
  } else {
    const stats = JSON.parse(fs.readFileSync(p, "utf8"));
    // `cryptids` se exime: la colección aparte (25 nov 2026) nace vacía y puede
    // estarlo con todas sus derivaciones sanas.
    const zero = Object.entries(stats).filter(([k, v]) => k !== "cryptids" && typeof v === "number" && v <= 0).map(([k]) => k);
    if (zero.length) {
      record("ERROR", path.join("scripts", "build-cases.mjs"), 0, `E51 cifra del sitio en 0: ${zero.join(", ")}. La derivación de site-stats perdió su fuente; revisa cómo la calcula build-cases.mjs.`);
    }
  }
}

// ─── 9ze. RULE E52: la guía de redacción (/redaccion), medida en el corpus ─
//
// La especificación de la ficha (oct 2026) fija límites que el lector nota:
// títulos de hasta 65 caracteres, lugar hasta 70, resumen de 400 a 650,
// `evidence` de 3–8 hechos de ≤ 600, relato de ≤ 12.000. Nacieron porque
// Skinwalker había crecido a 41.500 caracteres entrega tras entrega y 23
// títulos usaban jerga de piloto que el dueño no entendió. Antes ninguna sonda
// los medía, así que el problema se acumuló sin que nada avisara. WARN
// agregado mientras las capas de texto lo bajaron; ERROR desde que la capa 2
// pasó por las 396 fichas (31 oct 2026, decisión del dueño): una ficha que vuelva
// a romper un límite rompe el build.
{
  // Fuera las citas y los enlaces [[slug]]: un slug como pursue-release-2026
  // no es inglés en la prosa.
  const unq = (t) => (t || "").replace(/«[^»]*»|“[^”]*”|"[^"]*"|\[\[[^\]]*\]\]/g, " ");
  const esText = (c) => [c.summary, c.whatHappened, c.whyMatters, ...(c.evidence || [])].filter(Boolean).join("\n\n");
  const JERGA = /\b(?:engancha\w*|enganches?|ecos?|retornos?|pasadas|(?:el|un|del|al|los|dos) blancos?)\b|\b(?:GCI|AC&W|FEAF|ATIC|AF 112|CPS-1|APG-33|TPS-1D)\b/gi;
  const SPANGLISH = /\b(?:paper|papers|metadata|disclosure|sole-source|debriefing|peer-review\w*|timeline|footage|data warehouses?|thrusters?|craft|proceedings|ball lightning|frames)\b|\brelease\b/g;
  // «Caso de calibración», «ancla de calibración», «lectura calibrada»: valoración
  // sobre el propio caso, que la guía saca de «Por qué importa» (oct 2026).
  const CALIBRACION = /\b(?:caso|valor|ancla|anclaje|función|lección|trabajo) de calibraci[óo]n|calibraci[óo]n (?:escéptica|prudente|exige|debe|es simétrica|especialmente)|lectura calibrada|para la calibraci[óo]n/gi;
  const BITACORA = /\b(?:est[ea] (?:expediente|ficha)|la ficha) (?:describía|decía|venía citando|trataba|traía|afirmaba)\b|\bhasta ahora se citaba\b|\buna versión anterior de esta ficha\b/gi;
  const HERRAMIENTA = /\b(?:conector|extractor|techo de extracción|barrido automático)\b/gi;
  const checks = {
    "título > 65": (c) => c.name.length > 65,
    "lugar > 70": (c) => (c.location?.place || "").length > 70,
    "resumen fuera de 400–650": (c) => c.summary.length < 400 || c.summary.length > 650,
    "evidence fuera de 3–8 o ítem > 600": (c) => c.evidence && (c.evidence.length < 3 || c.evidence.length > 8 || c.evidence.some((e) => e.length > 600)),
    "relato > 12.000": (c) => (c.whatHappened || "").length + (c.whyMatters || "").length > 12000,
    // Cerrados el 31 oct 2026 (/blindar): el porqué de clase se pliega en la
    // ficha a partir de 700 caracteres, y el detalle no tiene pipeline de
    // markdown (solo resuelve [[slug]]), así que ** - # salen crudos.
    "porqué de clase > 700": (c) => (c.classBasis?.es || "").length > 700,
    "markdown en la prosa": (c) => [c.summary, c.summary_en, c.whatHappened, c.whatHappened_en, c.whyMatters, c.whyMatters_en, ...(c.evidence || []), ...(c.evidence_en || [])]
      .some((t) => /\*\*|(^|\n)(- |# )/.test(t || "")),
    "jerga ≥ 2 por 1.000 caracteres": (c) => { const t = unq(esText(c)); return t.length && ((t.match(JERGA) || []).length * 1000) / t.length >= 2; },
    "spanglish": (c) => SPANGLISH.test(unq(esText(c))) && !(SPANGLISH.lastIndex = 0),
  };
  const parts = [];
  for (const [label, f] of Object.entries(checks)) {
    const hit = cases.filter((c) => { SPANGLISH.lastIndex = 0; return f(c); });
    if (hit.length) parts.push(`${label}: ${hit.length} (${hit.slice(0, 3).map((c) => c.id).join(", ")}${hit.length > 3 ? "…" : ""})`);
  }
  for (const [label, re] of [["bitácora del redactor", BITACORA], ["herramienta del redactor", HERRAMIENTA], ["metadiscurso de calibración", CALIBRACION]]) {
    const hit = cases.filter((c) => { re.lastIndex = 0; return re.test(unq(esText(c))); });
    if (hit.length) parts.push(`${label}: ${hit.length} (${hit.slice(0, 3).map((c) => c.id).join(", ")}${hit.length > 3 ? "…" : ""})`);
  }
  if (parts.length) record("ERROR", "data/cases", 0, `E52 guía de redacción: ${parts.join(" · ")}. Ver .claude/commands/redaccion.md.`);
}

// ─── 9ze2. RULE E55: «convencional», no «prosaico» ni «mundano» ────────────
//
// La prosa llamaba a lo mismo prosaico, mundano, ordinario y convencional
// (oct 2026: ~300 usos de prosaic*/mundan* en 189 fichas). «Prosaico» es un
// calco del inglés y el lector no lo usa; el dueño eligió «convencional»
// (29 oct 2026). Solo mira los campos en español y fuera de las citas. Los
// identificadores de clase (`mundano_natural`, `ProsaicKey`) son código y no
// pasan por aquí. ERROR.
{
  const PALABRA = /\b(?:prosaic|mundan)[oa]s?\b|\bprosaicidad\b/i;
  const unq = (t) => (t || "").replace(/«[^»]*»|“[^”]*”|"[^"]*"|\[\[[^\]]*\]\]/g, " ");
  const hit = cases.filter((c) => [c.summary, c.whatHappened, c.whyMatters, ...(c.evidence || []), c.classBasis?.es].some((t) => PALABRA.test(unq(t))));
  if (hit.length) record("ERROR", "data/cases", 0, `E55 «prosaico»/«mundano» en la prosa: ${hit.length} (${hit.slice(0, 5).map((c) => c.id).join(", ")}${hit.length > 5 ? "…" : ""}). Se escribe «convencional».`);
}

// ─── 9zf0. RULE E56: muletillas e «IA slop» en la prosa (ERROR) ──────────
//
// Los mismos marcadores que cuenta el informe de deuda (scripts/lib/
// prose-markers.mjs): «el corpus», notas de sesión, «honesto», «Es uno de
// los», la fórmula «no es X, sino Y», la raya y los intensificadores vacíos.
// Se cerraron en la capa 2 (31 oct 2026) y desde /blindar rompen el build si
// reaparecen. Lo citado entre comillas es de la fuente y queda fuera, igual
// que la sinceridad de un testigo (SINCERE) y los contrastes factuales ya
// revisados (FORMULA_REVIEWED).
{
  const proseOf = (c) => [c.summary, c.summary_en, c.whatHappened, c.whatHappened_en, c.whyMatters, c.whyMatters_en, ...(c.evidence || []), ...(c.evidence_en || [])].filter(Boolean).join("\n");
  const hits = [];
  for (const c of cases) {
    const t = unquote(proseOf(c));
    for (const [label, re] of Object.entries(MARKERS))
      if (re.test(t.replace(SINCERE, ""))) hits.push(`${c.id} (${label})`);
    for (const [label, re] of Object.entries(SLOP))
      if (re.test(t) && !(label.startsWith("fórmula") && FORMULA_REVIEWED.has(c.id))) hits.push(`${c.id} (${label})`);
  }
  if (hits.length) record("ERROR", casesDir, 0, `E56 muletillas en la prosa: ${hits.length} — ${hits.slice(0, 8).join(", ")}${hits.length > 8 ? "…" : ""}. Reescribir (ver docs/brief-prosa.md y /redaccion); lo citado entre comillas no cuenta.`);
}

// ─── 9zf1. RULE E57: un enlace entre casos no ocupa el lugar de un nombre ─
//
// `[[slug]]` se dibujaba solo como «↗» (lib/caseRefs.tsx), así que tras un
// artículo o una preposición («por el de [[x]]», «en [[x]] y GoFast») la frase
// quedaba sin sustantivo. Desde nov 2026 el enlace lleva el nombre corto del
// caso, pero la regla sigue: la frase debe nombrar el caso por sí misma, y el
// enlace va detrás. Lo vio el lector en la auditoría de noviembre de 2026
// y ninguna sonda lo medía. ERROR desde nov 2026, cuando el lote que lo limpió
// terminó; la lógica vive en scripts/lib/case-ref-noun.mjs con su prueba unitaria.
{
  const hits = cases.flatMap((c) => caseRefNounFindings(c).map((h) => `${c.id} (${h.field}: «${h.before} [[${h.slug}]]»)`));
  if (hits.length) record("ERROR", casesDir, 0, `E57 enlace a otro caso usado como sustantivo: ${hits.length} — ${hits.slice(0, 6).join(", ")}${hits.length > 6 ? "…" : ""}. Nombrar el caso en el texto y dejar el «↗» detrás.`);
}

// ─── 9zf2. RULE E58: la bandera es la del país de la ficha ────────────────
//
// La cabecera pinta la bandera junto al lugar, así que una bandera que no es la
// del país contradice la ficha (JAL 1628 llevaba la de Japón sobre Alaska; nov
// 2026). Excepciones deliberadas en scripts/lib/flag.mjs. ERROR: hoy no hay
// ninguna y el arreglo es una línea.
{
  const bad = cases.filter((c) => !flagMatches(c)).map((c) => `${c.id} (${c.country} ${c.flag})`);
  if (bad.length) record("ERROR", casesDir, 0, `E58 bandera distinta del país de la ficha: ${bad.join(", ")}. Usa la del país del suceso (o un globo si no lo hay).`);
}

// ─── 9zf. RULE E53: todo elemento visual declara su papel ─────────────────
//
// La ficha ordena imágenes y documentos solo por su papel (`role`: prueba,
// documento, contexto; ver lib/caseVisuals.ts). Antes decidía por el campo y
// el tipo, y la foto de Trent acababa entre el papeleo mientras la entrada
// del rancho Skinwalker iba arriba. Un elemento sin papel caería en una regla
// por defecto, que es justo lo que la especificación quitó. ERROR.
{
  const ROLES = new Set(["prueba", "documento", "contexto"]);
  const sinPapel = [];
  for (const c of cases) {
    const items = [...(c.documents || []).map((d, i) => [`documents[${i}]`, d]), ...(c.primaryDocument ? [["primaryDocument", c.primaryDocument]] : []), ...(c.featuredDoc ? [["featuredDoc", c.featuredDoc]] : [])];
    for (const [k, d] of items) if (!ROLES.has(d.role)) sinPapel.push(`${c.id}#${k}`);
  }
  // Como mucho dos `prueba` por ficha (31 oct 2026, /blindar): van antes del
  // relato, y con más el visor esconde lo que importa (el informe del rancho
  // en Skinwalker quedó oculto tras cuatro modificaciones del contrato). Lo
  // demás que registra el suceso va como `documento`.
  const demasiadas = cases.filter((c) => [...(c.documents || []), c.primaryDocument, c.featuredDoc].filter((d) => d && d.role === "prueba").length > 2).map((c) => c.id);
  if (demasiadas.length) record("ERROR", "data/cases", 0, `E53 más de dos \`prueba\`: ${demasiadas.length} ficha(s) — ${demasiadas.slice(0, 5).join(", ")}${demasiadas.length > 5 ? "…" : ""}. Deja las dos que mejor registran el suceso y pasa el resto a \`documento\`.`);
  // Un críptido abre con su imagen aunque sea de contexto (23 dic 2026, decisión
  // del dueño): el papel ya no la manda al final. La posición real la mide qa-relato.
  const detalle = fs.readFileSync(path.join(root, "app", "cases", "[slug]", "page.tsx"), "utf8");
  if (!/isCryptidPage \? withLeadImage\(/.test(detalle) || !/<LeadImage /.test(detalle)) record("ERROR", "app/cases/[slug]/page.tsx", 0, "E53 imagen inicial: la ficha de críptido ya no abre con su imagen bajo el título (withLeadImage + LeadImage).");
  // Lo real va antes que el dibujo (26 dic 2026, decisión del dueño): una ficha
  // UAP no lleva dibujo hecho con código si tiene una imagen real o un documento
  // alojado del que sacar una página (`<id>-portada.jpg`). Las excepciones llevan
  // su porqué; si la ficha gana imagen o pierde el dibujo, se sacan de aquí.
  const DIBUJO_CON_DOCUMENTO = {
    "pork-chop-delta-1953": "el expediente trata de los objetos del radar y no nombra el objeto blanco que vieron los aviadores",
    "martinica-1965": "el documento es la gráfica de vientos de esa noche: no muestra la luz ni cuenta el suceso",
    "granada-gairy-1975": "el acta de la ONU solo dice que vio un ovni; lo que vio lo contó después a la prensa",
  "kwajalein-1973": "el extracto de Bell Labs trata de los ensayos del atolón y no nombra el caso (1 ene 2027)",
    "lakenheath-bentwaters-1956": "el escaneo del expediente es casi ilegible",
    "langley-drones-2023": "actas del Senado: la portada no nombra el caso",
    "kuwait-oil-fields-1978": "cable transcrito en texto plano, sin original escaneado",
    "genkai-nuclear-2025": "actas de la Dieta en texto corrido",
    "virginia-coast-swarm-2025": "informe anual de AARO: la portada no nombra el caso",
    "stephenville-2008": "correos de la FAA: enumeran aviones, no describen el objeto",
    "bariloche-1995": "informe francés de 1999 que no trata este suceso",
    "big-sur-vandenberg-1964": "lista de lanzamientos: una línea que no menciona el objeto",
    "capilla-del-monte-1986": "fotos de otros años y de otros casos",
    "tulsa-foto-1965": "fotos de una lámpara hechas en laboratorio, no la del testigo",
    "kerekere-congo-1965": "fotocopia casi ilegible",
    "solway-firth-spaceman-1964": "el único papel libre trata de otra película (Woomera), no de la foto",
    "hudson-valley-1983": "carta que solo dice que no hay registros, con la dirección del solicitante",
    "odense-kalundborg-1991": "noticia de Checoslovaquia sobre esa noche: no trata lo visto en Dinamarca",
    "oleada-mexico-1965": "aerograma de Mexicali: no trata la concentración en Reforma",
    "vins-sur-caramy-1957": "nota entre oficinas: no describe el objeto",
    "cressy-tasmania-1960": "carta de 1961 sobre el trámite, no sobre lo visto",
    "ilkley-moor-1987": "respuesta del Ministerio, sin el relato",
    "todmorden-godfrey-1980": "el Ministerio solo dice que no tiene el informe",
    "canary-islands-1976": "oficio de remisión: no cuenta el suceso",
    "west-midlands-2008": "respuesta que remite a otro informe, sin describir las luces",
  };
  const conDibujo = uapCases.filter((c) => (c.documents || []).some(isDrawing));
  const tapaReal = conDibujo.filter((c) =>
    !DIBUJO_CON_DOCUMENTO[c.id] && (c.primaryDocument || c.documents.some((d) => (d.type === "image" && !isDrawing(d)) || d.type === "pdf")));
  if (tapaReal.length) record("ERROR", "data/cases", 0, `E53 dibujo en lugar de material real: ${tapaReal.length} ficha(s) — ${tapaReal.slice(0, 5).map((c) => c.id).join(", ")}${tapaReal.length > 5 ? "…" : ""}. Quita el dibujo o la recreación y abre con la imagen real o con una página del documento (\`<id>-portada.jpg\`, role documento).`);
  const sobran = Object.keys(DIBUJO_CON_DOCUMENTO).filter((id) => !conDibujo.some((c) => c.id === id && (c.primaryDocument || c.documents.some((d) => d.type === "pdf" || (d.type === "image" && !isDrawing(d))))));
  // Ninguna ficha UAP sin imagen al abrir (26 dic 2026, decisión del dueño): un
  // video o un PDF solos no cuentan; se saca un cuadro (`lead: true`), una página
  // o, a falta de material, un dibujo. Misma regla que withCaseLeadImage.
  const abre = (c) => {
    const items = [...(c.documents || []), ...(c.primaryDocument ? [{ ...c.primaryDocument, type: "image" }] : [])];
    const hayPrueba = [...items, c.featuredDoc].some((d) => d?.role === "prueba");
    return items.some((d) => d.type === "image" && (d.role === "prueba" || (d.role === "documento" && (d.lead === true || (!hayPrueba && d.lead !== false))) || isDrawing(d)));
  };
  const sinInicial = uapCases.filter((c) => !abre(c)).map((c) => c.id);
  if (sinInicial.length) record("ERROR", "data/cases", 0, `E53 sin imagen inicial: ${sinInicial.length} ficha(s) — ${sinInicial.slice(0, 5).join(", ")}${sinInicial.length > 5 ? "…" : ""}. Un cuadro de su video (\`role: documento\`, \`lead: true\`), una página del documento, una recreación o un dibujo (tools/ilustraciones).`);
  // Recreación en grafito (31 dic 2026): sus campos los valida validate-schema; aquí,
  // que el fichero exista y pese poco, porque public/ roza el tope de Pages (E38).
  const recMal = cases.flatMap((c) => (c.documents || []).filter(isRecreation).flatMap((d) => {
    const f = path.join(root, "public", d.src);
    if (!fs.existsSync(f)) return [`${c.id} (no existe ${d.src})`];
    const kb = fs.statSync(f).size / 1024;
    return kb > MAX_RECREATION_KB ? [`${c.id} (${Math.round(kb)} KB)`] : [];
  }));
  if (recMal.length) record("ERROR", "public/pursue", 0, `E53 recreación sin fichero o de más de ${MAX_RECREATION_KB} KB: ${recMal.length} — ${recMal.slice(0, 5).join(", ")}${recMal.length > 5 ? "…" : ""}.`);
  // Fotos genéricas (decisión del dueño, 26 dic 2026: «las imágenes deben ser del
  // suceso, no genéricas»): ni el buque, ni el monumento, ni el retrato, ni la
  // causa probable. Una imagen `contexto` solo se admite si es del propio suceso.
  const CONTEXTO_DEL_SUCESO = {
    "cacheu-cocodrilos-2015": "el árbol de ADN con las dos muestras del caso y el mapa del mismo estudio; van en contexto para que no abra un gráfico",
    "antigua-corredora-1965": "el animal del caso, vivo",
    "dominica-diablotin-2015": "el ave del caso, viva",
    "1998-ky26-2026": "el propio objeto a escala",
    "apollo12-streaks-1969": "placas de la misión publicadas por la NASA para el caso",
    "colorado-springs-mach-triangle-2023": "representación del objeto hecha por el FBI",
    "dark-triangle-lights-2011": "representación del objeto hecha por el FBI",
    "eagle-river-1961": "la casa del testigo, fotografiada para el expediente",
    "glenn-fireflies-1962": "cámara a bordo de ese vuelo",
    "loch-raven-1958": "el puente del suceso, fotografiado por la Fuerza Aérea para el expediente",
    "mainbrace-1952": "las maniobras del suceso, en esas fechas",
    // Críptidos, desde el 1 ene 2027 (el dueño: «siguen fotos sin sentido»).
    "atacama-ata-2018": "figura del estudio del ejemplar",
    "blemios-ewaipanoma-1595": "grabado antiguo de la misma criatura",
    "celacanto-anjouan-1952": "el mismo avión que trajo el ejemplar",
    "gustave-ruzizi-2002": "restos de la instalación hecha para capturar al animal",
    "jackalope-shope-1933": "ejemplares de museo con la enfermedad del caso",
    "kellas-gato-negro-1984": "un ejemplar real de gato de Kellas",
    "kongamato-melland-1923": "mapa del libro donde se contó el caso",
    "lhakpa-la-huellas-1921": "foto y mapa de la propia expedición",
    "lovelock-gigantes-1911": "lámina del informe de la excavación",
    "mancha-chile-2003": "micrografía del tejido, figura del estudio",
    "monje-marino-1546": "el animal propuesto, en el mismo libro del caso",
    "nandi-bear-1912": "la huella atribuida al animal",
    "orang-pendek-1924": "el cráneo del falso ejemplar",
    "pecari-del-chaco-1975": "el animal del caso, vivo",
    "picogordo-santo-tome-1991": "el ave del caso, viva",
    "storsjon-proteccion-1986": "caricatura de prensa sobre el mismo monstruo",
    "takahe-1948": "fotos de la expedición de 1949",
    "tasmania-globster-1960": "micrografía del tejido, figura del estudio",
    "tigre-queensland-1871": "la huella dibujada por un testigo",
    "tilacino-avisos-tasmania-2019": "el animal que describen los avisos, vivo",
    "valhalla-serpiente-marina-1905": "el yate y un testigo, del libro del viaje",
    "yeti-adn-2017": "figura del estudio",
    "zana-genoma-2021": "figura del estudio",
  };
  const genericas = cases.filter((c) => !CONTEXTO_DEL_SUCESO[c.id] && (c.primaryDocument?.role === "contexto" || c.featuredDoc?.role === "contexto"
    || (c.documents || []).some((d) => d.type === "image" && d.role === "contexto" && !isDrawing(d))));
  if (genericas.length) record("ERROR", "data/cases", 0, `E53 foto genérica: ${genericas.length} ficha(s) — ${genericas.slice(0, 5).map((c) => c.id).join(", ")}${genericas.length > 5 ? "…" : ""}. Las imágenes deben ser del suceso: quítala, o añádela a CONTEXTO_DEL_SUCESO con su porqué si lo es.`);
  if (sobran.length) record("WARN", "scripts/audit-consistency.mjs", 0, `E53 DIBUJO_CON_DOCUMENTO: ${sobran.join(", ")} ya no necesita excepción; sácala de la lista.`);
  if (!/export function withCaseLeadImage[\s\S]*?v\.paper\.find\([\s\S]*?isDrawing/.test(fs.readFileSync(path.join(root, "lib", "caseVisuals.ts"), "utf8"))) record("ERROR", "lib/caseVisuals.ts", 0, "E53 imagen inicial: withCaseLeadImage ya no busca la imagen real antes que el dibujo.");
  if (sinPapel.length) record("ERROR", "data/cases", 0, `E53 elemento visual sin papel: ${sinPapel.length} sin \`role\` válido (prueba | documento | contexto): ${sinPapel.slice(0, 5).join(", ")}${sinPapel.length > 5 ? "…" : ""}.`);
}

// ─── 9zf2. RULE E59: párrafos de más de 900 caracteres (muro en el móvil) ─
//
// E52 cortaba en 1.200, que en 390 px son 25 a 31 líneas: la auditoría de
// noviembre de 2026 halló 401 muros en 283 fichas que esa regla aprobaba. La
// fase 1 del plan de remediación bajó el umbral a 900 (unas 19 líneas) como
// WARN; es ERROR desde que los lotes que partían esos párrafos terminaron (nov
// 2026), y E52 dejó de medir párrafos. Lógica y prueba unitaria en
// scripts/lib/long-paragraphs.mjs.
{
  const hit = cases.map((c) => [c.id, longParagraphs(c)]).filter(([, h]) => h.length);
  const n = hit.reduce((a, [, h]) => a + h.length, 0);
  if (n) record("ERROR", casesDir, 0, `E59 párrafos de más de ${MAX_PARAGRAPH} caracteres: ${n} en ${hit.length} fichas (${hit.slice(0, 4).map(([id, h]) => `${id} ×${h.length}`).join(", ")}${hit.length > 4 ? "…" : ""}). Partir por donde cambia la idea, igual en ES y EN.`);
}

// ─── 9zf3. RULE E60: notas del redactor en fuentes y documentos ─────────────
//
// E47 y E56 miran la prosa del caso, no las notas de las fuentes ni las
// descripciones de los documentos, y ahí la auditoría de noviembre de 2026 halló
// nombres internos de campos, notas de trabajo («no es accesible desde el
// entorno de revisión», «enlace heredado») y URL crudas. ERROR desde nov 2026,
// cuando el lote que las limpió terminó. Lógica y prueba en scripts/lib/note-hygiene.mjs.
{
  const all = cases.flatMap((c) => noteFindings(c).map((h) => ({ id: c.id, ...h })));
  const by = (k) => all.filter((h) => h.kind === k);
  const parts = [["campo", "nombre interno de campo"], ["nota", "nota de trabajo"], ["url", "URL cruda"]]
    .map(([k, label]) => [label, by(k)])
    .filter(([, h]) => h.length)
    .map(([label, h]) => `${label}: ${h.length} en ${new Set(h.map((x) => x.id)).size} fichas (${h.slice(0, 2).map((x) => `${x.id} «${x.match}»`).join(", ")}${h.length > 2 ? "…" : ""})`);
  if (parts.length) record("ERROR", casesDir, 0, `E60 texto del redactor en notas de fuentes y documentos: ${parts.join(" · ")}. El lector ve la nota tal cual: reescribirla como dato o quitarla.`);
}

// ─── 9zf4. RULE E61: la precisión del lugar casa con lo que dice el lugar ───
//
// El mapa de la región (16 nov 2026) dibuja un punto si `location.precision`
// es «exact», una zona si es «approx» y nada si es «none». Al revisar las
// coordenadas para el mapa, 32 fichas sin lugar revelado tenían coordenadas de
// relleno (Oriente Medio en 33, 44, Bagdad) y los sucesos en órbita o en la
// Luna apuntaban a Houston o a Cabo Cañaveral: un punto ahí afirmaría un lugar
// que la fuente no da. ERROR si un lugar «no revelado» o fuera de la Tierra no
// es «none», o si un punto «exact» tiene coordenadas enteras (de relleno).
{
  const NOT_DISCLOSED = /no revelad|no divulgad|clasificad|reservad/i;
  const OFF_EARTH = /órbita|cislunar|interestelar|superficie de la Luna|STS-|Skylab|Salyut/i;
  const bad = [];
  for (const c of cases) {
    const l = c.location ?? {};
    const text = `${l.place ?? ""} ${c.country_name ?? ""}`;
    if ((NOT_DISCLOSED.test(text) || OFF_EARTH.test(text)) && l.precision !== "none") bad.push(`${c.id} (${l.precision}: «${l.place}»)`);
    else if (l.precision === "exact" && Number.isInteger(l.lat) && Number.isInteger(l.lng)) bad.push(`${c.id} (exact con coordenadas enteras ${l.lat}, ${l.lng})`);
  }
  if (bad.length) record("ERROR", casesDir, 0, `E61 precisión del lugar incoherente en ${bad.length} ficha(s): ${bad.slice(0, 5).join(" · ")}${bad.length > 5 ? "…" : ""}. Un lugar no revelado o fuera de la Tierra va con precision «none» (sin mapa, o con el de su region); un punto «exact» no puede ser de relleno.`);
  // Toda ficha lleva mapa (31 dic 2026, decisión del dueño): sin lugar exacto, el de la
  // región. Que la página lo muestre tras el primer párrafo lo comprueba test-fichas.
  const sinMapa = cases.filter(missingMap).map((c) => c.id);
  if (sinMapa.length) record("ERROR", casesDir, 0, `E61 ficha sin mapa: ${sinMapa.length} — ${sinMapa.slice(0, 5).join(", ")}${sinMapa.length > 5 ? "…" : ""}. Añade \`location.region\` con el estado, el país o el mar que dé la fuente.`);
  const sobra = Object.keys(SIN_MAPA).filter((id) => { const c = cases.find((x) => x.id === id); return !c || hasMap(c); });
  if (sobra.length) record("WARN", "scripts/lib/region-map.mjs", 0, `E61 SIN_MAPA: ${sobra.join(", ")} ya tiene mapa o no existe; sácala de la lista.`);
}

// ─── 9zh. RULE E62: vocabulario de España en la prosa ES (ERROR) ──────────
//
// La guía /redaccion fija la norma latinoamericana: coche → auto, ordenador →
// computadora, aparcar → estacionar, permiso de conducir → licencia de
// conducir, centralita → conmutador (estas dos, de la auditoría de prosa de nov 2026). El verificador lo halló en dos de las
// cinco fichas de abducción de nov 2026 (registro en docs/hallazgos-
// verificacion.md) y un barrido halló 140 apariciones en 47 fichas, que se
// corrigieron de una vez comprobando palabra por palabra que no cambió nada
// más. Solo estas palabras: «rueda de prensa», «vaqueros» y «móvil» no las
// prohíbe la guía y «móvil» da falsos positivos («piezas móviles»). Lo citado
// entre comillas (cita literal de una fuente en español de España) queda fuera.
{
  const ESPANA = /\b(?:coches?|ordenadores?|aparcar|aparcad[oa]s?|permiso de conducir|centralitas?)\b/i;
  const fieldsOf = (c) => [c.name, c.summary, c.whatHappened, c.whyMatters, ...(c.evidence || []), c.classBasis?.es, c.location?.place,
    ...(c.documents || []).flatMap((d) => [d.title, d.description]), ...(c.sources || []).flatMap((s) => [s.name, s.note])].filter(Boolean).join("\n");
  const hit = [];
  for (const c of cases) {
    const m = unquote(fieldsOf(c)).replace(/\[\[[^\]]*\]\]/g, "").match(ESPANA);
    if (m) hit.push(`${c.id} («${m[0]}»)`);
  }
  if (hit.length) record("ERROR", casesDir, 0, `E62 vocabulario de España en la prosa ES: ${hit.length} ficha(s): ${hit.slice(0, 6).join(", ")}${hit.length > 6 ? "…" : ""}. Usar auto, computadora, estacionar, licencia de conducir, conmutador (guía /redaccion §5); lo citado entre comillas no cuenta.`);
}

// ─── 9zg. RULE E54: comillas, ortografía y fechas de la guía de redacción ─
//
// El diagnóstico de los relatos (oct 2026) halló, en las 397 fichas, tres
// deslices mecánicos que ninguna sonda miraba: comillas simples rectas como
// comillas ('así') en ES y EN (3.960 tramos en el inglés y 1.201 en el
// español, frente a «» y "…" de la guía), ortografía británica en el inglés
// (metres, defence, towards: ~1.350 casos en 326 fichas) y fechas día-mes
// («5 March 1952»). Se corrigieron de una vez con un script; esta regla evita
// que vuelvan. Se ignora lo que va entre comillas (cita literal de una fuente
// británica) y los nombres propios, que empiezan con mayúscula
// (Ministry of Defence). ERROR.
{
  const strip = (t) => t.replace(/«[^»]*»|“[^”]*”|"[^"\n]*"/g, " ");
  const MESES = "January|February|March|April|May|June|July|August|September|October|November|December";
  const BRIT = new RegExp("\\b(?:(?:colo|neighbo|favo|behavio|hono|labo|harbo|rumo|vapo|flavo|armo|odo|humo|endeavo)ur\\w*|(?:organi|recogni|reali|summari|authori|speciali|characteri|emphasi|critici|minimi|maximi|prioriti|standardi|utili|visuali|categori|digiti|apologi|civili|capitali|normali)s(?:e|ed|es|ing|ation|ations)|centre[sd]?|metres?|kilometres?|millimetres?|centimetres?|defence\\w*|offence|licence[sd]?|catalogue[sd]?|programmes?|analys(?:e|ed|ing)|sceptic(?:al|s|ism)?|grey\\w*|towards|whilst|amongst|manoeuvr\\w+|judgement|artefacts?|tyres?|aluminium|sulphur|aeroplanes?|lorr(?:y|ies))\\b", "g");
  const FECHA = new RegExp("\\b\\d{1,2}(?:\\s*(?:to|and|or|&|[–-])\\s*\\d{1,2})? (?:" + MESES + ")\\b", "g");
  const SIMPLE = /(?:^|[\s(\[¿¡])'(?=[A-Za-zÀ-ÿ])[^'\n]{1,300}?(?<=[\w.,…!?)\]])'(?=$|[\s.,;:!?)\]-])/;
  const get = (c, lang) => {
    const en = lang === "en";
    const k = (n) => (en ? n + "_en" : n);
    return [c[k("name")], c[k("summary")], c[k("whatHappened")], c[k("whyMatters")], ...(c[k("evidence")] || []), c.location?.[en ? "place_en" : "place"], c.classBasis?.[en ? "en" : "es"], ...(c.documents || []).map((d) => d[k("description")]), ...(c.sources || []).map((s) => s[k("note")])].filter((t) => typeof t === "string");
  };
  const simples = [], britanicas = [], fechas = [];
  for (const c of cases) {
    for (const lang of ["es", "en"]) {
      for (const t of get(c, lang)) {
        const u = strip(t);
        if (SIMPLE.test(u)) simples.push(c.id + ":" + lang);
        if (lang === "en") {
          if (BRIT.test(u)) britanicas.push(c.id);
          BRIT.lastIndex = 0;
          if (FECHA.test(u)) fechas.push(c.id);
          FECHA.lastIndex = 0;
        }
      }
    }
  }
  const uniq = (a) => [...new Set(a)];
  const fmt = (a) => `${uniq(a).length} fichas (${uniq(a).slice(0, 4).join(", ")}${uniq(a).length > 4 ? "…" : ""})`;
  const parts = [];
  if (simples.length) parts.push(`comillas simples como comillas: ${fmt(simples)}; usa «» en ES y "…" en EN`);
  if (britanicas.length) parts.push(`ortografía británica en el inglés: ${fmt(britanicas)}; usa inglés estadounidense`);
  if (fechas.length) parts.push(`fecha día-mes en el inglés: ${fmt(fechas)}; escribe «March 5, 1952»`);
  if (parts.length) record("ERROR", "data/cases", 0, `E54 guía de redacción: ${parts.join(" · ")}.`);
}

// ─── 10. REPORT ──────────────────────────────────────────────────────────

const errors = findings.filter((f) => f.level === "ERROR");
const warns = findings.filter((f) => f.level === "WARN");
const notes = findings.filter((f) => f.level === "NOTE");

const out = [];
out.push("");
out.push("═══════════════════════════════════════════════════════════════════");
out.push(" UAP Codex · Consistency Audit");
out.push("═══════════════════════════════════════════════════════════════════");
out.push("");
out.push(` Cases:        ${STATS.cases}`);
out.push(` Countries:    ${STATS.countries}`);
out.push(` Years:        ${STATS.years}`);
out.push(` Tier S/A/B:   ${STATS.tierS} / ${STATS.tierA} / ${STATS.tierB}`);
out.push(` Researchers linked to ≥1 case: ${linkedCount} / ${STATS.researchers}`);
out.push(` Patterns usados / total: ${STATS.patterns - orphanPatterns.length} / ${STATS.patterns}`);
out.push(` Client components ("use client"): ${clientComponents.length} / techo ${CLIENT_BUDGET}`);
out.push(` Descripciones ≥1 página (≥${PAGE_MIN_BODY} chars): ${cases.length - shortBodies.length} / ${cases.length}`);
out.push(` Casos con posterior MECE (no-documento): ${mecePosteriorCount}`);
out.push(` Assets de visor same-origin presentes en disco: ${presentAssets} / ${docAssetRefs.length}`);
{
  const meceTotal = Object.values(meceAgg).reduce((a, b) => a + b, 0) || 1;
  out.push(" MECE · partición del corpus (Σ esperado · %):");
  for (const k of [...MECE_CLASSES_AUDIT].sort((a, b) => meceAgg[b] - meceAgg[a])) {
    out.push(`   ${k.padEnd(16)} ${meceAgg[k].toFixed(1).padStart(6)}  (${(meceAgg[k] / meceTotal * 100).toFixed(1)}%)`);
  }
}
out.push("");
out.push(`─ Findings ─────────────────────────────────────────────`);
out.push(`  ERRORS: ${errors.length}    WARNS: ${warns.length}    NOTES: ${notes.length}`);
out.push("");

logProbeHits("audit-consistency", errors.map((f) => ({ rule: ruleOf(f.msg), where: f.file })));
if (errors.length > 0) {
  out.push("  🔴 ERRORS (must fix — break the build in CI):");
  for (const f of errors) {
    out.push(`     ${f.file}:${f.line}  ${f.msg}`);
  }
  out.push("");
}
if (warns.length > 0) {
  out.push("  🟡 WARNINGS (review):");
  for (const f of warns.slice(0, 30)) {
    out.push(`     ${f.file}:${f.line}  ${f.msg}`);
  }
  if (warns.length > 30) out.push(`     … and ${warns.length - 30} more`);
  out.push("");
}
if (notes.length > 0) {
  out.push("  ℹ️  NOTES (by-design, non-actionable):");
  for (const f of notes) {
    out.push(`     ${f.file}:${f.line}  ${f.msg}`);
  }
  out.push("");
}
if (errors.length === 0 && warns.length === 0) {
  out.push("  ✅ All consistency checks passed.");
  out.push("");
}
out.push("═══════════════════════════════════════════════════════════════════");
out.push("");

console.log(out.join("\n"));

const warnOnly = process.argv.includes("--warn");
if (errors.length > 0 && !warnOnly) process.exit(1);
