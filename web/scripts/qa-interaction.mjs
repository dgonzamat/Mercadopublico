// ─────────────────────────────────────────────────────────────────────────
//  Sonda de QA INTERACTIVA  ·  npm run qa:interaction
// ─────────────────────────────────────────────────────────────────────────
//  Las tres sondas de prebuild son node-plain y no renderizan un pixel; la de
//  QA visual (qa-screenshots) SÍ renderiza pero corre con JS DESHABILITADO por
//  defecto, así que fotografía el layout estático. Queda un hueco: nada del
//  repo ejercita la interactividad del cliente. Esta sonda lo cierra para los
//  filtros de /researchers, que con >100 actores son la vía principal de
//  navegación: escribe en el input por CDP y comprueba el resultado en el DOM
//  (tarjetas realmente visibles, conteo aria-live, secciones vacías).
//
//  Es ON-DEMAND, no un gate del prebuild, por lo mismo que qa:shots: necesita
//  out/ (`npm run build` antes) y Chromium, que las node-plain evitan a
//  propósito. Mismo mecanismo CDP que qa-screenshots.mjs.
//
//  Ojo con el idioma al añadir aserciones de rol: la raíz sirve INGLÉS, así
//  que `data-search` lleva `credentials_en` — buscar "senador" ahí da 0 y
//  "senator" da 4. No es un bug del filtro.
import fs from "fs";
import http from "http";
import path from "path";
import { spawn } from "child_process";

const OUT = "out", PORT = 4599;
const MIME = { ".html":"text/html", ".js":"text/javascript", ".css":"text/css", ".json":"application/json", ".png":"image/png", ".svg":"image/svg+xml", ".woff2":"font/woff2", ".xml":"application/xml", ".txt":"text/plain" };
const server = http.createServer((req, res) => {
  let file = path.join(OUT, decodeURIComponent(req.url.split("?")[0]));
  try {
    if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, "index.html");
    else if (!fs.existsSync(file) && fs.existsSync(file + ".html")) file += ".html";
    else if (!fs.existsSync(file)) file = path.join(file, "index.html");
    res.writeHead(200, { "content-type": MIME[path.extname(file)] || "application/octet-stream" });
    res.end(fs.readFileSync(file));
  } catch { res.writeHead(404); res.end("404"); }
});
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
const chrome = ["/usr/bin/chromium","/usr/bin/chromium-browser","/usr/bin/google-chrome",
  ...(process.env.PLAYWRIGHT_BROWSERS_PATH ? [path.join(process.env.PLAYWRIGHT_BROWSERS_PATH,"chromium")] : [])]
  .find(p => fs.existsSync(p));

await new Promise(r => server.listen(PORT, r));
const proc = spawn(chrome, ["--headless=new","--no-sandbox","--disable-gpu",
  "--remote-debugging-port=9456","--window-size=1440,2000","about:blank"], { stdio: "ignore" });

