#!/usr/bin/env node
// Divide out/sitemap.xml en un mapa por grupo y deja en su lugar un índice.
//
// Search Console filtra el informe de indexación por mapa enviado: con uno solo
// de 1.800 URL no se ve qué grupo indexa Google (dic 2026: 39 en total). La
// dirección /sitemap.xml no cambia, así que no hay que reenviar nada. Corre en
// postbuild; app/sitemap.ts sigue siendo la única lista de URL.
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const web = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const file = path.join(web, "out", "sitemap.xml");
const priority = JSON.parse(fs.readFileSync(path.join(web, "data", "fichas-prioritarias.json"), "utf8"));

const fail = (msg) => {
  console.error(`✗ split-sitemap: ${msg}`);
  process.exit(1);
};

const xml = fs.readFileSync(file, "utf8");
if (xml.includes("<sitemapindex")) {
  console.log("✓ split-sitemap: out/sitemap.xml ya es un índice");
  process.exit(0);
}
const head = xml.slice(0, xml.indexOf("<url>"));
const urls = xml.match(/<url>[\s\S]*?<\/url>/g) ?? [];
const site = urls[0]?.match(/<loc>(https:\/\/[^/]+)/)?.[1];
if (!site) fail("out/sitemap.xml no tiene URL");

const groups = new Map();
const seen = new Set();
for (const u of urls) {
  const loc = u.match(/<loc>(.*?)<\/loc>/)[1].slice(site.length);
  const es = loc.startsWith("/es/");
  const [section, id] = (es ? loc.slice(3) : loc).split("/").filter(Boolean);
  let kind = "secciones";
  if (id && id !== "decade" && section === "cases") kind = priority.includes(id) ? "prioritarias" : "casos";
  else if (id && section === "cryptids") kind = "criptidos";
  else if (id && section === "researchers") kind = "perfiles";
  if (kind === "prioritarias" && !es) seen.add(id);
  const name = `${kind}-${es ? "es" : "en"}`;
  groups.set(name, [...(groups.get(name) ?? []), u]);
}
const missing = priority.filter((id) => !seen.has(id));
if (missing.length) fail(`fichas prioritarias que no están en el mapa: ${missing.join(", ")}`);

const dir = path.join(web, "out", "sitemaps");
fs.rmSync(dir, { recursive: true, force: true });
fs.mkdirSync(dir);
const entries = [];
for (const [name, list] of [...groups].sort()) {
  fs.writeFileSync(path.join(dir, `${name}.xml`), `${head}${list.join("\n")}\n</urlset>\n`);
  const last = list.map((u) => u.match(/<lastmod>(.*?)<\/lastmod>/)?.[1]).filter(Boolean).sort().at(-1);
  entries.push(
    `<sitemap>\n<loc>${site}/sitemaps/${name}.xml</loc>${last ? `\n<lastmod>${last}</lastmod>` : ""}\n</sitemap>`,
  );
}
fs.writeFileSync(
  file,
  `<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${entries.join("\n")}\n</sitemapindex>\n`,
);
console.log(`✓ split-sitemap: ${urls.length} URL en ${groups.size} mapas`);
