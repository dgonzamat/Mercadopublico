#!/usr/bin/env node
// Sonda de las páginas construidas (31 dic 2026): lo que el lector ve en cada ficha,
// UAP y críptido, en español y en inglés. Corre en `postbuild`, junto a test-chart.
//
//  - Mapa «Dónde ocurrió»: una vez, justo tras el primer párrafo del relato, en el
//    idioma de la página y con su SVG publicado. Quien no lleva mapa no lo muestra.
//  - Recreación en grafito: abre la ficha si es su única imagen y lleva a la vista
//    «Recreación, no es una foto del suceso», con crédito y enlace si la licencia
//    obliga; su fichero existe.
//
// Las sondas de datos no lo ven: el mapa puede moverse o el rótulo perderse en la
// plantilla con todas las fichas correctas.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { hasMap } from "./lib/region-map.mjs";
import { isRecreation } from "./lib/recreation.mjs";

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const OUT = path.join(root, "out");
const casesDir = path.join(root, "data", "cases");
const cases = fs.readdirSync(casesDir).filter((f) => f.endsWith(".json")).map((f) => JSON.parse(fs.readFileSync(path.join(casesDir, f), "utf8")));

// Igual que test-chart: un `out/` rancio daría fallos (o aprobados) falsos.
try {
  if (fs.statSync(path.join(OUT, "es", "cases", "index.html")).mtimeMs < fs.statSync(path.join(root, "data", "cases.json")).mtimeMs) throw 0;
} catch {
  console.error("✗ test-fichas: out/ falta o está RANCIO. Corre `npm run build` antes.");
  process.exit(1);
}

const LABEL = { es: "Recreación, no es una foto del suceso", en: "Recreation, not a photo of the event" };
const text = (h) => h.replace(/<[^>]+>/g, "").replace(/&amp;/g, "&").replace(/&#x27;/g, "'");
const bad = [];
let pages = 0, maps = 0, recs = 0;
for (const c of cases) {
  for (const locale of ["es", "en"]) {
    const rel = path.join(locale === "es" ? "es" : "", c.category === "cryptid" ? "cryptids" : "cases", c.id, "index.html");
    const fail = (m) => bad.push(`${rel}: ${m}`);
    let html;
    try {
      html = fs.readFileSync(path.join(OUT, rel), "utf8").replace(/<script\b[\s\S]*?<\/script>/g, "").replace(/<!--[\s\S]*?-->/g, "");
    } catch {
      fail("la página no existe");
      continue;
    }
    pages++;

    const shown = [...html.matchAll(/\/maps\/(es|en)\/([^"/]+)\.svg/g)];
    if (!hasMap(c)) {
      if (shown.length) fail("muestra un mapa y la ficha no da lugar ni región");
    } else if (shown.length !== 1) fail(shown.length ? `muestra ${shown.length} mapas` : "sin mapa");
    else {
      maps++;
      if (shown[0][1] !== locale || shown[0][2] !== c.id) fail(`muestra el mapa ${shown[0][0]}`);
      if (!fs.existsSync(path.join(OUT, "maps", locale, `${c.id}.svg`))) fail("el archivo del mapa no está publicado");
      // El primer párrafo es el de la letra capital. Sin relato no hay a qué seguir.
      if (locale === "es" ? c.whatHappened : c.whatHappened_en) {
        const p = html.indexOf("first-letter:float-left");
        const after = p < 0 ? "" : html.slice(html.indexOf("</p>", p) + 4);
        if (!/^<figure\b(?:(?!<\/figure>)[\s\S])*?\/maps\//.test(after)) fail("el mapa no va tras el primer párrafo");
      }
    }

    const rec = (c.documents || []).find(isRecreation);
    if (!rec) continue;
    recs++;
    if (!fs.existsSync(path.join(OUT, rec.src))) fail("el archivo de la recreación no está publicado");
    const fig = [...html.matchAll(/<figure\b[\s\S]*?<\/figure>/g)].map((m) => m[0]).find((f) => f.includes(rec.src));
    const caption = text(fig?.match(/<figcaption[\s\S]*?<\/figcaption>/)?.[0] ?? "");
    if (!fig) fail("la recreación no abre la ficha");
    else {
      if (!caption.includes(LABEL[locale])) fail(`la recreación no lleva el rótulo «${LABEL[locale]}»`);
      if (/^CC BY/.test(rec.license || "")) {
        const credit = locale === "es" ? rec.source : rec.source_en;
        if (!caption.includes(credit) || !caption.includes(rec.license) || !fig.includes(`href="${rec.fallbackUrl.replace(/&/g, "&amp;")}"`)) fail("falta el crédito, la licencia o el enlace a la foto de base");
      }
    }
  }
}
if (bad.length) {
  console.error(`✗ test-fichas: ${bad.length} fallo(s) en ${pages} páginas`);
  bad.slice(0, 15).forEach((b) => console.error(`  ${b}`));
  process.exit(1);
}
console.log(`✓ test-fichas: ${pages} páginas · ${maps} con el mapa tras el primer párrafo · ${recs} con recreación rotulada`);
