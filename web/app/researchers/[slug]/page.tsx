import { LocaleLink } from "@/components/LocaleLink";

import { notFound } from "next/navigation";
import { pageMeta, hreflangFor } from "@/lib/seo";
import { researchers, getFramework } from "@/lib/data";
import { researcherJsonLd, serializeJsonLd } from "@/lib/jsonld";
import { BreadcrumbJsonLd } from "@/components/BreadcrumbJsonLd";
import { casesForResearcher } from "@/lib/researcherCases";
import { getEntityMorphology } from "@/lib/data";
import { CaseRow } from "@/components/CaseRow";
import { T } from "@/components/T";
import { Breadcrumb } from "@/components/Breadcrumb";
import { ShareButton } from "@/components/ShareButton";
import { PrevNext } from "@/components/PrevNext";
import { ResearcherAvatar } from "@/components/ResearcherAvatar";
import { Eyebrow, H1, Body, Caption } from "@/lib/typography";
import { DocumentsViewer } from "@/components/DocumentsViewer";
import { roleOf, roleOrder } from "@/lib/researcherRoles";
import { licenseLabel } from "@/lib/license";

export function generateStaticParams() {
  return researchers.map((r) => ({ slug: r.id }));
}

export async function generateMetadata(props: { params: Promise<{ slug: string }> }) {
  const params = await props.params;
  const r = researchers.find((x) => x.id === params.slug);
  if (!r) return { title: "Not found" };
  return {
    ...pageMeta({
      // Ruta INGLESA: `seoTitle`/`seoDescription` están en español y van en
      // /es/researchers (nov 2026: siete perfiles servían su título SEO en
      // español aquí). Mismo arreglo que /cases/[slug].
      // Con descriptor: «Jake Barber · UAP Codex» era idéntico en inglés y en
      // español (133 pares de títulos duplicados) y no decía qué es la página.
      title: `${r.name} — UAP profile and sources`,
      description: r.bio_short_en ?? r.bio_short,
      path: `/researchers/${r.id}/`,
    }),
    alternates: {
      canonical: `/researchers/${r.id}/`,
      languages: hreflangFor(`/researchers/${r.id}/`),
    },
  };
}

