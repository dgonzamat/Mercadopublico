#!/usr/bin/env node
// Prepara un export ya construido (rama gh-pages) para servirlo en Cloudflare.
// Uso: node preparar.mjs <directorio-del-sitio>
//
// Escribe tres archivos en ese directorio:
//   _redirects      excepciones a las rutas en las que Cloudflare difiere de GitHub Pages
//   _headers        noindex en *.workers.dev, para que Google no indexe la copia
//   .assetsignore   archivos que solo usa GitHub Pages
import fs from "node:fs";
import path from "node:path";

const site = process.argv[2];
if (!site || !fs.existsSync(path.join(site, "index.html"))) {
  console.error("Uso: node preparar.mjs <directorio con index.html>");
  process.exit(1);
}

const files = fs
  .readdirSync(site, { recursive: true, withFileTypes: true })
  .filter((e) => e.isFile())
  .map((e) => path.relative(site, path.join(e.parentPath, e.name)).split(path.sep).join("/"))
  .filter((f) => !f.startsWith(".git/"));

// 1. La verificación de Google exige 200 en el .html exacto; Cloudflare
//    redirige /x.html a /x.
const rules = files
  .filter((f) => /^google[0-9a-f]+\.html$/.test(f))
  .map((f) => `/${f} /${f.slice(0, -5)} 200`);

// 2. Cloudflare redirige las rutas con «$» a su forma codificada (%24). Los
//    datos de navegación de Next llevan «$» en el nombre: sin esta regla cada
//    precarga cuesta una petición de más. Una regla por nombre y ruta base; el
//    segmento que varía dentro del grupo pasa a ser un comodín.
const groups = new Map();
for (const f of files.filter((f) => f.includes("$"))) {
  const segs = f.split("/");
  const key = `${segs.length}|${segs.at(-1)}`;
  if (!groups.has(key)) groups.set(key, []);
  groups.get(key).push(segs);
}
for (const group of groups.values()) {
  const from = group[0].map((s, i) => (group.every((g) => g[i] === s) ? s : `:s${i}`));
  rules.push(`/${from.join("/")} /${from.map((s) => s.replaceAll("$", "%24")).join("/")} 200`);
}

const dynamic = rules.filter((r) => /\/:s\d/.test(r)).length;
if (dynamic > 100) {
  console.error(`${dynamic} reglas con comodín: Cloudflare admite 100`);
  process.exit(1);
}

fs.writeFileSync(path.join(site, "_redirects"), rules.join("\n") + "\n");
fs.writeFileSync(
  path.join(site, "_headers"),
  "https://:project.:account.workers.dev/*\n  X-Robots-Tag: noindex\n",
);
fs.writeFileSync(path.join(site, ".assetsignore"), ".git\n.nojekyll\nCNAME\n");

// Topes del plan gratis por versión publicada (dic 2026).
const big = files.filter((f) => fs.statSync(path.join(site, f)).size > 25 * 2 ** 20);
if (big.length) {
  console.error(`Superan 25 MiB: ${big.join(", ")}`);
  process.exit(1);
}
console.log(`${files.length} archivos (tope gratis: 20.000), ${rules.length} reglas de ruta`);
if (files.length > 19000) console.warn("AVISO: queda menos del 5 % del tope gratis de archivos");
