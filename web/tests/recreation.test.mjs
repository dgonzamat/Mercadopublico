// Pruebas unitarias de scripts/lib/recreation.mjs.
import { test } from "node:test";
import assert from "node:assert/strict";
import { isDrawing, recreationFindings } from "../scripts/lib/recreation.mjs";

const ok = {
  src: "/pursue/emilcin-1978-recreacion.webp", type: "image", role: "contexto",
  title: "Recreación · El objeto sobre el claro", title_en: "Recreation · The object above the clearing",
  source: "Dibujo de UAP Codex a partir de una foto de Lukke, Wikimedia Commons",
  source_en: "UAP Codex drawing based on a photo by Lukke, Wikimedia Commons",
  license: "CC BY-SA 2.5", fallbackUrl: "https://commons.wikimedia.org/wiki/File:Emilcin-polana1.jpg",
};
const n = (patch, extra = []) => recreationFindings("emilcin-1978", [{ ...ok, ...patch }, ...extra]).length;

test("aprueba la recreación completa y la que no usa foto ajena", () => {
  assert.equal(n({}), 0);
  assert.equal(n({ source: "Dibujo de UAP Codex", source_en: "UAP Codex drawing", license: undefined, fallbackUrl: undefined }), 0);
});
test("admite una base que no es una foto (la postal de Oloron)", () => {
  assert.equal(n({ source: "Dibujo de UAP Codex a partir de una postal de 1905 (Bibliothèque patrimoniale de Pau), Wikimedia Commons", source_en: "UAP Codex drawing based on a 1905 postcard (Bibliothèque patrimoniale de Pau), Wikimedia Commons" }), 0);
});
test("una ficha que conserva su dibujo no falla", () => {
  assert.deepEqual(recreationFindings("x", [{ src: "/pursue/x-esquema.png" }]), []);
  assert.deepEqual(recreationFindings("x", undefined), []);
});
test("marca cada dato que falta", () => {
  for (const p of [{ title: "El objeto" }, { title_en: "The object" }, { role: "prueba" }, { license: undefined }, { license: "CC BY-NC-SA 4.0" }, { license: "CC BY-ND 4.0" },
    { fallbackUrl: undefined }, { fallbackUrl: "https://example.org/a.jpg" }, { source: "Dibujo de UAP Codex" }, { src: "/pursue/otra-recreacion.webp" }, { src: "/pursue/emilcin-1978-recreacion.jpg" }, { src_en: "/pursue/x-en.png" }])
    assert.ok(n(p) > 0, JSON.stringify(p));
});
test("no convive con el dibujo que reemplaza", () => {
  assert.equal(n({}, [{ src: "/pursue/emilcin-1978-esquema.png" }]), 1);
});
test("ni el dibujo ni la recreación son material del caso", () => {
  assert.ok(isDrawing(ok) && isDrawing({ src: "/pursue/x-esquema.png" }));
  assert.ok(!isDrawing({ src: "/pursue/x-portada.jpg" }));
});
