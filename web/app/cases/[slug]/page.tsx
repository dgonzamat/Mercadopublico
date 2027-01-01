import { LocaleLink } from "@/components/LocaleLink";
import { fitTitle, metaDescription } from "@/lib/seo";
import { PrevNext } from "@/components/PrevNext";
import { notFound } from "next/navigation";
import { cases, cryptids, getEntityMorphology, getResearcher } from "@/lib/data";
import { CATEGORY_META, DOC_TIER_META, TIER_META } from "@/lib/ui";
import { posteriorFor } from "@/lib/meceModel";
import { PROSAIC_CLASSES, prosaicKey, objectDetailDef, shortLabel } from "@/lib/meceClasses";
import { CasePosterior } from "@/components/MeceChart";
import { CryptidPosterior } from "@/components/CryptidPosterior";
import { T } from "@/components/T";
import { countryEn } from "@/lib/i18n-geo";
import { Breadcrumb } from "@/components/Breadcrumb";
import { ShareButton } from "@/components/ShareButton";
import { ResearcherAvatar } from "@/components/ResearcherAvatar";
import { researchersForCase } from "@/lib/researcherCases";
import { DocumentsViewer, LeadImage } from "@/components/DocumentsViewer";
import { RegionMap } from "@/components/RegionMap";
import { caseShareImage, caseVisuals, withCaseLeadImage, withLeadImage } from "@/lib/caseVisuals";
import { caseDates } from "@/lib/seoData";
import { splitLead } from "@/lib/splitLead";
import { Eyebrow, H1, Caption } from "@/lib/typography";
import { creatureOf, groupOf } from "@/lib/cryptidTaxonomy";
import { caseJsonLd, serializeJsonLd } from "@/lib/jsonld";
import { BreadcrumbJsonLd } from "@/components/BreadcrumbJsonLd";
import { linkCaseRefs } from "@/lib/caseRefs";
import { CASE_ALIASES, CRYPTID_ALIASES, aliasCanonical, aliasHref } from "@/lib/caseAliases";

export function generateStaticParams() {
  return [...cases.map((c) => c.id), ...Object.keys(CASE_ALIASES)].map((slug) => ({ slug }));
}

// Mapa slug → nombre para el title/aria-label de las referencias cruzadas
// "[[slug]]" que linkCaseRefs enlaza en la prosa. Se construye una vez a nivel de
// módulo desde el corpus ya importado (server component), así el helper se
// mantiene data-free y sin coste por render.
// Los críptidos (colección aparte, 25 nov 2026) comparten el detalle: un
// [[slug]] puede apuntar a una ficha de cualquiera de las dos, y la de un
// críptido enlaza a /cryptids/.
const ALL_ENTRIES = [...cases, ...cryptids];
const CRYPTID_IDS: ReadonlySet<string> = new Set(cryptids.map((c) => c.id));
const hrefFor = (id: string) => `/${CRYPTID_IDS.has(id) ? "cryptids" : "cases"}/${id}`;
const NAME_BY_SLUG_ES = new Map(ALL_ENTRIES.map((c) => [c.id, c.name]));
const NAME_BY_SLUG_EN = new Map(ALL_ENTRIES.map((c) => [c.id, c.name_en ?? c.name]));
// Alias de fichas retiradas que hoy llevan a un perfil o a una entrega: sin su
// nombre en el mapa, el enlace se pintaba como un «↗» suelto con el slug crudo de
// título (once enlaces en nov 2026). Se nombran con el destino.
for (const [slug, target] of Object.entries(CASE_ALIASES)) {
  if (!target.startsWith("/")) continue;
  const person = target.match(/^\/researchers\/([a-z0-9-]+)$/);
  const release = target.match(/^\/releases\/(\d+)$/);
  const name = person ? getResearcher(person[1])?.name : undefined;
  const es = name ?? (release ? `Entrega ${release[1]} de PURSUE` : undefined);
  const en = name ?? (release ? `PURSUE Release ${release[1]}` : undefined);
  if (es && en) {
    NAME_BY_SLUG_ES.set(slug, es);
    NAME_BY_SLUG_EN.set(slug, en);
  }
}
// Un alias que apunta a otra ficha cuenta como cita de esa ficha.
const resolveRef = (slug: string) => {
  const t = CASE_ALIASES[slug];
  return t && !t.startsWith("/") ? t : slug;
};

// Grafo INVERSO de citas: para cada caso, qué otros casos lo citan en su prosa vía
// el markup "[[slug]]" (el mismo que linkCaseRefs enlaza hacia adelante). El grafo
// era unidireccional —ibas de A→B por la cita, pero en B no sabías que A lo cita—;
// esto cierra el bucle. Se construye una vez a nivel de módulo escaneando el corpus
// (server component), sin coste por render.
const CASE_REF = /\[\[([a-z0-9-]+)\]\]/g;
const proseOf = (c: (typeof cases)[number]) =>
  [
    c.summary, c.summary_en, c.whatHappened, c.whatHappened_en,
    c.whyMatters, c.whyMatters_en, ...(c.evidence ?? []), ...(c.evidence_en ?? []),
  ].filter(Boolean).join("\n");
const BACKLINKS = (() => {
  const map = new Map<string, Set<string>>();
  for (const c of ALL_ENTRIES) {
    for (const m of proseOf(c).matchAll(CASE_REF)) {
      const target = resolveRef(m[1]);
      if (target === c.id) continue; // no auto-citas
      if (!map.has(target)) map.set(target, new Set());
      map.get(target)!.add(c.id);
    }
  }
  return map;
})();

