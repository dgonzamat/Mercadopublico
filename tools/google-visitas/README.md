# Visitas según Google

Lee Google Analytics (GA4) y Search Console por sus API oficiales y deja un resumen de los últimos 28 días frente a los 28 anteriores. Se lanza a mano desde el workflow [`google-visitas.yml`](../../.github/workflows/google-visitas.yml); no tiene horario.

## Autorización única

Solo puede hacerla quien administra las cuentas de Google del sitio.

1. Abre [Cloud Shell](https://shell.cloud.google.com/?show=terminal), pega esta línea y acepta lo que pregunte. Al terminar imprime dos líneas, que no son secretas: van en `PROVEEDOR` y `CUENTA` del workflow.

   ```bash
   bash <(curl -fsSL https://raw.githubusercontent.com/dgonzamat/Mercadopublico/main/tools/google-visitas/preparar-google.sh)
   ```

2. En [Analytics](https://analytics.google.com/analytics/web/#/admin), propiedad › Gestión del acceso › **+** › Añadir usuarios: el correo de la «cuenta», con el rol Lector y sin aviso por correo.
3. En [Search Console](https://search.google.com/search-console/users), Usuarios y permisos › Añadir usuario: el mismo correo, con permiso Restringido.

Si los pasos 2 o 3 responden que el correo no existe, no es un error del correo: desde abril de 2026 hay informes de que Google tarda horas, y a veces más de un día, en reconocer una cuenta de servicio nueva. Se reintenta más tarde.

## Seguridad

- No hay clave que guardar ni que se pueda filtrar: GitHub se identifica ante Google (Workload Identity Federation) y recibe un token de solo lectura que dura diez minutos.
- Solo sirve para el workflow `google-visitas.yml` de la rama `main` de este repositorio.
- El repositorio es público y también el resultado de cada ejecución. Las búsquedas de los lectores solo se imprimen si se marca la casilla al lanzarlo.
- Para retirar el acceso, basta borrar el proyecto «UAP Codex visitas» en Google Cloud o quitar el correo de Analytics y Search Console.

## Costo y límites (documentación de Google, 24 dic 2026)

- [Search Console](https://developers.google.com/webmaster-tools/pricing): gratis, con [límites de uso](https://developers.google.com/webmaster-tools/limits) muy por encima de lo que hace este script.
- [Analytics](https://developers.google.com/analytics/devguides/reporting/data/v1/quotas): 200.000 unidades al día por propiedad estándar; la mayoría de las consultas gasta 10 o menos. La página de límites no menciona ningún precio.
- [IAM](https://cloud.google.com/iam/pricing): gratis. La guía de Workload Identity Federation pide comprobar que el proyecto tenga facturación; el script no la activa.

## Qué miden

El resumen parte por los **lectores**: usuarios de ciudades donde el tiempo medio de lectura llega a 10 segundos. No usa la «sesión con interacción» de Google porque también cuenta la que abre dos páginas y se va en 0 segundos: del 26 de noviembre al 23 de diciembre de 2026, todas las sesiones con origen en Facebook eran así, de ciudades con tiempos medios de 0 a 6 segundos. Es una aproximación por ciudad, porque la API no da el tiempo de cada persona. Los lugares con más de 10 sesiones por usuario van aparte, porque suelen ser del propio equipo.

Los lectores del resumen son un mínimo, no el total: del 26 de noviembre al 23 de diciembre de 2026, el contador propio vio unas 6 veces más visitas desde DuckDuckGo y Bing que Analytics. Analytics no cuenta como usuario a quien no acepta las cookies, y la [estimación de Google](https://support.google.com/analytics/answer/11161109) para completarlos exige unos 1.000 usuarios diarios que acepten. Sus cifras serán menores que las del contador propio, y las dos no tienen por qué cuadrar. Search Console mide clics en los resultados de Google, no visitas, y publica con días de retraso.
