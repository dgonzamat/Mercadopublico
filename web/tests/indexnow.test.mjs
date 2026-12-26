import { test } from "node:test";
import assert from "node:assert/strict";
import { changedUrls, parseUrls } from "../scripts/indexnow.mjs";

const map = (...rows) => parseUrls(rows.map(([l, d]) => `<url>\n<loc>${l}</loc>\n<lastmod>${d}</lastmod>\n</url>`).join("\n"));

test("avisa de páginas nuevas, cambiadas y retiradas, no de las iguales", () => {
  const before = map(["/a", "1"], ["/b", "1"], ["/d", "1"]);
  const after = map(["/a", "1"], ["/b", "2"], ["/c", "2"]);
  assert.deepEqual(changedUrls(before, after), ["/b", "/c", "/d"]);
});

test("sin cambios no avisa de nada", () => {
  assert.deepEqual(changedUrls(map(["/a", "1"]), map(["/a", "1"])), []);
});