export async function generateMetadata(props: { params: Promise<{ slug: string }> }) {
  const params = await props.params;
  const alias = CASE_ALIASES[params.slug];
  if (alias) return { title: "Case moved", alternates: { canonical: aliasCanonical(alias) }, robots: { index: false, follow: true } };
  const c = cases.find((x) => x.id === params.slug);
  if (!c) return { title: "Case not found" };
  const path = `/cases/${c.id}/`;
  // Ruta INGLESA: solo campos _en. Antes usaba `seoDescription`/`seoTitle`, que
  // están en español, y los servía tal cual a la SERP anglófona.
  const description = metaDescription(c.seoDescription_en ?? c.summary_en ?? c.summary);
  // Tarjeta social: la imagen propia del caso (foto, escaneo) lo identifica
  // mejor que la genérica del sitio.
  const share = caseShareImage(c, "en");
  return {
    // `seoTitle_en` (cuando existe) reemplaza el título completo, sin el sufijo
    // "· UAP Codex" del template, para controlar la longitud del snippet y
    // poner las keywords de la query primero. Si no, se usa el name + template.
    title: c.seoTitle_en ? { absolute: c.seoTitle_en } : fitTitle(c.name_en ?? c.name),
    description,
    alternates: {
      canonical: path,
      languages: {
        en: path,
        es: `/es${path}`,
        "x-default": path,
      },
    },
    openGraph: {
      type: "article",
      title: `${c.name_en ?? c.name} — ${c.year_start}${c.year_end ? `–${c.year_end}` : ""}`,
      description,
      url: path,
      locale: "en_US",
      alternateLocale: ["es_ES"],
      images: share ? [share] : [{ url: "/og.png", width: 1200, height: 630 }],
    },
    twitter: {
      card: "summary_large_image",
      title: `${c.name_en ?? c.name} — UAP Codex`,
      description,
      images: [share?.url ?? "/og.png"],
    },
  };
}


