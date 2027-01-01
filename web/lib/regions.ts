/**
 * Agrupación de países en regiones, para los filtros de casos e investigadores.
 *
 * Los casos traen un código ISO en `country`; los investigadores traen una
 * bandera emoji en `flag` (que se decodifica a ISO con `flagToCountry`).
 * Se incluyen códigos que aún no están en el corpus para que el filtro siga
 * funcionando cuando se agreguen.
 */
export type Region =
  | "norteamerica"
  | "latinoamerica"
  | "europa"
  | "asia"
  | "medio-oriente"
  | "oceania"
  | "africa";

export const REGION_ORDER: Region[] = [
  "norteamerica",
  "latinoamerica",
  "europa",
  "asia",
  "medio-oriente",
  "oceania",
  "africa",
];

export const REGION_LABELS: Record<Region, { es: string; en: string }> = {
  norteamerica: { es: "Norteamérica", en: "North America" },
  latinoamerica: { es: "Latinoamérica", en: "Latin America" },
  europa: { es: "Europa", en: "Europe" },
  asia: { es: "Asia", en: "Asia" },
  "medio-oriente": { es: "Medio Oriente", en: "Middle East" },
  oceania: { es: "Oceanía", en: "Oceania" },
  africa: { es: "África", en: "Africa" },
};

/**
 * País ISO → región. Lista a mano, PORQUE la agrupación es editorial (Rusia y
 * Eurasia van en Asia, el Caribe hispano en Latinoamérica) y ninguna tabla ISO
 * la daría. El precio de escribirla a mano es que se queda atrás cuando el
 * corpus crece: en sep 2026 había 28 casos de 16 países sin mapear —Grecia,
 * Irak, la URSS, Rumanía, Ucrania…— cayendo todos en `data-region="otro"`, que
 * NO existe como opción del filtro, así que quedaban inalcanzables en cuanto
 * alguien filtraba por región (el CSS oculta todo `[data-region]` que no calce).
 * El filtro anunciaba «Europe · 64» sobre 69 casos europeos reales.
 *
 * Por eso la completitud ya no depende de acordarse: `audit-consistency.mjs`
 * E35 falla el build si un caso trae un país que esta tabla no conoce.
 *
 * Territorios en disputa sin código ISO: llevan uno propio del rango «X?» que la
 * norma reserva a los usuarios, para no sumarlos al Estado vecino ni perderlos
 * en /cobertura: XA Abjasia, XN Chipre del Norte, XO Osetia del Sur, XS
 * Somalilandia, XT Transnistria (1 ene 2027). Van con globo, no con bandera. XK,
 * de Kosovo, es de uso común y tiene bandera. El JSON-LD publica su nombre.
 */