export async function ResearcherDetailPage({
  params,
  locale = "en",
}: {
  params: Promise<{ slug: string }>;
  locale?: "es" | "en";
}) {
  const { slug } = await params;
  const r = researchers.find((x) => x.id === slug);
  if (!r) notFound();

  const fw = r.framework ? getFramework(r.framework) : undefined;
  const lifespan = r.born
    ? r.death
      ? `${r.born}–${r.death}`
      : `${r.born}–`
    : "";
  const relatedCases = casesForResearcher(r.id);

  // Fisionomía que describió el testigo, derivada de sus casos. Solo en los
  // testigos de contacto: ahí el actor ES quien reportó la entidad. En los
  // demás papeles el mismo bloque se leería como si la hubiera visto él.
  const describedForms =
    r.role === "contacto"
      ? [
          ...new Set(relatedCases.flatMap((c) => c.entityMorphology ?? [])),
        ]
          .map(getEntityMorphology)
          .filter((f): f is NonNullable<typeof f> => Boolean(f))
      : [];

  // Orden secuencial = mismo del índice (por papel, estable dentro de cada uno).
  const ordered = [...researchers].sort(
    (a, b) => roleOrder(a.role) - roleOrder(b.role),
  );
  const idx = ordered.findIndex((x) => x.id === r.id);
  const prev = idx > 0 ? ordered[idx - 1] : null;
  const next =
    idx >= 0 && idx < ordered.length - 1 ? ordered[idx + 1] : null;

  return (
    <article className="mx-auto max-w-3xl space-y-12 py-4">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{
          __html: serializeJsonLd(researcherJsonLd(r, locale)),
        }}
      />
      <BreadcrumbJsonLd
        items={[
          { href: "/", label: locale === "es" ? "Inicio" : "Home" },
          {
            href: "/researchers/",
            label: locale === "es" ? "Actores" : "Researchers",
          },
          { label: r.name },
        ]}
      />
      <div className="flex items-center justify-between gap-4">
        <Breadcrumb
          items={[
            { href: "/", es: "Inicio", en: "Home" },
            { href: "/researchers", es: "Actores", en: "Actors" },
            { es: r.name, en: r.name },
          ]}
          locale={locale}
        />
        <ShareButton title={r.name} locale={locale} />
      </div>

      {/* Zone A — Identification · U-2 esquinas vivas (era rounded-lg) */}
      <header className="border border-border bg-surface-2 p-6 md:p-8">
        <div className="flex items-start gap-5">
          <ResearcherAvatar researcher={r} size="lg" />
          <div className="space-y-4">
            <Eyebrow>
              <T es={roleOf(r.role).es} en={roleOf(r.role).en} locale={locale} />
              {r.skeptic ? (
                <>
                  {" · "}
                  <T es="escéptico" en="skeptic" locale={locale} />
                </>
              ) : null}
              {lifespan ? ` · ${lifespan}` : ""}
            </Eyebrow>
            <H1>{r.name}</H1>
            {fw && (
              <p className="text-sm text-text">
                <span className="text-muted">
                  <T es="Marco teórico principal:" en="Primary framework:" locale={locale} />
                </span>{" "}
                <LocaleLink
                  href={`/frameworks/#${fw.id}`}
                  className="text-accent hover:underline"
                >
                  <T es={fw.name} en={fw.name_en} locale={locale} />
                </LocaleLink>
              </p>
            )}
          </div>
        </div>
        <Caption className="mt-4 border-t border-border pt-4">
          <T es={r.credentials} en={r.credentials_en} locale={locale} />
        </Caption>
        {r.photo && (r.photo_credit || r.photo_license) && (
          <p className="mt-3 font-mono text-[11px] text-muted">
            {[r.photo_credit, licenseLabel(r.photo_license, locale)].filter(Boolean).join(" · ")}
          </p>
        )}
      </header>

      {/* Zone B — Narrative. Bio larga (párrafos \n\n) cuando existe; si no,
          el bio_short de una línea. */}
      <section className="space-y-3">
        <Eyebrow>
          <T es="Biografía" en="Biography" locale={locale} />
        </Eyebrow>
        {r.bio ? (
          <div lang={locale} className="space-y-5">
            {(locale === "es" ? r.bio : r.bio_en ?? r.bio)
              .split("\n\n")
              .map((para, i) => (
                <Body key={i}>{para}</Body>
              ))}
          </div>
        ) : (
          <Body>
            <T es={r.bio_short} en={r.bio_short_en} locale={locale} />
          </Body>
        )}
      </section>

      {/* Zone C — Apparatus: works as timeline */}
      {r.works.length > 0 && (
        <section className="space-y-3 border-t border-border pt-10">
          <Eyebrow>
            <T
              es={`Por qué está acá · ${r.works.length} piezas`}
              en={`Why they're here · ${r.works.length} pieces`}
              locale={locale}
            />
          </Eyebrow>
          <ol className="space-y-3">
            {r.works.map((w) => (
              <li
                key={`${w.year}-${w.title}`}
                className="grid grid-cols-[4rem_1fr] gap-4 border-l border-border pl-4"
              >
                <span className="font-mono text-sm tabular-nums text-accent">
                  {w.year}
                </span>
                <div className="space-y-1">
                  <p className="text-sm font-medium text-text">
                    <T es={w.title} en={w.title_en ?? w.title} locale={locale} />
                  </p>
                  <p className="text-xs text-muted">
                    <T es={w.contribution} en={w.contribution_en} locale={locale} />
                  </p>
                </div>
              </li>
            ))}
          </ol>
        </section>
      )}

      {relatedCases.length > 0 ? (
        <section className="space-y-3 border-t border-border pt-10">
          <Eyebrow>
            <T
              es={`Casos asociados (${relatedCases.length})`}
              en={`Associated cases (${relatedCases.length})`}
              locale={locale}
            />
          </Eyebrow>
          <div>
            {relatedCases.map((c) => (
              <CaseRow key={c.id} caseData={c} locale={locale} section={c.category === "cryptid" ? "cryptids" : "cases"} />
            ))}
          </div>
        </section>
      ) : (
        <p className="border-t border-border pt-6 font-mono text-xs text-muted">
          <T
            es="Aporta un marco teórico, sin un caso concreto del archivo."
            en="Contributes a theoretical framework, with no specific case in the archive."
            locale={locale}
          />
        </p>
      )}

      {describedForms.length > 0 && (
        <section className="space-y-3 border-t border-border pt-10">
          <Eyebrow>
            <T
              es={`Fisionomía que describió (${describedForms.length})`}
              en={`Form they described (${describedForms.length})`}
              locale={locale}
            />
          </Eyebrow>
          <div className="flex flex-wrap gap-2">
            {describedForms.map((f) => (
              <LocaleLink
                key={f.slug}
                href={`/entities/${f.slug}`}
                className="inline-flex min-h-[44px] items-center border-2 px-3 py-1.5 text-xs hover:bg-text hover:text-bg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent"
                style={{ borderColor: f.color }}
                title={locale === "es" ? f.description : f.description_en}
              >
                {/* Solo el nombre: el slug interno («gris», «sin-forma») es español
                    y salía como rótulo duplicado en el sitio inglés (nov 2026). */}
                <T es={f.name} en={f.name_en} locale={locale} />
              </LocaleLink>
            ))}
          </div>
        </section>
      )}

      {/* Documentos después de la trayectoria y los casos (dic 2026, decisión del
          dueño): antes ocupaban cuatro pantallas entre la biografía y lo demás. */}
      {r.documents && r.documents.length > 0 && (
        <section className="border-t border-border pt-10">
          <DocumentsViewer docs={r.documents} locale={locale} />
        </section>
      )}

      {/* Zone D — Sources */}
      {r.sources && r.sources.length > 0 && (
        <section className="space-y-3 border-t border-border pt-10">
          <Eyebrow>
            <T es="Fuentes" en="Sources" locale={locale} />
          </Eyebrow>
          <ul className="space-y-2">
            {r.sources.map((s) => (
              <li key={s.name} className="text-sm text-text">
                {s.url ? (
                  <a
                    href={s.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-accent hover:underline"
                  >
                    <T es={s.name} en={s.name_en ?? s.name} locale={locale} />
                  </a>
                ) : (
                  <span>
                    <T es={s.name} en={s.name_en ?? s.name} locale={locale} />
                  </span>
                )}
                {(s.note || s.note_en) && (
                  <span className="text-muted">
                    {" — "}
                    <T es={s.note ?? ""} en={s.note_en ?? s.note ?? ""} locale={locale} />
                  </span>
                )}
              </li>
            ))}
          </ul>
        </section>
      )}

      <PrevNext
        label={locale === "es" ? "Navegación entre investigadores" : "Researcher navigation"}
        prev={
          prev
            ? {
                href: `/researchers/${prev.id}`,
                es: "← Anterior",
                en: "← Previous",
                title: prev.name,
              }
            : null
        }
        next={
          next
            ? {
                href: `/researchers/${next.id}`,
                es: "Siguiente →",
                en: "Next →",
                title: next.name,
              }
            : null
        }
        locale={locale}
      />
    </article>
  );
}

export default ResearcherDetailPage;
