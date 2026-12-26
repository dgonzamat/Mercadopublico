#!/usr/bin/env node
// Resumen de visitas de uapcodex.org según Google: Analytics (GA4) y Search
// Console. Solo lee. Compara los últimos 28 días con los 28 anteriores.
//
// Uso: GOOGLE_ACCESS_TOKEN=… node resumen.mjs [--consultas]
//   --consultas  añade las búsquedas con más clics. El repositorio es público y
//                sus ejecuciones también, así que por defecto no se imprimen.
import { pathToFileURL } from "node:url";

const MEASUREMENT_ID = "G-MZHZC5ZLY5"; // el de web/app/layout.tsx
const DOMINIO = "uapcodex.org";
const DIAS = 28;
const SEGUNDOS_LECTURA = 10; // el mismo umbral de tiempo de la sesión con interacción de GA4

const ADMIN = "https://analyticsadmin.googleapis.com/v1beta";
const DATA = "https://analyticsdata.googleapis.com/v1beta";
const GSC = "https://www.googleapis.com/webmasters/v3";

async function api(url, body) {
  const res = await fetch(url, {
    method: body ? "POST" : "GET",
    headers: {
      Authorization: `Bearer ${process.env.GOOGLE_ACCESS_TOKEN}`,
      "Content-Type": "application/json",
    },
    body: body && JSON.stringify(body),
    signal: AbortSignal.timeout(60_000),
  });
  const json = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(`${res.status} ${json.error?.message ?? res.statusText}`);
  return json;
}

async function paginas(url, clave) {
  const out = [];
  let token = "";
  do {
    const r = await api(`${url}?pageSize=200${token && `&pageToken=${encodeURIComponent(token)}`}`);
    out.push(...(r[clave] ?? []));
    token = r.nextPageToken ?? "";
  } while (token);
  return out;
}

/** Suma días a una fecha AAAA-MM-DD. */
export function sumaDias(fecha, n) {
  const d = new Date(`${fecha}T00:00:00Z`);
  d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
}

/** Los dos periodos consecutivos de `dias` días; el actual termina en `fin`. */
export function periodos(fin, dias = DIAS) {
  const inicio = sumaDias(fin, 1 - dias);
  return {
    actual: { startDate: inicio, endDate: fin },
    anterior: { startDate: sumaDias(inicio, -dias), endDate: sumaDias(inicio, -1) },
  };
}

export function cambio(actual, anterior) {
  if (!anterior) return "sin base";
  const p = Math.round((100 * (actual - anterior)) / anterior);
  return `${p > 0 ? "+" : ""}${p} %`;
}

/**
 * Separa los lugares por cómo se usó el sitio desde ellos. La API no da el
 * tiempo de cada persona, solo el medio de cada ciudad. No basta con la «sesión
 * con interacción» de Google: también cuenta la que abre dos páginas en 0 s.
 */
export function clasificar(lugares) {
  const grupos = { lectores: [], intensivo: [], sinLectura: [] };
  for (const l of lugares) {
    if (!l.usuarios) continue;
    if (l.sesiones / l.usuarios > 10) grupos.intensivo.push(l);
    else if (l.segundos / l.usuarios >= SEGUNDOS_LECTURA) grupos.lectores.push(l);
    else grupos.sinLectura.push(l);
  }
  return grupos;
}

const suma = (filas, campo) => filas.reduce((t, f) => t + f[campo], 0);

function agrupar(filas, clave, campo) {
  const m = new Map();
  for (const f of filas) m.set(f[clave], (m.get(f[clave]) ?? 0) + f[campo]);
  return [...m].sort((x, y) => y[1] - x[1]).slice(0, 10);
}

const num = (n) => Math.round(n).toLocaleString("es-CL");
const pct = (n) => `${(100 * n).toFixed(1).replace(".", ",")} %`;
const celda = (s) => String(s).replaceAll("|", "\\|").replace(/\s+/g, " ");

function tabla(cabecera, filas) {
  if (!filas.length) return "Sin datos en el periodo.\n";
  const linea = (c) => `| ${c.map(celda).join(" | ")} |`;
  return [linea(cabecera), linea(cabecera.map(() => "---")), ...filas.map(linea)].join("\n") + "\n";
}

