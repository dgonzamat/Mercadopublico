import { T } from "@/components/T";
import { VisitorsBars, toBars } from "@/components/VisitorsBars";
import { fmtDay, fmtNum } from "@/lib/visitorsFormat";

export interface VisitorsStatsData {
  total: number;
  countries: number;
  avgPerDay: number;
  peak: { day: string; count: number } | null;
  dailyTotals: { day: string; count: number }[]; // ascendente por día
}

/** Todas las visitas del periodo: total, una línea de contexto y la tendencia. */
export function VisitorsStats({ data, locale }: { data: VisitorsStatsData; locale: "es" | "en" }) {
  const { total, countries, avgPerDay, peak, dailyTotals } = data;
  const several = dailyTotals.length > 1;
  const line = (l: "es" | "en") => {
    const n = fmtNum(countries, l);
    const parts = [l === "es" ? `${n} ${countries === 1 ? "país" : "países"}` : `${n} ${countries === 1 ? "country" : "countries"}`];
    if (several) {
      const avg = fmtNum(Math.round(avgPerDay), l);
      parts.push(l === "es" ? `${avg} al día en promedio` : `${avg} a day on average`);
      if (peak) {
        const top = `${fmtNum(peak.count, l)} (${fmtDay(peak.day, l)})`;
        parts.push(l === "es" ? `día más alto: ${top}` : `highest day: ${top}`);
      }
    }
    return parts.join(" · ");
  };

  return (
    <div className="space-y-4">
      <div>
        <p className="text-3xl font-semibold leading-none text-text">
          <T es={fmtNum(total, "es")} en={fmtNum(total, "en")} />
        </p>
        <p className="mt-2 text-sm text-text">
          <T es={line("es")} en={line("en")} />
        </p>
      </div>
      <VisitorsBars bars={toBars(dailyTotals)} locale={locale} title={{ es: "Visitas", en: "Visits" }} />
    </div>
  );
}
