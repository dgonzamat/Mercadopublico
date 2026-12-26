import test from "node:test";
import assert from "node:assert/strict";
import { cambio, clasificar, elegirSitio, periodos } from "../../tools/google-visitas/resumen.mjs";

test("los dos periodos son contiguos, de 28 días, y cruzan el cambio de año", () => {
  assert.deepEqual(periodos("2027-01-10"), {
    actual: { startDate: "2026-12-14", endDate: "2027-01-10" },
    anterior: { startDate: "2026-11-16", endDate: "2026-12-13" },
  });
});

test("el cambio no divide por cero", () => {
  assert.equal(cambio(5, 0), "sin base");
  assert.equal(cambio(150, 100), "+50 %");
  assert.equal(cambio(50, 100), "-50 %");
});

test("prefiere la propiedad de dominio e ignora la no verificada", () => {
  const url = { siteUrl: "https://uapcodex.org/", permissionLevel: "siteRestrictedUser" };
  const dominio = { siteUrl: "sc-domain:uapcodex.org", permissionLevel: "siteFullUser" };
  assert.equal(elegirSitio([url, dominio]), dominio.siteUrl);
  assert.equal(elegirSitio([url, { ...dominio, permissionLevel: "siteUnverifiedUser" }]), url.siteUrl);
  assert.equal(elegirSitio([]), undefined);
});

test("solo cuentan como lectores los lugares con tiempo de lectura y uso normal", () => {
  const l = (lugar, usuarios, sesiones, segundos) => ({ lugar, usuarios, sesiones, segundos });
  const g = clasificar([l("lee", 2, 2, 20), l("rebota", 10, 12, 40), l("equipo", 4, 140, 16_000), l("vacío", 0, 1, 0)]);
  const nombres = (x) => x.map((f) => f.lugar);
  assert.deepEqual(nombres(g.lectores), ["lee"]);
  assert.deepEqual(nombres(g.sinLectura), ["rebota"]);
  assert.deepEqual(nombres(g.intensivo), ["equipo"]);
});