const COUNTRY_REGION: Record<string, Region> = {
  // Países y territorios que no son miembros de la ONU (tanda 40)
  VA: "europa", XK: "europa", XT: "europa", XA: "asia", XO: "asia", PS: "medio-oriente", XN: "medio-oriente",
  CK: "oceania", EH: "africa", XS: "africa",
  // Norteamérica
  US: "norteamerica", CA: "norteamerica", MX: "norteamerica", PR: "norteamerica",
  GL: "norteamerica", BM: "norteamerica", PM: "norteamerica",
  FO: "europa", AX: "europa", GI: "europa", IM: "europa", JE: "europa",
  TC: "latinoamerica", VG: "latinoamerica", VI: "latinoamerica", FK: "latinoamerica", SH: "africa",
  // Latinoamérica (Centro, Sur y Caribe hispano)
  AR: "latinoamerica", BO: "latinoamerica", BR: "latinoamerica", CL: "latinoamerica",
  CO: "latinoamerica", CR: "latinoamerica", EC: "latinoamerica", PE: "latinoamerica", PY: "latinoamerica",
  UY: "latinoamerica", VE: "latinoamerica", PA: "latinoamerica", GT: "latinoamerica",
  CU: "latinoamerica", SV: "latinoamerica", NI: "latinoamerica", HN: "latinoamerica",
  HT: "latinoamerica", DO: "latinoamerica", TT: "latinoamerica", SR: "latinoamerica", GY: "latinoamerica", BS: "latinoamerica", BB: "latinoamerica", JM: "latinoamerica", BZ: "latinoamerica",
  AG: "latinoamerica", DM: "latinoamerica", GD: "latinoamerica", KN: "latinoamerica", LC: "latinoamerica", VC: "latinoamerica",
  AW: "latinoamerica", CW: "latinoamerica", BQ: "latinoamerica", SX: "latinoamerica", MF: "latinoamerica", GP: "latinoamerica", MQ: "latinoamerica", GF: "latinoamerica", MS: "latinoamerica", KY: "latinoamerica",
  // Europa
  BE: "europa", CZ: "europa", ES: "europa", FR: "europa", GB: "europa", IT: "europa",
  NO: "europa", SE: "europa", DE: "europa", NL: "europa", PT: "europa", IE: "europa",
  PL: "europa", CH: "europa", AT: "europa", DK: "europa", FI: "europa", GG: "europa",
  GR: "europa", RO: "europa", UA: "europa", IS: "europa", BG: "europa", HU: "europa", RS: "europa", MD: "europa", SI: "europa",
  LT: "europa", LV: "europa", ME: "europa", HR: "europa", LI: "europa", MC: "europa", SM: "europa",
  AL: "europa", AD: "europa", BY: "europa", BA: "europa", SK: "europa", EE: "europa", LU: "europa", MK: "europa", MT: "europa",
  // Asia (incluye Rusia/Eurasia)
  RU: "asia", IN: "asia", NP: "asia", PK: "asia", PH: "asia", JP: "asia", CN: "asia", KR: "asia", ID: "asia",
  TH: "asia", SU: "asia", KZ: "asia", AF: "asia", VN: "asia", MY: "asia", KP: "asia", TW: "asia", LA: "asia",
  MM: "asia", BN: "asia", HK: "asia", UZ: "asia", BD: "asia", GE: "asia", MN: "asia", KH: "asia", BT: "asia", LK: "asia", MV: "asia",
  AM: "asia", AZ: "asia", KG: "asia", SG: "asia", TJ: "asia", TM: "asia",
  // Medio Oriente
  IR: "medio-oriente", TR: "medio-oriente", IL: "medio-oriente", SA: "medio-oriente",
  AE: "medio-oriente", EG: "medio-oriente", IQ: "medio-oriente", OM: "medio-oriente", YE: "medio-oriente",
  KW: "medio-oriente",
  SY: "medio-oriente",
  LB: "medio-oriente",
  CY: "medio-oriente",
  BH: "medio-oriente", QA: "medio-oriente", JO: "medio-oriente",
  // Oceanía
  AU: "oceania", NZ: "oceania", PG: "oceania", FJ: "oceania", PF: "oceania", GU: "oceania", KI: "oceania", FM: "oceania", SB: "oceania", PW: "oceania",
  WS: "oceania", TO: "oceania", TV: "oceania", VU: "oceania", MH: "oceania", NC: "oceania", AS: "oceania", MP: "oceania", NF: "oceania", CX: "oceania", CC: "oceania",
  // África
  DZ: "africa", DJ: "africa", AO: "africa", CD: "africa", CG: "africa", SD: "africa", TN: "africa", ZW: "africa", ZA: "africa",
  NG: "africa", NE: "africa", GH: "africa", GQ: "africa", KE: "africa", ET: "africa", MA: "africa", LY: "africa", BF: "africa",
  SL: "africa", ZM: "africa", NA: "africa", SN: "africa", CM: "africa", TD: "africa", TG: "africa", ML: "africa", MR: "africa",
  GM: "africa", GW: "africa", CV: "africa", TZ: "africa", MG: "africa", SO: "africa", RW: "africa", CI: "africa", MZ: "africa",
  GN: "africa", BW: "africa", ST: "africa", LR: "africa", CF: "africa", GA: "africa", BJ: "africa", KM: "africa", RE: "africa",
  UG: "africa", LS: "africa", ER: "africa", BI: "africa", SZ: "africa", MW: "africa", MU: "africa", SC: "africa", SS: "africa",
};

/** Región de un código ISO de país (o undefined si no está mapeado). */
export function regionOf(country: string): Region | undefined {
  return COUNTRY_REGION[country];
}

/** Decodifica una bandera emoji (dos indicadores regionales) a su código ISO. */
export function flagToCountry(flag: string): string {
  const cps = Array.from(flag).map((ch) => ch.codePointAt(0) ?? 0);
  if (cps.length === 2 && cps.every((c) => c >= 0x1f1e6 && c <= 0x1f1ff)) {
    return cps.map((c) => String.fromCharCode(c - 0x1f1e6 + 65)).join("");
  }
  return "";
}
