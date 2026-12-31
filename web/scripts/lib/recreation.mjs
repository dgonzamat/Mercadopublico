// Imágenes hechas por UAP Codex que abren una ficha sin material real: el dibujo
// `<id>-esquema.png` y, desde el 31 dic 2026 (decisión del dueño), la recreación en
// grafito `<id>-recreacion.webp`. Ninguna es un registro del suceso, así que no
// cuentan como visual del caso (E21, E63). La recreación sale casi siempre de una
// foto ajena: sin rótulo se leería como prueba, y sin crédito ni licencia
// incumpliría la de esa foto. Prueba en tests/recreation.test.mjs.
export const isRecreation = (d) => /-recreacion\./i.test(d?.src || "");
export const isDrawing = (d) => /-esquema\.(png|jpe?g)$/i.test(d?.src || "") || isRecreation(d);

/** Tope por imagen: las 199 fichas con dibujo tienen que caber en lo que queda de Pages (E38). */
export const MAX_RECREATION_KB = 130;

// Licencias que admiten una obra derivada en un sitio público. NC y ND quedan fuera.
const FREE = /^(CC0\b|CC BY(-SA)? \d\.\d|Dominio público)/;
const COMMONS_FILE = /^https:\/\/commons\.wikimedia\.org\/wiki\/File:\S+$/;

/** Lo que falla en las recreaciones de una ficha o un perfil. */
export function recreationFindings(id, documents) {
  const docs = Array.isArray(documents) ? documents : [];
  const recs = docs.filter(isRecreation);
  if (!recs.length) return [];
  const out = [];
  if (recs.length > 1) out.push("más de una recreación");
  if (docs.some((d) => isDrawing(d) && !isRecreation(d))) out.push("conserva el dibujo -esquema.png: la recreación lo reemplaza");
  for (const d of recs) {
    if (d.src !== `/pursue/${id}-recreacion.webp`) out.push(`src debe ser /pursue/${id}-recreacion.webp`);
    if (d.src_en !== undefined) out.push("sin src_en: la imagen no lleva texto");
    if (d.type !== "image" || d.role !== "contexto") out.push("va con type image y role contexto (no registra el suceso)");
    if (!/^Recreación · \S/.test(d.title || "")) out.push("title debe empezar con «Recreación · »");
    if (!/^Recreation · \S/.test(d.title_en || "")) out.push("title_en debe empezar con «Recreation · »");
    if (!/UAP Codex/.test(d.source || "") || !/UAP Codex/.test(d.source_en || "")) out.push("source y source_en deben decir que el dibujo es de UAP Codex");
    // Con foto de base ajena, los tres datos van juntos; sin ella, ninguno.
    const base = d.license !== undefined || d.fallbackUrl !== undefined || /\bfoto|Commons/i.test(d.source || "");
    if (!base) continue;
    if (!/a partir de una \w+ de \S.*, Wikimedia Commons/.test(d.source || "") || !/based on an? .+, Wikimedia Commons/.test(d.source_en || "")) out.push("source y source_en deben decir de qué foto sale y de quién es («a partir de una foto de <autor>, Wikimedia Commons»)");
    if (!FREE.test(d.license || "")) out.push(`license no admite una obra derivada o falta: «${d.license ?? ""}» (CC0, dominio público, CC BY o CC BY-SA)`);
    if (!COMMONS_FILE.test(d.fallbackUrl || "")) out.push("fallbackUrl debe ser la página File: de la foto de base en Commons");
  }
  return out;
}
