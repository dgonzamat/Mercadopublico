#!/usr/bin/env node
// caso-check.mjs — autochequeo de una ficha NUEVA o editada ANTES de lanzar al
// verificador independiente. Informa, no bloquea (salvo `num` repetido).
//
// Por qué existe: en las cinco fichas de abducción de nov 2026 el verificador
// halló errores de varias clases (ver docs/hallazgos-verificacion.md). Solo una
// se vigila con un patrón de texto sin falsos positivos graves: las afirmaciones
// de ausencia. El léxico de España pasó a E62 de audit-consistency (ERROR) y la
// paridad de cifras ES/EN se retiró (cero hallazgos reales en cinco fichas, 107
// avisos de ruido en el corpus). Lo demás (atribución, omisiones) solo lo ve un
// lector que abra la fuente: este script no lo sustituye, le quita trabajo.
//
// Uso (desde web/, node plano, sin node_modules):
//   node scripts/caso-check.mjs                 # fichas nuevas o editadas frente a origin/main
//   node scripts/caso-check.mjs id1 id2         # esas fichas
//   node scripts/caso-check.mjs --all           # todo el corpus (para medir falsos positivos)
//   node scripts/caso-check.mjs --strict ...    # exit 1 si hay ERROR (num repetido)
import fs from "fs";
import path from "path";
import { execSync } from "child_process";
import { fileURLToPath } from "url";
import { recreationFindings } from "./lib/recreation.mjs";
import { missingMap } from "./lib/region-map.mjs";

const WEB = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const CASES = path.join(WEB, "data", "cases");
const args = process.argv.slice(2);
const strict = args.includes("--strict");
const all = args.includes("--all");
const ids = args.filter((a) => !a.startsWith("--"));

const sh = (cmd) => {
  try { return execSync(cmd, { cwd: WEB, stdio: ["ignore", "pipe", "ignore"] }).toString(); } catch { return ""; }
};

// ─── qué fichas mirar ───────────────────────────────────────────────────────
let targets;
if (ids.length) targets = ids;
else if (all) targets = fs.readdirSync(CASES).filter((f) => f.endsWith(".json")).map((f) => f.replace(/\.json$/, ""));
else {
  const changed = sh("git diff --name-only origin/main -- data/cases").split("\n");
  const untracked = sh("git ls-files --others --exclude-standard -- data/cases").split("\n");
  targets = [...new Set([...changed, ...untracked])].filter((f) => f.endsWith(".json")).map((f) => path.basename(f, ".json"));
}
if (!targets.length) { console.log("caso-check: ninguna ficha nueva o editada frente a origin/main."); process.exit(0); }