export async function CaseDetailPage(
  props: {
    params: Promise<{ slug: string }>;
    locale?: "es" | "en";
    /** Colección: los críptidos reutilizan este detalle desde /cryptids/. */
    collection?: "cases" | "cryptids";
  }
) {
  const params = await props.params;
  const locale = props.locale ?? "en";
  const isCryptidPage = props.collection === "cryptids";
  const pool = isCryptidPage ? cryptids : cases;
  const alias = isCryptidPage ? CRYPTID_ALIASES[params.slug] : CASE_ALIASES[params.slug];
  if (alias) {
    // Ficha fusionada: la ruta relativa conserva el basePath y el prefijo /es.
    return (
      <div className="mx-auto max-w-3xl px-4 py-16">
        <meta httpEquiv="refresh" content={`0; url=${aliasHref(alias)}`} />
        <a href={aliasHref(alias)} className="text-accent underline">
          <T es="Esta ficha se integró en otra página. Ir a la página vigente." en="This entry was folded into another page. Go to the current page." locale={locale} />
        </a>
      </div>
    );
  }
  const c = pool.find((x) => x.id === params.slug);
  if (!c) notFound();

  const caseResearchers = researchersForCase(c.id);
  // Un documento cuelga de lo que respalda: su miga lleva al primer caso que
  // documenta si es uno solo o, si no, al actor que respalda.
  const docParentCase = c.category === "document" && c.relatedCases?.length === 1 ? cases.find((x) => x.id === c.relatedCases?.[0]) : undefined;
  const docParentActor = c.category === "document" && !docParentCase ? caseResearchers[0] : undefined;
  const crumbParent = docParentCase
    ? { href: `/cases/${docParentCase.id}`, es: docParentCase.name.split(" · ")[0], en: (docParentCase.name_en ?? docParentCase.name).split(" · ")[0] }
    : docParentActor
      ? { href: `/researchers/${docParentActor.id}`, es: docParentActor.name, en: docParentActor.name }
      : c.category === "document"
        // Un documento que respalda varios casos y ningún actor no cuelga de
        // ninguno, y la lista de /cases ya no lo incluye: la miga va directa.
        ? null
        : isCryptidPage
          ? { href: "/cryptids", es: "Críptidos", en: "Cryptids" }
          : { href: "/cases", es: "Casos", en: "Cases" };
  // «Anterior / siguiente» recorre solo sucesos (un documento no es un caso) y va
  // por fecha, no por número de registro: el número es el orden de carga y sus
  // vecinos no tenían relación (Nueva Zelanda 1909 entre Brooklyn 1989 y Aztec
  // 1948). Dentro de un mismo año desempata `num`, que ahí ya es indiferente.
  const sortedByDate = pool
    .filter((x) => x.category !== "document")
    .sort((a, b) => a.year_start - b.year_start || a.num - b.num);
  const idx = sortedByDate.findIndex((x) => x.id === c.id);
  const prev = idx > 0 ? sortedByDate[idx - 1] : null;
  const next = idx < sortedByDate.length - 1 ? sortedByDate[idx + 1] : null;

  const year = c.year_end
    ? `${c.year_start}–${c.year_end}`
    : c.year_start.toString();

  const caseEntityForms = (c.entityMorphology ?? [])
    .map((slug) => getEntityMorphology(slug))
    .filter((f): f is NonNullable<typeof f> => f !== undefined);

  // Relacionados por lo que la ficha sí afirma: el mismo objeto concreto, o la
  // misma explicación ordinaria en el mismo país. El país y la época, solos, ya
  // no bastan (nov 2026): en EE. UU. (el país con más casos) «mismo país, misma década» era
  // casi cualquier caso, y repetía lo que ya hace «Navegar por fecha» justo
  // debajo; 95 fichas mostraban solo tarjetas así. Compartir un patrón genérico (8h, 8e) enlazaba Núremberg 1561
  // con Campeche 2004; ya no cuenta. Tampoco la clase amplia sola con la época
  // (nov 2026): «aeronave» o «fraude» en la misma década unía casos que el
  // lector no ve como afines (Gran Diómedes con Nash-Fortenberry, Ariel con
  // Meng Zhaoguo); quitó 170 enlaces en 67 fichas.
  const myKey = c.mundanoType ? prosaicKey(c.mundanoType, c.misidSubtype) : undefined;
  const byCause = cases
    .filter((x) => x.id !== c.id && x.category !== "document")
    .map((x) => {
      const xKey = x.mundanoType ? prosaicKey(x.mundanoType, x.misidSubtype) : undefined;
      const sameCountry = x.country === c.country;
      const classMatch = Boolean(myKey && xKey === myKey && myKey !== "sin_propuesta");
      const sameObject = classMatch && Boolean(c.objectDetail && x.objectDetail === c.objectDetail);
      // La clase amplia solo cuenta junto al mismo país; el objeto concreto, solo.
      const sameClass = classMatch && sameCountry;
      const nearYear = Math.abs(x.year_start - c.year_start) <= 10;
      return {
        caseData: x,
        cited: false,
        sameClass,
        sameObject,
        sameCountry,
        nearYear,
        score: (sameObject ? 4 : 0) + (sameClass ? 2 : 0) + (sameCountry ? 2 : 0) + (nearYear ? 1 : 0),
      };
    })
    .filter((x) => x.sameObject || x.sameClass)
    .sort((a, b) => b.score - a.score || Math.abs(a.caseData.year_start - c.year_start) - Math.abs(b.caseData.year_start - c.year_start));

  // Los casos que la propia ficha cita en su texto ([[slug]]) van primero: son la
  // relación que eligió el redactor, y la regla por clase y país, sola, ofrecía a
  // quien llega por un video viral (Anchorage 2026) casos del FBI y de drones
  // militares (nov 2026). Los que además citan a éste quedan en «Citado por».
  const citesBack = BACKLINKS.get(c.id) ?? new Set<string>();
  const cited = [...new Set([...proseOf(c).matchAll(CASE_REF)].map((m) => resolveRef(m[1])))]
    .filter((id) => id !== c.id && !citesBack.has(id))
    .map((id) => ALL_ENTRIES.find((x) => x.id === id))
    .filter((x): x is NonNullable<typeof x> => Boolean(x) && x!.category !== "document")
    .map((x) => ({
      caseData: x,
      cited: true,
      sameClass: false,
      sameObject: false,
      sameCountry: x.country === c.country,
      nearYear: Math.abs(x.year_start - c.year_start) <= 10,
      score: 0,
    }));
  const citedIds = new Set(cited.map((x) => x.caseData.id));
  const similar = [...cited, ...byCause.filter((x) => !citedIds.has(x.caseData.id))].slice(0, 4);

  // Backlinks: casos que CITAN a éste en su prosa (grafo inverso de [[slug]]).
  // Distinto de `similar` (heurístico por patrones/país): esto es cita explícita.
  const backlinks = [...(BACKLINKS.get(c.id) ?? [])]
    .map((id) => ALL_ENTRIES.find((x) => x.id === id))
    .filter((x): x is NonNullable<typeof x> => Boolean(x))
    .sort((a, b) => b.year_start - a.year_start);

  // Documentos ↔ casos: un documento declara en `relatedCases` los incidentes de
  // los que es evidencia; la ficha del incidente lo lista en sentido inverso.
  const documentedCases = (c.relatedCases ?? [])
    .map((id) => cases.find((x) => x.id === id))
    .filter((x): x is NonNullable<typeof x> => Boolean(x));
  const supportingDocs = cases.filter(
    (d) => d.category === "document" && d.relatedCases?.includes(c.id),
  );
  const isLinkedDoc = c.category === "document" && documentedCases.length > 0;

  // Para el CTA de un caso SIN expandir: el primer similar que sí lo esté.
  // `similar` ordena por patrones/país, no por contenido, así que su primer
  // elemento puede ser otro caso sin expandir — y un botón que promete «caso
  // similar expandido» llevando a otro callejón sin salida es peor que no
  // ofrecer salida: rompe la confianza en la navegación.
  const similarExpandido = similar.find(
    (s) => Boolean(s.caseData.whatHappened || s.caseData.whyMatters),
  );

  const hasNarrative = Boolean(c.whatHappened || c.whyMatters);
  // En un críptido la primera imagen abre la ficha, bajo el título: en 45 de 69
  // quedaba a más de tres pantallas, después de las fuentes (dic 2026).
  const { lead, ...visuals } = isCryptidPage ? withLeadImage(caseVisuals(c)) : withCaseLeadImage(caseVisuals(c));
  const hasEvidence = Boolean(c.evidence && c.evidence.length > 0);
  const hasSources = Boolean(c.sources && c.sources.length > 0);
  const hasRichContent = hasNarrative || hasEvidence || hasSources;


  const whatHappenedParas = c.whatHappened
    ? c.whatHappened.split("\n\n")
    : [];

  // Antes decía «La noche en cuestión» en todo caso de un solo año, y muchos
  // ocurrieron de día (Kenneth Arnold, Kilimanjaro): el rótulo afirmaba algo
  // falso. Un rótulo neutro vale para todos (oct 2026).
  const whTitle = { es: "Qué pasó", en: "What happened" };

  // whyMatters es prosa multi-párrafo en ~80% del corpus: se divide por \n\n
  // igual que whatHappened. El display font solo aguanta textos cortos; sobre
  // ~800 chars se baja a la tipografía de lectura del cuerpo.
  const whyMattersLong = (c.whyMatters?.length ?? 0) > 800;
  const wmClass = whyMattersLong
    ? "text-lg leading-relaxed text-text md:text-xl"
    : "font-display text-xl leading-snug text-text md:text-2xl";

  // El summary es el LEDE (display prominente), pero ~46% de los casos lo tienen
  // largo y en text-3xl se vuelve un muro que ocupa media primera pantalla. Es el
  // MISMO problema que whyMatters ya resolvía con un guard de longitud — olvidado
  // en el summary, que además se renderiza aún más grande. Dos umbrales (por el
  // idioma más largo, el DOM sirve ES+EN): >800 chars → cuerpo legible (idéntico a
  // whyMattersLong, para el ~10% extremo que ni a text-2xl deja de saturar);
  // 500-800 → un paso menor de display (conserva la voz de lede); corto → display
  // prominente.
  const summaryLen =
    Math.max((c.summary ?? "").length, (c.summary_en ?? "").length);
  const summaryClass =
    summaryLen > 800
      ? "text-lg leading-relaxed text-text md:text-xl"
      : summaryLen > 500
        ? `font-display text-lg leading-snug text-text ${lead && !isCryptidPage ? "" : "md:text-2xl"}`
        : `font-display text-xl leading-snug text-text ${lead && !isCryptidPage ? "" : "md:text-3xl"}`;

  // Los <script> de datos estructurados van fuera del <article>: como primeros
  // hijos recibían el margen de space-y y abrían un hueco de 64 px en móvil.
  return (
    <>
      <script
        type="application/ld+json"
        // Per-case Schema.org Article+Event+Place graph for rich snippets
        // (article cards in SERPs) and knowledge-graph entity linking on
        // the case's geographic location.
        dangerouslySetInnerHTML={{
          __html: serializeJsonLd(caseJsonLd(c, locale, caseDates(c.id))),
        }}
      />
      <BreadcrumbJsonLd
        items={[
          { href: "/", label: locale === "es" ? "Inicio" : "Home" },
          ...(crumbParent ? [{ href: `${crumbParent.href}/`, label: locale === "es" ? crumbParent.es : crumbParent.en }] : []),
          { label: locale === "es" ? c.name : c.name_en ?? c.name },
        ]}
      />
    <article className="mx-auto max-w-3xl space-y-16 py-4 md:space-y-32">
      {/* Ruta y cabecera juntas: con el space-y-32 del artículo quedaban ~130 px
          vacíos entre «Inicio › Casos» y el título (revisiones de diseño, dic 2026). */}
      <div className="space-y-8">
      <div className="flex items-center justify-between gap-4">
        <Breadcrumb
          locale={locale}
          items={[
            { href: "/", es: "Inicio", en: "Home" },
            ...(crumbParent ? [crumbParent] : []),
            // El título ya es el H1 justo debajo: la ruta cierra con el número.
            { es: `nº ${c.num}`, en: `No. ${c.num}` },
          ]}
        />
        <ShareButton title={locale === "es" ? c.name : c.name_en ?? c.name} locale={locale} />
      </div>

      {/* ────────── ZONE A — HERO EDITORIAL ────────── */}
      <header className="space-y-8">
        <div className="grid grid-cols-1 items-baseline gap-x-6 gap-y-4 md:grid-cols-[auto_1fr] md:gap-x-10">
          {/* El número es de caso: un documento no lo muestra. En móvil va en la
              ruta, para que el título use todo el ancho. */}
          <span
            aria-hidden
            className="hidden font-display text-8xl leading-none tabular-nums text-accent md:block"
          >
            {c.category === "document" ? "" : String(c.num).padStart(2, "0")}
          </span>
          <div className="space-y-3">
            <p className="text-sm text-muted">
              {c.flag && <span aria-hidden className="mr-2 tracking-normal">{c.flag}</span>}
              {year}
              <span className="mx-2 text-text/30">·</span>
              {c.location.place ? (
                <T locale={locale}
                  es={c.location.place}
                  en={c.location.place_en ?? c.location.place}
                />
              ) : (
                <T locale={locale} es={c.country_name} en={countryEn(c.country_name)} />
              )}
            </p>
            {isCryptidPage && groupOf(c.cryptid) && (
              <p className="text-sm text-muted">
                <LocaleLink href={`/cryptids#${groupOf(c.cryptid)!.id}`} className="text-accent underline-offset-4 hover:underline">
                  <T locale={locale} es={groupOf(c.cryptid)!.es} en={groupOf(c.cryptid)!.en} />
                </LocaleLink>
                <span className="mx-2 text-text/30">·</span>
                <T locale={locale} es={creatureOf(c.cryptid)!.es} en={creatureOf(c.cryptid)!.en} />
              </p>
            )}
            <H1>
              <span className="sr-only">
                <T locale={locale} es={c.country_name} en={countryEn(c.country_name)} />.
              </span>
              <T locale={locale} es={c.name} en={c.name_en ?? c.name} />
            </H1>
          </div>
        </div>

        {/* En PC la imagen va junto al resumen: encima, lo sacaba de la primera
            pantalla. Un críptido la conserva a todo el ancho, porque es una foto. */}
        <div className={lead && !isCryptidPage ? "grid grid-cols-1 gap-8 md:grid-cols-2" : "space-y-8"}>
        {lead && <LeadImage doc={lead} locale={locale} />}

        {/* Resúmenes de hasta 1.500 caracteres en letra grande empujaban todo
            fuera de la pantalla: se muestra la entrada y el resto se pliega. */}
        {(() => {
          const sum = splitLead(locale === "es" ? c.summary : c.summary_en ?? c.summary, 450);
          return (
            <div className="space-y-3">
              <p className={summaryClass}>{linkCaseRefs(sum.lead, (locale === "es" ? NAME_BY_SLUG_ES : NAME_BY_SLUG_EN), CRYPTID_IDS)}</p>
              {sum.rest && (
                <details className="group">
                  <summary className="cursor-pointer text-sm text-accent">
                    <T locale={locale} es="Seguir leyendo el resumen" en="Read the rest of the summary" />
                  </summary>
                  <p className="mt-2 text-lg leading-relaxed text-text">{linkCaseRefs(sum.rest, (locale === "es" ? NAME_BY_SLUG_ES : NAME_BY_SLUG_EN), CRYPTID_IDS)}</p>
                </details>
              )}
            </div>
          );
        })()}
        </div>

        {/* Una sola línea de cifras: año, lugar y país ya están sobre el título,
            y la categoría solo se dice cuando no es un incidente. El reparto
            completo va una sola vez, en el bloque «Qué fue» de abajo. */}
        <p className="flex flex-wrap items-baseline gap-x-4 gap-y-1 border-y-2 border-text py-3 font-mono text-sm text-text">
          <span>
            Tier <strong className="font-semibold">{c.tier}</strong>
            {!isLinkedDoc && c.category !== "document" && (
              <span className="font-sans text-muted"> · <T locale={locale} es={TIER_META[c.tier].plain} en={TIER_META[c.tier].plain_en} /></span>
            )}
          </span>
          {isLinkedDoc ? (
            <span>
              <T locale={locale}
                es={`Documenta ${documentedCases.length} ${documentedCases.length === 1 ? "caso" : "casos"}`}
                en={`Documents ${documentedCases.length} ${documentedCases.length === 1 ? "case" : "cases"}`}
              />
            </span>
          ) : null}
          {c.category !== "incident" && (
            <span className="text-muted">
              <T locale={locale}
                es={CATEGORY_META[c.category]?.label ?? c.category}
                en={CATEGORY_META[c.category]?.label_en ?? c.category}
              />
            </span>
          )}
          {!isLinkedDoc && (
            <LocaleLink href="/about#tiers" className="ml-auto font-sans text-xs text-accent underline-offset-4 hover:underline">
              <T locale={locale} es="¿Qué significan?" en="What do they mean?" />
            </LocaleLink>
          )}
        </p>
        {!isLinkedDoc && c.category !== "document" && (
          <Caption>
            <T locale={locale} es={`${TIER_META[c.tier].description}.`} en={`${TIER_META[c.tier].description_en}.`} />
          </Caption>
        )}
        {isLinkedDoc && (
        <Caption>
          <T locale={locale}
            es={`${DOC_TIER_META[c.tier].description}. Es evidencia de los casos que documenta, listados abajo.`}
            en={`${DOC_TIER_META[c.tier].description_en}. It is evidence for the cases it documents, listed below.`}
          />
        </Caption>
        )}
        {c.category === "cryptid" && <CryptidPosterior c={c} locale={locale} />}
        {!isLinkedDoc && c.category !== "document" && c.category !== "cryptid" && (
          <section className="space-y-4">
            <Eyebrow>
              <T locale={locale} es="Qué fue" en="What it was" />
            </Eyebrow>
            <CasePosterior posterior={posteriorFor(c)} mundanoType={c.mundanoType} misidSubtype={c.misidSubtype} objectDetail={c.objectDetail} locale={locale} />
            <ClassBasis c={c} locale={locale} />
          </section>
        )}
      </header>
      </div>

      {/* Bloque 4 · la prueba del caso: lo que registró el suceso (vídeo del
          sensor, foto o dibujo del objeto), hasta dos, antes del relato. */}
      <DocumentsViewer
        docs={visuals.top}
        locale={locale}
        heading={{ es: "Registro del suceso", en: "Record of the event" }}
        priority={!lead}
      />

      {/* EN-only disclaimer when no EN narrative available */}
      {hasNarrative && !c.whatHappened_en && locale === "en" && (
        <div lang="en" data-lang="en" className="border-2 border-text bg-panel p-5">
          <p className="text-sm font-semibold text-accent">
            Translation note
          </p>
          <p className="mt-2 text-sm text-text">
            The detailed narrative below is in Spanish. English translation
            pending for this specific case.
          </p>
        </div>
      )}

      {/* ────────── ZONE B — NARRATIVE ────────── */}
      {hasNarrative && (
        <section className="space-y-16">
          {c.whatHappened && (
            <div className="space-y-8">
              <header className="space-y-3 border-b-2 border-text pb-4">
                <h2 className="font-display text-3xl font-medium leading-tight text-text md:text-4xl">
                  <T locale={locale} es={whTitle.es} en={whTitle.en} />
                </h2>
              </header>

              {/* ES paragraphs */}
              {locale === "es" && (
              <div lang="es" data-lang="es" className="space-y-8">
                {whatHappenedParas.map((para, i) => (
                  <div key={i} className="space-y-8">
                    <p
                      className={
                        i === 0
                          ? "text-lg leading-relaxed text-text first-letter:float-left first-letter:mr-3 first-letter:mt-2 first-letter:font-display first-letter:text-7xl first-letter:font-medium first-letter:leading-[0.85] first-letter:text-accent md:text-xl md:first-letter:text-8xl"
                          : "text-lg leading-relaxed text-text md:text-xl"
                      }
                    >
                      {linkCaseRefs(para, NAME_BY_SLUG_ES, CRYPTID_IDS)}
                    </p>
                    {i === 0 && <RegionMap id={c.id} location={c.location} locale={locale} />}
                  </div>
                ))}
              </div>
              )}

              {/* EN paragraphs if available */}
              {locale === "en" && c.whatHappened_en && (
                <div lang="en" data-lang="en" className="space-y-8">
                  {c.whatHappened_en.split("\n\n").map((para, i) => (
                    <div key={i} className="space-y-8">
                    <p
                      className={
                        i === 0
                          ? "text-lg leading-relaxed text-text first-letter:float-left first-letter:mr-3 first-letter:mt-2 first-letter:font-display first-letter:text-7xl first-letter:font-medium first-letter:leading-[0.85] first-letter:text-accent md:text-xl md:first-letter:text-8xl"
                          : "text-lg leading-relaxed text-text md:text-xl"
                      }
                    >
                      {linkCaseRefs(para, NAME_BY_SLUG_EN, CRYPTID_IDS)}
                    </p>
                    {i === 0 && <RegionMap id={c.id} location={c.location} locale={locale} />}
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}

          {/* Sin relato en este idioma, el mapa no tiene primer párrafo al que seguir. */}
          {!(locale === "es" ? c.whatHappened : c.whatHappened && c.whatHappened_en) && (
            <RegionMap id={c.id} location={c.location} locale={locale} />
          )}

          {c.whyMatters && (
            <div className="space-y-8">
              <header className="space-y-3 border-b-2 border-text pb-4">
                <h2 className="font-display text-3xl font-medium leading-tight text-text md:text-4xl">
                  <T locale={locale}
                    es="Por qué importa"
                    en="Why it matters"
                  />
                </h2>
              </header>
              {locale === "es" && (
              <div lang="es" data-lang="es" className="space-y-6">
                {c.whyMatters.split("\n\n").map((para, i) => (
                  <p key={i} className={wmClass}>
                    {linkCaseRefs(para, NAME_BY_SLUG_ES, CRYPTID_IDS)}
                  </p>
                ))}
              </div>
              )}
              {locale === "en" && (
              <div lang="en" data-lang="en" className="space-y-6">
                {(c.whyMatters_en ?? c.whyMatters).split("\n\n").map((para, i) => (
                  <p key={i} className={wmClass}>
                    {linkCaseRefs(para, NAME_BY_SLUG_EN, CRYPTID_IDS)}
                  </p>
                ))}
              </div>
              )}
            </div>
          )}
        </section>
      )}

      {/* ────────── ZONE C — APPARATUS ────────── */}
      <section className="space-y-12 border-t-2 border-text pt-12">
        <header className="space-y-3">
          <h2 className="font-display text-3xl font-medium leading-tight text-text md:text-4xl">
            <T locale={locale} es="Documentos y fuentes" en="Documents and sources" />
          </h2>
        </header>

        {/* Bloque 6 · el papeleo, después del relato: antes iba entre la
            cabecera y el relato y empujaba el primer párrafo a casi 3 pantallas
            en la ficha típica (9,6 en Skinwalker; medido en las 397, oct 2026). */}
        <DocumentsViewer docs={visuals.paper} locale={locale} />

        {(hasEvidence || hasSources) && (
          <div className="grid gap-12 md:grid-cols-2">
            {hasEvidence && (
              <div className="min-w-0 space-y-4">
                <Eyebrow>
                  <T locale={locale} es="Evidencia documentada" en="Documented evidence" />
                </Eyebrow>
                {(() => {
                  // Más de 6 ítems (hasta 15 en algunas fichas) se leían como un
                  // muro: los 5 primeros a la vista, el resto plegado.
                  const renderItem = (item: string, i: number) => (
                    <li
                      key={i}
                      className="grid grid-cols-[2rem_minmax(0,1fr)] gap-3 text-base leading-relaxed text-text [overflow-wrap:anywhere]"
                    >
                      <span
                        aria-hidden
                        className="font-display text-xl tabular-nums leading-none text-accent"
                      >
                        {String(i + 1).padStart(2, "0")}
                      </span>
                      <span>
                        <T locale={locale}
                          es={linkCaseRefs(item, NAME_BY_SLUG_ES, CRYPTID_IDS)}
                          en={linkCaseRefs(c.evidence_en?.[i] ?? item, NAME_BY_SLUG_EN, CRYPTID_IDS)}
                        />
                      </span>
                    </li>
                  );
                  const ev = c.evidence!;
                  const head = ev.length > 6 ? ev.slice(0, 5) : ev;
                  const tail = ev.length > 6 ? ev.slice(5) : [];
                  return (
                    <>
                      <ol className="space-y-3">{head.map((item, i) => renderItem(item, i))}</ol>
                      {tail.length > 0 && (
                        <details className="mt-3">
                          <summary className="cursor-pointer text-sm text-accent">
                            <T locale={locale} es={`Ver ${tail.length} hechos más`} en={`Show ${tail.length} more facts`} />
                          </summary>
                          <ol className="mt-3 space-y-3">{tail.map((item, k) => renderItem(item, k + 5))}</ol>
                        </details>
                      )}
                    </>
                  );
                })()}
              </div>
            )}

            {hasSources && (
              <div className="min-w-0 space-y-4">
                <Eyebrow>
                  <T locale={locale} es="Fuentes" en="Sources" />
                </Eyebrow>
                <ol className="space-y-3">
                  {c.sources!.map((s, i) => (
                    <li
                      key={i}
                      className="grid grid-cols-[2rem_minmax(0,1fr)] gap-3 text-sm leading-relaxed [overflow-wrap:anywhere]"
                    >
                      <span
                        aria-hidden
                        className="font-mono text-xs tabular-nums text-muted"
                      >
                        {String(i + 1).padStart(2, "0")}
                      </span>
                      <span>
                        {s.url ? (
                          <a
                            href={s.url}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="text-text underline decoration-text/30 underline-offset-4 hover:text-accent hover:decoration-accent"
                          >
                            <T locale={locale} es={s.name} en={s.name_en ?? s.name} />{" "}
                            <span aria-hidden>↗</span>
                          </a>
                        ) : (
                          <span className="text-text">
                            <T locale={locale} es={s.name} en={s.name_en ?? s.name} />
                          </span>
                        )}
                        {s.note && (
                          <span className="text-muted">
                            {" "}
                            — <T locale={locale} es={s.note} en={s.note_en ?? s.note} />
                          </span>
                        )}
                      </span>
                    </li>
                  ))}
                </ol>
              </div>
            )}
          </div>
        )}

        {caseEntityForms.length > 0 && (
          <div className="space-y-4">
            <Eyebrow>
              <T locale={locale}
                es={`Fisionomía de la entidad (${caseEntityForms.length})`}
                en={`Entity form (${caseEntityForms.length})`}
              />
            </Eyebrow>
            <div className="flex flex-wrap gap-2">
              {caseEntityForms.map((f) => (
                <LocaleLink
                  key={f.slug}
                  href={`/entities/${f.slug}`}
                  className="inline-flex min-h-[44px] items-center border-2 px-3 py-1.5 text-xs hover:bg-text hover:text-bg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent"
                  style={{ borderColor: f.color }}
                  title={locale === "es" ? f.description : f.description_en ?? f.description}
                >
                  {/* Solo el nombre: el slug interno («gris», «sin-forma») salía al lado
                      y se leía como un rótulo duplicado (auditoría de página, nov 2026). */}
                  <T locale={locale} es={f.name} en={f.name_en} />
                </LocaleLink>
              ))}
            </div>
          </div>
        )}

        {!hasRichContent && (
          <div className="space-y-6 border-l-2 border-accent/40 bg-panel p-6">
            <Caption className="italic">
              <T locale={locale}
                es="Esta ficha todavía no tiene descripción."
                en="This record has no description yet."
              />
            </Caption>
            <div className="flex flex-wrap gap-3">
              <LocaleLink
                href="/cases"
                className="inline-flex min-h-[44px] items-center border-2 border-text bg-bg px-4 py-2 font-mono text-sm text-text transition-colors hover:bg-text hover:text-bg"
              >
                <T locale={locale}
                  es="← Ver todos los casos"
                  en="← See all cases"
                />
              </LocaleLink>
              {similarExpandido && (
                <LocaleLink
                  href={hrefFor(similarExpandido.caseData.id)}
                  className="inline-flex min-h-[44px] items-center border-2 border-accent bg-bg px-4 py-2 font-mono text-sm text-accent transition-colors hover:bg-accent hover:text-bg"
                >
                  <T locale={locale}
                    es={`Caso similar expandido`}
                    en={`Expanded similar case`}
                  />
                </LocaleLink>
              )}
            </div>
          </div>
        )}

        {/* Bloque 7 · contexto: el lugar, el avión, una persona, un monumento.
            Ayuda a situar, pero no es del suceso, así que va al final. */}
        <DocumentsViewer
          docs={visuals.context}
          locale={locale}
          heading={{ es: "Contexto (no son imágenes del suceso)", en: "Context (not images of the event)" }}
        />
      </section>

      {/* ────────── DOCUMENTOS ↔ CASOS ────────── */}
      {(documentedCases.length > 0 || supportingDocs.length > 0) && (
        <section className="space-y-6 border-t-2 border-text pt-12">
          <Eyebrow>
            {documentedCases.length > 0 ? (
              <T locale={locale} es="Casos que documenta" en="Cases it documents" />
            ) : (
              <T locale={locale} es="Documentos que lo respaldan" en="Documents that back it" />
            )}
          </Eyebrow>
          <ul className="grid gap-px bg-text sm:grid-cols-2">
            {(documentedCases.length > 0 ? documentedCases : supportingDocs).map((d) => (
              <li key={d.id} className="flex">
                <LocaleLink
                  href={`/cases/${d.id}`}
                  className="group flex w-full flex-col gap-1 bg-bg p-4 hover:bg-text hover:text-bg"
                >
                  <p className="font-display text-lg font-medium leading-snug text-text group-hover:text-bg">
                    <T locale={locale} es={d.name} en={d.name_en ?? d.name} />
                  </p>
                  <p className="mt-auto font-mono text-xs tabular-nums text-muted group-hover:text-bg/60">
                    {d.category === "document" ? (
                      <T locale={locale} es={`${d.year_start} · Documento · Tier ${d.tier}`} en={`${d.year_start} · Document · Tier ${d.tier}`} />
                    ) : (
                      `${d.year_start} · Tier ${d.tier}`
                    )}
                  </p>
                </LocaleLink>
              </li>
            ))}
          </ul>
        </section>
      )}

      {/* ────────── BACKLINKS (casos que citan a éste) ────────── */}
      {backlinks.length > 0 && (
        <section className="space-y-6 border-t-2 border-text pt-12">
          <Eyebrow>
            <T locale={locale}
              es={`Citado por ${backlinks.length} ${backlinks.length === 1 ? "caso" : "casos"}`}
              en={`Referenced by ${backlinks.length} ${backlinks.length === 1 ? "case" : "cases"}`}
            />
          </Eyebrow>
          <ul className="grid gap-px bg-text sm:grid-cols-2">
            {backlinks.map((b) => (
              <li key={b.id} className="flex">
                <LocaleLink
                  href={hrefFor(b.id)}
                  className="group flex w-full flex-col gap-1 bg-bg p-4 hover:bg-text hover:text-bg"
                >
                  <p className="font-display text-lg font-medium leading-snug text-text group-hover:text-bg">
                    <T locale={locale} es={b.name} en={b.name_en ?? b.name} />
                  </p>
                  <p className="mt-auto font-mono text-xs tabular-nums text-muted group-hover:text-bg/60">
                    {b.year_start} · Tier {b.tier}
                  </p>
                </LocaleLink>
              </li>
            ))}
          </ul>
        </section>
      )}

      {/* ────────── RELATED + NEXT CASE ────────── */}
      {similar.length > 0 && (
        <section className="space-y-6 border-t-2 border-text pt-12">
          <Eyebrow>
            <T locale={locale} es="Casos relacionados" en="Related cases" />
          </Eyebrow>
          <p className="-mt-3 text-sm text-muted">
            {similar.some((s) => s.cited) ? (
              <T locale={locale}
                es="Casos que este caso cita y casos con la misma causa probable."
                en="Cases this case cites and cases with the same likely cause."
              />
            ) : (
              <T locale={locale}
                es="Casos con la misma causa probable."
                en="Cases with the same likely cause."
              />
            )}
          </p>
          <div className="grid gap-px border-y-2 border-text bg-text sm:grid-cols-2">
            {similar.map((s) => {
              // La razón nombra lo que se comparte (la causa, no solo «mismo objeto»):
              // «mismo objeto» sobre «contagio colectivo» no era un objeto y no se entendía.
              const myClass = myKey ? PROSAIC_CLASSES.find((k) => k.key === myKey) : undefined;
              const myDetail = myKey ? objectDetailDef(myKey, c.objectDetail) : undefined;
              // El objeto concreto solo si lo comparten; si solo comparten la clase
              // (astronómico), nombrar «meteoro» sería falso para un planeta.
              const causeFor = (lang: "es" | "en") =>
                s.cited
                  ? (lang === "es" ? "Citado en este caso" : "Cited in this case")
                  : s.sameObject && myDetail
                  ? shortLabel(lang === "es" ? myDetail.label : myDetail.labelEn)
                  : myClass ? (lang === "es" ? myClass.label : myClass.labelEn) : "";
              // El subtítulo ya dice «misma causa probable»: la tarjeta solo la nombra.
              const reasonFor = (lang: "es" | "en") =>
                [
                  causeFor(lang) || null,
                  s.sameCountry ? (lang === "es" ? "Mismo país" : "Same country") : null,
                  s.nearYear ? (lang === "es" ? "Dentro de 10 años" : "Within 10 years") : null,
                ]
                  .filter(Boolean)
                  .join(" · ");
              return (
                <LocaleLink
                  key={s.caseData.id}
                  href={hrefFor(s.caseData.id)}
                  className="group flex flex-col gap-2 bg-bg p-5 hover:bg-text hover:text-bg"
                >
                  <p className="text-xs text-muted group-hover:text-bg/60">
                    <T locale={locale} es={reasonFor("es")} en={reasonFor("en")} />
                  </p>
                  <p className="font-display text-xl font-medium leading-tight text-text group-hover:text-bg">
                    <T locale={locale}
                      es={s.caseData.name}
                      en={s.caseData.name_en ?? s.caseData.name}
                    />
                  </p>
                  <p className="mt-auto font-mono text-xs tabular-nums text-muted group-hover:text-bg/60">
                    {s.caseData.year_start} · Tier {s.caseData.tier}
                  </p>
                </LocaleLink>
              );
            })}
          </div>
        </section>
      )}

      {/* ────────── INVESTIGADORES ASOCIADOS ────────── */}
      {caseResearchers.length > 0 && (
        <section className="space-y-4 border-t-2 border-text pt-12">
          <Eyebrow>
            <T locale={locale}
              es={`Actores asociados (${caseResearchers.length})`}
              en={`Associated actors (${caseResearchers.length})`}
            />
          </Eyebrow>
          {/* Columnas minmax(0,1fr): sin ellas una etiqueta larga ensanchaba la tarjeta
              más allá de la pantalla y el truncate no actuaba (auditoría, nov 2026). */}
          <div className="grid grid-cols-[minmax(0,1fr)] gap-3 sm:grid-cols-[repeat(2,minmax(0,1fr))]">
            {caseResearchers.map((r) => (
              <LocaleLink
                key={r.id}
                href={`/researchers/${r.id}`}
                className="flex min-w-0 items-center gap-3 border border-border bg-panel p-3 transition hover:border-accent/50"
              >
                <ResearcherAvatar researcher={r} size="sm" />
                <span className="min-w-0 flex-1">
                  <span className="block truncate text-sm font-medium text-text">
                    {r.name}
                  </span>
                  <span className="block truncate text-xs text-muted">
                    <T locale={locale} es={r.section_label} en={r.section_label_en} />
                  </span>
                </span>
              </LocaleLink>
            ))}
          </div>
        </section>
      )}

      <p className="text-sm text-muted">
        <LocaleLink href="/about#autoria" className="text-accent underline-offset-4 hover:underline">
          <T locale={locale} es="Quién hace estas fichas y cómo" en="Who makes these files, and how" />
        </LocaleLink>
      </p>

      {/* ────────── PREV / NEXT NAVIGATION (solo sucesos) ────────── */}
      {/* Mismo componente que actores, formas, posts y entregas (nov 2026). */}
      {c.category !== "document" && (
        <PrevNext
          label={locale === "es" ? "Navegar por fecha" : "Browse by date"}
          locale={locale}
          prev={
            prev
              ? {
                  href: hrefFor(prev.id),
                  es: `← Anterior · ${prev.year_start}`,
                  en: `← Earlier · ${prev.year_start}`,
                  title: <T locale={locale} es={prev.name} en={prev.name_en ?? prev.name} />,
                }
              : null
          }
          next={
            next
              ? {
                  href: hrefFor(next.id),
                  es: `Posterior · ${next.year_start} →`,
                  en: `Later · ${next.year_start} →`,
                  title: <T locale={locale} es={next.name} en={next.name_en ?? next.name} />,
                }
              : null
          }
        />
      )}
    </article>
    </>
  );
}

export default CaseDetailPage;

/** Qué fue más plausiblemente, en términos prosaicos, y por qué: la clase
 *  (mundanoType + misidSubtype + objectDetail) y la frase de la fuente que la
 *  fija (`classBasis`). Sin la frase, lo dice: la clase aún no se contrastó. */
function ClassBasis({ c, locale }: { c: (typeof cases)[number]; locale: "es" | "en" }) {
  if (!c.mundanoType && !c.classBasis) return null;
  const pk = c.mundanoType ? prosaicKey(c.mundanoType, c.misidSubtype) : undefined;
  const cls = pk ? PROSAIC_CLASSES.find((k) => k.key === pk) : undefined;
  const detail = pk ? objectDetailDef(pk, c.objectDetail) : undefined;
  const b = c.classBasis;
  // El rótulo de la fuente tiene par inglés: el sitio es inglés-primario.
  const src = b ? (locale === "es" ? b.source : b.source_en ?? b.source) : "";
  // La barra y la leyenda de arriba ya dicen qué pesa más y cuánto; aquí solo
  // va el porqué, citado de la fuente. Cuando lo mundano no es lo más
  // probable, se aclara a qué parte del reparto se refiere la cita.
  const label = cls ? (detail ? { es: `${cls.label} · ${shortLabel(detail.label)}`, en: `${cls.labelEn} · ${shortLabel(detail.labelEn)}` } : { es: cls.label, en: cls.labelEn }) : undefined;
  // La etiqueta no mete la clase dentro de una frase: con «sin_propuesta»
  // salía «sería causa ordinaria probable, sin identificar» / «it would be
  // likely ordinary, unidentified», agramatical en los dos idiomas (oct 2026).
  // Plegado tras una línea que nombra la causa: abierto, el porqué (hasta 700
  // caracteres, a veces con un télex en mayúsculas) pesaba más que la cifra de
  // arriba y el bloque ocupaba una pantalla de móvil (Shag Harbour, 16 nov 2026).
  const named = label ? (detail ? { es: shortLabel(detail.label), en: shortLabel(detail.labelEn) } : label) : undefined;
  const lcf = (t: string) => t[0].toLowerCase() + t.slice(1);
  const why = pk === "sin_propuesta" || !named
    ? { es: "Por qué no se identifica una causa ordinaria", en: "Why no ordinary cause is identified" }
    : { es: `Causa ordinaria que proponen las fuentes: ${lcf(named.es)}`, en: `Ordinary cause the sources propose: ${lcf(named.en)}` };
  const es = b ? splitOriginal(b.es) : undefined;
  const en = b ? splitOriginal(b.en) : undefined;
  const author = src.split(/[,—(«“"]/)[0].trim();
  const namesSource = author.length > 3 && ((locale === "es" ? es : en)?.text ?? "").slice(0, 160).includes(author);
  return (
    <div className="space-y-2">
      {b ? (
        <details className="text-sm text-text">
          <summary className="cursor-pointer text-accent hover:underline">
            <T locale={locale} es={why.es} en={why.en} />
          </summary>
          <div className="mt-2 border-l-2 border-text/30 pl-4">
          {/* Entero, sin cortar: E52 lo limita a 700 caracteres. */}
          {(locale === "es" ? es! : en!).text}{" "}
          <span className="text-muted">
            (
            {b.url ? (
              <a href={b.url} target="_blank" rel="noopener noreferrer" className="text-accent underline-offset-4 hover:underline">
                {/* Si el porqué ya nombra al autor al empezar, el enlace no lo repite
                    (unas 204 fichas leían la misma referencia dos veces, nov 2026). */}
                {namesSource ? (locale === "es" ? "fuente" : "source") : src} ↗
              </a>
            ) : (
              src
            )}
            )
          </span>
          {(locale === "es" ? es : en)?.original && (
            <details className="mt-2 text-xs text-muted">
              <summary className="cursor-pointer text-accent">
                <T locale={locale} es="Cita en el idioma original" en="Quote in the original language" />
              </summary>
              <span className="mt-1 block">{(locale === "es" ? es : en)!.original}</span>
            </details>
          )}
          </div>
        </details>
      ) : (
        <p className="text-sm italic text-muted">
          <T
            locale={locale}
            es="Por qué: pendiente. Esta clase todavía no se ha contrastado con la fuente que la fijaría."
            en="Why: pending. This class has not yet been checked against the source that would pin it."
          />
        </p>
      )}
    </div>
  );
}

/** Separa la cita en el idioma original («Original en alemán: «…»» /
 *  «German original: «…»») del resto del porqué: se pliega para que el
 *  bloque no lea la misma frase dos veces. */
function splitOriginal(t: string): { text: string; original?: string } {
  const m = t.match(/\s*(?:Original en [a-záéíóú]+|[A-Z][a-z]+ original):\s*(«[^»]*»(?:[;,]\s*«[^»]*»)*)\.?/);
  if (!m || m.index === undefined) return { text: t };
  return { text: (t.slice(0, m.index) + " " + t.slice(m.index + m[0].length)).replace(/\s+/g, " ").trim(), original: m[1] };
}