/** La propiedad de GA4 cuyo flujo web lleva el ID instalado en el sitio. */
async function buscarPropiedad() {
  const cuentas = await paginas(`${ADMIN}/accountSummaries`, "accountSummaries");
  const props = cuentas.flatMap((c) => c.propertySummaries ?? []);
  for (const p of props) {
    const flujos = await paginas(`${ADMIN}/${p.property}/dataStreams`, "dataStreams");
    if (flujos.some((f) => f.webStreamData?.measurementId === MEASUREMENT_ID)) return p.property;
  }
  throw new Error(`la cuenta de servicio ve ${props.length} propiedades y ninguna es ${MEASUREMENT_ID}: falta darle acceso de lector en Analytics`);
}

async function analytics() {
  const prop = await buscarPropiedad();
  const { timeZone } = await api(`${ADMIN}/${prop}`);
  const hoy = new Intl.DateTimeFormat("en-CA", { timeZone }).format(new Date());
  const { actual, anterior } = periodos(sumaDias(hoy, -1));

  const METRICAS = ["activeUsers", "sessions", "screenPageViews", "engagementRate"];
  const informe = async (rango, dimensiones, metricas, limit) => {
    const r = await api(`${DATA}/${prop}:runReport`, {
      dateRanges: [rango],
      dimensions: dimensiones.map((name) => ({ name })),
      metrics: metricas.map((name) => ({ name })),
      limit,
    });
    return (r.rows ?? []).map((f) => ({
      claves: (f.dimensionValues ?? []).map((d) => d.value),
      valores: f.metricValues.map((v) => Number(v.value)),
    }));
  };
  const top = async (titulo, dimension, metrica, unidad) => {
    const filas = await informe(actual, [dimension], [metrica], 10);
    return `\n### ${titulo}\n\n${tabla([titulo, unidad], filas.map((f) => [f.claves[0], num(f.valores[0])]))}`;
  };

  const porLugar = async (rango) =>
    clasificar((await informe(rango, ["city", "region", "country"], ["activeUsers", "sessions", "userEngagementDuration"], 10_000))
      .map(({ claves, valores: [usuarios, sesiones, segundos] }) => ({ lugar: claves.join("|"), pais: claves[2], usuarios, sesiones, segundos })));
  const hoyLugar = await porLugar(actual);
  const antesLugar = await porLugar(anterior);
  const leen = new Set(hoyLugar.lectores.map((l) => l.lugar));
  const origenes = (await informe(actual, ["city", "region", "country", "sessionSource"], ["sessions"], 10_000))
    .map(({ claves, valores }) => ({ lugar: claves.slice(0, 3).join("|"), origen: claves[3], sesiones: valores[0] }))
    .filter((f) => leen.has(f.lugar));
  const fila = (nombre, grupo) => {
    const x = suma(hoyLugar[grupo], "usuarios");
    const y = suma(antesLugar[grupo], "usuarios");
    return [nombre, num(x), num(y), cambio(x, y)];
  };

  const cero = METRICAS.map(() => 0);
  const a = (await informe(actual, [], METRICAS))[0]?.valores ?? cero;
  const b = (await informe(anterior, [], METRICAS))[0]?.valores ?? cero;
  return [
    `## Google Analytics\n\nDel ${actual.startDate} al ${actual.endDate}, frente a los ${DIAS} días anteriores. Quien no acepta las cookies no se cuenta como usuario, así que estas cifras quedan por debajo de las visitas reales.\n`,
    `### Lectores que aceptaron las cookies\n\nNo es el total de lectores: faltan quienes no aceptaron. Son los usuarios de ciudades donde el tiempo medio de lectura llega a ${SEGUNDOS_LECTURA} segundos. Es una aproximación: Google no da el tiempo de cada persona.\n`,
    tabla(["Usuarios", "Actual", "Anterior", "Cambio"], [
      fila("Lectores que aceptaron las cookies", "lectores"),
      fila("Uso intensivo (más de 10 sesiones por usuario; suele ser el propio equipo)", "intensivo"),
      fila(`Menos de ${SEGUNDOS_LECTURA} segundos`, "sinLectura"),
    ]),
    tabla(["País de los lectores", "Usuarios"], agrupar(hoyLugar.lectores, "pais", "usuarios").map(([k, v]) => [k, num(v)])),
    tabla(["Origen de los lectores", "Sesiones"], agrupar(origenes, "origen", "sesiones").map(([k, v]) => [k, num(v)])),
    "### Total sin separar\n",
    tabla(["Métrica", "Actual", "Anterior", "Cambio"], [
      ["Usuarios activos", num(a[0]), num(b[0]), cambio(a[0], b[0])],
      ["Sesiones", num(a[1]), num(b[1]), cambio(a[1], b[1])],
      ["Páginas vistas", num(a[2]), num(b[2]), cambio(a[2], b[2])],
      ["Sesiones con interacción", pct(a[3]), pct(b[3]), ""],
    ]),
    await top("Canal", "sessionDefaultChannelGroup", "sessions", "Sesiones"),
    await top("País", "country", "activeUsers", "Usuarios"),
    await top("Página", "pagePath", "screenPageViews", "Vistas"),
  ].join("\n");
}

