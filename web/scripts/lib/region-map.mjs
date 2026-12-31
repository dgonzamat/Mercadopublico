// Qué ficha lleva el mapa «Dónde ocurrió» y cuál no (31 dic 2026, decisión del
// dueño: todas lo llevan; sin lugar exacto, el de la región). La misma condición que
// components/RegionMap.tsx y scripts/build-maps.mjs. Prueba en tests/region-map.test.mjs.
export const hasMap = (c) => !!c.location && (c.location.precision !== "none" || !!c.location.region);

// Los sucesos fuera de la Tierra no tienen lugar que dibujar.
const OFF_EARTH = /órbita|orbital|Luna\b|Skylab|Salyut|estación espacial/i;

// Los demás sin mapa, con su porqué. Una ficha nueva no entra aquí: lleva `location.region`.
export const SIN_MAPA = {
  "1998-ky26-2026": "asteroide; el lugar es el del telescopio",
  "3i-atlas-2025": "cometa interestelar; el lugar es el del telescopio",
  "oumuamua-2017": "objeto interestelar; el lugar es el del telescopio",
  "caballero-negro-1998": "objeto en órbita; el lugar es el del centro de control",
  "soho-objeto-brillante-2026": "imagen de una sonda solar; el lugar es el del centro de control",
  "stereo-soho-2011": "imagen de sondas solares; el lugar es el del centro de control",
  "uso-formation-nonlinear-edit-2024": "la fuente no da ni la región",
};

/** Ficha que se queda sin mapa sin motivo. */
export const missingMap = (c) => !hasMap(c) && !OFF_EARTH.test(c.location?.place || "") && !SIN_MAPA[c.id];
