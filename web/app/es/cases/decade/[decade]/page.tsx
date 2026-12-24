import { DecadeView, generateStaticParams } from "@/app/cases/decade/[decade]/page";
import { decades } from "@/lib/decades";
import { esMeta } from "@/lib/seo";

export { generateStaticParams };

export async function generateMetadata(props: { params: Promise<{ decade: string }> }) {
  const { decade } = await props.params;
  const d = decades.find((x) => x.slug === decade);
  if (!d) return {};
  return esMeta({
    title: `Casos ovni de ${d.es}: ${d.cases.length} documentados`,
    description: `${d.cases.length} casos ovni de ${d.start} a ${d.end}, año por año, cada uno con sus fuentes, su nivel de evidencia y su explicación más probable.`,
    enPath: `/cases/decade/${d.slug}/`,
  });
}

export default async function EsPage(props: { params: Promise<{ decade: string }> }) {
  return <DecadeView slug={(await props.params).decade} locale="es" />;
}
