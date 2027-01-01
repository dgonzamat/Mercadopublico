// Mapa de la región del suceso: un SVG estático por ficha e idioma, generado en
// el build (cero JS en la página, sin teselas ni servicios externos). Corre en
// prebuild tras build-cases; escribe en public/maps/{es,en}/<id>.svg (gitignored).
//
// Respeta location.precision (16 nov 2026): «exact» dibuja el punto, «approx»
// una zona sin punto, «none» no genera mapa salvo que la ficha traiga
// `location.region`: entonces muestra la región entera, sin punto. La sonda E61 de audit-consistency
// vigila que la precisión case con lo que dice el lugar.
//
// Contornos y fronteras: Natural Earth 1:50m vía world-atlas (dominio público).
// A la escala del mapa (unos 450 km de radio) su error de pocos kilómetros no
// se ve; los nombres de país en español salen del mismo diccionario del sitio
// (lib/i18n-geo.ts), parseado y no duplicado.
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";
import { createRequire } from "module";
import { geoAzimuthalEqualArea, geoOrthographic, geoPath, geoCircle, geoDistance, geoGraticule10, geoBounds, geoArea, geoCentroid } from "d3-geo";
import { feature, mesh } from "topojson-client";

const require = createRequire(import.meta.url);
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const world = require("world-atlas/countries-50m.json");
const world110 = require("world-atlas/countries-110m.json");
const land = feature(world, world.objects.land);
const borders = mesh(world, world.objects.countries, (a, b) => a !== b);
const countries = feature(world, world.objects.countries).features;
const land110 = feature(world110, world110.objects.land);
// Estados de EE. UU. (us-atlas, Census Bureau, dominio público): un tercio de
// las fichas están en EE. UU. y, sin los estados, el mapa de una ficha del
// interior era tierra lisa (Mantell, nov 2026).
const usTopo = require("us-atlas/states-10m.json");
// Ciudades de referencia (Natural Earth 1:10m populated places, dominio
// público), reducidas a [en, es|0, lat, lng, scalerank, población] y ya
// ordenadas por importancia. Sitúan al lector sin pedir teselas a nadie.
const CITIES = require("./data/ne-populated-places.json").rows;
const MAX_CITIES = 6;
const NOT_CONTIGUOUS = new Set(["Alaska", "Hawaii", "Puerto Rico", "Guam", "American Samoa", "United States Virgin Islands", "Commonwealth of the Northern Mariana Islands"]);
const usStates = feature(usTopo, usTopo.objects.states).features;
const usStateLines = mesh(usTopo, usTopo.objects.states, (a, b) => a !== b);
const STATE_ES = { "New Mexico": "Nuevo México", "New York": "Nueva York", "New Jersey": "Nueva Jersey", "New Hampshire": "Nuevo Hampshire", "North Carolina": "Carolina del Norte", "South Carolina": "Carolina del Sur", "North Dakota": "Dakota del Norte", "South Dakota": "Dakota del Sur", Pennsylvania: "Pensilvania", Hawaii: "Hawái", Louisiana: "Luisiana", Mississippi: "Misisipi", Missouri: "Misuri", Oregon: "Oregón", "West Virginia": "Virginia Occidental", Michigan: "Míchigan", "District of Columbia": "Distrito de Columbia" };
// Caja de cada país, para descartar rápido los que no tocan el encuadre.
const boxes = countries.map((f) => geoBounds(f));
const stateBoxes = usStates.map((f) => geoBounds(f));
// Tierra y fronteras recortadas a la región antes de proyectar: proyectar el
// mundo entero en cada uno de los ~750 mapas llevaba minutos.
const landPolys = (land.features ?? [land]).flatMap((f) => (f.geometry.type === "Polygon" ? [f.geometry.coordinates] : f.geometry.coordinates));
const landParts = landPolys.map((poly) => ({ type: "Feature", geometry: { type: "Polygon", coordinates: poly }, bbox: geoBounds({ type: "Polygon", coordinates: poly }) }));
const borderParts = borders.coordinates.map((line) => ({ type: "LineString", coordinates: line, bbox: geoBounds({ type: "LineString", coordinates: line }) }));
const near = (bbox, lat, lng, padDeg) => {
  const [[w, s], [e, n]] = bbox;
  if (s - padDeg > lat || n + padDeg < lat) return false;
  if (w <= e) return lng >= w - padDeg / Math.max(0.2, Math.cos((lat * Math.PI) / 180)) && lng <= e + padDeg / Math.max(0.2, Math.cos((lat * Math.PI) / 180));
  return true; // cruza el antimeridiano
};

