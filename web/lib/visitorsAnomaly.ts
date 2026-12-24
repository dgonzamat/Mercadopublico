/**
 * Días con posible tráfico automático (panel /visitantes, dic 2026).
 *
 * El contador no puede saber si una visita es de una persona, pero un rastreador
 * que se hace pasar por navegador deja un patrón: el día supera de lejos lo
 * habitual y las visitas se reparten entre muchas páginas. Un caso viral también
 * dispara el día, pero concentra las vistas en una página (Anchorage, nov 2026:
 * la ficha tuvo entre 0,88 y 1,3 vistas por visita; el 18, 22 y 23 dic la página más
 * vista no pasó de 0,13). Es un indicio, no una comprobación.
 */
export interface DayCount {
  day: string; // YYYY-MM-DD
  count: number;
}

const WINDOW_DAYS = 28;
const MIN_HISTORY_DAYS = 14;
const MIN_RATIO = 2;
const MIN_EXCESS = 15;
const MAX_TOP_PAGE_PER_VISIT = 0.25;

function median(values: number[]): number {
  const s = [...values].sort((a, b) => a - b);
  const mid = Math.floor(s.length / 2);
  return s.length % 2 ? s[mid] : (s[mid - 1] + s[mid]) / 2;
}

/** Días muy por encima de la mediana de los 28 anteriores. Un día sin fila es un cero. */
export function spikeDays(history: DayCount[]): DayCount[] {
  if (history.length === 0) return [];
  const counts = new Map(history.map((d) => [d.day, d.count]));
  const first = Date.parse(`${history[0].day}T00:00:00Z`);
  return history.filter(({ day, count }) => {
    const at = Date.parse(`${day}T00:00:00Z`);
    const previous: number[] = [];
    for (let i = 1; i <= WINDOW_DAYS; i++) {
      const t = at - i * 86_400_000;
      if (t < first) break;
      previous.push(counts.get(new Date(t).toISOString().slice(0, 10)) ?? 0);
    }
    if (previous.length < MIN_HISTORY_DAYS) return false;
    const usual = median(previous);
    return count >= usual * MIN_RATIO && count >= usual + MIN_EXCESS;
  });
}

/** De los días altos, los que no tienen una página que explique el alza. */
export function likelyAutomatedDays(spikes: DayCount[], pages: DayCount[]): Set<string> {
  const top = new Map<string, number>();
  for (const p of pages) top.set(p.day, Math.max(top.get(p.day) ?? 0, p.count));
  return new Set(
    spikes
      .filter((s) => top.has(s.day) && top.get(s.day)! / s.count < MAX_TOP_PAGE_PER_VISIT)
      .map((s) => s.day),
  );
}