let targets;
for (let i = 0; i < 60; i++) {
  try { targets = await (await fetch("http://localhost:9456/json")).json(); if (targets?.length) break; } catch {}
  await sleep(150);
}
const ws = new WebSocket(targets.find(t => t.type === "page").webSocketDebuggerUrl);
await new Promise(r => (ws.onopen = r));
let id = 0; const pending = new Map();
ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); } };
const send = (method, params = {}) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
const evalJs = async (expr) => (await send("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true })).result.value;

await send("Page.enable"); await send("Runtime.enable");
await send("Page.navigate", { url: `http://localhost:${PORT}/researchers/` });
await sleep(3000);

// Cuenta tarjetas REALMENTE visibles (offsetParent null = oculta por CSS)
const visible = `[...document.querySelectorAll('[data-region] a')].filter(a=>a.offsetParent!==null).length`;
const countText = `document.querySelector('[aria-live=polite]')?.textContent.trim()`;
const emptyGroups = `[...document.querySelectorAll('[data-group]')].filter(g=>g.hasAttribute('data-empty')).length`;

const type = async (val) => {
  await evalJs(`(() => {
    const i = document.querySelector('input[type=search]');
    const set = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype,'value').set;
    set.call(i, ${JSON.stringify(val)});
    i.dispatchEvent(new Event('input', { bubbles: true }));
  })()`);
  await sleep(400);
};

let fails = 0;
const check = (name, actual, expected) => {
  const ok = typeof expected === "function" ? expected(actual) : actual === expected;
  console.log(`  ${ok ? "✓" : "✗"} ${name}: ${JSON.stringify(actual)}`);
  if (!ok) fails++;
};

const toggles = `[...document.querySelectorAll('[data-toggle]')].filter(b=>!b.hidden).length`;
const clickToggle = async (code) => {
  await evalJs(`document.querySelector('[data-toggle="${code}"]').click()`);
  await sleep(400);
};

console.log("Filtro de /researchers · prueba interactiva\n");
// Las cifras se derivan de data/researchers.json y de PER_SECTION de
// components/RegionFilter.tsx: escritas a mano envejecían con cada actor nuevo
// (decían 125 tarjetas y A=33 restantes con 128 actores y A=42, nov 2026).
const RESEARCHERS = JSON.parse(fs.readFileSync("data/researchers.json", "utf-8"));
const perSectionSrc = fs.readFileSync("components/RegionFilter.tsx", "utf-8").match(/const PER_SECTION = (\d+);/);
if (!perSectionSrc) { console.error("✗ no se pudo leer PER_SECTION en components/RegionFilter.tsx"); process.exit(2); }
const PER_SECTION = Number(perSectionSrc[1]);
const bySection = {};
for (const r of RESEARCHERS) bySection[r.role] = (bySection[r.role] || 0) + 1;
const TOTAL = Object.values(bySection).reduce((a, b) => a + b, 0);
const SECTIONS = Object.keys(bySection).length;
const INITIAL = Object.values(bySection).reduce((a, n) => a + Math.min(n, PER_SECTION), 0);
const TOGGLES = Object.values(bySection).filter((n) => n > PER_SECTION).length;
// El primer papel de /researchers (data/researcher-roles.json) hace de grupo de prueba.
const FIRST = JSON.parse(fs.readFileSync("data/researcher-roles.json", "utf-8")).roles[0].id;
const REST_A = Math.max(0, (bySection[FIRST] || 0) - PER_SECTION);

check(`truncado inicial: ${INITIAL} visibles de ${TOTAL}`, await evalJs(visible), INITIAL);
check(`las ${TOTAL} siguen en el HTML (SEO)`, await evalJs(`document.querySelectorAll('[data-search]').length`), TOTAL);
check(`${TOGGLES} secciones ofrecen 'ver todos'`, await evalJs(toggles), TOGGLES);
check("conteo cuenta el TOTAL, no lo visible", await evalJs(countText), `${TOTAL} actors`);
check("sin secciones vacías", await evalJs(emptyGroups), 0);

await clickToggle(FIRST);
check(`desplegar ${FIRST} suma sus ${REST_A} restantes`, await evalJs(visible), INITIAL + REST_A);
await clickToggle(FIRST);
check(`plegar ${FIRST} vuelve a ${INITIAL}`, await evalJs(visible), INITIAL);

await type("zamora");
check("busca 'zamora' → 1 visible", await evalJs(visible), 1);
check("conteo refleja el filtro", await evalJs(countText), `1 of ${TOTAL} actors`);
check(`${SECTIONS - 1} de ${SECTIONS} secciones vacías`, await evalJs(emptyGroups), SECTIONS - 1);

await type("antonio");                       // sin acento debe encontrar "Antônio"
check("'antonio' encuentra a Antônio (sin diacríticos)", await evalJs(visible), (n) => n >= 1);

await type("valdes");                        // sin tilde debe encontrar "Valdés"
check("'valdes' encuentra a Valdés", await evalJs(visible), (n) => n >= 1);

await type("senator");                       // la raíz sirve EN → credentials_en
check("'senator' matchea por rol (ruta EN)", await evalJs(visible), (n) => n >= 1);

await type("police officer");
check("'police officer' matchea por rol", await evalJs(visible), (n) => n >= 2);

await type("zzzzq");
check("sin resultados → 0 visibles", await evalJs(visible), 0);
check("aparece el estado vacío", await evalJs(`!!document.body.textContent.match(/No actor matches/)`), true);

await type("hill");
check("buscar LEVANTA el truncado (no esconde resultados)", await evalJs(visible), (n) => n >= 2);
check("buscando no se ofrece 'ver todos'", await evalJs(toggles), 0);

await type("");
check(`limpiar vuelve al truncado de ${INITIAL}`, await evalJs(visible), INITIAL);
check("secciones vacías vuelven a 0", await evalJs(emptyGroups), 0);
check("los toggles reaparecen", await evalJs(toggles), TOGGLES);

ws.close(); proc.kill(); server.close();
console.log(fails ? `\n✗ ${fails} fallo(s)` : "\n✓ todas las aserciones pasaron");
process.exit(fails ? 1 : 0);
