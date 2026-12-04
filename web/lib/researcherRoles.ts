import data from "@/data/researcher-roles.json";

/**
 * Papeles de los actores (dic 2026, decisión del dueño). El único hogar de la
 * lista es data/researcher-roles.json; cada actor lleva uno en `role`, y el
 * escepticismo, que es una postura y no un papel, va aparte en `skeptic`.
 */
export type ResearcherRoleId =
  | "cientificos"
  | "ufologia"
  | "oficiales"
  | "denunciantes"
  | "testigos"
  | "politicos"
  | "periodistas"
  | "promotores"
  | "contacto";

export interface ResearcherRole {
  id: ResearcherRoleId;
  es: string;
  en: string;
  desc_es: string;
  desc_en: string;
}

export const ROLES = data.roles as ResearcherRole[];

const BY_ID = new Map(ROLES.map((r) => [r.id, r]));

export function roleOf(id: ResearcherRoleId): ResearcherRole {
  const r = BY_ID.get(id);
  if (!r) throw new Error(`papel de actor desconocido: ${id}`);
  return r;
}

/** Posición del papel en /researchers, para ordenar perfiles. */
export const roleOrder = (id: ResearcherRoleId) => ROLES.findIndex((r) => r.id === id);
