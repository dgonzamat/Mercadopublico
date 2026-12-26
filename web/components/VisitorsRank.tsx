import { T } from "@/components/T";
import { fmtNum } from "@/lib/visitorsFormat";

export interface RankRow {
  key: string;
  label: React.ReactNode;
  count: number;
}

function Rows({ rows, total, max }: { rows: RankRow[]; total?: number; max: number }) {
  return (
    <ul>
      {rows.map((r) => {
        const pct = total ? (r.count / total) * 100 : 0;
        const shown = pct > 0 && pct < 1 ? "<1" : String(Math.round(pct));
        return (
          <li key={r.key} className="border-b border-text/15 py-2">
            <div className="flex items-baseline justify-between gap-3 text-sm text-text">
              <span className="min-w-0 truncate">{r.label}</span>
              <span className="whitespace-nowrap font-mono text-xs">
                <T es={fmtNum(r.count, "es")} en={fmtNum(r.count, "en")} />
                {total ? (
                  <span className="text-muted">
                    {" · "}
                    <T es={`${shown} %`} en={`${shown}%`} />
                  </span>
                ) : null}
              </span>
            </div>
            <span className="mt-1 block h-1 bg-accent" style={{ width: `${(r.count / max) * 100}%`, minWidth: 1 }} aria-hidden />
          </li>
        );
      })}
    </ul>
  );
}

/**
 * Lista ordenada con las primeras filas a la vista y el resto plegado
 * (`<details>`, sin JS). Con `total` muestra también el porcentaje.
 */
export function VisitorsRank({
  title,
  note,
  rows,
  total,
  limit = 8,
  more,
}: {
  title: React.ReactNode;
  note?: React.ReactNode;
  rows: RankRow[];
  total?: number;
  limit?: number;
  more: { es: string; en: string };
}) {
  const max = rows[0]?.count || 1;
  const rest = rows.slice(limit);
  return (
    <section className="min-w-0">
      <h3 className="text-base font-semibold text-text">{title}</h3>
      {note && <p className="mt-0.5 text-sm text-muted">{note}</p>}
      {rows.length === 0 ? (
        <p className="mt-2 text-sm text-muted">
          <T es="Sin datos en este periodo." en="No data in this period." />
        </p>
      ) : (
        <>
          <Rows rows={rows.slice(0, limit)} total={total} max={max} />
          {rest.length > 0 && (
            <details className="group">
              <summary className="flex min-h-[44px] cursor-pointer items-center text-sm font-semibold text-accent underline underline-offset-4 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent">
                <T es={more.es} en={more.en} />
              </summary>
              <Rows rows={rest} total={total} max={max} />
            </details>
          )}
        </>
      )}
    </section>
  );
}
