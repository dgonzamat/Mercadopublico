import { pageMeta } from "@/lib/seo";
import { T } from "@/components/T";
import { Eyebrow, H1, Lede } from "@/lib/typography";
import { VisitorsPanel } from "@/components/VisitorsPanel";

export const metadata = pageMeta({
  title: "Visitors by country",
  description:
    "UAP Codex corpus traffic broken down by country. Aggregate counts, no cookies and no personal data.",
  path: "/visitantes/",
});

export default function VisitantesPage() {
  return (
    <article className="mx-auto max-w-3xl space-y-10 py-8">
      <header className="space-y-4">
        <Eyebrow>
          <T es="Tráfico del sitio" en="Site traffic" />
        </Eyebrow>
        <H1>
          <T es="Lecturas y visitas" en="Reads and visits" />
        </H1>
        <Lede>
          <T
            es="Cuánta gente lee el sitio, desde dónde y cómo llega."
            en="How many people read the site, where they are and how they arrive."
          />
        </Lede>
      </header>

      <VisitorsPanel />
    </article>
  );
}
