import { getCase } from "@/lib/data";
import type { UAPCase } from "@/lib/types";

/**
 * Fichas que la portada enlaza. Hasta dic 2026 la portada no enlazaba ninguna:
 * se llegaba a todas por /cases/. Son de tier S, el único que exige un registro
 * instrumental, y por eso el título del bloque puede decirlo; una que baje de
 * tier o cambie de id rompe el build en vez de dejar el título en falso.
 */
const FEATURED = [
  "nimitz-2004",
  "washington-dc-1952",
  "belgian-wave-1989",
  "jal1628-1986",
  "kaikoura-1978",
  "campeche-2004",
  "naval-chile-2014",
  "colares-1977",
  "lakenheath-bentwaters-1956",
  "kinross-incident-1953",
  "roosevelt-2014",
  "lake-huron-2023",
];

export const featuredCases: UAPCase[] = FEATURED.map((id) => {
  const c = getCase(id);
  if (!c || c.tier !== "S") throw new Error(`featuredCases: ${id} no existe o ya no es tier S`);
  return c;
}).sort((a, b) => a.year_start - b.year_start);
