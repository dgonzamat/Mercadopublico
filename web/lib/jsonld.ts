import { SITE_URL } from "./site";
import { countryEn } from "./i18n-geo";
import type { UAPCase, Post, Researcher } from "./types";
import { STATS } from "./siteStats";
import { caseShareImage } from "./caseVisuals";

/**
 * Schema.org JSON-LD helpers.
 *
 * Injected as <script type="application/ld+json"> in the layout (site-wide)
 * and per case page. Enables Google rich snippets (article cards,
 * knowledge-graph entity recognition) and helps the corpus be legible to
 * LLM crawlers as structured data, not just prose.
 *
 * Cases are emitted as `Article` (editorial content about a historical
 * event), NOT as `Event` — `Event` triggers Google's commercial-event
 * validator that demands `organizer`, `performer`, `offers`, none of which
 * apply to a historical case.
 */

/**
 * Serializa un objeto JSON-LD para inyectarlo en <script type="application/ld+json">.
 * Escapa `<` como secuencia unicode (\\u003c): si algún campo del corpus llegara a contener
 * "</script>" o "<!--", no puede cerrar el tag ni abrir comentario HTML
 * (el JSON resultante sigue siendo válido). Usar SIEMPRE este helper en vez
 * de JSON.stringify directo dentro de dangerouslySetInnerHTML.
 */
export function serializeJsonLd(obj: unknown): string {
  return JSON.stringify(obj).replace(/</g, "\\u003c");
}

/**
 * BreadcrumbList para las páginas de detalle. Refleja el componente
 * <Breadcrumb> visible; los labels van en español (idioma base del sitio).
 * El último ítem (página actual) se incluye sin `item` propio — Google lo
 * acepta y evita duplicar la URL canónica.
 */
export function breadcrumbJsonLd(
  items: { href?: string; label: string }[],
) {
  return {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: items.map((it, i) => ({
      "@type": "ListItem",
      position: i + 1,
      name: it.label,
      ...(it.href ? { item: `${SITE_URL}${it.href}` } : {}),
    })),
  };
}

export function websiteJsonLd() {
  return {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "@id": `${SITE_URL}/#website`,
    name: "UAP Codex",
    // Variantes por las que la gente BUSCA de verdad, no un eslogan: en Search
    // Console `uapcodex` (una palabra) sale en posición 3,7 y `uap codex` (dos)
    // en 6,2 — con espacio, Google la lee en parte como consulta genérica sobre
    // UAP en vez de como marca. `alternateName` ayuda a unir ambas formas.
    alternateName: ["UAPCodex", "uapcodex", "UAP Codex"],
    url: SITE_URL,
    // En inglés: es el idioma primario del sitio desde jul 2026.
    description: `${STATS.years} years of institutionally documented UAP phenomena. ${STATS.cases} cases across ${STATS.countries} countries, with a comparable probability model (MECE).`,
    inLanguage: ["en", "es"],
    publisher: {
      "@type": "Organization",
      "@id": `${SITE_URL}/#org`,
      name: "UAP Codex",
      url: SITE_URL,
      // Señal principal para que Google consolide la ENTIDAD de marca en vez de
      // tratar "uap codex" como dos palabras sueltas. Perfiles verificados en
      // el footer del sitio (Pinterest es además la fuente #1 de tráfico real).
      sameAs: [
        "https://www.instagram.com/uapcodex2026",
        "https://www.pinterest.com/uapcodex2026",
      ],
    },
  };
}

/**
 * `locale` es OBLIGATORIO en los helpers que emiten texto del corpus.
 *
 * El corpus es bilingüe y sus campos vienen en pares (`name`/`name_en`,
 * `summary`/`summary_en`, `bio_short`/`bio_short_en`), pero estos helpers los
 * consumían CRUDOS — así que la ruta raíz, que es la INGLESA, publicaba
 * `headline` y `description` en español a los rich results, y su `url`/`@id`
 * apuntaban siempre a la variante EN aunque el consumidor fuera `/es`. Es el
 * mismo anti-pattern de «campo con par bilingüe consumido crudo» que ya se
 * corrigió en el render y en `generateMetadata`; los datos estructurados eran
 * la tercera superficie y nadie la miraba (jul 2026).
 *
 * Al ser un parámetro requerido, `tsc` fuerza que toda call-site lo threadee —
 * misma red de completitud que usa el threading de `<T locale>`.
 */
export type JsonLdLocale = "es" | "en";

/** Prefijo de ruta del espejo: `/es` en español, raíz en inglés. */
const localePrefix = (locale: JsonLdLocale) => (locale === "es" ? "/es" : "");

