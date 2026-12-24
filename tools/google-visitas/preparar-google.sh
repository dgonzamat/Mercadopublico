#!/usr/bin/env bash
# Autorización única, para ejecutar en Google Cloud Shell. Crea un proyecto y una
# cuenta de servicio sin permisos sobre nada, y deja que solo el workflow
# google-visitas.yml de la rama main actúe en su nombre. No crea ninguna clave:
# GitHub y Google se reconocen con un token que caduca en una hora.
# Se puede repetir sin duplicar nada.
set -euo pipefail

NOMBRE="UAP Codex visitas"
REPO="dgonzamat/Mercadopublico"
REPO_ID="1224121524"
WORKFLOW="$REPO/.github/workflows/google-visitas.yml@refs/heads/main"

PROYECTO=$(gcloud projects list --filter="name='$NOMBRE' AND lifecycleState=ACTIVE" --format="value(projectId)" --limit=1)
if [ -z "$PROYECTO" ]; then
  PROYECTO="uapcodex-visitas-$(od -An -N3 -tx1 /dev/urandom | tr -d ' \n')"
  gcloud projects create "$PROYECTO" --name="$NOMBRE" --quiet
fi
NUMERO=$(gcloud projects describe "$PROYECTO" --format="value(projectNumber)")
CUENTA="lector-visitas@$PROYECTO.iam.gserviceaccount.com"
G=(--project="$PROYECTO" --quiet)

echo "Activando las API (uno o dos minutos)…"
gcloud services enable iam.googleapis.com iamcredentials.googleapis.com sts.googleapis.com \
  cloudresourcemanager.googleapis.com analyticsdata.googleapis.com \
  analyticsadmin.googleapis.com searchconsole.googleapis.com "${G[@]}"

gcloud iam service-accounts describe "$CUENTA" "${G[@]}" >/dev/null 2>&1 ||
  gcloud iam service-accounts create lector-visitas --display-name="Lector de visitas" "${G[@]}"

POOL=(--workload-identity-pool=github --location=global)
# En un proyecto recién creado, el permiso de dueño tarda hasta un minuto en valer aquí.
for intento in 1 2 3 4 5 6; do
  gcloud iam workload-identity-pools describe github --location=global "${G[@]}" >/dev/null 2>&1 && break
  gcloud iam workload-identity-pools create github --location=global "${G[@]}" && break
  [ "$intento" = 6 ] && { echo "No se pudo crear el enlace. Repite el comando en unos minutos."; exit 1; }
  sleep 10
done
gcloud iam workload-identity-pools providers describe uapcodex "${POOL[@]}" "${G[@]}" >/dev/null 2>&1 ||
  gcloud iam workload-identity-pools providers create-oidc uapcodex "${POOL[@]}" "${G[@]}" \
    --issuer-uri="https://token.actions.githubusercontent.com/" \
    --attribute-mapping="google.subject=assertion.sub,attribute.repository_id=assertion.repository_id" \
    --attribute-condition="assertion.repository_id == '$REPO_ID' && assertion.workflow_ref == '$WORKFLOW'"

# Una cuenta recién creada tarda unos segundos en existir para el resto de Google.
for intento in 1 2 3 4 5 6; do
  gcloud iam service-accounts add-iam-policy-binding "$CUENTA" "${G[@]}" \
    --role=roles/iam.workloadIdentityUser \
    --member="principalSet://iam.googleapis.com/projects/$NUMERO/locations/global/workloadIdentityPools/github/attribute.repository_id/$REPO_ID" \
    >/dev/null && break
  [ "$intento" = 6 ] && { echo "No se pudo vincular GitHub. Repite el comando en unos minutos."; exit 1; }
  sleep 10
done

cat <<FIN

Listo. Estas dos líneas no son secretas; cópialas en el chat:

  proveedor: projects/$NUMERO/locations/global/workloadIdentityPools/github/providers/uapcodex
  cuenta:    $CUENTA

La «cuenta» es el correo que se añade en Analytics y en Search Console.
FIN
