/**
 * Helpers compartidos del módulo /visitantes (formato de país y fecha).
 * Sin estado ni red — solo formateo, reutilizable por la tabla, el panel y el mapa.
 */

/** Código ISO-2 → emoji de bandera (indicadores regionales). */
export function flagEmoji(cc: string): string {
  if (!/^[A-Z]{2}$/.test(cc)) return "🏳️";
  const BASE = 0x1f1e6; // 🇦
  return String.fromCodePoint(
    BASE + cc.charCodeAt(0) - 65,
    BASE + cc.charCodeAt(1) - 65,
  );
}

/**
 * Número formateado según el idioma activo (no el del navegador). es-ES usa
 * "1.000"; en-US usa "1,000". Pensado para envolver en <T es={..} en={..}/>
 * y que el separador de miles siga al toggle de idioma, no al locale del SO.
 */
export function fmtNum(
  n: number,
  locale: "es" | "en",
  opts?: Intl.NumberFormatOptions,
): string {
  return n.toLocaleString(locale === "es" ? "es-ES" : "en-US", opts);
}

const NAME_ES = new Intl.DisplayNames(["es"], { type: "region" });
const NAME_EN = new Intl.DisplayNames(["en"], { type: "region" });

/** Código ISO-2 → nombre del país en es/en. "XX"/desconocido → fallback. */
export function countryName(cc: string, locale: "es" | "en"): string {
  const fallback = locale === "es" ? "Desconocido" : "Unknown";
  if (cc === "XX" || !/^[A-Z]{2}$/.test(cc)) return fallback;
  const dn = locale === "es" ? NAME_ES : NAME_EN;
  try {
    return dn.of(cc) || cc;
  } catch {
    return cc;
  }
}

const SECTION_LABEL: Record<string, { es: string; en: string }> = {
  "": { es: "Inicio", en: "Home" },
  cases: { es: "Casos", en: "Cases" },
  cryptids: { es: "Críptidos", en: "Cryptids" },
  probabilidades: { es: "Probabilidades", en: "Probabilities" },
  atlas: { es: "Atlas", en: "Atlas" },
  researchers: { es: "Actores", en: "Actors" },
  frameworks: { es: "Marcos teóricos", en: "Frameworks" },
  about: { es: "Metodología", en: "Methodology" },
  resumen: { es: "Resumen", en: "Summary" },
  visitantes: { es: "Visitantes", en: "Visitors" },
  blog: { es: "Blog", en: "Blog" },
  releases: { es: "Entregas", en: "Releases" },
  entities: { es: "Entidades", en: "Entities" },
  cobertura: { es: "Cobertura", en: "Coverage" },
  fuentes: { es: "Fuentes", en: "Sources" },
  contact: { es: "Contacto", en: "Contact" },
  laboratorio: { es: "Laboratorio", en: "Data Lab" },
  // Rutas retiradas que siguen en el histórico de visitas.
  patterns: { es: "Patrones", en: "Patterns" },
  posts: { es: "Blog", en: "Blog" },
};

/** Convierte un slug ("rendlesham-1980") en texto legible ("Rendlesham 1980"). */
function prettySlug(slug: string): string {
  const s = decodeURIComponent(slug).replace(/-/g, " ").trim();
  return s.replace(/\b\w/g, (c) => c.toUpperCase());
}

/** Suma cada página con su espejo español (/es/x + /x), de mayor a menor. */
export function mergeMirrors(rows: { path: string; count: number }[]): { path: string; count: number }[] {
  const sum = new Map<string, number>();
  for (const r of rows) {
    const path = r.path.replace(/^\/es(?=\/|$)/, "") || "/";
    sum.set(path, (sum.get(path) ?? 0) + r.count);
  }
  return [...sum].map(([path, count]) => ({ path, count })).sort((a, b) => b.count - a.count);
}

/**
 * Ruta → etiqueta legible en es/en. "/" → Inicio; "/cases" → Casos;
 * "/cases/rendlesham-1980" → "Rendlesham 1980". Rutas desconocidas caen al
 * propio path.
 */
export function pageLabel(path: string, locale: "es" | "en"): string {
  const clean = path.split("?")[0].split("#")[0];
  const parts = clean.split("/").filter(Boolean); // ["cases","slug"]
  const section = SECTION_LABEL[parts[0] ?? ""];
  if (!section) return clean || "/";
  return parts.length <= 1 ? section[locale] : prettySlug(parts.slice(1).join("/"));
}

/** Día (YYYY-MM-DD) → "25 jun" en es/en, fijado a UTC para no desfasar. */
export function fmtDay(day: string, locale: string): string {
  try {
    return new Date(`${day}T00:00:00Z`).toLocaleDateString(locale, {
      day: "2-digit",
      month: "short",
      timeZone: "UTC",
    });
  } catch {
    return day;
  }
}

/** Tramo de días: "25 dic – 26 dic", o un solo día si coinciden. */
export function dayRange(from: string, to: string, locale: "es" | "en"): string {
  return from === to ? fmtDay(from, locale) : `${fmtDay(from, locale)} – ${fmtDay(to, locale)}`;
}

/** Fecha + hora en formato 12h (AM/PM), en la zona horaria del visitante. */
export function fmtDateTime(iso: string, locale: string): string {
  try {
    return new Date(iso).toLocaleString(locale, {
      day: "2-digit",
      month: "short",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
      hour12: true,
    });
  } catch {
    return iso;
  }
}
