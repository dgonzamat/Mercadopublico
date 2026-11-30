#!/usr/bin/env node
// Build-time aggregator: reads data/cases/*.json (one file per case)
// and writes data/cases.json (the bundle imported by lib/data.ts).
// Source of truth = data/cases/. The bundle is generated artifact.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { aggregateJsonFiles } from "./lib/aggregate-json.mjs";
import { gitCaseDates, localImageDims } from "./lib/seo-data.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const casesDir = path.join(__dirname, "..", "data", "cases");
const outFile = path.join(__dirname, "..", "data", "cases.json");

// Críptidos (25 nov 2026, decisión del dueño): colección aparte, con su propio
// modelo y fuera de todo total UAP. Este es el único punto de corte: cases.json
// (y de ahí cases-client, el atlas y site-stats) no los lleva; van a
// data/cryptids.json, que lee lib/data.ts como `cryptids`.
const all = aggregateJsonFiles(casesDir, outFile);
const isCryptid = (c) => c.category === "cryptid";
const cases = all.filter((c) => !isCryptid(c));
const cryptids = all.filter(isCryptid);
fs.writeFileSync(outFile, JSON.stringify(cases, null, 2) + "\n");
fs.writeFileSync(path.join(__dirname, "..", "data", "cryptids.json"), JSON.stringify(cryptids, null, 2) + "\n");
console.log(`build-cases: aggregated ${cases.length} cases → data/cases.json; ${cryptids.length} cryptids → data/cryptids.json`);

// Client bundle: same corpus WITHOUT the heavy narrative prose. Client
// components (map, explorer) never render whatHappened/whyMatters, but importing
// the full cases.json into them shipped ~2.6 MB (68%) of dead weight to the
// browser and wrecked LCP. lib/dataClient.ts imports this slim file; server
// components keep using the full cases.json via lib/data.ts.
const HEAVY_PROSE = ["whatHappened", "whatHappened_en", "whyMatters", "whyMatters_en"];
// Nov 2026: el archivo seguía en 5,5 MB porque desde julio se sumaron campos que
// ningún componente cliente lee (documentos con su descripción, porqué de clase,
// resúmenes, SEO, la evidencia en inglés). El laboratorio solo usa la CANTIDAD de
// evidencias y de fuentes, así que viajan como conteo (`evidenceCount`,
// `sourcesCount`, que lee lib/explorer/fields.ts). Si un componente cliente
// necesita uno de estos campos, se proyecta aquí en vez de devolverlo entero.
const CLIENT_UNUSED = [
  "summary", "summary_en", "classBasis", "documents", "primaryDocument", "featuredDoc",
  "seoTitle", "seoTitle_en", "seoDescription", "seoDescription_en", "evidence_en",
];
const clientCases = cases.map((c) => {
  const slim = { ...c };
  for (const k of [...HEAVY_PROSE, ...CLIENT_UNUSED]) delete slim[k];
  slim.evidenceCount = c.evidence?.length ?? 0;
  slim.sourcesCount = c.sources?.length ?? 0;
  delete slim.evidence;
  delete slim.sources;
  return slim;
});
const clientOutFile = path.join(__dirname, "..", "data", "cases-client.json");
fs.writeFileSync(clientOutFile, JSON.stringify(clientCases) + "\n");
console.log(`build-cases: client bundle (no prose) → data/cases-client.json`);

// Atlas bundle: SOLO los campos que el mapa (WorldMap, client) renderiza —
// coords + un puñado de labels. cases-client.json sigue pesando ~1.5 MB porque
// conserva summary/evidence/sources/posterior/name_en…, y el mapa no usa NADA
// de eso: solo id (nav), name+country_name+year+tier+probability (tooltip/filtro)
// y location (marcador). Esta proyección diminuta (~60 KB) es lo que
// lib/atlasData.ts embarca a /atlas, en vez de arrastrar el corpus client entero.
const ATLAS_FIELDS = ["id", "name", "name_en", "tier", "country", "country_name", "year_start", "probability"];
// Solo incidentes: los casos-documento son evidencia, no sucesos, y no se
// cuentan como casos (ver siteStats.cases); el mapa y su conteo deben cuadrar.
// Sin marcador: las fichas cuyo lugar no se revela o no está en la Tierra
// (`location.precision === "none"`: órbita, la Luna, objetos astronómicos y
// ubicaciones «no reveladas» de CENTCOM o del FBI). Su location es un relleno
// (el centro de la NASA que llevaba la misión, el de Oriente Medio o el de EE. UU.)
// y un marcador diría que el suceso fue ahí (decisión del dueño, oct 2026; la
// lista manual de 12 casos orbitales dejaba fuera los 40 «no revelados» que
// marcó la regla del 16 nov 2026). Salen del mapa, no del corpus; /atlas dice
// cuántos son.
const offMap = (c) => c.location?.precision === "none";
const atlasPoints = cases
  .filter((c) => c.category !== "document" && !offMap(c) && c.location && typeof c.location.lat === "number")
  .map((c) => {
    const p = { location: { lat: c.location.lat, lng: c.location.lng } };
    for (const k of ATLAS_FIELDS) p[k] = c[k];
    return p;
  });
