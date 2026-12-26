#!/usr/bin/env node
/**
 * Avisa a los buscadores del protocolo IndexNow (Bing, y con él DuckDuckGo;
 * Google no participa) de las páginas nuevas o cambiadas en cada deploy.
 *
 *   node scripts/indexnow.mjs diff <lista>   antes de publicar: compara los
 *                                            mapas de out/ con los publicados
 *   node scripts/indexnow.mjs send <lista>   después: espera a que el sitio
 *                                            esté al día y envía la lista
 *   node scripts/indexnow.mjs all <lista>    lista con todo el sitio publicado
 *
 * La clave no es secreta: el protocolo exige publicarla en /<clave>.txt.
 */
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const HOST = "uapcodex.org";
const KEY = "1910e8eb4c299b6842dca5228073eb88";
const SITE = `https://${HOST}`;

const tags = (xml, tag) => [...xml.matchAll(new RegExp(`<${tag}>([^<]+)</${tag}>`, "g"))].map((m) => m[1]);

/** url → lastmod de un mapa del sitio. */
export function parseUrls(xml) {
  return new Map(xml.split("<url>").slice(1).map((b) => [tags(b, "loc")[0], tags(b, "lastmod")[0] ?? ""]));
}

/** Páginas nuevas, con otra fecha, o retiradas (para que las quiten). */
export function changedUrls(before, after) {
  const changed = [...after].filter(([url, date]) => before.get(url) !== date).map(([url]) => url);
  const removed = [...before.keys()].filter((url) => !after.has(url));
  return [...changed, ...removed];
}

async function readAll(read) {
  const urls = new Map();
  for (const loc of tags(await read("/sitemap.xml"), "loc")) {
    for (const [url, date] of parseUrls(await read(new URL(loc).pathname))) urls.set(url, date);
  }
  if (!urls.size) throw new Error("mapa del sitio vacío");
  return urls;
}

const local = async (path) => readFileSync(join("out", path), "utf8");
const live = async (path) => {
  const res = await fetch(`${SITE}${path}?t=${Date.now()}`, { cache: "no-store" });
  if (!res.ok) throw new Error(`${path}: HTTP ${res.status}`);
  return res.text();
};

async function waitUntilLive() {
  const expected = await local("/sitemap.xml");
  for (let i = 0; i < 20; i++) {
    if ((await live("/sitemap.xml").catch(() => "")) === expected) return;
    await new Promise((r) => setTimeout(r, 15_000));
  }
  throw new Error("el sitio no se actualizó en 5 minutos");
}

async function send(urlList) {
  if ((await live(`/${KEY}.txt`)).trim() !== KEY) throw new Error("la clave publicada no coincide");
  const res = await fetch("https://api.indexnow.org/indexnow", {
    method: "POST",
    headers: { "Content-Type": "application/json; charset=utf-8" },
    body: JSON.stringify({ host: HOST, key: KEY, keyLocation: `${SITE}/${KEY}.txt`, urlList }),
  });
  if (!res.ok) throw new Error(`IndexNow: HTTP ${res.status} ${await res.text()}`);
  console.log(`IndexNow: ${urlList.length} páginas avisadas (HTTP ${res.status})`);
}

async function main([mode, file]) {
  if (!file) throw new Error("uso: indexnow.mjs diff|send|all <lista>");
  if (mode === "diff" || mode === "all") {
    const urls = mode === "all" ? [...(await readAll(live)).keys()] : changedUrls(await readAll(live), await readAll(local));
    writeFileSync(file, urls.join("\n"));
    console.log(`IndexNow: ${urls.length} páginas por avisar`);
  } else if (mode === "send") {
    const urls = existsSync(file) ? readFileSync(file, "utf8").split("\n").filter(Boolean) : [];
    if (!urls.length) return console.log("IndexNow: nada que avisar");
    if (existsSync("out/sitemap.xml")) await waitUntilLive();
    await send(urls);
  } else throw new Error(`modo desconocido: ${mode}`);
}

if (process.argv[1] === fileURLToPath(import.meta.url)) await main(process.argv.slice(2));
