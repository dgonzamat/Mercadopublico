import { LocaleLink } from "@/components/LocaleLink";

import { pageMeta, hreflangFor } from "@/lib/seo";
import { cases } from "@/lib/data";
import { T } from "@/components/T";
import { Eyebrow, H1, Lede } from "@/lib/typography";

export const metadata = {
  ...pageMeta({
  title: "PURSUE / AARO releases — UAP declassifications",
  description:
    "The batches of UAP files declassified by the Department of War (PURSUE / AARO) and the UAP Codex cases that cite each one.",
  path: "/releases/",
}),
  alternates: { canonical: "/releases/", languages: hreflangFor("/releases/") },
};

const pad = (n: number) => String(n).padStart(2, "0");

const LABELS: Record<number, { es: string; en: string }> = {
  1: { es: "Fundacional · FBI + USAF temprana", en: "Foundational · FBI + early USAF" },
  2: { es: "DOE / DOW / CIA · Sandia green fireballs", en: "DOE / DOW / CIA · Sandia green fireballs" },
  3: { es: "Archivo histórico de la CIA · Robertson, U-2", en: "CIA historical archive · Robertson, U-2" },
  4: { es: "Pantex 2015, STS-80, Range Fouler, Sign/Blue Book", en: "Pantex 2015, STS-80, Range Fouler, Sign/Blue Book" },
  5: { es: "FBI/DoW · Puerto Rico, Bahía, Golfo de Omán, triángulos 2011-2026", en: "FBI/DoW · Puerto Rico, Bahia, Gulf of Oman, 2011-2026 triangles" },
  6: { es: "AAWSAP · contrato y 37 DIRD, Tremonton 1952, Ruppelt, mar Amarillo", en: "AAWSAP · contract and 37 DIRDs, Tremonton 1952, Ruppelt, Yellow Sea" },
  7: { es: "Triángulo negro 2026 (FBI y AARO), BAASS y el rancho de Utah, expedientes USAF 1949-1957", en: "Black triangle 2026 (FBI and AARO), BAASS and the Utah ranch, USAF files 1949-1957" },
  8: { es: "CIA 1952, AAWSAP y el senador Reid, oleada de noviembre de 1957, California 1949-1966", en: "CIA 1952, AAWSAP and Senator Reid, the November 1957 wave, California 1949-1966" },
  9: { es: "Oleada de Washington de 1952 y la rueda de prensa de Samford, partes de la Armada en W-72 2013-2014, SkyWatch de la FAA", en: "The 1952 Washington wave and the Samford press conference, Navy W-72 hazard reports 2013-2014, FAA SkyWatch" },
};

export default function ReleasesIndex() {
  return <ReleasesView locale="en" />;
}

export function ReleasesView({ locale }: { locale: "es" | "en" }) {
  const releases = Array.from(
    new Set(cases.flatMap((c) => c.pursueReleases ?? [])),
  ).sort((a, b) => b - a); // más reciente primero

  const latest = Math.max(...releases); // derivado, nunca escrito en el copy
  const rows = releases.map((n) => {
    const list = cases.filter((c) => c.pursueReleases?.includes(n));
    const t = { S: 0, A: 0, B: 0 };
    for (const c of list) t[c.tier] += 1;
    return { n, count: list.length, t };
  });

  return (
    <div className="space-y-8 py-8">
      <header className="space-y-4">
        <Eyebrow>
          <T es="Desclasificaciones · PURSUE / AARO" en="Declassifications · PURSUE / AARO" locale={locale} />
        </Eyebrow>
        <H1>
          <T es="Entregas de PURSUE" en="PURSUE releases" locale={locale} />
        </H1>
        <Lede className="max-w-3xl text-muted">
          <T
            es="Lo que aportó a los casos cada entrega de archivos UAP desclasificados por el Departamento de Guerra."
            en="What each release of UAP files declassified by the Department of War added to the cases."
            locale={locale}
          />
        </Lede>
      </header>

      <section className="grid gap-4 sm:grid-cols-2">
        {rows.map(({ n, count, t }) => (
          <LocaleLink
            key={n}
            href={`/releases/${pad(n)}`}
            className="group flex flex-col gap-2 border border-border bg-panel p-5 transition hover:border-accent/50"
          >
            <div className="flex items-baseline justify-between">
              <span className="font-mono text-xs uppercase tracking-widest text-muted">
                Release {pad(n)}
                {n === latest && (
                  <span className="text-accent">
                    {" · "}
                    <T es="más reciente" en="most recent" locale={locale} />
                  </span>
                )}
              </span>
              <span className="font-mono text-sm font-semibold tabular-nums text-text group-hover:text-accent">
                {count} <T es="casos" en="cases" locale={locale} />
              </span>
            </div>
            <p className="text-sm text-text">
              <T es={LABELS[n]?.es ?? `Release ${pad(n)}`} en={LABELS[n]?.en ?? `Release ${pad(n)}`} locale={locale} />
            </p>
            <p className="font-mono text-xs text-muted">
              Tier S {t.S} · A {t.A} · B {t.B}
            </p>
          </LocaleLink>
        ))}
      </section>

      <nav className="flex flex-wrap gap-3 border-t border-border pt-6 text-sm">
        <a
          href="https://www.war.gov/UFO/"
          target="_blank"
          rel="noopener noreferrer"
          className="inline-flex min-h-[44px] items-center border border-border bg-panel px-4 py-2 text-text hover:border-accent/50"
        >
          <T es="Portal oficial (war.gov) ↗" en="Official portal (war.gov) ↗" locale={locale} />
        </a>
      </nav>
    </div>
  );
}
