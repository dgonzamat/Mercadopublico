// Pruebas unitarias de scripts/lib/region-map.mjs.
import { test } from "node:test";
import assert from "node:assert/strict";
import { hasMap, missingMap } from "../scripts/lib/region-map.mjs";

const none = (place, extra = {}) => ({ id: "x", location: { place, precision: "none", ...extra } });
test("con lugar o con región hay mapa", () => {
  assert.ok(hasMap({ id: "x", location: { precision: "approx" } }));
  assert.ok(hasMap(none("Georgia", { region: { name: "Georgia" } })));
});
test("sin región, solo se libra lo que ocurrió fuera de la Tierra o está exento", () => {
  assert.ok(missingMap(none("Ubicación no revelada")));
  assert.ok(!missingMap(none("Órbita terrestre baja · misión Gemini 4 (NASA)")));
  assert.ok(!missingMap({ ...none("Ubicación no revelada"), id: "uso-formation-nonlinear-edit-2024" }));
});