// Marcadores apilados: varias fichas comparten coordenadas (ubicaciones «no
// reveladas» de CENTCOM o Nevada, la misma base aérea, el mismo centro de la
// NASA) y en el mapa se tapan unas a otras, así que solo se ve una. Se reparten
// en un círculo pequeño (~0,1°, unos 10 km) alrededor del punto común, en orden
// de id para que el resultado sea estable. Solo cambia el dibujo del atlas:
// la ficha conserva su location.
const stacks = new Map();
for (const p of atlasPoints) {
  const key = `${p.location.lat.toFixed(3)},${p.location.lng.toFixed(3)}`;
  if (!stacks.has(key)) stacks.set(key, []);
  stacks.get(key).push(p);
}
for (const group of stacks.values()) {
  if (group.length < 2) continue;
  group.sort((x, y) => x.id.localeCompare(y.id));
  group.forEach((p, i) => {
    const angle = (2 * Math.PI * i) / group.length;
    p.location = {
      lat: +(p.location.lat + 0.1 * Math.sin(angle)).toFixed(4),
      lng: +(p.location.lng + 0.1 * Math.cos(angle)).toFixed(4),
    };
  });
}
const atlasOutFile = path.join(__dirname, "..", "data", "atlas-points.json");
fs.writeFileSync(atlasOutFile, JSON.stringify(atlasPoints) + "\n");
console.log(`build-cases: atlas points (${atlasPoints.length}) → data/atlas-points.json`);

// Capa de críptidos del atlas (25 nov 2026, decisión del dueño): apagada por
// defecto en /atlas y en su propio archivo, para que el conteo y los filtros
// del mapa sigan siendo solo UAP. Misma proyección mínima y misma regla de
// marcador (sin `precision: "none"`); el cliente nunca importa cryptids.json.
const atlasCryptids = cryptids
  .filter((c) => !offMap(c) && c.location && typeof c.location.lat === "number")
  .map((c) => {
    const p = { location: { lat: c.location.lat, lng: c.location.lng } };
    for (const k of ATLAS_FIELDS) p[k] = c[k];
    return p;
  });
fs.writeFileSync(path.join(__dirname, "..", "data", "atlas-cryptids.json"), JSON.stringify(atlasCryptids) + "\n");
console.log(`build-cases: atlas cryptids (${atlasCryptids.length}) → data/atlas-cryptids.json`);

// Site stats: a tiny JSON of the aggregate corpus counts that lib/siteStats.ts
// exposes as STATS. It exists so siteStats — which MobileNav (a CLIENT component
// in the global layout) imports for a single number — does NOT pull the full
// corpus into a client chunk shipped on every page. Without this, importing
// cases/patterns/etc. into siteStats bundled the entire 4 MB corpus site-wide.
const dataDir = path.join(__dirname, "..", "data");
const readArr = (f) => JSON.parse(fs.readFileSync(path.join(dataDir, f), "utf-8"));
const patterns = readArr("patterns.json");
const frameworks = readArr("frameworks.json");
const researchers = readArr("researchers.json");
// Ancla DELIBERADA de la era institucional moderna (Roswell/Twining, 1947) —
// NO es el mínimo del corpus y NO debe derivarse de él. El corpus incluye ~19
// antecedentes históricos anteriores (nuremberg-1561, utsuro-bune-1803,
// mystery-airships-1896, foo-fighters-1944, ghost-rockets-1946…), visibles en
// /cases y en la columna «‹1940» de /cobertura. El copy narra "1947–2026" como
// la secuencia institucional moderna (page.tsx/about.tsx atan 1947→Roswell),
// con esos casos como profundidad histórica, no como parte del rango titular.
// Derivar `startYear` del min (1561) rompería ese framing — no "corregir".
const CORPUS_START_YEAR = 1947;
const corpusEndYear = Math.max(...cases.map((c) => c.year_start));
// `cases` cuenta INCIDENTES: los casos-documento son evidencia de los
// incidentes, no casos (decisión del dueño, sep 2026).
// Así el conteo del sitio coincide con el centro del gráfico de /probabilidades.
// `documents` cuenta los documentos embebidos en los visores de casos y de
// perfiles de actores: PDF y tarjetas de enlace a documentos. Las fichas-
// documento desaparecieron el 15 oct 2026 y la cuenta anterior (fichas con
// category "document") quedó en 0; las imágenes y los vídeos no cuentan,
// porque muchas son fotos de contexto (decisión del dueño, 19 oct 2026).
const isDocument = (d) => d.type === "pdf" || d.type === "link";
const embeddedDocuments = [...cases, ...researchers]
  .flatMap((x) => x.documents ?? [])
  .filter(isDocument).length;
const siteStats = {
  cases: cases.filter((c) => c.category !== "document").length,
  documents: embeddedDocuments,
  patterns: patterns.length,
  frameworks: frameworks.length,
  researchers: researchers.length,
  tierS: cases.filter((c) => c.tier === "S").length,
  tierA: cases.filter((c) => c.tier === "A").length,
  tierB: cases.filter((c) => c.tier === "B").length,
  offMap: cases.filter((c) => c.category !== "document" && offMap(c)).length,
  countries: new Set(cases.filter((c) => c.category !== "document").map((c) => c.country)).size,
  startYear: CORPUS_START_YEAR,
  endYear: corpusEndYear,
  years: corpusEndYear - CORPUS_START_YEAR,
  // Críptidos: colección aparte; su cifra solo la usa el menú.
  cryptids: cryptids.length,
};
const statsOutFile = path.join(dataDir, "site-stats.json");
fs.writeFileSync(statsOutFile, JSON.stringify(siteStats, null, 2) + "\n");
console.log(`build-cases: site stats → data/site-stats.json`);

// Fechas de alta y modificación (git) y dimensiones de las imágenes locales:
// las leen el JSON-LD y el visor de documentos. Ver scripts/lib/seo-data.mjs.
const webDir = path.join(__dirname, "..");
const seoData = {
  dates: gitCaseDates(webDir),
  dims: localImageDims(webDir, [...cases, ...cryptids]),
};
fs.writeFileSync(path.join(dataDir, "seo-data.json"), JSON.stringify(seoData) + "\n");
console.log(`build-cases: seo data → data/seo-data.json (${Object.keys(seoData.dates).length} fechas, ${Object.keys(seoData.dims).length} imágenes)`);
