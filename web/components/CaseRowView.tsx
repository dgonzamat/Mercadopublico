"use client";

import { LocaleLink } from "@/components/LocaleLink";

/**
 * Fila de caso ya resuelta (idioma, país, tier): solo pinta cadenas. Es cliente
 * a propósito: como componente de servidor, el payload de Next repetía el árbol
 * entero de cada fila y /cases/ iba en 1,75 MB, cerca de los 2 MB que lee
 * Google (dic 2026). Así el payload lleva solo estas props. No importar aquí el
 * corpus ni los diccionarios de país: los resuelve CaseRow en el servidor.
 */
export function CaseRowView({
  href,
  num,
  flag,
  country,
  title,
  year,
  sum,
  tier,
  tierColor,
  tierLabel,
}: Record<
  "href" | "num" | "flag" | "country" | "title" | "year" | "sum" | "tier" | "tierColor" | "tierLabel",
  string
>) {
  return (
    <LocaleLink href={href} className="cr group">
      <span className="cr-num">{num}</span>
      <span className="cr-flag" aria-hidden>
        {flag}
      </span>
      <span className="sr-only">{country}.</span>
      <div className="min-w-0">
        <div className="flex items-center gap-2">
          <p className="cr-title">
            {title}
            <span className="cr-year-sm">· {year}</span>
          </p>
        </div>
        <p className="cr-sum">{sum}</p>
      </div>
      <span className="cr-year">{year}</span>
      {/* Letra y palabra: solo con el color, el tier no se leía (revisión
          Impeccable, dic 2026). */}
      <span className={`cr-tier ${tierColor}`}>
        <strong className="font-semibold">{tier}</strong>{" "}
        <span className="text-muted">{tierLabel}</span>
      </span>
    </LocaleLink>
  );
}