export function caseJsonLd(
  c: UAPCase,
  locale: JsonLdLocale,
  dates?: { created: string; modified: string },
) {
  // Los críptidos viven en su propia sección (25 nov 2026).
  const section = c.category === "cryptid" ? "cryptids" : "cases";
  const url = `${SITE_URL}${localePrefix(locale)}/${section}/${c.id}/`;
  const place =
    locale === "es" ? c.location.place : c.location.place_en ?? c.location.place;
  // Fechas del artículo, no del suceso: alta y última modificación de la
  // ficha según git (scripts/lib/seo-data.mjs). Antes la publicación era el
  // 1 de enero del año del caso y la modificación, el día del build en todas
  // las fichas a la vez. Sin historia de git (clon superficial) se omiten.
  // Las pasa la página (`caseDates`, lib/seoData.ts): este módulo llega al
  // navegador vía BreadcrumbJsonLd y no importa datos del build.
  // La imagen propia de la ficha si la tiene; si no, la genérica del sitio.
  const share = caseShareImage(c, locale)?.url;
  const image = [share ? (share.startsWith("/") ? `${SITE_URL}${share}` : share) : `${SITE_URL}/og.png`];
  return {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "Article",
        "@id": `${url}#article`,
        headline: locale === "es" ? c.name : c.name_en ?? c.name,
        description: locale === "es" ? c.summary : c.summary_en ?? c.summary,
        articleSection: section === "cryptids" ? "Cryptid files" : "UAP institutional cases",
        // Cada URL sirve un solo idioma (la inglesa cae al español sin traducción).
        inLanguage: locale === "en" && !c.whatHappened_en ? "es" : locale,
        url,
        ...(dates ? { datePublished: dates.created, dateModified: dates.modified } : {}),
        image,
        author: {
          "@type": "Organization",
          "@id": `${SITE_URL}/#org`,
          name: "UAP Codex",
          url: SITE_URL,
        },
        publisher: { "@id": `${SITE_URL}/#org` },
        isPartOf: { "@id": `${SITE_URL}/#website` },
        contentLocation: {
          "@type": "Place",
          name:
            place ||
            (locale === "es" ? c.country_name : countryEn(c.country_name)),
          address: {
            "@type": "PostalAddress",
            // Los códigos propios (XA, XN…; ver lib/regions.ts) no son ISO: va el nombre.
            addressCountry: /^X[A-JL-Z]$/.test(c.country)
              ? (locale === "es" ? c.country_name : countryEn(c.country_name)).split(" (")[0]
              : c.country,
            addressLocality: place || undefined,
          },
          // Sin coordenadas si el lugar no se reveló o no está en la Tierra:
          // las de la ficha son un relleno y afirmarían un lugar.
          ...(c.location.precision === "none"
            ? {}
            : {
                geo: {
                  "@type": "GeoCoordinates",
                  latitude: c.location.lat,
                  longitude: c.location.lng,
                },
              }),
        },
        ...(c.sources && c.sources.length > 0
          ? {
              citation: c.sources.map((s) => ({
                "@type": "CreativeWork",
                // Tercera superficie del par bilingüe: Google publica este
                // nombre en los rich results, así que la ruta inglesa no puede
                // emitir el español. Los 81 `name_en` migrados desde el viejo
                // `sources_en` llegaban al render pero no aquí. (sep 2026)
                name: locale === "es" ? s.name : (s.name_en ?? s.name),
                ...(s.url ? { url: s.url } : {}),
              })),
            }
          : {}),
      },
    ],
  };
}

export function postJsonLd(p: Post, locale: JsonLdLocale) {
  const url = `${SITE_URL}${localePrefix(locale)}/blog/${p.id}/`;
  return {
    "@context": "https://schema.org",
    "@type": "BlogPosting",
    "@id": `${url}#post`,
    headline: locale === "es" ? p.title : p.title_en ?? p.title,
    description: locale === "es" ? p.summary : p.summary_en ?? p.summary,
    inLanguage: locale === "en" && !p.body_en ? "es" : locale,
    url,
    datePublished: p.date,
    dateModified: p.date,
    image: [`${SITE_URL}/og.png`],
    ...(p.tags && p.tags.length > 0 ? { keywords: p.tags.join(", ") } : {}),
    author: {
      "@type": "Organization",
      "@id": `${SITE_URL}/#org`,
      name: "UAP Codex",
      url: SITE_URL,
    },
    publisher: { "@id": `${SITE_URL}/#org` },
    isPartOf: { "@id": `${SITE_URL}/#website` },
    mainEntityOfPage: { "@type": "WebPage", "@id": url },
  };
}