const geoSrc = fs.readFileSync(path.join(ROOT, "lib/i18n-geo.ts"), "utf8");
const EN_TO_ES = { "United States of America": "Estados Unidos", "Dem. Rep. Congo": "R. D. del Congo",
  // Vecinos sin ficha propia, que no están en i18n-geo y salían en inglés (31 dic 2026).
  Jordan: "Jordania", Azerbaijan: "Azerbaiyán", Belarus: "Bielorrusia", Cameroon: "Camerún", Croatia: "Croacia", Slovenia: "Eslovenia", Slovakia: "Eslovaquia", Czechia: "Chequia", Lithuania: "Lituania", Latvia: "Letonia", Turkmenistan: "Turkmenistán", Tajikistan: "Tayikistán", Kyrgyzstan: "Kirguistán", Qatar: "Catar", "S. Sudan": "Sudán del Sur", "W. Sahara": "Sahara Occidental", "Bosnia and Herz.": "Bosnia y Herz.", "Dominican Rep.": "Rep. Dominicana", "Central African Rep.": "Rep. Centroafricana", "Côte d'Ivoire": "Costa de Marfil", "Eq. Guinea": "Guinea Ecuatorial", Gabon: "Gabón", Botswana: "Botsuana", Cambodia: "Camboya", Macedonia: "Macedonia del Norte", "Solomon Is.": "Islas Salomón" };
