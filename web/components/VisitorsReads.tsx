import { T } from "@/components/T";
import { SHARED_HOST } from "@/lib/shareLink";
import { countryName, flagEmoji, fmtDay, fmtNum } from "@/lib/visitorsFormat";

/** Primer día completo de lecturas (la migración 0013 se aplicó el 24 dic 2026 por la tarde). */
export const READS_SINCE = "2026-12-25";

export interface KeyCount {
  key: string;
  count: number;
}
export interface VisitorsReadsData {
  days: KeyCount[]; // día → lecturas
  countries: KeyCount[];
  domains: KeyCount[];
  /** Visitas de los mismos días, para el «de cada 100». */
  visitDays: KeyCount[];
}

const DOMAIN_LABEL: Record<string, { es: string; en: string }> = {
  [SHARED_HOST]: { es: "Enlace compartido", en: "Shared link" },
  directo: { es: "Directo o desconocido", en: "Direct or unknown" },
  otro: { es: "Otro", en: "Other" },
};

function TopList({ title, rows }: { title: React.ReactNode; rows: { key: string; label: React.ReactNode; count: number }[] }) {
  return (
    <div className="min-w-0">
      <p className="text-sm font-semibold text-muted">{title}</p>
      <ul className="mt-1">
        {rows.map((r) => (
          <li key={r.key} className="flex items-baseline justify-between gap-3 border-b border-text/15 py-1.5 text-sm text-text">
            <span className="min-w-0 truncate">{r.label}</span>
            <span className="font-mono text-xs">
              <T es={fmtNum(r.count, "es")} en={fmtNum(r.count, "en")} />
            </span>
          </li>
        ))}
      </ul>
    </div>
  );
}

const top = (rows: KeyCount[]) => [...rows].sort((a, b) => b.count - a.count).slice(0, 5);

/**
 * Lecturas (migración 0013): visitas que se quedaron 10 s o más y además
 * tocaron, movieron o desplazaron la página. Es la cifra principal del panel:
 * a un programa automático le cuesta más imitarla que una visita (dic 2026,
 * decisión del dueño). Las visitas quedan debajo, sin filtrar.
 */
export function VisitorsReads({ data, locale }: { data: VisitorsReadsData; locale: "es" | "en" }) {
  const total = data.days.reduce((s, d) => s + d.count, 0);
  const visits = data.visitDays.reduce((s, d) => s + d.count, 0);
  const readsOf = new Map(data.days.map((d) => [d.key, d.count]));
  const days = data.visitDays.map((d) => ({ day: d.key, count: readsOf.get(d.key) ?? 0 }));
  const max = Math.max(1, ...days.map((d) => d.count));
  const labels = days.length <= 31;
  const pct = visits ? Math.round((total / visits) * 100) : 0;

  return (
    <div className="space-y-4 border-2 border-text bg-panel px-4 py-4">
      <div>
        <h2 className="text-lg font-semibold text-text">
          <T es="Lecturas" en="Reads" />
        </h2>
        <p className="mt-1 text-5xl font-semibold leading-none text-accent">
          <T es={fmtNum(total, "es")} en={fmtNum(total, "en")} />
        </p>
        {visits > 0 && (
          <p className="mt-2 text-base text-text">
            <T
              es={`${pct} % de las ${fmtNum(visits, "es")} visitas ${days.length > 1 ? "de esos días" : "de ese día"}`}
              en={`${pct}% of the ${fmtNum(visits, "en")} visits ${days.length > 1 ? "on those days" : "that day"}`}
            />
          </p>
        )}
        <p className="mt-1 text-sm text-muted">
          <T
            es="Se quedaron 10 segundos o más e interactuaron con la página. Medido desde el 24 dic 2026; aquí se suma desde el 25, el primer día completo."
            en="Stayed 10 seconds or more and interacted with the page. Measured since Dec 24, 2026; totals here start on the 25th, the first full day."
          />
        </p>
      </div>

      {days.length >= 2 && (
        <div>
          <p className="text-sm font-semibold text-muted">
            <T es="Lecturas por día" en="Reads per day" />
          </p>
          <div
            className="mt-2 flex h-24 items-end gap-1"
            role="img"
            aria-label={
              locale === "es"
                ? `Lecturas por día: ${days.map((d) => `${fmtDay(d.day, "es")}, ${d.count}`).join("; ")}`
                : `Reads per day: ${days.map((d) => `${fmtDay(d.day, "en")}, ${d.count}`).join("; ")}`
            }
          >
            {days.map((d) => (
              <div key={d.day} className="flex h-full min-w-0 max-w-20 flex-1 flex-col items-center justify-end" title={`${fmtDay(d.day, locale)} · ${d.count}`}>
                {labels && (
                  <span className="mb-0.5 font-mono text-xs leading-none text-text">
                    <T es={fmtNum(d.count, "es")} en={fmtNum(d.count, "en")} />
                  </span>
                )}
                <div className="w-full bg-accent" style={{ height: `${Math.max((d.count / max) * 80, 2)}%` }} />
              </div>
            ))}
          </div>
          <p className="mt-1 font-mono text-xs text-muted">
            <T
              es={`${fmtDay(days[0].day, "es")} – ${fmtDay(days[days.length - 1].day, "es")}`}
              en={`${fmtDay(days[0].day, "en")} – ${fmtDay(days[days.length - 1].day, "en")}`}
            />
          </p>
        </div>
      )}

      {total > 0 && (
        <div className="grid gap-4 sm:grid-cols-2 sm:gap-8">
          <TopList
            title={<T es="Desde qué país leen" en="Where readers are" />}
            rows={top(data.countries).map((r) => ({
              ...r,
              label: (
                <>
                  <span aria-hidden>{flagEmoji(r.key)} </span>
                  <T es={countryName(r.key, "es")} en={countryName(r.key, "en")} />
                </>
              ),
            }))}
          />
          <TopList
            title={<T es="Cómo llegaron" en="How they arrived" />}
            rows={top(data.domains).map((r) => {
              const l = DOMAIN_LABEL[r.key];
              return { ...r, label: l ? <T es={l.es} en={l.en} /> : r.key };
            })}
          />
        </div>
      )}
    </div>
  );
}
