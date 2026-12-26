import type { DocEmbed, UAPCase, VisualRole } from "@/lib/types";

const isContext = (d: { title?: string }) => /^(Contexto|Context)\b/.test(d.title ?? "");

/** Papel de un elemento: el que declara el dato y, si falta (la sonda E53 lo
 *  impide en el corpus), el que se deduce del tipo. */
export function visualRole(d: DocEmbed): VisualRole {
  if (d.role) return d.role;
  if (d.type === "video") return "prueba";
  if (d.type === "image") return isContext(d) ? "contexto" : "prueba";
  return "documento";
}

/** Todos los elementos visuales de una ficha —`documents`, `primaryDocument`
 *  y `featuredDoc`— como una sola lista, repartida por papel (especificación
 *  de la ficha, oct 2026). La página ya no decide la posición por el campo en
 *  que está guardado un elemento ni por su tipo, sino solo por su papel:
 *  `top` (la prueba, antes del relato, hasta dos), `paper` (el papeleo y la
 *  prueba que no cupo arriba) y `context` (al final). */
export function caseVisuals(c: UAPCase): { top: DocEmbed[]; paper: DocEmbed[]; context: DocEmbed[] } {
  const items: DocEmbed[] = [];
  if (c.featuredDoc) {
    const f = c.featuredDoc;
    items.push({ type: "link", src: f.url, title: f.label, title_en: f.label_en, description: f.note, description_en: f.note_en, role: f.role ?? "documento" });
  }
  items.push(...(c.documents ?? []));
  if (c.primaryDocument) {
    const p = c.primaryDocument;
    items.push({ type: "image", src: p.url, title: p.caption, title_en: p.caption_en, source: p.source, source_en: p.source_en, license: p.license, fallbackUrl: p.href, role: p.role, lead: p.lead });
  }
  const proof = items.filter((d) => visualRole(d) === "prueba");
  return {
    top: proof.slice(0, 2),
    paper: [...proof.slice(2), ...items.filter((d) => visualRole(d) === "documento")],
    context: items.filter((d) => visualRole(d) === "contexto"),
  };
}

/** Saca de las listas la imagen que abre la ficha de un críptido: la primera que
 *  registra el suceso; si no hay, la de un documento del caso; si no, la de contexto. */
export function withLeadImage(v: ReturnType<typeof caseVisuals>) {
  const lead = [...v.top, ...v.paper, ...v.context].find((d) => d.type === "image");
  const rest = (list: DocEmbed[]) => list.filter((d) => d !== lead);
  return { lead, top: rest(v.top), paper: rest(v.paper), context: rest(v.context) };
}

/** Lo mismo para un caso UAP: lo real va antes que el dibujo (decisión del dueño,
 *  26 dic 2026). Abre la imagen que registra el suceso; si no hay ninguna prueba,
 *  la de un documento del caso; luego la foto de contexto marcada con `lead` (el
 *  marcador, la réplica, el buque); y solo a falta de todas, el dibujo hecho con
 *  código. Una foto de contexto sin `lead` no abre
 *  nunca, ni un documento con `lead: false` (una carátula en blanco). */
export function withCaseLeadImage(v: ReturnType<typeof caseVisuals>) {
  const image = (d: DocEmbed) => d.type === "image";
  const lead = v.top.find(image)
    ?? (v.top.length ? undefined : v.paper.find((d) => image(d) && d.lead !== false))
    ?? v.context.find((d) => d.lead)
    ?? v.context.find((d) => /-esquema\.png$/.test(d.src));
  const rest = (list: DocEmbed[]) => list.filter((d) => d !== lead);
  return { lead, top: rest(v.top), paper: rest(v.paper), context: rest(v.context) };
}

/** Imagen que identifica la ficha fuera del sitio: la tarjeta al compartirla
 *  (og:image) y la `image` del JSON-LD. Es la primera imagen de mapa de bits
 *  que registra el suceso o es un documento del caso; nunca una de contexto
 *  (un avión del mismo modelo se leería como el objeto) ni un PDF o un SVG,
 *  que las redes no pintan. Hasta nov 2026 solo se miraba `primaryDocument`:
 *  17 fichas tenían tarjeta propia, 5 de ellas apuntando a un PDF o un SVG, y
 *  más de 250 con imagen alojada compartían la tarjeta genérica del sitio. */
export function caseShareImage(c: UAPCase, locale: "es" | "en"): { url: string; alt: string } | undefined {
  const { top, paper } = caseVisuals(c);
  const img = [...top, ...paper].find(
    (d) => d.type === "image" && /\.(jpe?g|png|webp)(\?|$)/i.test(d.src),
  );
  if (!img) return undefined;
  const p = c.primaryDocument;
  const alt =
    p && p.url === img.src
      ? (locale === "es" ? p.alt : p.alt_en ?? p.alt)
      : undefined;
  return { url: img.src, alt: alt ?? (locale === "es" ? img.title : img.title_en ?? img.title) };
}
