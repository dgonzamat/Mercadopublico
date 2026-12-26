"use client";

import { useEffect, useMemo, useState } from "react";
import { T } from "@/components/T";
import { useLocale } from "@/components/explorer/useLocale";
import { supabase } from "@/lib/supabase/client";
import { dayRange, fmtDateTime, fmtNum } from "@/lib/visitorsFormat";
import { VisitorsTable, type VisitorRow } from "@/components/VisitorsTable";
import {
  VisitorsStats,
  type VisitorsStatsData,
} from "@/components/VisitorsStats";
import {
  READS_SINCE,
  VisitorsReads,
  type KeyCount,
  type VisitorsReadsData,
} from "@/components/VisitorsReads";
import { VisitorsPages, type PageRow } from "@/components/VisitorsPages";
import { VisitorsReferrers, type ReferrerRow } from "@/components/VisitorsReferrers";
import {
  VisitorsSubscribers,
  type VisitorsSubscribersData,
} from "@/components/VisitorsSubscribers";
import { continentOf, type Continent } from "@/lib/continents";

interface CountryRow {
  country: string;
  count: number;
}
interface DayRow {
  day: string; // YYYY-MM-DD
  count: number;
}

type Period = "today" | "7d" | "30d" | "all";
type State = "loading" | "ok" | "empty" | "error" | "unconfigured";

const PERIODS: { key: Period; es: string; en: string }[] = [
  { key: "today", es: "Hoy", en: "Today" },
  { key: "7d", es: "7 días", en: "7 days" },
  { key: "30d", es: "30 días", en: "30 days" },
  { key: "all", es: "Todo", en: "All" },
];

/** Fecha (UTC, YYYY-MM-DD) de hace `days` días. */
function utcDayMinus(days: number): string {
  const d = new Date();
  d.setUTCDate(d.getUTCDate() - days);
  return d.toISOString().slice(0, 10);
}

/** Días transcurridos del periodo — NO los días con filas. `visits_day_agg`
 *  hace `group by day`, así que un día sin visitas no devuelve fila; usarlo de
 *  divisor sacaba los ceros del promedio y lo inflaba. */
function daysElapsed(period: Period, dailyTotals: DayRow[]): number {
  if (period === "today") return 1;
  if (period === "7d") return 7;
  if (period === "30d") return 30;
  // "all": del primer día registrado a hoy, ambos inclusive.
  const first = dailyTotals[0]?.day;
  if (!first) return 0;
  const ms =
    Date.parse(`${utcDayMinus(0)}T00:00:00Z`) - Date.parse(`${first}T00:00:00Z`);
  return Math.floor(ms / 86_400_000) + 1;
}

/** Fecha de corte (UTC) para cada periodo; null = todo el histórico. */
function cutoffFor(period: Period): string | null {
  switch (period) {
    case "today":
      return utcDayMinus(0);
    case "7d":
      return utcDayMinus(6);
    case "30d":
      return utcDayMinus(29);
    default:
      return null;
  }
}

