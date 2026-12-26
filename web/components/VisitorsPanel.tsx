"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { T } from "@/components/T";
import { useLocale } from "@/components/explorer/useLocale";
import { supabase } from "@/lib/supabase/client";
import {
  countryName,
  dayRange,
  flagEmoji,
  fmtDateTime,
  fmtNum,
  mergeMirrors,
  pageLabel,
} from "@/lib/visitorsFormat";
import { VisitorsRank } from "@/components/VisitorsRank";
import { VisitorsStats, type VisitorsStatsData } from "@/components/VisitorsStats";
import {
  DOMAIN_LABEL,
  READS_SINCE,
  VisitorsReads,
  type KeyCount,
  type VisitorsReadsData,
} from "@/components/VisitorsReads";

interface PageRow {
  path: string;
  count: number;
}
interface ReferrerRow {
  domain: string;
  count: number;
}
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
  const [subTotal, setSubTotal] = useState<number | null>(null);
  // Clics en «Apoya UAP Codex» (migración 0009): mide la intención de aportar
  // antes de abrir aportes. Pocas filas (día × lugar del botón), así que se
  // leen crudas y se suman aquí.
  const [support, setSupport] = useState<number | null>(null);
  // Lecturas (migración 0013). null = no cargaron: el bloque no se muestra.
  const [reads, setReads] = useState<VisitorsReadsData | null>(null);
  const [updatedAt, setUpdatedAt] = useState<string | null>(null);
  const [period, setPeriod] = useState<Period>("7d");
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
        .rpc("visits_pages_agg", { p_since: since, p_limit: 200 })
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

      let q = sb.from("support_intent").select("clicks");
      if (since) q = q.gte("day", since);
      void q.then(({ data, error }) => {
        if (!alive || error || !data) return;
        setSupport((data as Array<{ clicks: unknown }>).reduce((s, r) => s + num(r.clicks), 0));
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

  const stats = useMemo<VisitorsStatsData>(() => {
    const total = countryRows.reduce((s, r) => s + r.count, 0);
    const elapsed = daysElapsed(period, dayRows);
    return {
      total,
      countries: countryRows.length,
      avgPerDay: elapsed > 0 ? total / elapsed : 0,
      peak: dayRows.reduce<DayRow | null>((best, d) => (!best || d.count > best.count ? d : best), null),
      dailyTotals: dayRows, // ya viene ascendente por día
    };
  }, [countryRows, dayRows, period]);
  const pages = useMemo(() => mergeMirrors(pageRowsRaw), [pageRowsRaw]);
  const referrersTotal = referrerRows.reduce((s, r) => s + r.count, 0);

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
    // Skeleton que imita el layout (filtros + lecturas + listas) para evitar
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
        <div className="h-96 animate-pulse border-2 border-text/30 bg-panel" />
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
  // completo igual, así se ven los filtros. Cada
  // sección tiene su propio estado vacío.

  return (
    <section className="space-y-8">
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
      <div className="space-y-4 border-t-2 border-text pt-6">
        <div>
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
      </div>

      <div className="grid gap-8 sm:grid-cols-2">
        {/* Se cuentan páginas abiertas, no visitas: va sin porcentaje para que no
            parezca parte del mismo total. */}
        <VisitorsRank
          title={<T es="Páginas más vistas" en="Most viewed pages" />}
          note={<T es="Veces que se abrió cada página, en los dos idiomas" en="Times each page was opened, in both languages" />}
          rows={pages.slice(0, 20).map((r) => ({
            key: r.path,
            count: r.count,
            label: (
              <Link href={r.path} className="underline decoration-text/30 underline-offset-4 hover:text-accent">
                <T es={pageLabel(r.path, "es")} en={pageLabel(r.path, "en")} />
              </Link>
            ),
          }))}
          more={{ es: "Ver más páginas", en: "Show more pages" }}
        />
        <VisitorsRank
          title={<T es="De dónde llegan" en="Where visits come from" />}
          note={<T es="Sitio desde el que entraron; se registra desde el 20 nov 2026" en="Site they came from; recorded since Nov 20, 2026" />}
          rows={referrerRows.map((r) => {
            const l = DOMAIN_LABEL[r.domain];
            return { key: r.domain, count: r.count, label: l ? <T es={l.es} en={l.en} /> : r.domain };
          })}
          total={referrersTotal}
          more={{ es: "Ver los demás sitios", en: "Show the other sites" }}
        />
      </div>

      <VisitorsRank
        title={<T es="Países de las visitas" en="Countries of all visits" />}
        rows={countryRows.map((r) => ({
          key: r.country,
          count: r.count,
          label: (
            <>
              <span aria-hidden>{flagEmoji(r.country)} </span>
              <T es={countryName(r.country, "es")} en={countryName(r.country, "en")} />
            </>
          ),
        }))}
        total={stats.total}
        more={{
          es: `Ver los ${countryRows.length} países`,
          en: `Show all ${countryRows.length} countries`,
        }}
      />

      {/* Suscriptores y clics en «Apoya UAP Codex» (migración 0009; las
          donaciones aún no están abiertas). Cifras de una sola línea. */}
      {(subTotal !== null || support !== null) && (
        <section>
          <h3 className="text-base font-semibold text-text">
            <T es="Suscriptores y apoyo" en="Subscribers and support" />
          </h3>
          <dl className="text-sm text-text">
            {subTotal !== null && (
              <div className="flex justify-between gap-3 border-b border-text/15 py-2">
                <dt>
                  <T es="Suscriptores registrados, en total" en="Registered subscribers, all time" />
                </dt>
                <dd className="font-mono text-xs">
                  <T es={fmtNum(subTotal, "es")} en={fmtNum(subTotal, "en")} />
                </dd>
              </div>
            )}
            {support !== null && (
              <div className="flex justify-between gap-3 border-b border-text/15 py-2">
                <dt>
                  <T es="Clics en «Apoya UAP Codex» en el periodo" en="Clicks on “Support UAP Codex” in the period" />
                </dt>
                <dd className="font-mono text-xs">
                  <T es={fmtNum(support, "es")} en={fmtNum(support, "en")} />
                </dd>
              </div>
            )}
          </dl>
        </section>
      )}

      <p className="text-xs text-muted">
        {updatedAt && (
          <>
            <T
              es={`Actualizado: ${fmtDateTime(updatedAt, "es").replace(/\.$/, "")}. `}
              en={`Updated: ${fmtDateTime(updatedAt, "en")}. `}
            />
          </>
        )}
        <T
          es="Cifras agregadas, sin cookies ni direcciones IP. Los días cambian a medianoche UTC."
          en="Aggregate figures, no cookies or IP addresses. Days change at midnight UTC."
        />
      </p>
    </section>
  );
}
