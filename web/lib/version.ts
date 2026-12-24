/**
 * Build version shown discreetly in the site footer.
 *
 * Set at build time in CI (.github/workflows/deploy-pages.yml) from the
 * merged PR number — e.g. "v78". Falls back to the short commit SHA when
 * no PR number is present, and to "dev" for local builds.
 *
 * Purpose: let anyone confirm at a glance which release is live on
 * https://dgonzamat.github.io/Mercadopublico/ without digging into git.
 *
 * Solo se importa desde componentes de servidor: si entra en un componente
 * cliente, el número queda dentro de un .js y ese archivo cambia de nombre en
 * cada publicación, con lo que Google tiene que volver a bajarlo en todas las
 * páginas (dic 2026).
 */
export const BUILD_VERSION =
  process.env.NEXT_PUBLIC_BUILD_VERSION?.trim() || "dev";