export function VisitorsPanel() {
  const locale = useLocale();
  // Agregados YA calculados por el servidor para el periodo activo (RPCs
  // *_agg). No traemos filas crudas: PostgREST corta en 1000 filas y la
  // agregación en cliente se truncaba en silencio al crecer las tablas.
  const [countryRows, setCountryRows] = useState<CountryRow[]>([]);
  const [dayRows, setDayRows] = useState<DayRow[]>([]);
  const [pageRowsRaw, setPageRowsRaw] = useState<PageRow[]>([]);
  const [referrerRows, setReferrerRows] = useState<ReferrerRow[]>([]);
  const [subDayRows, setSubDayRows] = useState<DayRow[]>([]);
  const [subTotal, setSubTotal] = useState<number | null>(null);
  // Clics en «Apoya UAP Codex» (migración 0009): mide la intención de aportar
  // antes de abrir aportes. Pocas filas (día × lugar del botón), así que se
  // leen crudas y se suman aquí.
  const [support, setSupport] = useState<{ footer: number; about: number; header: number } | null>(null);
  // Lecturas (migración 0013). null = no cargaron: el bloque no se muestra.
  const [reads, setReads] = useState<VisitorsReadsData | null>(null);
  const [updatedAt, setUpdatedAt] = useState<string | null>(null);
  const [period, setPeriod] = useState<Period>("all");
  const [state, setState] = useState<State>(
    supabase ? "loading" : "unconfigured",
  );

  // El total de suscriptores casi no cambia: una sola vez, no por periodo.
  useEffect(() => {
    const sb = supabase;
    if (!sb) return;
    let alive = true;
    void sb.rpc("subscriber_total").then(({ data, error }) => {
      if (!alive || error) return;
      setSubTotal(Number(data));
    });
    return () => {
      alive = false;
    };
  }, []);

  // Carga de agregados por periodo (re-fetch al cambiar de periodo). No
  // reseteamos a "loading" en cada cambio para no parpadear el skeleton: se
  // mantienen los datos previos hasta que llegan los nuevos.
  useEffect(() => {
    const sb = supabase;
    if (!sb) return;
    let alive = true;
    let lastLoad = 0;
    const since = cutoffFor(period);

    const num = (v: unknown) => Number(v);

    const load = () => {
      lastLoad = Date.now();
      void sb
        .rpc("visits_country_agg", { p_since: since })
        .then(({ data, error }) => {
          if (!alive) return;
          if (error || !data) {
            setState("error");
            return;
          }
          const rows = (data as Array<{ country: string; count: unknown }>).map(
            (r) => ({ country: r.country, count: num(r.count) }),
          );
          setCountryRows(rows);
          setState(rows.length ? "ok" : "empty");
        });

      void sb.rpc("visits_day_agg", { p_since: since }).then(({ data }) => {
        if (!alive || !data) return;
        setDayRows(
          (data as Array<{ day: string; count: unknown }>).map((r) => ({
            day: r.day,
            count: num(r.count),
          })),
        );
      });

      void sb
        .rpc("visits_pages_agg", { p_since: since, p_limit: 50 })
        .then(({ data }) => {
          if (!alive || !data) return;
          setPageRowsRaw(
            (data as Array<{ path: string; count: unknown }>).map((r) => ({
              path: r.path,
              count: num(r.count),
            })),
          );
        });

      // Origen (migración 0011). Si la función aún no existe, el error deja la
      // lista vacía y el bloque dice que no hay datos.
      void sb.rpc("visits_referrer_agg", { p_since: since }).then(({ data }) => {
        if (!alive) return;
        setReferrerRows(
          ((data ?? []) as Array<{ domain: string; count: unknown }>).map((r) => ({
            domain: r.domain,
            count: num(r.count),
          })),
        );
      });

      // Lecturas y visitas de los mismos días: nunca antes de READS_SINCE, para
      // que el porcentaje no divida por días en que aún no se medían lecturas.
      const readsSince = since && since > READS_SINCE ? since : READS_SINCE;
      void Promise.all([
        sb.rpc("visits_reads_agg", { p_since: readsSince }),
        sb.rpc("visits_day_agg", { p_since: readsSince }),
      ]).then(([r, v]) => {
        if (!alive || r.error || v.error) return;
        const all = (r.data as Array<{ kind: string; key: string; count: unknown }>);
        const of = (kind: string): KeyCount[] =>
          all.filter((x) => x.kind === kind).map((x) => ({ key: x.key, count: num(x.count) }));
        setReads({
          days: of("day"),
          countries: of("country"),
          domains: of("domain"),
          visitDays: (v.data as Array<{ day: string; count: unknown }>).map((x) => ({
            key: x.day,
            count: num(x.count),
          })),
        });
      });

      void sb.rpc("subscriber_day_agg", { p_since: since }).then(({ data }) => {
        if (!alive || !data) return;
        setSubDayRows(
          (data as Array<{ day: string; count: unknown }>).map((r) => ({
            day: r.day,
            count: num(r.count),
          })),
        );
      });

      let q = sb.from("support_intent").select("source, clicks");
      if (since) q = q.gte("day", since);
      void q.then(({ data, error }) => {
        if (!alive || error || !data) return;
        const sum = { footer: 0, about: 0, header: 0 };
        for (const r of data as Array<{ source: string; clicks: unknown }>) {
          if (r.source === "footer" || r.source === "about" || r.source === "header") sum[r.source] += num(r.clicks);
        }
        setSupport(sum);
      });

      void sb
        .from("visits_by_country")
        .select("updated_at")
        .then(({ data }) => {
          if (!alive || !data) return;
          const last = (data as Array<{ updated_at: string }>).reduce(
            (m, r) => (r.updated_at > m ? r.updated_at : m),
            "",
          );
          setUpdatedAt(last || null);
        });
    };

    load();
    // Recarga unas veces tras el beacon para ver la propia visita: la geo-IP
    // encadena proveedores y puede tardar unos segundos.
    const timers = [3500, 7000, 12000].map((ms) => setTimeout(load, ms));
    const onVisible = () => {
      if (
        document.visibilityState === "visible" &&
        Date.now() - lastLoad > 20000
      ) {
        load();
      }
    };
    document.addEventListener("visibilitychange", onVisible);
    return () => {
      alive = false;
      timers.forEach(clearTimeout);
      document.removeEventListener("visibilitychange", onVisible);
    };
  }, [period]);

  const { rows, total, stats, pageRows, subscribers } = useMemo(() => {
    const today = utcDayMinus(0);

    const list: VisitorRow[] = countryRows; // ya viene ordenado desc del server
    const totalVisits = list.reduce((s, r) => s + r.count, 0);

    const dailyTotals = dayRows; // ya viene ascendente por día
    const peak = dailyTotals.reduce<{ day: string; count: number } | null>(
      (best, d) => (!best || d.count > best.count ? d : best),
      null,
    );

    const byRegion: Record<string, number> = {};
    for (const r of countryRows) {
      const region: Continent | "XX" = continentOf(r.country) ?? "XX";
      byRegion[region] = (byRegion[region] ?? 0) + r.count;
    }
    const byContinent = Object.entries(byRegion)
      .map(([key, count]) => ({ key: key as Continent | "XX", count }))
      .sort((a, b) => b.count - a.count);

    const statsData: VisitorsStatsData = {
      total: totalVisits,
      countries: list.length,
      avgPerDay: (() => {
        const d = daysElapsed(period, dailyTotals);
        return d > 0 ? totalVisits / d : 0;
      })(),
      peak,
      dailyTotals,
      byContinent,
    };

    const subsData: VisitorsSubscribersData = {
      total: subTotal,
      activeToday: subDayRows.find((r) => r.day === today)?.count ?? 0,
      daily: subDayRows,
    };

    return {
      rows: list,
      total: totalVisits,
      stats: statsData,
      pageRows: pageRowsRaw,
      subscribers: subsData,
    };
  }, [countryRows, dayRows, pageRowsRaw, subDayRows, subTotal, period]);

  // Las visitas cubren todo el periodo elegido y las lecturas solo desde
  // READS_SINCE: cada bloque dice su tramo para que no se comparen entre sí.
  const visitDays = stats.dailyTotals;
  const visitsRange = visitDays.length
    ? {
        es: dayRange(visitDays[0].day, visitDays[visitDays.length - 1].day, "es"),
        en: dayRange(visitDays[0].day, visitDays[visitDays.length - 1].day, "en"),
      }
    : null;

  if (state === "unconfigured" || state === "error") {
    return (
      <p className="border-2 border-text bg-panel px-4 py-6 text-sm text-muted">
        <T
          es="No se pudieron cargar las estadísticas en este momento."
          en="Could not load the statistics right now."
        />
      </p>
    );
  }

  if (state === "loading") {
    // Skeleton que imita el layout (filtros + tarjetas + listas) para evitar
    // el salto de contenido cuando llegan los datos. animate-pulse en bloques.
    return (
      <section
        className="space-y-5"
        aria-busy="true"
        aria-label={locale === "es" ? "Cargando estadísticas" : "Loading statistics"}
      >
        <div className="flex flex-wrap gap-2">
          {PERIODS.map((p) => (
            <div
              key={p.key}
              className="h-11 w-20 animate-pulse border-2 border-text/30 bg-panel"
            />
          ))}
        </div>
        <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">
          {[0, 1, 2, 3].map((i) => (
            <div
              key={i}
              className="h-20 animate-pulse border-2 border-text/30 bg-panel"
            />
          ))}
        </div>
        <div className="space-y-2">
          {[0, 1, 2, 3, 4].map((i) => (
            <div
              key={i}
              className="h-8 animate-pulse border-b border-text/15 bg-panel/60"
            />
          ))}
        </div>
        <span className="sr-only">
          <T es="Cargando…" en="Loading…" />
        </span>
      </section>
    );
  }

  // Nota: con state === "empty" (cero visitas) NO cortamos: mostramos el panel
  // completo igual, así se ven los filtros y el bloque de suscriptores. Cada
  // sección tiene su propio estado vacío.

  return (
    <section className="space-y-5">
      {/* Filtro de periodo */}
      <div className="flex flex-wrap gap-2" role="group" aria-label={locale === "es" ? "Periodo" : "Period"}>
        {PERIODS.map((p) => {
          const active = p.key === period;
          return (
            <button
              key={p.key}
              type="button"
              onClick={() => setPeriod(p.key)}
              aria-pressed={active}
              className={`inline-flex min-h-[44px] items-center border px-4 font-mono text-xs uppercase tracking-widest focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent ${
                active
                  ? "border-accent bg-accent text-bg"
                  : "border-text/30 bg-panel text-muted hover:text-text"
              }`}
            >
              <T es={p.es} en={p.en} />
            </button>
          );
        })}
      </div>

      {/* Cifra principal: quienes leen */}
      {reads && <VisitorsReads data={reads} locale={locale} />}

      {/* Dato secundario: todas las visitas, sin filtrar */}
      <div className="pt-3">
        <h2 className="text-lg font-semibold text-text">
          <T es="Todas las visitas" en="All visits" />
        </h2>
        <p className="mt-1 text-sm text-muted">
          {visitsRange && (
            <>
              <T es={visitsRange.es} en={visitsRange.en} />
              {". "}
            </>
          )}
          <T
            es="Incluye a quien se fue enseguida y puede incluir programas automáticos."
            en="Includes people who left right away and may include automated programs."
          />
        </p>
      </div>
      <VisitorsStats data={stats} locale={locale} />

      {/* Suscriptores (usuarios autenticados) */}
      <VisitorsSubscribers data={subscribers} locale={locale} />

      {/* Donaciones: clics en «Apoya UAP Codex» (migración 0009). Aún no se
          cobra nada: mide cuánta gente estaría dispuesta a aportar antes de
          abrir donaciones. El % es sobre los visitantes-día del periodo. */}
      {support && (
        <div className="space-y-3 border-2 border-text bg-panel px-3 py-3">
          <p className="text-sm font-semibold text-muted">
            <T es="Donaciones" en="Donations" />
          </p>
          <p className="text-sm text-text">
            <T
              es="Personas que pulsaron «Apoya UAP Codex». Las donaciones aún no están abiertas: esto mide la intención de aportar."
              en="People who clicked “Support UAP Codex”. Donations are not open yet: this measures the intention to contribute."
            />
          </p>
          <div className="grid grid-cols-2 gap-2 sm:grid-cols-5">
            {[
              { es: "Dispuestos a aportar", en: "Willing to give", v: fmtNum(support.footer + support.about + support.header, "es"), vEn: fmtNum(support.footer + support.about + support.header, "en") },
              {
                es: "De los visitantes",
                en: "Of visitors",
                v: stats.total ? `${fmtNum(((support.footer + support.about + support.header) / stats.total) * 100, "es", { maximumFractionDigits: 1 })} %` : "—",
                vEn: stats.total ? `${fmtNum(((support.footer + support.about + support.header) / stats.total) * 100, "en", { maximumFractionDigits: 1 })}%` : "—",
              },
              { es: "Desde la barra superior", en: "From top bar", v: fmtNum(support.header, "es"), vEn: fmtNum(support.header, "en") },
              { es: "Desde el pie", en: "From footer", v: fmtNum(support.footer, "es"), vEn: fmtNum(support.footer, "en") },
              { es: "Desde Metodología", en: "From Method", v: fmtNum(support.about, "es"), vEn: fmtNum(support.about, "en") },
            ].map((c) => (
              <div key={c.en} className="border-2 border-text bg-bg px-3 py-3">
                <p className="font-mono text-xs uppercase tracking-widest text-muted">
                  <T es={c.es} en={c.en} />
                </p>
                <p className="mt-1 text-xl font-semibold text-text">
                  <T es={c.v} en={c.vEn} />
                </p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Tabla por país */}
      <p className="text-sm font-semibold text-muted">
        <T es="Por país" en="By country" />
      </p>
      <VisitorsTable rows={rows} total={total} />

      {/* Páginas más visitadas */}
      <VisitorsPages rows={pageRows} />

      {/* De dónde llegan (dominio de la página de entrada) */}
      <VisitorsReferrers rows={referrerRows} />

      {updatedAt && (
        <p className="font-mono text-[11px] uppercase tracking-widest text-muted">
          <T es="Actualizado" en="Updated" />{": "}
          <span className="text-text">
            <T
              es={fmtDateTime(updatedAt, "es")}
              en={fmtDateTime(updatedAt, "en")}
            />
          </span>
        </p>
      )}

      <div className="border-t-2 border-text pt-4">
        <p className="font-mono text-[11px] uppercase tracking-widest text-muted">
          <T
            es="Agregado por país · sin cookies ni IPs"
            en="Aggregated by country · no cookies or IPs"
          />
        </p>
      </div>
    </section>
  );
}
