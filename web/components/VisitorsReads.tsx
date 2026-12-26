import { T } from "@/components/T";
import { SHARED_HOST } from "@/lib/shareLink";
import { countryName, dayRange, flagEmoji, fmtDay, fmtNum } from "@/lib/visitorsFormat";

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
  const first = days[0]?.day ?? READS_SINCE;
  const last = days[days.length - 1]?.day ?? first;
  // El día en curso (UTC, como el contador) aún suma: se dibuja distinto.
  const today = new Date().toISOString().slice(0, 10);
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
              es={`${dayRange(first, last, "es")} · ${pct} % de ${fmtNum(visits, "es")} visitas`}
              en={`${dayRange(first, last, "en")} · ${pct}% of ${fmtNum(visits, "en")} visits`}
            />
          </p>
        )}
        <p className="mt-1 text-sm text-muted">
          <T
            es="Al menos 10 segundos y alguna interacción. Datos desde el 25 dic 2026."
            en="At least 10 seconds and some interaction. Data since Dec 25, 2026."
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
                <div className={`w-full ${d.day === today ? "border-2 border-b-0 border-dashed border-accent" : "bg-accent"}`} style={{ height: `${Math.max((d.count / max) * 80, 2)}%` }} />
              </div>
            ))}
          </div>
          <p className="mt-1 text-xs text-muted">
            {last === today ? (
              <T
                es={`${dayRange(first, last, "es")}. La barra punteada es hoy, aún sin terminar.`}
                en={`${dayRange(first, last, "en")}. The dashed bar is today, still in progress.`}
              />
            ) : (
              <T es={dayRange(first, last, "es")} en={dayRange(first, last, "en")} />
            )}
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