export function researcherJsonLd(r: Researcher, locale: JsonLdLocale) {
  const url = `${SITE_URL}${localePrefix(locale)}/researchers/${r.id}/`;
  return {
    "@context": "https://schema.org",
    "@type": "Person",
    "@id": `${url}#person`,
    // `name` es un nombre propio: no se traduce (0/91 tienen `name_en`).
    name: r.name,
    description:
      locale === "es" ? r.bio_short : r.bio_short_en ?? r.bio_short,
    url,
    ...(r.photo ? { image: r.photo } : {}),
    ...(r.credentials
      ? { jobTitle: locale === "es" ? r.credentials : r.credentials_en ?? r.credentials }
      : {}),
    ...(r.born ? { birthDate: String(r.born) } : {}),
    ...(r.death ? { deathDate: String(r.death) } : {}),
    subjectOf: { "@id": `${SITE_URL}/#website` },
  };
}

/**
 * Dataset para el corpus completo (emitido en /cases/, la página canónica del
 * archivo). Complementa al CollectionPage: `Dataset` es el schema.org que
 * habilita elegibilidad en **Google Dataset Search** —un canal de descubrimiento
 * aparte del índice web, natural para un corpus de investigación—. Describe la
 * cobertura temporal/geográfica, la técnica de medición (juicio analítico
 * estructurado + modelo MECE) y las variables por caso, y expone una
 * distribución machine-readable real (`search-index.json`, desplegado y estable).
 * `@id` estable para que Google lo dedupe entre /cases/ y su espejo /es/cases/.
 * Se omite `license` a propósito: el corpus no declara una licencia de datos de
 * sitio (solo licencias por-imagen), y no se inventa una.
 */
export function corpusDatasetJsonLd() {
  return {
    "@context": "https://schema.org",
    "@type": "Dataset",
    "@id": `${SITE_URL}/cases/#dataset`,
    name: `UAP Codex — Institutional UAP case corpus (${STATS.startYear}–${STATS.endYear})`,
    description: `A structured corpus of ${STATS.cases} institutional UAP cases across ${STATS.countries} countries (${STATS.startYear}–${STATS.endYear}), each with an evidence tier and a comparable per-case probability distribution over six mutually exclusive, exhaustive narratives (MECE model).`,
    url: `${SITE_URL}/cases/`,
    isPartOf: { "@id": `${SITE_URL}/#website` },
    inLanguage: ["en", "es"],
    keywords: [
      "UAP",
      "UFO",
      "unidentified anomalous phenomena",
      "institutional cases",
      "declassified documents",
      "MECE probability",
      "evidence tier",
    ],
    creator: { "@id": `${SITE_URL}/#org` },
    temporalCoverage: `${STATS.startYear}/${STATS.endYear}`,
    measurementTechnique:
      "Structured analytic judgment (ICD-203); comparable MECE probability model",
    variableMeasured: [
      {
        "@type": "PropertyValue",
        name: "tier",
        description: "Evidence tier (S/A/B) by strength of institutional documentation",
      },
      {
        "@type": "PropertyValue",
        name: "probability",
        description: "Per-case heterogeneity probability (0–100)",
      },
      {
        "@type": "PropertyValue",
        name: "posterior",
        description: "MECE distribution over six mutually exclusive narratives, summing to 1",
      },
      {
        "@type": "PropertyValue",
        name: "country",
        description: "ISO country code of the incident location",
      },
      {
        "@type": "PropertyValue",
        name: "year_start",
        description: "Year the incident began",
      },
    ],
    distribution: {
      "@type": "DataDownload",
      encodingFormat: "application/json",
      contentUrl: `${SITE_URL}/search-index.json`,
    },
  };
}

/**
 * CollectionPage + ItemList para el índice /cases/. Anuncia la colección
 * completa como lista ordenada de casos (nombre + URL) — para rich results de
 * colección y para que crawlers/LLM lean el corpus como un conjunto
 * estructurado, no solo una página de enlaces. Ligado al WebSite vía isPartOf.
 */
export function casesCollectionJsonLd(
  cases: UAPCase[],
  locale: JsonLdLocale,
) {
  const base = `${SITE_URL}${localePrefix(locale)}/cases/`;
  return {
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    "@id": `${base}#collection`,
    name:
      locale === "es" ? "Casos UAP institucionales" : "Institutional UAP cases",
    url: base,
    isPartOf: { "@id": `${SITE_URL}/#website` },
    inLanguage: ["es", "en"],
    mainEntity: {
      "@type": "ItemList",
      numberOfItems: cases.length,
      itemListOrder: "https://schema.org/ItemListOrderAscending",
      itemListElement: cases.map((c, i) => ({
        "@type": "ListItem",
        position: i + 1,
        url: `${base}${c.id}/`,
        name: locale === "es" ? c.name : c.name_en ?? c.name,
      })),
    },
  };
}
