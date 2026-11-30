import seoData from "@/data/seo-data.json";

/**
 * Datos de SEO que genera el build (scripts/lib/seo-data.mjs). Módulo aparte,
 * solo para componentes de servidor: `lib/jsonld.ts` lo importa un componente
 * cliente (BreadcrumbJsonLd) y no debe arrastrar este JSON al navegador.
 */
const DATES = seoData.dates as Record<string, { created: string; modified: string }>;
const DIMS = seoData.dims as Record<string, { width: number; height: number }>;

/** Alta y última modificación de una ficha según git; undefined sin historia. */
export const caseDates = (id: string) => DATES[id];

/** Ancho y alto de una imagen local de ficha («/pursue/x.jpg»). */
export const imageDims = (src: string) => DIMS[src];
