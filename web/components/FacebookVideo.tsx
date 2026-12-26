"use client";

import { useState } from "react";

/**
 * Reproductor oficial de Facebook para el video ORIGINAL que publicó el propio
 * testigo, cuando es el único registro del suceso (Anchorage 2026, nov 2026,
 * decisión del dueño). No se copia el archivo: sigue en la cuenta de su autor.
 *
 * Carga al pulsar, no al abrir la ficha: el reproductor trae los scripts y
 * las cookies de Meta, y el sitio no carga terceros sin un gesto del
 * visitante (GA4 también espera al consentimiento). Por eso la portada no
 * lleva miniatura: pedirla a Facebook ya sería contactar con Meta.
 *
 * Proporción 9:16 fija para que no haya salto de layout al cargar.
 *
 * El mismo patrón sirve el reproductor de X (`platform="x"`) para el video
 * oficial que una institución publicó solo en X (Secretaría de Prensa de El
 * Salvador, vuelo 15 de Starship, nov 2026): tarjeta del post con su video,
 * de alto fijo por la misma razón. Y el de YouTube (`platform="youtube"`, dic
 * 2026), en 16:9, para la grabación que solo circula ahí (Port St. John 2026).
 */
export default function FacebookVideo({
  src,
  title,
  locale,
  platform = "facebook",
}: {
  src: string;
  title: string;
  locale: "es" | "en";
  platform?: "facebook" | "x" | "youtube";
}) {
  const [on, setOn] = useState(false);
  const es = locale === "es";
  const name = platform === "x" ? "X" : platform === "youtube" ? "YouTube" : "Facebook";
  const box =
    platform === "x"
      ? "mx-auto h-[660px] w-full max-w-[360px] border border-text/15 bg-surface-2"
      : platform === "youtube"
      ? "aspect-video w-full border border-text/15 bg-surface-2"
      : "mx-auto aspect-[9/16] w-full max-w-[320px] border border-text/15 bg-surface-2";
  return (
    <div className={box}>
      {on ? (
        <iframe
          src={platform === "youtube" ? `${src}?autoplay=1` : src}
          title={title}
          allowFullScreen
          referrerPolicy="strict-origin-when-cross-origin"
          allow="autoplay; encrypted-media; fullscreen; picture-in-picture"
          className="h-full w-full"
        />
      ) : (
        <div className="flex h-full flex-col items-center justify-center gap-4 p-6 text-center">
          <button
            type="button"
            onClick={() => setOn(true)}
            className="min-h-[44px] border border-accent px-4 py-2 text-sm font-semibold text-accent hover:bg-accent hover:text-bg"
          >
            {es ? `Ver el video en ${name}` : `Watch the video on ${name}`}
          </button>
          <p className="text-xs leading-snug text-muted">
            {es
              ? `Al pulsar, ${name} carga su reproductor y sus cookies.`
              : `When you click, ${name} loads its player and its cookies.`}
          </p>
        </div>
      )}
    </div>
  );
}
