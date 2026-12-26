import { T } from "@/components/T";
import { dayRange, fmtNum } from "@/lib/visitorsFormat";

export interface Bar {
  from: string; // YYYY-MM-DD
  to: string;
  count: number;
}

/** Con más días que estos, cada barra es una semana: 180 barras no caben en un celular. */
const MAX_DAYS = 31;

const shift = (day: string, n: number) =>
  new Date(Date.parse(`${day}T00:00:00Z`) + n * 86_400_000).toISOString().slice(0, 10);

/** Día → barra, con los días sin visitas en cero; por semanas (de lunes a domingo) si son muchos. */
export function toBars(days: { day: string; count: number }[]): Bar[] {
  if (days.length === 0) return [];
  const byDay = new Map(days.map((d) => [d.day, d.count]));
  const last = days[days.length - 1].day;
  const bars: Bar[] = [];
  for (let d = days[0].day; d <= last; d = shift(d, 1)) bars.push({ from: d, to: d, count: byDay.get(d) ?? 0 });
  if (bars.length <= MAX_DAYS) return bars;
  const weeks: Bar[] = [];
  for (const b of bars) {
    const monday = new Date(`${b.from}T00:00:00Z`).getUTCDay() === 1;
    const week = weeks[weeks.length - 1];
    if (!week || monday) weeks.push({ ...b });
    else {
      week.to = b.to;
      week.count += b.count;
    }
  }
  return weeks;
}

/** Barras por día o por semana, cada una con su cifra. La que contiene hoy va punteada. */
export function VisitorsBars({ bars, locale, title }: { bars: Bar[]; locale: "es" | "en"; title: { es: string; en: string } }) {
  if (bars.length < 2) return null;
  const weekly = bars.some((b) => b.from !== b.to);
  const max = Math.max(1, ...bars.map((b) => b.count));
  const vertical = bars.length > 14;
  const today = new Date().toISOString().slice(0, 10); // UTC, como el contador
  const partial = bars[bars.length - 1].to === today;
  const first = bars[0].from;
  const last = bars[bars.length - 1].to;
  const heading = {
    es: `${title.es} por ${weekly ? "semana" : "día"}`,
    en: `${title.en} per ${weekly ? "week" : "day"}`,
  };
  const note = {
    es: weekly ? "La barra punteada es esta semana, aún sin terminar." : "La barra punteada es hoy, aún sin terminar.",
    en: weekly ? "The dashed bar is this week, still in progress." : "The dashed bar is today, still in progress.",
  };

  return (
    <div>
      <h3 className="text-sm font-semibold text-muted">
        <T es={heading.es} en={heading.en} />
      </h3>
      <div
        className={`mt-2 flex h-28 items-end ${vertical ? "gap-[2px]" : "gap-1"}`}
        role="img"
        aria-label={`${heading[locale]}: ${bars.map((b) => `${dayRange(b.from, b.to, locale)}, ${b.count}`).join("; ")}`}
      >
        {bars.map((b, i) => (
          <div
            key={b.from}
            className="flex h-full min-w-0 max-w-20 flex-1 flex-col items-center justify-end"
            title={`${dayRange(b.from, b.to, locale)} · ${b.count}`}
          >
            <span className={`mb-0.5 font-mono leading-none text-text ${vertical ? "rotate-180 text-[10px] [writing-mode:vertical-rl]" : "text-xs"}`}>
              <T es={fmtNum(b.count, "es")} en={fmtNum(b.count, "en")} />
            </span>
            <div
              className={`w-full ${partial && i === bars.length - 1 ? "border-2 border-b-0 border-dashed border-accent" : "bg-accent"}`}
              style={{ height: `${Math.max((b.count / max) * (vertical ? 74 : 84), 1)}%` }}
            />
          </div>
        ))}
      </div>
      <p className="mt-1 text-xs text-muted">
        <T es={`${dayRange(first, last, "es")}.`} en={`${dayRange(first, last, "en")}.`} />
        {partial && (
          <>
            {" "}
            <T es={note.es} en={note.en} />
          </>
        )}
      </p>
    </div>
  );
}
