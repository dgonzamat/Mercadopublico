/**
 * Marca de los enlaces que salen del botón «Compartir» (dic 2026).
 *
 * Un enlace abierto desde WhatsApp, un correo o un chat llega sin referrer y el
 * contador lo sumaba a «directo». La marca `?via=share` permite distinguirlo.
 * No toca el SEO: la canónica de cada página es fija y no lleva query.
 *
 * El beacon la traduce a un origen con forma de URL porque el servidor
 * (migración 0011) solo guarda dominios; no hizo falta otra migración.
 */
const PARAM = "via";
const VALUE = "share";

export const SHARED_HOST = "compartido.uapcodex.org";
export const SHARED_ORIGIN = `https://${SHARED_HOST}/`;

export function sharedUrl(href: string): string {
  const url = new URL(href);
  url.searchParams.set(PARAM, VALUE);
  return url.toString();
}

/** La URL sin la marca, o `null` si no la llevaba. */
export function stripShareMark(href: string): string | null {
  const url = new URL(href);
  if (url.searchParams.get(PARAM) !== VALUE) return null;
  url.searchParams.delete(PARAM);
  return url.toString();
}
