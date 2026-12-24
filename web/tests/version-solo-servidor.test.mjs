// El número de versión no puede entrar en el JavaScript del cliente: cambiaría
// el nombre de un archivo que cargan todas las páginas en cada publicación.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const raiz = new URL("..", import.meta.url).pathname;

function* archivos(dir) {
  for (const e of readdirSync(dir, { withFileTypes: true })) {
    const p = join(dir, e.name);
    if (e.isDirectory()) yield* archivos(p);
    else if (/\.tsx?$/.test(e.name)) yield p;
  }
}

test("ningún componente cliente importa lib/version", () => {
  const malos = ["app", "components", "lib"]
    .flatMap((d) => [...archivos(join(raiz, d))])
    .filter((p) => {
      const s = readFileSync(p, "utf8");
      return /^\s*["']use client["']/.test(s) && /["'](@\/lib|\.{1,2}(\/lib)?)\/version["']/.test(s);
    });
  assert.deepEqual(malos, []);
});
