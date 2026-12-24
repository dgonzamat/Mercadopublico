import { notFound } from "next/navigation";
import { Breadcrumb } from "@/components/Breadcrumb";
import { CaseRow } from "@/components/CaseRow";
import { DecadeLinks } from "@/components/DecadeLinks";
import { T } from "@/components/T";
import { decades } from "@/lib/decades";
import { countryEn } from "@/lib/i18n-geo";
import { hreflangFor, pageMeta } from "@/lib/seo";
import { Eyebrow, H1, H2, Lede } from "@/lib/typography";

export function generateStaticParams() {
  return decades.map((d) => ({ decade: d.slug }));
}

export async function generateMetadata(props: { params: Promise<{ decade: string }> }) {
  const { decade } = await props.params;
  const d = decades.find((x) => x.slug === decade);
  if (!d) return {};
  const enPath = `/cases/decade/${d.slug}/`;
  return {
    ...pageMeta({
      title: `UFO cases of ${d.en}: ${d.cases.length} documented`,
      description: `${d.cases.length} UFO and UAP cases from ${d.start} to ${d.end}, year by year, each with its sources, evidence tier and most likely explanation.`,
      path: enPath,
    }),
    alternates: { canonical: enPath, languages: hreflangFor(enPath) },
  };
}

export default async function Page(props: { params: Promise<{ decade: string }> }) {
  return <DecadeView slug={(await props.params).decade} locale="en" />;
}

export function DecadeView({ slug, locale }: { slug: string; locale: "es" | "en" }) {
  const d = decades.find((x) => x.slug === slug);
  if (!d) notFound();
  const es = locale === "es";
  const byYear = new Map<number, typeof d.cases>();
  for (const c of d.cases) byYear.set(c.year_start, [...(byYear.get(c.year_start) ?? []), c]);
  // Fuera lo que no es un país (zonas militares sin lugar revelado, mares,
  // espacio): «Oriente Medio (ubicación exacta…)» salía entre los tres primeros.
  const inCountry = d.cases.filter(
    (c) => !/^(Espacio|Órbita|Frente|Antártida|Multi-país|Océano|Ubicación|Área|Oriente Medio|Asia|Golfo)/.test(c.country_name),
  );
  const byCountry = new Map<string, number>();
  for (const c of inCountry) {
    const name = (es ? c.country_name : countryEn(c.country_name)).split(/ [(·]/)[0];
    byCountry.set(name, (byCountry.get(name) ?? 0) + 1);
  }
  const top = [...byCountry].filter(([, k]) => k > 1).sort((x, y) => y[1] - x[1]).slice(0, 3);
  const solid = d.cases.filter((c) => c.tier === "S").length;
  const countries = new Set(inCountry.map((c) => c.country)).size;
  const facts: Array<[string, string]> = [
    [String(d.cases.length), es ? "casos en el archivo" : "cases in the archive"],
    [String(solid), es ? "con evidencia sólida (S)" : "with solid evidence (S)"],
    [String(countries), es ? "países y territorios" : "countries and territories"],
  ];
  return (
    <div className="space-y-12 py-8">
      <Breadcrumb
        locale={locale}
        items={[
          { href: "/", es: "Inicio", en: "Home" },
          { href: "/cases", es: "Casos", en: "Cases" },
          { es: `${d.start}–${d.end}`, en: `${d.start}–${d.end}` },
        ]}
      />
      <header className="space-y-6">
        <H1>
          <T es={`Casos ovni de ${d.es}`} en={`UFO cases of ${d.en}`} locale={locale} />
        </H1>
        <Lede className="max-w-3xl text-muted">{(es ? d.introEs : d.introEn)[0]}</Lede>
        {(es ? d.introEs : d.introEn).slice(1).map((p) => (
          <p key={p} className="max-w-3xl leading-relaxed text-text">
            {p}
          </p>
        ))}
        <dl className="grid max-w-3xl grid-cols-3 gap-4 border-y border-border py-5">
          {facts.map(([n, label]) => (
            <div key={label} className="flex flex-col-reverse gap-1">
              <dt className="text-sm text-muted">{label}</dt>
              <dd className="font-display text-3xl font-medium tabular-nums">{n}</dd>
            </div>
          ))}
        </dl>
        <p className="max-w-3xl text-sm text-muted">
          <T
            es={`Países con más casos: ${top.map(([n, k]) => `${n} (${k})`).join(", ")}. Las cifras dependen de qué archivos se han publicado, no de cuántos avistamientos hubo.`}
            en={`Countries with the most cases: ${top.map(([n, k]) => `${n} (${k})`).join(", ")}. The figures depend on which files have been published, not on how many sightings there were.`}
            locale={locale}
          />
        </p>
      </header>

      <section className="space-y-6">
        <H2>
          <T es="Todos los casos, año por año" en="All cases, year by year" locale={locale} />
        </H2>
        <nav aria-label={es ? "Años" : "Years"} className="flex flex-wrap gap-2">
          {[...byYear].map(([y, list]) => (
            <a
              key={y}
              href={`#y${y}`}
              className="inline-flex min-h-[44px] items-center border border-border px-3 font-mono text-sm hover:border-text"
            >
              {y}&nbsp;<span className="text-muted">({list.length})</span>
            </a>
          ))}
        </nav>
        {[...byYear].map(([y, list]) => (
          <div key={y} id={`y${y}`} className="scroll-mt-24">
            <h3 className="border-b-2 border-text pb-2 font-display text-xl font-medium">{y}</h3>
            {list.map((c) => (
              <CaseRow key={c.id} caseData={c} locale={locale} />
            ))}
          </div>
        ))}
      </section>

      <nav aria-label={es ? "Décadas" : "Decades"} className="space-y-3 border-t-2 border-text pt-6">
        <Eyebrow>
          <T es="Otras décadas" en="Other decades" locale={locale} />
        </Eyebrow>
        <DecadeLinks current={d.slug} locale={locale} />
      </nav>
    </div>
  );
}