// ─── reglas ─────────────────────────────────────────────────────────────────
// 1. Afirmaciones de ausencia: la causa de 4 de 5 fichas con hallazgo. Una frase
//    «nadie halló…» es un resultado de búsqueda disfrazado de hecho. No es un error:
//    obliga a preguntarse qué búsqueda la respalda y a escribir «no lo tenemos».
//    También las ausencias de alcance global («los documentos no dan…», «ningún
//    documento dice…»): en Fürstenfeldbruck (nov 2026) otra página del mismo legajo
//    sí daba la hora que la frase negaba. El aviso pide acotarla al documento leído.
const AUS_ES = /[^.]*\b(no consta(n)?|no se (ha |han )?(hall|encontr|conserv)\w*|no (hall|encontr)(ó|aron|amos)|no hemos (hall|encontr)\w*|no hay (ning[uú]n|ninguna) (registro|an[aá]lisis|documento|prensa|fuente)|ninguna fuente|no existe(n)? (ning|registro)|ning[uú]n documento|los documentos no|ninguna (otra )?p[aá]gina|el (legajo|expediente) no (trae|dice|da|recoge))[^.]*\./gi;
const AUS_EN = /[^.]*\b(no record (from|of)|has not been found|have not been found|we have found no|we have not found|is no (record|independent|evidence from)|no independent (analysis|examination)|no document|the documents do not|no other page|the file (holds no|does not))\b[^.]*\./gi;
// Cuánto circula una versión: es una afirmación sobre el mundo y necesita fuente.
// En la serie 547–556 salió en tres fichas («la versión que más circula», «apenas
// circula fuera del archivo») y solo la vieron el verificador o los lectores.
// «Cálculo propio»: no dice de qué datos sale el cálculo (/redaccion §7; los dos
// lectores de Woomera releyeron la frase, nov 2026).
const CALCULO_PROPIO = /[^.]*(c[aá]lculo propio|razonamiento propio|lectura propia|deducci[oó]n propia|own calculation|our own (reasoning|reading)|\(own deduction\))[^.]*\./giu;
const DIFUSION = /[^.]*\b(que m[aá]s circula|apenas circula|circula poco|(versi[oó]n|explicaci[oó]n) m[aá]s difundida|most widely circulated|circulates (the )?most|barely circulates|version that circulates most)[^.]*\./gi;
// 2. Voz del redactor (la guía /redaccion la prohíbe).
// Límites de palabra Unicode: con `\b`, que es solo ASCII, la «í» contaba como
// frontera y «explícito» daba «cito» (latakia-p8a-2016, nov 2026).
const VOZ_ES = /(?<![\p{L}\p{N}_])(cito|citamos|hemos|este expediente|esta ficha|nuestro an[aá]lisis|el corpus)(?![\p{L}\p{N}_])/giu;
const VOZ_EN = /\b(I cite|we cite|this file|this entry|our analysis|the corpus)\b/gi;
// 3. Párrafos largos (E59 corta en 900; aquí se avisa antes).
const MAX_PARA = 880;
// 4. Frases que el lector tiene que releer. En el piloto de nov 2026, los dos
//    lectores marcaron sobre todo frases de más de ~45 palabras y cadenas de dos o
//    más punto y coma, varias nacidas al aplicar arreglos del verificador. Se cuentan
//    las palabras con lo citado entre comillas reducido a «…».
const MAX_WORDS = 70;
const splitSentences = (t) => (t || "").split(/\n\n/).flatMap((p) => p.split(/(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÑ¿«"(])/));

const strip = (t) => (t || "").replace(/«[^»]*»|"[^"]*"|\[\[[^\]]*\]\]/g, "«…»");

// 5. Párrafos cargados de datos técnicos (grados, horas GMT, rumbos compuestos,
//    números de informe o catálogo, cálculos). En las tandas 557–565 (nov 2026) los
//    lectores se perdieron sobre todo en esos párrafos, y pedir en el encargo que el
//    detalle fuera a `evidence` no bastó. Umbral calibrado con los borradores de esas
//    nueve fichas: 3 datos por párrafo marcó 10 párrafos, 8 de ellos señalados por un
//    lector. Lo citado entre comillas no cuenta.
const TECNICOS = [
  /\b\d+(?:[.,]\d+)?\s*(?:°|grados?\b|degrees?\b)/gi,
  /\b\d{1,2}[:.]\d{2}\s*(?:GMT|UTC)\b|\b\d{2}\/?\d{4}Z\b|\bhora de Greenwich|Greenwich time/gi,
  /\b(?:acimut|azimut|azimuth|cénit|zenith|efemérides|ephemer\w*|magnitud|magnitude|elevación|elevation)\b/gi,
  /\b(?:IR|AF IN|AFL|ATIC|AFCIN|FTD)[- ]?\d[\w-]*/g,
  /\b\d{4}-\d{2,3}[A-Z]{1,2}\b|n[uú]mero de cat[aá]logo|catalog number/gi,
  /\b\d[\d.,]*\s*(?:pies|feet|ft|nudos|knots|millas náuticas|nautical miles)\b/gi,
  /\b(?:un|el mismo|según un|del) cálculo\b|\b(?:a|the same) calculation\b|\bworking out where\b/gi,
  /\b(?:nor|sur)-(?:nordeste|noroeste|sureste|suroeste|este|oeste)\b|\b(?:north|south)-(?:northeast|northwest|southeast|southwest|east|west)\b|\bhorizonte\b|\bhorizon\b/gi,
];
const MAX_TECNICOS = 3;

// 6. Atribución a un medio: «dijo a BioBioChile», «contó a T13», «told Reuters».
//    El verbo afirma que el medio habló con la persona; muchas veces el medio solo
//    reproduce sus palabras («aseveró», «según publicó…»). En el bólido de Chile
//    (nov 2026) el verificador tumbó dos así; la atribución es la categoría que más
//    se repite en docs/hallazgos-verificacion.md. Solo se avisa cuando el destinatario
//    es una fuente citada en `sources` (un medio), no una persona.
const A_MEDIO_ES = /(?<![\p{L}])(dijo|dijeron|cont[oó]|contaron|declar[oó]|declararon|explic[oó]|explicaron|asegur[oó]|confirm[oó]|confirmaron) (?:al |a la |a los |a |ante )(?:(?:diario|agencia|canal|radio|cadena|revista|sitio|peri[oó]dico) )?([A-ZÁÉÍÓÚ0-9][\p{L}0-9.&-]+)/gu;
const A_MEDIO_EN = /\b(told|said to|explained to|confirmed to) (?:the )?(?:(?:newspaper|agency|channel|outlet|station|magazine|website|broadcaster) )?([A-Z0-9][\p{L}0-9.&-]+)/gu;

const maxRemote = (() => {
  const files = sh("git ls-tree -r origin/main --name-only").split("\n").filter((f) => /^web\/data\/cases\/.*\.json$/.test(f));
  if (!files.length) return null;
  let max = 0;
  for (const f of files) {
    try { max = Math.max(max, JSON.parse(sh(`git show origin/main:${f}`)).num); } catch {}
  }
  return max;
})();
const remoteIds = new Set(sh("git ls-tree -r origin/main --name-only").split("\n").filter((f) => /^web\/data\/cases\/.*\.json$/.test(f)).map((f) => path.basename(f, ".json")));

const tally = {};
const bump = (k) => (tally[k] = (tally[k] || 0) + 1);
let errors = 0;

for (const id of targets) {
  const file = path.join(CASES, id + ".json");
  if (!fs.existsSync(file)) { console.log(`✗ ${id}: no existe data/cases/${id}.json`); errors++; continue; }
  const c = JSON.parse(fs.readFileSync(file, "utf8"));
  const out = [];

  // ERROR: num que choca con origin/main (solo si la ficha aún no está en main)
  if (maxRemote !== null && !remoteIds.has(id) && c.num <= maxRemote) {
    out.push(["ERROR", "num", `num ${c.num} ya está ocupado o es anterior al máximo de origin/main (${maxRemote}); el siguiente libre es ${maxRemote + 1}`]);
    errors++; bump("num");
  }

  const es = [c.summary, c.whatHappened, c.whyMatters, ...(c.evidence || [])].filter(Boolean).join("\n\n");
  const en = [c.summary_en, c.whatHappened_en, c.whyMatters_en, ...(c.evidence_en || [])].filter(Boolean).join("\n\n");
  const esN = strip(es), enN = strip(en);

  // WARN: mapa y recreación (los mismos que rompen el build en E61 y validate-schema)
  if (missingMap(c)) { out.push(["WARN", "mapa", "sin mapa: añade location.region con el estado, el país o el mar que dé la fuente"]); bump("mapa"); }
  for (const f of recreationFindings(c.id, c.documents)) { out.push(["WARN", "recreación", f]); bump("recreación"); }

  // WARN: ausencia
  const aus = [...(esN.match(AUS_ES) || []), ...(enN.match(AUS_EN) || [])].map((s) => s.trim().replace(/\s+/g, " "));
  for (const s of aus) { out.push(["WARN", "ausencia", s.length > 170 ? s.slice(0, 170) + "…" : s]); bump("ausencia"); }
  // WARN: difusión de una versión sin fuente
  for (const s of [...(esN.match(CALCULO_PROPIO) || []), ...(enN.match(CALCULO_PROPIO) || [])].map((s) => s.trim().replace(/\s+/g, " "))) { out.push(["WARN", "cálculo", `${s.length > 170 ? s.slice(0, 170) + "…" : s} («según un cálculo hecho para este caso», con sus datos si la frase no los deja claros)`]); bump("cálculo"); }
  for (const s of [...(esN.match(DIFUSION) || []), ...(enN.match(DIFUSION) || [])].map((s) => s.trim().replace(/\s+/g, " "))) { out.push(["WARN", "difusión", `${s.length > 170 ? s.slice(0, 170) + "…" : s} (¿qué fuente dice cuánto circula?)`]); bump("difusión"); }
  // WARN: atribución a un medio citado
  const srcTxt = (c.sources || []).map((x) => `${x.name || ""} ${x.url || ""}`).join(" ").toLowerCase();
  const seen = new Set();
  for (const re of [A_MEDIO_ES, A_MEDIO_EN]) {
    for (const m of (re === A_MEDIO_ES ? es : en).matchAll(re)) {
      const who = m[2].replace(/[.,;:]+$/, "");
      if (who.length < 3 || /^(el|la|los|las|the|del)$/i.test(who) || seen.has(m[0]) || !srcTxt.includes(who.toLowerCase())) continue;
      seen.add(m[0]);
      out.push(["WARN", "atribución", `«${m[0]}»: ¿dice ${who} que habló con esa persona? Si solo reproduce sus palabras, «según ${who}»`]); bump("atribución");
    }
  }
  // WARN: voz del redactor
  for (const m of new Set([...(esN.match(VOZ_ES) || []), ...(enN.match(VOZ_EN) || [])])) { out.push(["WARN", "voz", `«${m}» (voz del redactor)`]); bump("voz"); }
  // WARN: párrafos largos
  for (const [k, t] of [["whatHappened", c.whatHappened], ["whyMatters", c.whyMatters], ["whatHappened_en", c.whatHappened_en], ["whyMatters_en", c.whyMatters_en]]) {
    const long = (t || "").split("\n\n").filter((p) => p.length > MAX_PARA).length;
    if (long) { out.push(["WARN", "párrafo", `${k}: ${long} párrafo(s) de más de ${MAX_PARA} caracteres`]); bump("párrafo"); }
  }

  // WARN: párrafos cargados de datos técnicos
  for (const [k, t] of [["whatHappened", c.whatHappened], ["whyMatters", c.whyMatters], ["whatHappened_en", c.whatHappened_en], ["whyMatters_en", c.whyMatters_en]]) {
    (t || "").split("\n\n").forEach((p, i) => {
      const hits = TECNICOS.flatMap((r) => strip(p).match(r) || []);
      if (hits.length >= MAX_TECNICOS) {
        out.push(["WARN", "tecnicismo", `${k} §${i + 1}: ${hits.length} datos técnicos (${[...new Set(hits)].slice(0, 5).join(", ")}). ¿Cabe la conclusión en una frase y el detalle en evidence?`]);
        bump("tecnicismo");
      }
    });
  }

  // WARN: frases largas o con cadenas de punto y coma
  for (const [k, txt] of [["summary", c.summary], ["whatHappened", c.whatHappened], ["whyMatters", c.whyMatters], ["summary_en", c.summary_en], ["whatHappened_en", c.whatHappened_en], ["whyMatters_en", c.whyMatters_en]]) {
    for (const s of splitSentences(strip(txt))) {
      const words = s.split(/\s+/).filter(Boolean).length;
      const semis = (s.match(/;/g) || []).length;
      if (words > MAX_WORDS || semis >= 2) {
        const why = [words > MAX_WORDS ? `${words} palabras` : "", semis >= 2 ? `${semis} punto y coma` : ""].filter(Boolean).join(", ");
        out.push(["WARN", "frase", `${k} (${why}): ${s.length > 120 ? s.slice(0, 120) + "…" : s}`]); bump("frase");
      }
    }
  }

  console.log(`\n${id} (num ${c.num}, Tier ${c.tier}): ${out.length ? out.length + " aviso(s)" : "sin avisos"}`);
  for (const [lvl, k, msg] of out) console.log(`  ${lvl === "ERROR" ? "✗" : "·"} [${k}] ${msg}`);
}

console.log("\nResumen por categoría:", Object.keys(tally).length ? JSON.stringify(tally) : "sin avisos");
console.log("Recuerda: la atribución solo se avisa en el caso «dijo a [medio]»; el resto de la atribución y las omisiones las revisa el verificador independiente.");
if (strict && errors) process.exit(1);
