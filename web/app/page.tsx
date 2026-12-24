import { TimelineByYear } from "@/components/TimelineByYear";
import { CaseRow } from "@/components/CaseRow";
import { Cta } from "@/components/Cta";
import { HeroRadar } from "@/components/HeroRadar";
import { HypothesesSnapshot } from "@/components/HypothesesSnapshot";
import { InstagramLink } from "@/components/InstagramLink";
import { PinterestLink } from "@/components/PinterestLink";
import { T } from "@/components/T";
import { Lede } from "@/lib/typography";
import { featuredCases } from "@/lib/featuredCases";
import { STATS } from "@/lib/siteStats";

export const metadata = {
  title: "UAP Codex — The institutional evidence",
  description: `${STATS.cases} UAP cases (${STATS.startYear}–${STATS.endYear}) from governments, militaries and the press, each with its sources, evidence tier and a comparable probability across six explanations.`,
  // Canonical/hreflang específicos de la home. NO van en el layout: ahí se
  // heredan a todas las páginas y hacían que cada ruta canonicalizara a "/".
  alternates: {
    canonical: "/",
    languages: {
      en: "/",
      es: "/es/",
      "x-default": "/",
    },
  },
};

export default function HomePage() {
  return <HomeView locale="en" />;
}

export function HomeView({ locale }: { locale: "es" | "en" }) {
  return (
    <div className="space-y-16 md:space-y-24">
      {/* ────────── 1 · HERO (radar oscuro + count-up) ────────── */}
      <section className="full-bleed relative -mt-8 overflow-hidden bg-text">
        <HeroRadar contacts={STATS.cases} />
        <div className="relative z-10 mx-auto grid min-h-[100svh] max-w-6xl grid-cols-1 items-end gap-12 px-4 pb-20 pt-16 md:pt-28">
          <div className="max-w-2xl space-y-8">
            <h1 className="font-display text-[clamp(2.75rem,7vw,5rem)] font-medium leading-[1.05] tracking-tight text-bg">
              <T
                locale={locale}
                es={
                  <>
                    <span className="text-accent-bright italic">
                      {STATS.years} años
                    </span>{" "}
                    sin explicación oficial.
                  </>
                }
                en={
                  <>
                    <span className="text-accent-bright italic">
                      {STATS.years} years
                    </span>{" "}
                    without an official explanation.
                  </>
                }
              />
            </h1>
            <Lede className="max-w-2xl !text-bg/70">
              <T
                locale={locale}
                es={`¿Qué hay de verdad detrás de los UAP? Reunimos ${STATS.cases} casos con sus documentos oficiales y los revisamos uno por uno: cuáles tienen explicación, cuáles no y cuánta evidencia hay en cada uno.`}
                en={`${STATS.cases} cases documented by governments, militaries and the press since 1947, each with its sources, its evidence tier and a comparable probability. It also includes the ones with an ordinary explanation, so you can see what is explained and what is not.`}
              />
            </Lede>
            <div className="flex flex-wrap gap-3 pt-2">
              <Cta href="/cases" variant="primary" onDark>
                <T
                  locale={locale}
                  es={`Explorar los ${STATS.cases} casos`}
                  en={`Explore the ${STATS.cases} cases`}
                />
                <span aria-hidden>→</span>
              </Cta>
              <Cta href="/probabilidades" variant="ghost" onDark>
                <T
                  locale={locale}
                  es="Cuántos casos siguen sin explicación"
                  en="How likely each explanation is"
                />
              </Cta>
            </div>
            {/* Social · Instagram. Tono "dark" por el hero oscuro (D1 contraste);
                target 44px en el componente (D4). */}
            <div className="flex items-center gap-3 pt-2">
              <span className="text-xs text-bg/55">
                <T locale={locale} es="Síguenos" en="Follow" />
              </span>
              <InstagramLink tone="dark" locale={locale} />
              <PinterestLink tone="dark" locale={locale} />
            </div>
          </div>
        </div>
      </section>

      {/* ────────── 2 · EL ALCANCE (una frase con las cifras, sin franja de números) ────────── */}
      <section className="border-y-2 border-text/15 py-16 md:py-24">
        <div className="max-w-3xl space-y-6">
          <h2 className="font-display text-2xl font-medium leading-snug text-text md:text-3xl">
            <T
              locale={locale}
              es="Una colección documentada de evidencia, caso por caso."
              en="A documented collection of evidence, case by case."
            />
          </h2>
          <Lede>
            <T
              locale={locale}
              es={`${STATS.cases} casos de ${STATS.countries} países, de ${STATS.startYear} a ${STATS.endYear}, respaldados por ${STATS.documents} documentos oficiales. Hay registros en todos los continentes salvo la Antártida.`}
              en={`${STATS.cases} cases from ${STATS.countries} countries, from ${STATS.startYear} to ${STATS.endYear}, backed by ${STATS.documents} official documents. There are records on every continent except Antarctica.`}
            />
          </Lede>
        </div>
        <div className="mt-10 flex flex-wrap gap-4">
          <Cta href="/atlas" variant="secondary">
            <T locale={locale} es="Ver el mapa global" en="See the global map" />
          </Cta>
        </div>
      </section>

      {/* ────────── 3 · FICHAS DE PARTIDA (la portada enlaza casos, no solo secciones) ────────── */}
      <section className="space-y-8">
        <div className="max-w-3xl space-y-4">
          <h2 className="font-display text-2xl font-medium leading-snug text-text md:text-3xl">
            <T
              locale={locale}
              es="Casos con registro de radar, cámara u otro instrumento"
              en="Cases recorded by radar, camera or another instrument"
            />
          </h2>
          <Lede>
            <T
              locale={locale}
              es="Son del nivel de evidencia más alto del archivo. El nivel mide la solidez del registro, no qué era el objeto: varios tienen una explicación probable."
              en="They hold the archive's highest evidence tier. The tier measures how solid the record is, not what the object was: several have a likely explanation."
            />
          </Lede>
        </div>
        <div>
          {featuredCases.map((c) => (
            <CaseRow key={c.id} caseData={c} locale={locale} />
          ))}
        </div>
        <Cta href="/cases" variant="secondary">
          <T locale={locale} es="Ver todos los casos" en="See all cases" />
        </Cta>
      </section>

      {/* ────────── 4 · TESIS + TIMELINE (una sola banda oscura · RD-1) ────────── */}
      <section className="full-bleed bg-text py-32 text-bg md:py-48">
        <div className="mx-auto max-w-6xl space-y-16 px-4">
          <div className="space-y-6">
            <h2 className="font-display text-3xl font-medium leading-tight text-bg md:text-5xl lg:text-6xl">
              <T
                locale={locale}
                es={
                  <>
                    Los UAP no son una sola cosa: son varias, mezcladas bajo la misma etiqueta.
                  </>
                }
                en={
                  <>
                    UAP are not one single thing: they are several, mixed under the same label.
                  </>
                }
              />
            </h2>
          </div>

          {/* PB-1 · el foco del sitio: la respuesta en números, no solo detrás de un CTA */}
          <HypothesesSnapshot locale={locale} />

          <div className="flex flex-wrap items-center gap-4">
            <Cta
              href="/probabilidades"
              variant="primary"
              onDark
              className="sm:whitespace-nowrap"
            >
              <T
                locale={locale}
                es="Cómo se reparte el archivo entre explicaciones"
                en="How the archive splits among the explanations"
              />
            </Cta>
          </div>
        </div>

        {/* RD-1 · La timeline es la evidencia visual de la tesis — misma banda oscura,
            separada por un border sutil en vez de un hueco crema entre dos bloques negros. */}
        <div className="mx-auto mt-20 max-w-6xl space-y-10 border-t border-bg/20 px-4 pt-16 md:mt-28 md:pt-20">
          <div className="space-y-6">
            <h2 className="font-display text-3xl font-medium leading-tight text-bg md:text-5xl">
              <T
                locale={locale}
                es={
                  <>
                    El archivo es más denso donde los gobiernos abrieron sus expedientes.
                  </>
                }
                en={
                  <>
                    The archive is densest where governments opened their files.
                  </>
                }
              />
            </h2>
            <p className="max-w-3xl text-base leading-snug text-bg/80 md:text-lg">
              <T
                locale={locale}
                es={
                  <>
                    En los años <strong className="font-semibold text-bg">cincuenta</strong>, la mayoría de los casos sale de los expedientes de Blue Book, el proyecto de la Fuerza Aérea de EE. UU.; desde <strong className="font-semibold text-bg">2020</strong>, de las entregas de la AARO y de PURSUE. Por eso la altura de cada barra mide, sobre todo, cuántos registros se han publicado de esa década.
                  </>
                }
                en={
                  <>
                    In the <strong className="font-semibold text-bg">1950s</strong>, most cases come from the files of Project Blue Book, the US Air Force project; since <strong className="font-semibold text-bg">2020</strong>, from AARO and the PURSUE releases. So the height of each bar mostly measures how many records from that decade have been published.
                  </>
                }
              />
            </p>
          </div>
          <TimelineByYear locale={locale} />
          <Cta href="/cases" variant="secondary" onDark>
            <T
              locale={locale}
              es={`Recorrer los ${STATS.cases} casos en orden cronológico`}
              en={`Walk the ${STATS.cases} cases chronologically`}
            />
          </Cta>
        </div>
      </section>

    </div>
  );
}
