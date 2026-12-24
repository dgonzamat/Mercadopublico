# Copia del sitio en Cloudflare (plan B de alojamiento)

Aprobada por el dueño como copia de prueba el 24 dic 2026. El sitio público sigue en GitHub Pages; cambiar el dominio es otra decisión.

**Motivo.** El 24 dic 2026 la rama `gh-pages` pesaba 1.425 MB en 14.908 archivos, y GitHub Pages fija un máximo de 1 GB. E38 solo mide `web/public/` (898 MB), no las páginas generadas (527 MB). Cloudflare Workers admite gratis 20.000 archivos por versión, de hasta 25 MiB cada uno; el plan de pago, 100.000.

**Publicar la copia.** Workflow «Copia en Cloudflare» (`workflow_dispatch`), con los secretos `CLOUDFLARE_API_TOKEN` (plantilla «Edit Cloudflare Workers», limitada a la cuenta) y `CLOUDFLARE_ACCOUNT_ID`. Sube lo que haya en `gh-pages`, sin reconstruir.

**Probar en local.** Con una copia de `gh-pages` en `tools/cloudflare/site`: `node preparar.mjs site && npx wrangler@4.177.0 dev`.

## Diferencias con GitHub Pages

| Ruta | GitHub Pages | Cloudflare |
|---|---|---|
| Sin barra final (`/about`) | 301 | 307, no configurable por archivo |
| Verificación de Google (`/google….html`) | 200 | 307; `preparar.mjs` lo deja en 200 |
| Datos de navegación con `$` en el nombre | 200 | 307; `preparar.mjs` lo deja en 200 |
| `*.workers.dev` | no aplica | `noindex`, solo en ese dominio |

**No** añadas una regla `/cases/:slug → /cases/:slug/` para recuperar el 301: el comodín también captura `/cases/__next._tree.txt` y rompe la navegación (probado).

## Paso del dominio (sin aprobar)

1. Añadir `uapcodex.org` a Cloudflare con los registros actuales, todavía hacia GitHub, y cambiar los servidores de nombres en Porkbun.
2. Hacer que `deploy-pages.yml` publique también en Cloudflare y vigilar el tope de archivos.
3. Apuntar el dominio al Worker. Para volver atrás se restauran los registros de GitHub.
