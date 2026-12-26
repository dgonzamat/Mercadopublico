import { CaseRowView } from "@/components/CaseRowView";
import type { UAPCase } from "@/lib/types";
import { TIER_META } from "@/lib/ui";
import { countryEn } from "@/lib/i18n-geo";

export function CaseRow({
  caseData,
  locale,
  section = "cases",
}: {
  caseData: UAPCase;
  locale: "es" | "en";
  /** Sección del detalle: los críptidos viven en /cryptids/. */
  section?: "cases" | "cryptids";
}) {
  const year = caseData.year_end
    ? `${caseData.year_start}–${String(caseData.year_end).slice(-2)}`
    : caseData.year_start.toString();
  const es = locale === "es";
  const meta = TIER_META[caseData.tier];
  return (
    <CaseRowView
      href={`/${section}/${caseData.id}`}
      num={String(caseData.num).padStart(2, "0")}
      flag={caseData.flag}
      country={es ? caseData.country_name : countryEn(caseData.country_name)}
      title={es ? caseData.name : caseData.name_en ?? caseData.name}
      year={year}
      // La fila muestra una línea truncada: mandar el resumen entero (hasta
      // 1.500 caracteres) inflaba /cases sin que el lector viera más; 90
      // (~15 palabras) bastan para la línea visible (oct 2026).
      sum={clip(es ? caseData.summary : caseData.summary_en ?? caseData.summary)}
      tier={caseData.tier}
      tierColor={meta.color}
      tierLabel={es ? meta.plain : meta.plain_en}
    />
  );
}

export function clip(t: string, max = 90): string {
  if (t.length <= max) return t;
  const cut = t.slice(0, max);
  return cut.slice(0, cut.lastIndexOf(" ")) + "…";
}
