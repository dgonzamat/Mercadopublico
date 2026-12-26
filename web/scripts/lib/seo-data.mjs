// Datos que el build necesita para el SEO y que no viven en las fichas:
//
//  · dates: fecha de alta y de última modificación de cada ficha, leídas de
//    git. Las usa el JSON-LD `Article` (lib/jsonld.ts). Hasta nov 2026 la
//    fecha de publicación era el 1 de enero del año del suceso (un artículo
//    «publicado» en 1947) y la de modificación, el día del build en las más
//    de mil fichas a la vez, que es justo la señal que Google descuenta.
//  · dims: ancho y alto de las imágenes locales de las fichas, para que el
//    <img> reserve su hueco antes de cargar (CLS).
//
// Sin dependencias: lo llama build-cases.mjs, que corre también sin
// node_modules. En un clon sin historia (o sin git) `dates` queda vacío y el
// JSON-LD omite las fechas en vez de inventarlas.
import { execSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

/** id de ficha → { created, modified } (AAAA-MM-DD). */
export function gitCaseDates(webDir) {
  const dates = {};
  let out = "";
  try {
    // Un clon superficial solo conoce su último commit: todas las fichas
    // saldrían «publicadas» ese día.
    const shallow = execSync("git rev-parse --is-shallow-repository", { cwd: webDir, encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim();
    if (shallow !== "false") return dates;
    out = execSync("git log --format=%x00%cI --name-only -- data/cases", {
      cwd: webDir,
      encoding: "utf8",
      maxBuffer: 256 * 1024 * 1024,
      stdio: ["ignore", "pipe", "ignore"],
    });
  } catch {
    return dates;
  }
  let day = null;
  for (const line of out.split("\n")) {
    if (line.startsWith("\x00")) {
      day = line.slice(1, 11);
      continue;
    }
    const m = line.match(/data\/cases\/([^/]+)\.json$/);
    if (!m || !day) continue;
    // El log va del commit más nuevo al más viejo: la primera aparición es la
    // última modificación y la última, el alta.
    const d = (dates[m[1]] ??= { created: day, modified: day });
    d.created = day;
  }
  return dates;
}

/** Ancho y alto de un PNG, JPEG, GIF o WebP leyendo su cabecera. */
export function imageSize(buf) {
  if (buf.length > 24 && buf.readUInt32BE(0) === 0x89504e47) {
    return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
  }
  if (buf.length > 10 && buf.toString("latin1", 0, 3) === "GIF") {
    return { width: buf.readUInt16LE(6), height: buf.readUInt16LE(8) };
  }
  if (buf.length > 30 && buf.toString("latin1", 0, 4) === "RIFF" && buf.toString("latin1", 8, 12) === "WEBP") {
    const kind = buf.toString("latin1", 12, 16);
    if (kind === "VP8X") return { width: 1 + buf.readUIntLE(24, 3), height: 1 + buf.readUIntLE(27, 3) };
    if (kind === "VP8 ") return { width: buf.readUInt16LE(26) & 0x3fff, height: buf.readUInt16LE(28) & 0x3fff };
    if (kind === "VP8L") {
      const b = buf.readUInt32LE(21);
      return { width: 1 + (b & 0x3fff), height: 1 + ((b >> 14) & 0x3fff) };
    }
    return null;
  }
  if (buf.length > 4 && buf[0] === 0xff && buf[1] === 0xd8) {
    let i = 2;
    while (i + 9 < buf.length) {
      if (buf[i] !== 0xff) return null;
      const marker = buf[i + 1];
      if (marker === 0xff) { i++; continue; }
      // SOF0–SOF15, menos DHT (C4), JPG (C8) y DAC (CC).
      if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
        return { width: buf.readUInt16BE(i + 7), height: buf.readUInt16BE(i + 5) };
      }
      i += 2 + buf.readUInt16BE(i + 2);
    }
  }
  return null;
}

/** src local («/pursue/x.jpg») → { width, height } de las imágenes de las fichas. */
export function localImageDims(webDir, entries) {
  const dims = {};
  for (const c of entries) {
    const srcs = [c.primaryDocument?.url, ...(c.documents ?? []).filter((d) => d.type === "image").flatMap((d) => [d.src, d.src_en])];
    for (const src of srcs) {
      if (!src || !src.startsWith("/") || dims[src]) continue;
      try {
        const size = imageSize(fs.readFileSync(path.join(webDir, "public", decodeURIComponent(src))));
        if (size && size.width > 0 && size.height > 0) dims[src] = size;
      } catch {
        /* fichero ausente: lo reporta E17 */
      }
    }
  }
  return dims;
}