/** Elige la propiedad del dominio entre las que ve la cuenta de servicio. */
export function elegirSitio(sitios) {
  const urls = sitios.filter((s) => s.permissionLevel !== "siteUnverifiedUser").map((s) => s.siteUrl);
  return [`sc-domain:${DOMINIO}`, `https://${DOMINIO}/`, `https://www.${DOMINIO}/`].find((u) => urls.includes(u));
}

async function searchConsole(conConsultas) {
  const { siteEntry = [] } = await api(`${GSC}/sites`);
  const sitio = elegirSitio(siteEntry);
  if (!sitio) throw new Error(`la cuenta de servicio no ve ${DOMINIO}: falta añadirla como usuario en Search Console`);
  const consulta = async (rango, dimension, rowLimit = 10) =>
    (await api(`${GSC}/sites/${encodeURIComponent(sitio)}/searchAnalytics/query`, {
      ...rango,
      dimensions: dimension ? [dimension] : [],
      rowLimit,
    })).rows ?? [];

  // Search Console publica con días de retraso: el periodo termina en el
  // último día con datos definitivos, no ayer.
  const hoy = new Date().toISOString().slice(0, 10);
  const dias = await consulta({ startDate: sumaDias(hoy, -14), endDate: hoy }, "date", 100);
  if (!dias.length) throw new Error("Search Console no tiene datos de los últimos 14 días");
  const { actual, anterior } = periodos(dias.map((d) => d.keys[0]).sort().at(-1));

  const cero = { clicks: 0, impressions: 0, ctr: 0, position: 0 };
  const a = (await consulta(actual))[0] ?? cero;
  const b = (await consulta(anterior))[0] ?? cero;
  const pos = (n) => (n ? n.toFixed(1).replace(".", ",") : "—");
  const top = async (titulo, dimension) => {
    const filas = await consulta(actual, dimension);
    return `\n### ${titulo}\n\n${tabla([titulo, "Clics", "Impresiones", "Posición"],
      filas.map((f) => [f.keys[0], num(f.clicks), num(f.impressions), pos(f.position)]))}`;
  };
  return [
    `## Search Console\n\nDel ${actual.startDate} al ${actual.endDate}, frente a los ${DIAS} días anteriores.\n`,
    tabla(["Métrica", "Actual", "Anterior", "Cambio"], [
      ["Clics desde Google", num(a.clicks), num(b.clicks), cambio(a.clicks, b.clicks)],
      ["Impresiones", num(a.impressions), num(b.impressions), cambio(a.impressions, b.impressions)],
      ["Clics por impresión", pct(a.ctr), pct(b.ctr), ""],
      ["Posición media", pos(a.position), pos(b.position), ""],
    ]),
    await top("Página en Google", "page"),
    await top("País de la búsqueda", "country"),
    conConsultas ? await top("Búsqueda", "query") : "",
  ].join("\n");
}

async function main() {
  if (!process.env.GOOGLE_ACCESS_TOKEN) throw new Error("falta GOOGLE_ACCESS_TOKEN");
  console.log(`# Visitas de ${DOMINIO} según Google\n`);
  // Si una fuente falla, la otra se informa igual, pero la ejecución queda en rojo.
  const fuentes = [
    ["Google Analytics", analytics],
    ["Search Console", () => searchConsole(process.argv.includes("--consultas"))],
  ];
  for (const [nombre, leer] of fuentes) {
    try {
      console.log(await leer());
    } catch (e) {
      console.log(`## ${nombre}\n\nNo se pudo leer: ${e.message}\n`);
      process.exitCode = 1;
    }
  }
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? "").href) await main();