for (const m of geoSrc.matchAll(/^\s*(?:"([^"]+)"|([\p{L} .]+)):\s*"([^"]+)",/gmu)) EN_TO_ES[m[3]] ??= m[1] ?? m[2];
if (Object.keys(EN_TO_ES).length < 50) {
  console.error("build-maps: el diccionario de países de lib/i18n-geo.ts rindió menos de 50 entradas");
  process.exit(1);
}
const EN_NAME = { "United States of America": "United States", "Dem. Rep. Congo": "DR Congo", "Solomon Is.": "Solomon Islands" };

const casesDir = path.join(ROOT, "data/cases");
const cases = fs.readdirSync(casesDir).filter((f) => f.endsWith(".json"))
  .map((f) => JSON.parse(fs.readFileSync(path.join(casesDir, f), "utf8")));

// Tokens del sitio (tailwind.config.ts).
const C = { bg: "#f2f3f1", panel: "#e7e9e5", border: "#bcc1b9", text: "#1a1a1a", muted: "#545a60", accent: "#c41e3a", sea: "#dde3e1" };
const R_EARTH = 6371;
const W = 640, H = 360;
const RADIUS_KM = 450;
const APPROX_KM = 90;
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const FONT = 'font-family="Inter, system-ui, sans-serif"';

// Trazo que descarta los puntos a menos de `min` px del anterior: el globo mide
// 76 px y su contorno a escala 1:110m traía unos 20 KB de puntos encimados.
function coarsePath(projection, min = 1.5) {
  return (obj) => {
    let d = "", lx = null, ly = null, first = null;
    const ctx = {
      moveTo(x, y) { d += `M${Math.round(x)},${Math.round(y)}`; lx = x; ly = y; first = [x, y]; },
      lineTo(x, y) { if (Math.hypot(x - lx, y - ly) >= min) { d += `L${Math.round(x)},${Math.round(y)}`; lx = x; ly = y; } },
      closePath() { d += "Z"; },
      arc() {},
    };
    geoPath(projection, ctx)(obj);
    return d;
  };
}

// Mismo trazo en coordenadas relativas y sin puntos repetidos: con el redondeo a
// píxeles enteros, pinta lo mismo y pesa cerca de la mitad. Los mapas viajan en
// public/ y cuentan en el presupuesto de GitHub Pages (E38, dic 2026).
function compact(d) {
  let out = "", x = 0, y = 0;
  const num = (n) => (n < 0 ? `${n}` : ` ${n}`);
  for (const sub of (d ?? "").split("M").slice(1)) {
    const closed = sub.endsWith("Z");
    const pts = sub.replace("Z", "").split("L").map((s) => s.split(",").map(Number));
    const [sx, sy] = pts[0];
    let seg = "", cx = sx, cy = sy;
    for (const [px, py] of pts.slice(1)) {
      if (px === cx && py === cy) continue;
      seg += num(px - cx) + num(py - cy);
      cx = px; cy = py;
    }
    if (!seg) continue;
    out += (`m${num(sx - x)}${num(sy - y)}l${seg}`).replace(/([ml]) /g, "$1") + (closed ? "z" : "");
    [x, y] = closed ? [sx, sy] : [cx, cy];
  }
  return out;
}

function niceKm(km) {
  return [10, 20, 25, 50, 100, 200, 250, 500, 1000].reduce((best, s) => (s <= km ? s : best), 10);
}

function regionMap(c, locale) {
  const { lat, lng, precision } = c.location;
  const center = [lng, lat];
  const deg = (km) => (km / R_EARTH) * (180 / Math.PI);
  const proj = geoAzimuthalEqualArea().rotate([-lng, -lat])
    .fitExtent([[0, 0], [W, H]], geoCircle().center(center).radius(deg(RADIUS_KM))())
    .clipExtent([[-2, -2], [W + 2, H + 2]]);
  const p = geoPath(proj).digits(0);
  const [x, y] = proj(center);
  const pxKm = (proj([lng + 1, lat])[0] - x) / (111.32 * Math.cos((lat * Math.PI) / 180));
  const barKm = niceKm((W * 0.18) / pxKm);
  const barPx = barKm * pxKm;

  const pad = deg(RADIUS_KM * 1.8);
  const landHere = { type: "FeatureCollection", features: landParts.filter((f) => near(f.bbox, lat, lng, pad)) };
  const bordersHere = { type: "MultiLineString", coordinates: borderParts.filter((l) => near(l.bbox, lat, lng, pad)).map((l) => l.coordinates) };
  // Los puntos vecinos son casos UAP: un críptido tiene su mapa, pero no se
  // dibuja como vecino de otra ficha (colección aparte, 25 nov 2026).
  const nearCases = cases.filter((o) => o.id !== c.id && o.category !== "cryptid" && o.location?.precision === "exact" && geoDistance(center, [o.location.lng, o.location.lat]) * R_EARTH < RADIUS_KM * 1.3)
    .map((o) => proj([o.location.lng, o.location.lat]))
    .filter((pt) => pt && pt[0] > 4 && pt[0] < W - 4 && pt[1] > 4 && pt[1] < H - 4);

  const labels = countries.map((f, i) => {
    if (!near(boxes[i], lat, lng, pad) || p.area(f) < 2500) return null;
    const pt = p.centroid(f);
    if (!(pt[0] > 40 && pt[0] < W - 100 && pt[1] > 20 && pt[1] < H - 30)) return null;
    // Junto al punto, el rótulo del país baja para no taparlo.
    const ly = Math.hypot(pt[0] - x, pt[1] - y) < 40 ? Math.min(H - 40, y + 46) : pt[1];
    const name = f.properties.name;
    return { name: locale === "es" ? EN_TO_ES[name] ?? name : EN_NAME[name] ?? name, x: pt[0], y: ly, size: 11 };
  }).filter(Boolean);
  const stateLabels = usStates.map((f, i) => {
    if (!near(stateBoxes[i], lat, lng, pad) || p.area(f) < 1800) return null;
    const pt = p.centroid(f);
    if (!(pt[0] > 30 && pt[0] < W - 100 && pt[1] > 20 && pt[1] < H - 30)) return null;
    const ly = Math.hypot(pt[0] - x, pt[1] - y) < 34 ? Math.min(H - 40, y + 40) : pt[1];
    const name = f.properties.name;
    return { name: locale === "es" ? STATE_ES[name] ?? name : name, x: pt[0], y: ly, size: 9.5 };
  }).filter(Boolean);
  const hasStates = stateLabels.length > 0 || usStates.some((f, i) => near(stateBoxes[i], lat, lng, 0));
  if (hasStates) for (const l of labels) if (l.name === "Estados Unidos" || l.name === "United States") l.drop = true;

  const placeFull = (locale === "es" ? c.location.place : c.location.place_en ?? c.location.place) ?? "";
  const place = placeFull.split(/[,(]/)[0].trim();
  const right = x < W - 200;
  const tx = right ? x + 12 : x - 12;
  const anchor = right ? "start" : "end";

  // Ciudades: se aceptan de mayor a menor importancia si su punto y su nombre
  // no chocan con lo ya dibujado (el suceso y su rótulo, los países, los
  // estados, el globo, la escala y las otras ciudades).
  const textW = (t, size) => t.length * size * 0.56;
  const hit = (a, b) => a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < a.y1;
  const markR = precision === "exact" ? 16 : Math.max(16, APPROX_KM * pxKm);
  const taken = [
    { x0: x - markR, x1: x + markR, y0: y - markR, y1: y + markR },
    { x0: W - 96, x1: W, y0: 0, y1: 96 },
    { x0: 0, x1: 16 + barPx + 30, y0: H - 40, y1: H },
  ];
  const labelBox = (l) => {
    const w = textW(l.name, l.size) * 1.15;
    return { x0: l.x - w / 2 - 3, x1: l.x + w / 2 + 3, y0: l.y - l.size - 2, y1: l.y + 3 };
  };
  if (place) {
    const w = textW(place, 13);
    const pb = right ? { x0: tx - 2, x1: tx + w + 4, y0: y - 10, y1: y + 8 } : { x0: tx - w - 4, x1: tx + 2, y0: y - 10, y1: y + 8 };
    taken.push(pb);
    // Un rótulo de país o estado que pisa el nombre del lugar baja una línea
    // (Hessdalen: «SUECIA» caía sobre «Valle de Hessdalen»).
    for (const l of [...labels, ...stateLabels]) if (hit(labelBox(l), pb)) l.y = pb.y1 + l.size + 6;
  }
  // Un rótulo cortado por el borde o tapado por el globo no se dibuja
  // (Teherán: «TURKMENIST»).
  for (const l of [...labels, ...stateLabels]) {
    const b = labelBox(l);
    if (b.x0 < 0 || b.x1 > W || hit(b, taken[1])) l.drop = true;
  }
  for (const l of [...labels, ...stateLabels].filter((l) => !l.drop)) taken.push(labelBox(l));
  const cityLabels = [];
  for (const [en, es, clat, clng] of CITIES) {
    if (cityLabels.length >= MAX_CITIES) break;
    if (Math.abs(clat - lat) > 8 || geoDistance(center, [clng, clat]) * R_EARTH > RADIUS_KM * 1.6) continue;
    const pt = proj([clng, clat]);
    if (!pt) continue;
    const [cx, cy] = pt;
    if (!(cx > 8 && cx < W - 8 && cy > 14 && cy < H - 8)) continue;
    const name = locale === "es" ? es || en : en;
    const w = textW(name, 10);
    const dot = { x0: cx - 4, x1: cx + 4, y0: cy - 4, y1: cy + 4 };
    const sides = [
      { x0: cx + 5, x1: cx + 7 + w, y0: cy - 7, y1: cy + 5, tx: cx + 6, anchor: "start" },
      { x0: cx - 7 - w, x1: cx - 5, y0: cy - 7, y1: cy + 5, tx: cx - 6, anchor: "end" },
    ];
    if (taken.some((b) => hit(b, dot))) continue;
    const side = sides.find((sb) => sb.x0 > 2 && sb.x1 < W - 2 && !taken.some((b) => hit(b, sb)));
    if (!side) continue;
    taken.push(dot, side);
    cityLabels.push({ name, cx, cy, tx: side.tx, anchor: side.anchor });
  }

  const g = geoOrthographic().rotate([-lng, -lat * 0.6]).scale(38).translate([W - 50, 50]).clipAngle(90);
  const gp = coarsePath(g);
  const [gx, gy] = g(center);

  const mark = precision === "exact"
    ? `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="14" fill="${C.accent}" opacity="0.15"/>
    <circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="5.5" fill="${C.accent}" stroke="${C.bg}" stroke-width="2"/>`
    : `<path d="${compact(p(geoCircle().center(center).radius(deg(APPROX_KM))()))}" fill="${C.accent}" fill-opacity="0.12" stroke="${C.accent}" stroke-width="1.2" stroke-dasharray="4 3"/>`;
  const label = place
    ? `<text x="${tx.toFixed(1)}" y="${(y + 4).toFixed(1)}" text-anchor="${anchor}" ${FONT} font-size="13" font-weight="600" fill="${C.text}" stroke="${C.bg}" stroke-width="3" paint-order="stroke">${esc(place)}</text>`
    : "";

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}">
<rect width="${W}" height="${H}" fill="${C.sea}"/>
<path d="${compact(p(geoGraticule10()))}" fill="none" stroke="${C.border}" stroke-width="0.4" opacity="0.6"/>
<path d="${compact(p(landHere))}" fill="${C.panel}" stroke="${C.muted}" stroke-width="0.6"/>
<path d="${compact(p(bordersHere))}" fill="none" stroke="${C.muted}" stroke-width="0.6" stroke-dasharray="3 2"/>
${nearCases.map(([nx, ny]) => `<circle cx="${nx.toFixed(1)}" cy="${ny.toFixed(1)}" r="3" fill="${C.muted}" opacity="0.55"/>`).join("")}
${hasStates ? `<path d="${compact(p(usStateLines))}" fill="none" stroke="${C.muted}" stroke-width="0.4" stroke-dasharray="2 2" opacity="0.8"/>` : ""}
${[...labels, ...stateLabels].filter((l) => !l.drop).map((l) => `<text x="${l.x.toFixed(1)}" y="${l.y.toFixed(1)}" text-anchor="middle" ${FONT} font-size="${l.size}" letter-spacing="1.2" fill="${C.muted}">${esc(l.name.toUpperCase())}</text>`).join("")}
${cityLabels.map((l) => `<circle cx="${l.cx.toFixed(1)}" cy="${l.cy.toFixed(1)}" r="2" fill="${C.text}" opacity="0.7"/><text x="${l.tx.toFixed(1)}" y="${(l.cy + 3.5).toFixed(1)}" text-anchor="${l.anchor}" ${FONT} font-size="10" fill="${C.text}" opacity="0.8" stroke="${C.panel}" stroke-width="2.5" paint-order="stroke">${esc(l.name)}</text>`).join("")}
${mark}
${label}
<g transform="translate(16 ${H - 22})" ${FONT} font-size="11" fill="${C.text}">
<rect width="${barPx.toFixed(1)}" height="4" fill="${C.text}"/>
<rect x="${(barPx / 2).toFixed(1)}" width="${(barPx / 2).toFixed(1)}" height="4" fill="${C.bg}" stroke="${C.text}" stroke-width="0.8"/>
<text y="-5">${barKm} km</text>
</g>
<circle cx="${W - 50}" cy="50" r="38" fill="${C.sea}" stroke="${C.muted}" stroke-width="0.8"/>
<path d="${compact(gp(land110))}" fill="${C.panel}" stroke="${C.muted}" stroke-width="0.4"/>
<circle cx="${gx.toFixed(1)}" cy="${gy.toFixed(1)}" r="3" fill="${C.accent}"/>
</svg>
`;
}

// Mapa de una región sin punto (31 dic 2026): la fuente no da el lugar exacto,
// pero sí el estado, el país o el mar. Sombrea las áreas; un mar solo se encuadra
// y se rotula. A más de 1.500 km de radio usa el contorno 1:110m, que pesa menos.
const countries110 = feature(world110, world110.objects.countries).features;
const borders110 = mesh(world110, world110.objects.countries, (a, b) => a !== b);
const areaKm = (f) => geoArea(f) * R_EARTH * R_EARTH;
function wideMap(c, locale) {
  const { lat, lng, region } = c.location;
  // Contiguos: Alaska y Hawái llevarían el encuadre de «Estados Unidos» al Pacífico.
  const shapes = (region.areas ?? []).flatMap((name) => {
    if (name === "United States of America") return usStates.filter((f) => !NOT_CONTIGUOUS.has(f.properties.name));
    const f = usStates.find((s) => s.properties.name === name) ?? countries.find((s) => s.properties.name === name);
    if (!f) throw new Error(`build-maps: ${c.id}: región desconocida «${name}»`);
    if (f.geometry.type !== "MultiPolygon") return [f];
    // Sin los territorios lejanos (la Guayana Francesa agrandaba el mapa de Francia).
    const parts = f.geometry.coordinates.map((coordinates) => ({ type: "Feature", properties: f.properties, geometry: { type: "Polygon", coordinates } }));
    const main = parts.reduce((a, b) => (areaKm(b) > areaKm(a) ? b : a));
    return parts.filter((q) => geoDistance(geoCentroid(q), geoCentroid(main)) * R_EARTH < 1500);
  });
  const fc = { type: "FeatureCollection", features: shapes };
  const center = shapes.length && !region.km ? geoCentroid(fc) : [lng, lat];
  const proj = geoAzimuthalEqualArea().rotate([-center[0], -center[1]]);
  if (region.km) proj.fitExtent([[0, 0], [W, H]], geoCircle().center(center).radius((region.km / R_EARTH) * (180 / Math.PI))());
  else proj.fitExtent([[60, 45], [W - 110, H - 45]], fc);
  const kmPx = R_EARTH / proj.scale();
  // Un estado solo no dice dónde está: al menos 300 km de radio.
  if (kmPx * (H / 2) < 300) proj.scale(proj.scale() * ((kmPx * (H / 2)) / 300)).translate([W / 2, H / 2]);
  proj.clipExtent([[-2, -2], [W + 2, H + 2]]);
  if (region.km) proj.clipAngle(89);
  const p = geoPath(proj).digits(0);
  const pxKm = proj.scale() / R_EARTH;
  const big = H / 2 / pxKm > 1500;
  const barKm = [2000, 1000, 500, 250, 200, 100, 50].find((k) => k * pxKm <= W * 0.18) ?? 50;
  const barPx = barKm * pxKm;
  const hit = (a, b) => a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < a.y1;
  const box = (name, x, y, size) => {
    const w = name.length * size * 0.66 + (name.length - 1) * 1.2;
    return { x0: x - w / 2 - 3, x1: x + w / 2 + 3, y0: y - size - 2, y1: y + 4 };
  };
  const taken = [{ x0: W - 96, x1: W, y0: 0, y1: 96 }, { x0: 0, x1: 16 + barPx + 30, y0: H - 40, y1: H }];
  const title = locale === "es" ? region.name : region.name_en;
  const [cx, cy] = p.centroid(shapes.length ? fc : { type: "Point", coordinates: [lng, lat] });
  // Una isla o un país diminuto queda debajo de su propio rótulo: se rodea y el nombre sube.
  const [[bx0, by0], [bx1, by1]] = shapes.length ? p.bounds(fc) : [[0, 0], [W, H]];
  const ring = Math.max(bx1 - bx0, by1 - by0) < 40 ? Math.max(bx1 - bx0, by1 - by0) / 2 + 12 : 0;
  const [mx, my] = [cx, ring ? cy - ring - 12 : cy];
  taken.push(box(title, mx, my + 5, 15));
  const texts = [];
  const put = (f, name, size, min) => {
    const vis = p.area(f);
    if (vis < min || name === title) return;
    const [x, y] = p.centroid(f);
    const b = box(name, x, y, size);
    if (b.x0 < 4 || b.x1 > W - 4 || b.y0 < 4 || b.y1 > H - 4 || taken.some((t) => hit(t, b))) return;
    taken.push(b);
    texts.push({ name, x, y, size });
  };
  const usa = usStates.some((f) => shapes.includes(f));
  if (usa && !big) for (const f of usStates) put(f, locale === "es" ? STATE_ES[f.properties.name] ?? f.properties.name : f.properties.name, 9.5, 900);
  for (const f of [...countries].sort((a, b) => geoArea(b) - geoArea(a))) {
    const n = f.properties.name;
    if (n === "United States of America" && usa) continue;
    put(f, locale === "es" ? EN_TO_ES[n] ?? n : EN_NAME[n] ?? n, 10, 1100);
  }
  const g = geoOrthographic().rotate([-center[0], -center[1] * 0.6]).scale(38).translate([W - 50, 50]).clipAngle(90);
  const gp = coarsePath(g);
  const [gx, gy] = g(center);
  const landD = p(big ? land110 : land), bordD = p(big ? borders110 : borders);
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}">
<rect width="${W}" height="${H}" fill="${C.sea}"/>
<path d="${compact(p(geoGraticule10()))}" fill="none" stroke="${C.border}" stroke-width="0.4" opacity="0.6"/>
<path d="${compact(landD)}" fill="${C.panel}" stroke="${C.muted}" stroke-width="0.6"/>
${shapes.length ? `<path d="${compact(shapes.map((f) => coarsePath(proj, 1)(f)).join(""))}" fill="${C.accent}" fill-opacity="0.16"/>` : ""}
<path d="${compact(bordD)}" fill="none" stroke="${C.muted}" stroke-width="0.6" stroke-dasharray="3 2"/>
${usa ? `<path d="${compact(p(usStateLines))}" fill="none" stroke="${C.muted}" stroke-width="0.4" stroke-dasharray="2 2" opacity="0.8"/>` : ""}
${texts.map((l) => `<text x="${l.x.toFixed(1)}" y="${l.y.toFixed(1)}" text-anchor="middle" ${FONT} font-size="${l.size}" letter-spacing="1.2" fill="${C.muted}">${esc(l.name.toUpperCase())}</text>`).join("")}
${ring ? `<circle cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="${ring.toFixed(1)}" fill="none" stroke="${C.accent}" stroke-width="1.5" stroke-dasharray="4 3"/>` : ""}
<text x="${mx.toFixed(1)}" y="${(my + 5).toFixed(1)}" text-anchor="middle" ${FONT} font-size="15" font-weight="600" fill="${C.text}" stroke="${C.bg}" stroke-width="3" paint-order="stroke">${esc(title)}</text>
<g transform="translate(16 ${H - 22})" ${FONT} font-size="11" fill="${C.text}">
<rect width="${barPx.toFixed(1)}" height="4" fill="${C.text}"/>
<rect x="${(barPx / 2).toFixed(1)}" width="${(barPx / 2).toFixed(1)}" height="4" fill="${C.bg}" stroke="${C.text}" stroke-width="0.8"/>
<text y="-5">${barKm} km</text>
</g>
<circle cx="${W - 50}" cy="50" r="38" fill="${C.sea}" stroke="${C.muted}" stroke-width="0.8"/>
<path d="${compact(gp(land110))}" fill="${C.panel}" stroke="${C.muted}" stroke-width="0.4"/>
<circle cx="${gx.toFixed(1)}" cy="${gy.toFixed(1)}" r="${Math.min(30, Math.max(5, (H / 2 / pxKm / R_EARTH) * 38)).toFixed(1)}" fill="${C.accent}" fill-opacity="0.25" stroke="${C.accent}" stroke-width="1"/>
</svg>
`;
}

const outRoot = path.join(ROOT, "public/maps");
fs.rmSync(outRoot, { recursive: true, force: true });
let n = 0;
for (const locale of ["es", "en"]) {
  fs.mkdirSync(path.join(outRoot, locale), { recursive: true });
  for (const c of cases) {
    if (!c.location || (c.location.precision === "none" && !c.location.region)) continue;
    fs.writeFileSync(path.join(outRoot, locale, `${c.id}.svg`), (c.location.region ? wideMap : regionMap)(c, locale));
    n++;
  }
}
console.log(`build-maps: ${n} mapas (${n / 2} fichas × 2 idiomas) en public/maps/`);
