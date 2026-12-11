# Inventario · videos DVIDS `DOW-UAP-PR*` por entrega PURSUE

Catálogo público de DVIDS cruzado contra el corpus. **Generado ago 2026.**

La entrega de cada video se deriva de su **fecha de publicación en DVIDS**, no del nombre: sus etiquetas codifican `AARO`+fecha (`AARO080726` = Release 05, `AARO071026` = Release 04, `AAR052226` = Release 02) y coinciden exactamente con las fechas de apertura de cada entrega. Verificado contra los 37 videos ya embebidos: **35 coincidían, 2 no** — `PR102`/`PR103` estaban en un caso de Release 01 siendo Release 04, y se retiraron.

**Hallazgo crítico (ago 2026) · Release 02 NO comparte cadena de custodia con 01/04/05.** El meta description (`og:description`) de cada ficha de DVIDS —no visible en el bloque "VIDEO INFO", hay que leerlo aparte— revela dos banners de procedencia radicalmente distintos, verificados en una muestra de los 50 videos de Release 02 y 10+ de las otras entregas:
- **Releases 01, 04 y 05**: 'The United States [CENTCOM/NORTHCOM/INDOPACOM/Navy UAPTF] submitted a report / transferred this media to AARO' — cadena institucional trazable, título coherente con el expediente (a veces citando un informe DoW-UAP-D## acompañante).
- **Release 02 (los 50 videos, sin excepción confirmada)**: 'On March 6, 2026, eight members of the U.S. House of Representatives requested access to 51 potentially UAP-related records... AARO identified a collection of responsive materials held on a classified network. Many of these materials lack a substantiated chain-of-custody.' El título de cada clip es 'uploader-defined' — lo asignó quien subió el archivo a la red clasificada, NO el Departamento de Guerra — y la AARO solo 'assesses... likely' el origen, sin confirmarlo. Ver caso [[reeves-foia-classified-network-2023]].

Esto obligó a corregir 4 casos que este mismo documento había marcado `[x]` con framing de 'título oficial del DoW' (`tyndall-uscg-tictac-2024`, `three-fast-moving-uap-2020`, `spherical-afghanistan-2020`, `spherical-uap-quad-clip-2021`) más el caso agregador `pursue-release-2026` y la nota de procedencia en `lake-huron-2023`. **Lección operativa: antes de construir un caso desde un solo video, leer el `og:description` completo — no solo el título ni el bloque VIDEO INFO— porque puede describir una cadena de custodia radicalmente distinta a la que el nombre del archivo sugiere.**


| Entrega | Fecha | Videos | Embebidos |
|---|---|---|---|
| **Release 01** | 8 may 2026 | 27 | 27 |
| **Release 02** | 22 may 2026 | 50 | 50 |
| **Release 04** | 10 jul 2026 | 19 | 19 |
| **Release 05** | 7 ago 2026 | 15 | 15 |
| **Release 03** | 12 jun 2026 | 6 | 6 |
| | | **117** | **117** |

**Actualización (21 nov 2026)**: el 15 oct 2026 (PR #1103) se retiraron las fichas de catálogo (`dow-centcom-2020`, `dow-uap-release02-catalog-2023`, `dow-uap-release04-05-catalog-2025`, `pursue-release-2026`, `reeves-foia-classified-network-2023`) por la regla de que ningún documento tiene ficha propia; sus 72 vídeos sin caso propio (18 de la 01, 36 de la 02, 14 de la 04 y 4 de la 05) quedaron fuera del sitio hasta el 21 nov, cuando pasaron a la sección «vídeos sin ficha propia» de cada `/releases/NN`, con el reproductor de DVIDS incrustado y el título, la fecha y la procedencia que da DVIDS (`web/data/release-videos.json`); al lado, los informes que los acompañan (`web/data/release-documents.json`). Un análisis vídeo por vídeo no halló ninguno que sea con seguridad el mismo suceso que una ficha existente; seis clips de la entrega 02 que coinciden en fecha con misiones de `persian-gulf-mq9-2020` se dejaron fuera por decisión del dueño (sin cadena de custodia y sin lugar confirmado). Donde abajo dice «→ catálogo», léase esa sección.

**Las cinco entregas de PURSUE están 100% mapeadas** (ago 2026): todo video con caso individual verificado tiene su propia ficha narrativa; el resto —sin informe acompañante, comentario técnico, admisión de edición, morfología distintiva ni duración atípica— está embebido en uno de tres catálogos agregadores para que ninguno quede fuera del sitio: `dow-centcom-2020` (Release 01), `dow-uap-release02-catalog-2023` (Release 02, red clasificada) y `dow-uap-release04-05-catalog-2025` (Release 04-05, procedencia institucional directa). Ver la nota de cierre al final de esta sección.

**Tabla completa (todas las series de DVIDS mapeadas en el corpus, no solo PURSUE numerado)** — 158 documentos de video embebidos en 43 casos al cierre de esta sesión (ago 2026):

| Serie | Videos embebidos | Nota |
|---|---|---|
| `DOW-UAP-PR*` (Releases 01/02/04/05) | 111 | Ver tabla PURSUE arriba |
| `FBI-UAP-PR*` (Release 03) | 6 | Ver tabla PURSUE arriba |
| `AARO Case Resolution Reports` (`PR-001`…`PR-018` + 3 sin numerar) | 21 de 21 | Serie separada, no-PURSUE; catálogo completo en `aaro-case-resolution-reports` |
| Audiencia congresional Scott Bray (17 may 2022) | 2 | `uss-russell-2019` + `navy-2021-flyby` |
| Videos Navy históricos (2004/2014-15, ya desclasificados) | 3 | FLIR→`nimitz-2004`; GOFAST+GIMBAL→`roosevelt-2014` |
| Casos AARO resueltos hallados sueltos (`q=AARO video`, etc.) | 6 | Aguadilla (2), South Asian Object (2), Western US Objects (2) |
| Casos AARO resueltos individuales | 2 | Mt. Etna (1), Al Taqaddum (1) |
| Mosul Orb — adiciones (audiencia Senado + Middle East Object) | 2 | `mosul-orb-2016` |
| **Total** | **158 en 43 casos** | |

**Revisión dirigida de Release 02 (ago 2026, tras feedback del usuario)**: el descarte categórico de los 31 videos restantes de Release 02 no aplicaba el mismo criterio de "morfología/comportamiento distintivo" usado para rescatar 3 casos de Release 01. Revisión de las 31 descripciones completas encontró 2 más con valor real: `PR050` (formación de 4 objetos que sí coincide con su título, caso de control) y `PR054` (donde la AARO señala EXPLÍCITAMENTE que "las alteraciones digitales... influyen significativamente en el desempeño aparente" — la confirmación más limpia del patrón título-vs-descripción de todo el lote). Quedan ~29 sin caso propio, genuinamente sin informe ni comportamiento distintivo tras esta segunda pasada.

**Misma revisión aplicada a Release 04/05 (ago 2026)**: de los 19 videos restantes (11 de Release 04, 8 de Release 05), 2 calificaron: `PR115` trae un "AARO Comment" —formato poco común— explicando la física del parpadeo térmico en sensores IR, contenido pedagógico que no existe en el resto del corpus. `PR106` (hallado en una revisión posterior, un tercer paso de la misma auditoría) tiene un debrief acompañante (DOW-UAP-D089) con descripción morfológica real ('apariencia metálica', 'parte inferior reflectante') que el metraje de apenas 3-4 segundos útiles no logra sostener — el mismo grupo de debriefs que ya había producido `eastern-us-civilian-sensor-2019` (D090) y `atlantic-ocean-balloon-2020` (D091), pero que se había pasado por alto en la primera pasada. Los otros 17 se mantienen sin caso propio: se revisaron sus descripciones completas y no muestran comportamiento distintivo, admisión de edición, comentario técnico ni debrief acompañante.

**Barrido sistemático final sobre los 62 videos aún pendientes (ago 2026)**: dos pasadas grep sobre el `og:description` completo de los 62 restantes. La primera (`debrief|mission report|accompanying`) no encontró más casos con informe acompañante — confirma que `PR106`/D089 fue el último de ese patrón. La segunda (`AARO Comment|AARO assesses|...`) encontró un hallazgo genuino: `PR45` (id 1006105, Release 01) trae un "AARO Comment" explicando que el aumento aparente de tamaño del objeto en pantalla se debe al cierre de distancia de la propia plataforma, no al objeto → `middle-east-closing-distance-2020`. Es el reverso analítico de `PR115`/`gulf-america-thermal-camouflage-2019` (mismo género de comentario correctivo, geometría de observación en vez de artefacto de sensor).

**Tercera pasada, por morfología/comportamiento distintivo (ago 2026)**: sobre los 61 pendientes restantes, grep por señales de forma/comportamiento no cubiertas por las dos pasadas anteriores (`triangular|cube|disc-shaped|cylindric|rotat|hover|instantaneous|acceleration|trail|wake|no visible means|right angle|sharp turn|pulsat|split|merge|multiple areas of contrast|N area`). 3 coincidencias; 1 calificó: `PR052` (id 1007708, Release 02), un clip de 8:16 —varias veces más largo que el promedio del lote— donde la AARO señala múltiples cortes internos y que el segmento final probablemente repite una porción anterior en vez de continuar cronológicamente → `uso-formation-nonlinear-edit-2024`. Es el único expediente del lote donde la AARO cuestiona el orden temporal del clip, no solo su integridad. Los otros 2 (`PR097`/1007728, `PR099`/1007738 — mismo día, 23-25 sep 2019, CENTCOM, ~4h20 de diferencia) se revisaron completos y quedaron descartados: descripción genérica de seguimiento de sensor sin comportamiento distintivo verificable, aunque comparten un detalle notable —la cita de la AARO en `PR099` da la fecha del título como "23SEP19" mientras la ficha y el ID del video dicen "25SEP19", una inconsistencia interna en la propia cita oficial, no solo en el título del uploader— insuficiente por sí sola para sostener un caso propio.

Con esto, las tres pasadas de grep sobre los 61 pendientes restantes quedan agotadas: no quedan más candidatos con debrief, comentario técnico de la AARO, o morfología/comportamiento distintivo detectables por este método.

**Cuarta pasada, por duración atípica (ago 2026)**: en vez de palabras clave, se extrajo el campo "Video Duration" de los 60 restantes y se ordenó de mayor a menor. `PR058` (id 1007723, Release 02) resultó ser el video más largo de todo el lote: 10:48, casi el doble del siguiente (`PR052`, 8:16, ya construido). Su descripción revela una estructura inusual: el propio uploader compiló tres versiones sucesivas de la misma toma —acelerada 8x con el rótulo propio 'possible changes of shape', original procesada, y original sin editar— separadas por rótulos en pantalla. La descripción instrumental de la AARO, que cubre las tres versiones, no describe ningún cambio de forma → `three-versions-same-clip-2024`. El resto de duraciones (~290-300s) resultaron ser el largo estándar de ese sub-lote, no outliers.

**Quinta pasada, lectura manual completa de las 59 descripciones restantes (ago 2026)**: en vez de una nueva palabra clave, se leyó el cuerpo completo de la descripción visual de los 59 videos pendientes tras la cuarta pasada. Encontró lo que ninguna de las cuatro pasadas anteriores por palabra clave podía detectar: `PR123` a `PR127` (ids 1017805, 1017806, 1017788, 1017790, 1017791) son cinco archivos que la propia AARO señala como 'capturados de forma contemporánea' — el mismo evento sobre el océano Pacífico en 2019, documentado por tres capturas secundarias de un display de sensor IR y dos grabaciones de mano a simple vista que describen explícitamente 'varias fuentes de luz aparentes' (plural) → `pacific-ocean-uaptf-lights-2019`. A diferencia del resto del lote Release 02 (hallazgo en red clasificada tras la petición de ocho miembros de la Cámara, 6 mar 2026; no fue un FOIA), estos cinco llegaron a la AARO por transferencia directa de la UAPTF de la Armada en 2022 — cadena de custodia más trazable —, aunque solo se publicaron en DVIDS con la quinta entrega de PURSUE (7 ago 2026). Es el único caso de todo este barrido con más de dos fuentes documentales independientes y contemporáneas del mismo evento.

La misma lectura manual encontró un segundo hallazgo, menor pero real: `PR40` (id 1006093, Release 01) tiene una anotación hecha por el propio reportero original —no la AARO ni un analista posterior— quien pausó el video y trazó una línea blanca con la leyenda 'U/I SMALL THERMAL SIGNATURE' sobre el área de interés, en el momento mismo de reportar el evento → `middle-east-thermal-signature-annotation-2020`. Es el único expediente del corpus con una anotación de campo del testigo original preservada intacta por la AARO.

Con estos dos hallazgos, cinco señales independientes (debrief, AARO Comment, morfología/comportamiento por palabra clave, duración atípica, y lectura manual completa) se aplicaron sobre el pool de pendientes. La lectura manual —más lenta pero más completa que cualquier grep— es la que finalmente encontró los dos hallazgos de mayor valor analítico de las cinco pasadas; **lección operativa**: ninguna pasada automatizada por palabra clave detecta un patrón que depende de leer varias fichas relacionadas en conjunto (el 'capturado de forma contemporánea' que conecta PR123-127) ni una frase de fraseo variable que ningún término de búsqueda anticipado captura (la anotación de PR40). El barrido de esta sesión se da por agotado tras esta quinta pasada.

**Cierre del inventario · los 53 videos sin caso individual quedaron catalogados igual (ago 2026)**: agotado el barrido de búsqueda de contenido distintivo, quedaban 53 videos —8 de Release 01, 27 de Release 02, 14 de Release 04, 4 de Release 05— sin ninguna de las cinco señales, pero eso no significa que debieran quedar invisibles en el sitio: cada uno se mapeó a un catálogo agregador, sin narrativa individual pero con su video embebido y su origen documentado.
- Los 8 de Release 01 se sumaron al catálogo ya existente `dow-centcom-2020` (13→21 videos embebidos), que ya cubría el mismo tipo de expediente CENTCOM/INDOPACOM.
- Los 27 de Release 02 se agruparon en un catálogo nuevo, `dow-uap-release02-catalog-2023`, con la misma advertencia de cadena de custodia no sustanciada que el resto del lote de la red clasificada, PURSUE Release 02.
- Los 14 de Release 04 y 4 de Release 05 (procedencia institucional directa, sin el problema de custodia de Release 02) se agruparon en otro catálogo nuevo, `dow-uap-release04-05-catalog-2025`.

Con esto, **las cinco entregas de PURSUE quedan 100% mapeadas**: 117/117 videos tienen un video embebido en algún caso del corpus (individual o catálogo agregador), y 64 de esos 117 (55%) sostienen además una narrativa propia. El barrido de esta sesión —cinco pasadas de búsqueda de contenido distintivo más el cierre por catalogación— se da por completo.

**Barrido por siglas alternativas (ago 2026, tras pedido explícito del usuario)**: con PURSUE y la serie AARO CRR cerrados, se probaron 14 términos de búsqueda adicionales en DVIDS no usados hasta ahora —`UAPTF`, `unidentified anomalous phenomena`, `AARO`, `USSF-UAP`, `SPACECOM-UAP`, `ODNI-UAP`, `HPSCI-UAP`, `NGA-UAP`, `DIA-UAP`, `STRATCOM-UAP`, `AATIP`, `Project Blue Book`, `UFO`, `anomalous phenomena`— comparando cada resultado contra los 154 IDs de video ya embebidos en el corpus. De ~74 resultados únicos, solo 8 eran genuinamente nuevos, y de esos 8 solo uno era contenido real relacionado (los otros 7 son falsos positivos por coincidencia de sigla o palabra: un evento de tropas de STRATCOM 2013, un equipo de ingeniería civil también llamado "AARO", dos videos de la nebulosa de Orión del Hubble, un perfil de veterano, un sargento instructor, y un video del 4 de julio).

El hallazgo real: `950338`, "The Satellite Flaring Phenomenon" — una animación educativa oficial de la AARO/DoD que explica el mecanismo óptico de destello satelital (reflejo solar en antenas/paneles) como causa de mala identificación de UAP. No es metraje de un incidente, así que no encaja como documento embebido de un caso — se agregó como fuente de referencia (no embebida) en [[fbi-pilot-recurring-lights-2023-2024]], el único caso del corpus donde el testigo descarta explícitamente "destellos de Starlink" como explicación de las luces que reporta. Con este barrido, las siglas y organismos gubernamentales conocidos relacionados con UAP (AARO, UAPTF, FBI, además de los comandos combatientes) quedan cubiertos; no se descarta que aparezca contenido nuevo si DVIDS publica una entrega futura.

> **Corregido (ago 2026):** el Release 03 NO está vacío — el conteo "0" anterior era un falso negativo del método de búsqueda, no un hallazgo real. Sus 6 videos existen en DVIDS, pero bajo una serie de numeración completamente distinta, `FBI-UAP-PR*` (IDs 1010263-1010276), no `DOW-UAP-PR*` como el resto de las entregas — por eso ninguna búsqueda de `q=DOW-UAP` ni el tag `AARO061226` los encontraba. Descubiertos vía `q=FBI-UAP`. Ver sección abajo.


## Release 01 — 8 may 2026 (27 videos)

- [x] `PR19` · 05.01.2022 — unresolved-uap-report-middle-east-may-2022 → `dow-centcom-2020` · [ver](https://www.dvidshub.net/video/1006056)
- [x] `PR21` · 05.01.2022 — unresolved-uap-report-iraq-may-2022 → `dow-centcom-2020` · [ver](https://www.dvidshub.net/video/1006059)
- [x] `PR22` · 07.01.2022 — unresolved-uap-report-syria-july-2022 → `dow-centcom-2020` · [ver](https://www.dvidshub.net/video/1006060)
- [x] `PR23` · 12.01.2022 — unresolved-uap-report-iraq-december-2022 → `dow-centcom-2020` · [ver](https://www.dvidshub.net/video/1006062)
- [x] `PR26` · 10.01.2023 — unresolved-uap-report-united-arab-emirates-october-2023 → `dow-centcom-2020` · [ver](https://www.dvidshub.net/video/1006063)
- [x] `PR27` · 10.01.2023 — unresolved-uap-report-united-arab-emirates-october-2023 → `dow-centcom-2020` · [ver](https://www.dvidshub.net/video/1006067)
- [x] `PR28` · 01.01.2024 — unresolved-uap-report-greece-january-2024 → `dow-centcom-2020`, `greece-diamond-swir-2024` · [ver](https://www.dvidshub.net/video/1006073)
- [x] `PR29` · 06.01.2024 — unresolved-uap-report-united-arab-emirates-june-2024 → `uae-teardrop-reflection-2024` · [ver](https://www.dvidshub.net/video/1006074)
- [x] `PR31` · 10.01.2024 — unresolved-uap-report-syria-october-2024 → `dow-centcom-2020` · [ver](https://www.dvidshub.net/video/1006076)
- [x] `PR32` · 10.01.2024 — unresolved-uap-report-syria-october-2024 → `dow-centcom-2020` · [ver](https://www.dvidshub.net/video/1006078)
- [x] `PR33` · 10.01.2024 — unresolved-uap-report-syria-october-2024 → `dow-centcom-2020` · [ver](https://www.dvidshub.net/video/1006079)
- [x] `PR34` · 10.01.2023 — unresolved-uap-report-greece-october-2023 → `dow-centcom-2020`, `greece-sea-skimming-2023` · [ver](https://www.dvidshub.net/video/1006080)
- [x] `PR35` · 10.01.2023 — unresolved-uap-report-greece-october-2023 → `dow-centcom-2020`, `greece-sea-skimming-2023` · [ver](https://www.dvidshub.net/video/1006082)
- [x] `PR36` · 05.01.2020 — unresolved-uap-report-middle-east-may-2020 → `dow-centcom-2020` · [ver](https://www.dvidshub.net/video/1006083)
- [x] `PR37` · 01.01.2020 — unresolved-uap-report-middle-east-2020 → `dow-centcom-2020`(https://www.dvidshub.net/video/1006087)
- [x] `PR38` · 01.01.2013 — unresolved-uap-report-middle-east-2013 → `eight-pointed-star-2013` · [ver](https://www.dvidshub.net/video/1006088)
- [x] `PR39` · 01.01.2020 — unresolved-uap-report-middle-east-2020 → `dow-centcom-2020`(https://www.dvidshub.net/video/1006089)
- [x] `PR40` · 01.01.2020 — unresolved-uap-report-middle-east-2020 → `middle-east-thermal-signature-annotation-2020` · [ver](https://www.dvidshub.net/video/1006093)
- [x] `PR41` · 01.01.2020 — unresolved-uap-report-middle-east-2020 → `dow-centcom-2020`(https://www.dvidshub.net/video/1006094)
- [x] `PR42` · 01.01.2020 — unresolved-uap-report-middle-east-2020 → `dow-centcom-2020`(https://www.dvidshub.net/video/1006097)
- [x] `PR43` · 01.01.2025 — unresolved-uap-report-africa-2025 → `dow-centcom-2020`(https://www.dvidshub.net/video/1006159)
- [x] `PR44` · 01.01.2020 — unresolved-uap-report-middle-east-2020 → `dow-centcom-2020`(https://www.dvidshub.net/video/1006104)
- [x] `PR45` · 01.01.2020 — unresolved-uap-report-middle-east-2020 → `middle-east-closing-distance-2020` · [ver](https://www.dvidshub.net/video/1006105)
- [x] `PR46` · 01.01.2024 — unresolved-uap-report-indopacom-2024 → `football-shaped-projections-2024` · [ver](https://www.dvidshub.net/video/1006106)
- [x] `PR47` · 01.01.2023 — unresolved-uap-report-indopacom-2023 → `three-objects-fixed-formation-2023` · [ver](https://www.dvidshub.net/video/1006107)
- [x] `PR48` · 01.01.2024 — unresolved-uap-report-indopacom-2024 → `dow-centcom-2020`(https://www.dvidshub.net/video/1006110)
- [x] `PR49` · 01.01.2026 — unresolved-uap-report-department-army-2026 → `dow-centcom-2020`(https://www.dvidshub.net/video/1006111)

## Release 02 — 22 may 2026 (50 videos)

- [x] `PR050` · 08.26.2022 — 4-uap-formation-iran-26-aug-2022-over-water-callsign → `four-object-formation-iran-2022` · [ver](https://www.dvidshub.net/video/1007706)
- [x] `PR051` · 01.01.2021 — syrian-uap-instant-acceleration → `syria-instant-acceleration-2021` · [ver](https://www.dvidshub.net/video/1007707)
- [x] `PR052` · 06.01.2024 — uap-uso-formation-callsign-mission → `uso-formation-nonlinear-edit-2024` · [ver](https://www.dvidshub.net/video/1007708)
- [x] `PR053` · 10.15.2022 — cigar-shaped-fast-spherical-uap-clip-15-oct-22 → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007709)
- [x] `PR054` · 08.01.2022 — spherical-uap-erratic-movement-callsign-mission-2022 → `spherical-erratic-editing-artifact-2022` · [ver](https://www.dvidshub.net/video/1007711)
- [x] `PR055` · 11.23.2020 — spherical-uap-over-afg-and-out-clouds-23-nov-2020 → `spherical-afghanistan-2020` · [ver](https://www.dvidshub.net/video/1007713)
- [x] `PR056` · 06.01.2024 — spherical-uap-pulsing-over-water-callsign → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007718)
- [x] `PR057A` · 01.01.2023 — spherical-uap-clouds → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007720)
- [x] `PR058` · 06.24.2024 — callsign-mission-uap → `three-versions-same-clip-2024` · [ver](https://www.dvidshub.net/video/1007723)
- [x] `PR059` · 06.01.2020 — nag-uap-1-jun-20 → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007727)
- [x] `PR060` · 04.12.2021 — spherical-uap-callsign-2021-04-12-obj-2 → `spherical-uap-quad-clip-2021` · [ver](https://www.dvidshub.net/video/1007734)
- [x] `PR061` · 04.12.2021 — spherical-uap-callsign-2021-04-12-vid-0 → `spherical-uap-quad-clip-2021` · [ver](https://www.dvidshub.net/video/1007735)
- [x] `PR062` · 04.12.2021 — spherical-uap-callsign-2021-04-12-vid-1 → `spherical-uap-quad-clip-2021` · [ver](https://www.dvidshub.net/video/1007739)
- [x] `PR063` · 04.12.2021 — spherical-uap-callsign-2021-04-12-vid-2 → `spherical-uap-quad-clip-2021` · [ver](https://www.dvidshub.net/video/1007740)
- [x] `PR064` · 07.01.2017 — afsoc-kabul-uap-jul-2017 → `pursue-release-2026` · [ver](https://www.dvidshub.net/video/1007741)
- [x] `PR065` · 04.24.2024 — uscg-c-144-tyndall-uap-2-tic-tac-ir-hot-24-april-2024 → `tyndall-uscg-tictac-2024`, `pursue-release-2026` · [ver](https://www.dvidshub.net/video/1007777)
- [x] `PR066` · 04.24.2024 — uscg-c-144-tyndall-uap-1-tic-tac-ir-hot-24-april-2024 → `tyndall-uscg-tictac-2024` · [ver](https://www.dvidshub.net/video/1007778)
- [x] `PR067` · 03.25.2022 — multiple-spherical-uap-uso-near-sub-callsign-2022-03-25-and-out- → `pursue-release-2026` · [ver](https://www.dvidshub.net/video/1007779)
- [x] `PR068` · 01.23.2020 — iir-1-666-s0151-23-video-footage-unidentified-aerial-phenomenon- → `reeves-foia-classified-network-2023` · [ver](https://www.dvidshub.net/video/1007780)
- [x] `PR069` · 01.01.2022 — f-18-flir-uap → `pursue-release-2026` · [ver](https://www.dvidshub.net/video/1007781)
- [x] `PR070` · 02.13.2023 — iir-1-655-s0301-23-eglin-afb-aircrew-observed-unidentified-aeria → `pursue-release-2026` · [ver](https://www.dvidshub.net/video/1007783)
- [x] `PR071` · 02.12.2023 — usaf-ang-f-16c-callsign-callsign-shoots-down-uap-over-lake-huron → `lake-huron-2023` · [ver](https://www.dvidshub.net/video/1007784)
- [x] `PR072` · 03.01.2022 — administrative-revision-iir-1777-j0032-22-kazakhstan-uap-vicinit → `pursue-release-2026` · [ver](https://www.dvidshub.net/video/1007788)
- [x] `PR073` · 11.01.2022 — iir-1-655-s0053-23-several-unidentified-aerial-phenomenon-encoun → `pursue-release-2026` · [ver](https://www.dvidshub.net/video/1007790)
- [x] `PR074` · 06.01.2022 — callsign-missionhd-20220613 → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007791)
- [x] `PR075` · 06.09.2021 — 09jun2021-platform-observed-uap-ecs → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007795)
- [x] `PR076` · 01.03.2021 — 03-january-2021-callsign-mission-observes-uap → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007804)
- [x] `PR077` · 11.02.2020 — 2-november-2020-callsign-callsign-observes-and-tracks-uap-1-2 → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007809)
- [x] `PR078` · 11.02.2020 — 2-november-2020-callsign-callsign-observes-and-tracks-uap-2-2 → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007812)
- [x] `PR079` · 10.29.2020 — 29-october-2020-callsign-mission-observes-3-fast-moving-uaps → `three-fast-moving-uap-2020` · [ver](https://www.dvidshub.net/video/1007816)
- [x] `PR080` · 10.20.2020 — 20-october-2020-callsign-callsign-observes-uap → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007803)
- [x] `PR081` · 10.18.2020 — 18-oct-2020-callsign-observes-uap → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007805)
- [x] `PR082` · 10.16.2020 — 16-oct-2020-callsign-views-uap → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007807)
- [x] `PR083` · 10.07.2020 — 7-october-2020-callsign-observes-uap → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007808)
- [x] `PR084` · 09.17.2020 — 17-sept-2020-callsign-observes-uap → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007810)
- [x] `PR085` · 09.16.2020 — 16-sept-2020-callsign-callsign-observes-uap → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007796)
- [x] `PR086` · 12.01.2019 — uap-dec-2019-east-coast → `pursue-release-2026` · [ver](https://www.dvidshub.net/video/1007797)
- [x] `PR087` · 09.05.2020 — 05-september-2020-callsign-uap → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007799)
- [x] `PR088` · 08.31.2020 — 31-aug-callsign-callsign-observes-uap → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007800)
- [x] `PR089` · 08.31.2020 — 31-aug-callsign-callsign-observes-uap-part2 → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007712)
- [x] `PR090` · 08.24.2020 — 24-aug-2020-callsign-mission-observes-uap → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007719)
- [x] `PR091` · 08.21.2020 — 21-aug-callsign-observes-uap-persian-gulf → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007716)
- [x] `PR092` · 08.08.2020 — 08-aug-2020-callsign-callsign-uap-observation → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007715)
- [x] `PR093` · 05.05.2020 — may-05-2020-gulf-arabia-callsign-platform-dual-uap → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007721)
- [x] `PR094` · 02.13.2020 — callsign-mission-hd-2020-02-13 → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007722)
- [x] `PR095` · 05.05.2020 — may-05-2020-gulf-arabia-callsign-platform-dual-uap → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007725)
- [x] `PR096` · 07.03.2018 — hh11-03-july-2018-uaps → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007726)
- [x] `PR097` · 09.25.2019 — hi-res-callsign-observes-uap-25sep19-2135z → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007728)
- [x] `PR098` · 01.01.2019 — ufos-formation-over-persian-gulf → `pursue-release-2026` · [ver](https://www.dvidshub.net/video/1007737)
- [x] `PR099` · 09.23.2019 — hi-res-callsign-observes-uap-25sep19-1715z → `dow-uap-release02-catalog-2023`(https://www.dvidshub.net/video/1007738)

## Release 04 — 10 jul 2026 (19 videos)

- [x] `PR024` · 01.01.2023 — unresolved-uap-report-middle-east-2023 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014100)
- [x] `PR030` · 01.01.2023 — unresolved-uap-report-middle-east-2023 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014102)
- [x] `PR100` · 01.01.2023 — unresolved-uap-report-yellow-sea-2023 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014096)
- [x] `PR101` · 01.01.2024 — unresolved-uap-report-south-china-sea-2024 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014097)
- [x] `PR102` · 01.01.2024 — unresolved-uap-report-east-china-sea-2024 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014098)
- [x] `PR103` · 01.01.2024 — unresolved-uap-report-east-china-sea-2024 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014099)
- [x] `PR104` · 01.01.2025 — unresolved-uap-report-yellow-sea-2025 → `yellow-sea-star-2025` (caso ya existente, se agregó el video) · [ver](https://www.dvidshub.net/video/1014101)
- [x] `PR105` · 01.01.2025 — unresolved-uap-report-east-china-sea-2025 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014103)
- [x] `PR106` · 01.01.2020 — unresolved-uap-report-eastern-united-states-2020 → `eastern-us-metallic-reflective-2020` · [ver](https://www.dvidshub.net/video/1014104)
- [x] `PR107` · 01.01.2020 — unresolved-uap-report-eastern-united-states-2020 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014105)
- [x] `PR108` · 01.01.2020 — unresolved-uap-report-western-united-states-2020 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014106)
- [x] `PR109` · 01.01.2015 — unresolved-uap-report-eastern-united-states-2015 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014108)
- [x] `PR110` · 01.01.2020 — unresolved-uap-report-eastern-united-states-2020 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014112)
- [x] `PR111` · 01.01.2020 — unresolved-uap-report-eastern-united-states-2020 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014114)
- [x] `PR112` · 01.01.2019 — unresolved-uap-report-eastern-united-states-2019 → `eastern-us-civilian-sensor-2019` · [ver](https://www.dvidshub.net/video/1014128)
- [x] `PR113` · 01.01.1996 — unresolved-uap-report-western-united-states-1996 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014119)
- [x] `PR114` · 01.01.2016 — unresolved-uap-report-atlantic-ocean-2016 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1014121)
- [x] `PR115` · 01.01.2019 — unresolved-uap-report-gulf-america-2019 → `gulf-america-thermal-camouflage-2019` · [ver](https://www.dvidshub.net/video/1014123)
- [x] `PR116` · 01.01.2020 — unresolved-uap-report-atlantic-ocean-2020 → `atlantic-ocean-balloon-2020` · [ver](https://www.dvidshub.net/video/1014124)

## Release 05 — 7 ago 2026 (15 videos)

- [x] `PR117` · 09.08.2021 — unresolved-uap-report-gulf-oman-2021 → `gulf-of-oman-2021` · [ver](https://www.dvidshub.net/video/1017793)
- [x] `PR118` · 09.08.2021 — unresolved-uap-report-gulf-oman-2021 → `gulf-of-oman-2021` · [ver](https://www.dvidshub.net/video/1017795)
- [x] `PR119` · 09.08.2021 — unresolved-uap-report-gulf-oman-2021 → `gulf-of-oman-2021` · [ver](https://www.dvidshub.net/video/1017798)
- [x] `PR120` · 09.08.2021 — unresolved-uap-report-gulf-oman-2021 → `gulf-of-oman-2021` · [ver](https://www.dvidshub.net/video/1017800)
- [x] `PR121` · 09.08.2021 — unresolved-uap-report-gulf-oman-2021 → `gulf-of-oman-2021` · [ver](https://www.dvidshub.net/video/1017802)
- [x] `PR122` · 09.08.2021 — unresolved-uap-report-gulf-oman-2021 → `gulf-of-oman-2021` · [ver](https://www.dvidshub.net/video/1017803)
- [x] `PR123` · 01.01.2019 — unresolved-uap-report-pacific-ocean-2019 → `pacific-ocean-uaptf-lights-2019` · [ver](https://www.dvidshub.net/video/1017805)
- [x] `PR124` · 01.01.2019 — unresolved-uap-report-pacific-ocean-2019 → `pacific-ocean-uaptf-lights-2019` · [ver](https://www.dvidshub.net/video/1017806)
- [x] `PR125` · 01.01.2019 — unresolved-uap-report-pacific-ocean-2019 → `pacific-ocean-uaptf-lights-2019` · [ver](https://www.dvidshub.net/video/1017788)
- [x] `PR126` · 01.01.2019 — unresolved-uap-report-pacific-ocean-2019 → `pacific-ocean-uaptf-lights-2019` · [ver](https://www.dvidshub.net/video/1017790)
- [x] `PR127` · 01.01.2019 — unresolved-uap-report-pacific-ocean-2019 → `pacific-ocean-uaptf-lights-2019` · [ver](https://www.dvidshub.net/video/1017791)
- [x] `PR134` · 01.01.2025 — unresolved-uap-report-middle-east-2025 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1017792)
- [x] `PR136` · 01.01.2023 — unresolved-uap-report-middle-east-2023 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1017796)
- [x] `PR142` · 01.01.2025 — unresolved-uap-report-middle-east-2025 → `dow-uap-release04-05-catalog-2025`(https://www.dvidshub.net/video/1017797)
- [x] `PR149` · 01.01.2023 — unresolved-uap-report-middle-east-2023 → `dow-uap-release04-05-catalog-2025` · [ver](https://www.dvidshub.net/video/1017799)

## Release 08 — 20 nov 2026 (3 videos)

Etiqueta `AARO112026`, publicados el 20 nov 2026 (la página de DVIDS da «Date Taken» 01.01.AAAA como marcador de año, o la fecha de preparación del archivo, nunca el día del suceso). Los tres son de CENTCOM, sin parte acompañante ni comentario de la AARO, y por decisión del dueño cada uno tiene ficha propia:

| Código | DVIDS | Ficha |
|---|---|---|
| DOW-UAP-PR166 (IR, 20 s, 2020) | 1030270 | `middle-east-ir-contrast-2020` |
| DOW-UAP-PR168 (EO/IR, 54 s, 2026) | 1030274 | `middle-east-two-contrasts-2026` |
| DOW-UAP-PR169 (EO/IR, 13 s, 2023) | 1030277 | `middle-east-eoir-track-2023` |

**PR167 no aparece**: `/unit/AARO` lista solo los tres; los IDs 1030255–1030300 (y 1030100–1030450 por título) se recorrieron uno a uno; 1030271, 1030272 y 1030275 dan 404 y 1030273 y 1030276 son videos ajenos. El buscador de DVIDS no indexa la etiqueta, así que su silencio no prueba nada.

## Release 09 — 11 dic 2026 (3 audios)

Publicados el 11 dic 2026 en DVIDS como «Briefings» (Date Taken 07.29.1952): son las tres partes del audio de la rueda de prensa del general Samford del 29 jul 1952, no vídeos de sensor. Van en el visor de `washington-dc-1952` (type `video`, role `documento`), junto a su transcripción nueva DOW-UAP-D267.

| Código | DVIDS | Ficha |
|---|---|---|
| DOW-UAP-PR171 (rueda de Samford, parte 1) | 1032655 | `washington-dc-1952` |
| DOW-UAP-PR172 (parte 2) | 1032660 | `washington-dc-1952` |
| DOW-UAP-PR173 (parte 3) | 1032662 | `washington-dc-1952` |

La entrega trae 78 PDF (D214–D277, FAA-UAP-D001–D012, NARA-UAP-D001–D002). Montados en fichas: D215, D216, D225, D235, D267 y extractos de D265 y D266 en `washington-dc-1952`; D233 en `nash-fortenberry-1952`; D268–D273, D275 y FAA-UAP-D001–D004 en `roosevelt-2014`; D250 y un extracto de D221 en la ficha nueva `newport-news-langley-1952`. Los 59 restantes se listan en `/releases/09` (`data/release-documents.json`) con enlace a war.gov hasta que el espejo `pursue-uap-documents-2026` de archive.org sume la carpeta Release_09. El listado oficial fecha D276 el 18 jul 2005; el memorando sitúa el suceso en 2026.

## Serie separada · AARO Case Resolution Reports (hallada vía `q=Anomaly+Resolution+Office`)

Búsqueda más amplia que `q=DOW-UAP` destapó **27 videos adicionales**, ninguno relacionado con PURSUE: son la serie propia de la AARO (`PR-001`…`PR-018`, EUCOM/AFRICOM) más metraje de audiencias públicas (Senado, panel de la NASA). Todos con evaluación oficial adjunta como texto.

- [x] Serie `PR-001`…`PR-018` (18 videos) + 3 adicionales sin numeración PR (961723, 962722, 964843) — **catálogo completo (21/21) embebido en `aaro-case-resolution-reports`** (ago 2026, tras "continua el mapping"): la ficha original solo embebía 8 como "muestra representativa" y describía el resto sin haberlos leído todos; al completar el catálogo se corrigió también un conteo erróneo heredado de esa muestra parcial ("5 aves" cuando en realidad son 2) y se descubrió una categoría de resolución no representada en la muestra original: "objeto físico confirmado, sin rasgos que ameriten más análisis" (5 expedientes: PR-012, 013, 014, 015, 018). Desglose final verificado sobre los 21: 2 aves, 6 globo (≥95% confianza), 1 "no anómalo", 1 "en análisis", 5 "objeto confirmado sin rasgos relevantes", 6 sin resolver por falta de telemetría.
- [x] `Middle East Red Balloon 2024` — mismo caso agregado
- [x] `Middle East Object` (2022) + audiencia completa del Senado (19 abr 2023) — agregados a `mosul-orb-2016`
- [x] `South Asian Object 1/2` — caso propio `south-asian-object-2023` (resuelto: aeronave comercial + artefacto de compresión)
- [x] `Western U.S. Objects` (2 versiones) — caso propio `western-us-objects-2021` (resuelto: 3 aeronaves comerciales confirmadas por radar)

## Serie separada · FBI-UAP-PR (Release 03, hallada vía `q=FBI-UAP`)

Los 6 videos del Release 03 (12 jun 2026) — que la búsqueda `q=DOW-UAP` y el tag `AARO061226` no encontraban — usan la serie `FBI-UAP-PR001`…`PR006` (IDs DVIDS 1010263-1010276), con evaluación de credibilidad del testigo hecha explícitamente por el FBI (no la AARO). Dos grupos temáticos distintos:

- [x] `FBI-UAP-PR001` "Triangle-Orbs" (nov 2021) — `PR002` "Red Orb Rotation" (mar 2022) — `PR003` "Orbs Over the Pond" (oct 2024, autenticado por el gobierno) — `PR004` (jul 2025, 2 testigos) → agregados en `northeastern-us-orbs-2021-2025`: 4 avistamientos dentro de un radio de 25 millas en el mismo tramo rural del noreste de EE.UU. a lo largo de casi 4 años. Documentos de respaldo referenciados (FBI-UAP-D004 a D010) no localizados como activos independientes en DVIDS.
- [x] `FBI-UAP-PR005`/`PR006` "Narrative Statement 3-1"/"3-2" (2023) → caso `aaro-mother-orb-2023` (era ficha propia, `western-sensitive-site-recreation-2023`, fusionada el 30 oct 2026): recreaciones digitales (no metraje real) de un incidente de 2 días cerca de un sitio sensible de seguridad nacional en el oeste de EE.UU., reportado por un agente especial federal, preparadas por el FBI a pedido del Departamento de Guerra en 2026.

**Bonus del mismo barrido** (`q=orb+UAP`, `q=plasma+UAP`): los videos oficiales de **FLIR** (id 955825), **GOFAST** (956683) y **GIMBAL** (956955) —los tres videos Navy más famosos del ciclo UAP moderno, ya desclasificados desde 2020— también están espejados en DVIDS. Se agregaron a `nimitz-2004` (FLIR) y `roosevelt-2014` (GOFAST + GIMBAL), que antes solo tenían una imagen de contexto sin el video primario.

**Segunda pasada — diff de IDs vs. corpus (`q=UAP` paginado, todo tipo video)**: se generó una lista completa de IDs de video que devuelve DVIDS para `q=UAP` y se comparó contra los ya catalogados, revelando series adicionales no descubiertas por los términos de búsqueda anteriores:
- **`NASA-UAP-D008`…`D025`+** (IDs 1007870-1010337): audio histórico de misiones Apollo/Mercury (incluida la entrevista con Gordon Cooper de 1962 que `pursue-release-2026` ya cita). DVIDS los clasifica como `type=video` pero son pistas de audio — el schema del sitio no soporta `type: "audio"` todavía, así que no se embebieron; pendiente de decisión sobre si vale la pena extender el visor.
- **`FBI-UAP-PR007`** "Slow-moving Objects" (id 1017801, Release 05): coincide exactamente con el caso ya existente `fbi-thermal-slow-objects-2026` (que solo tenía los PDF D032/D033) — se agregó el video real de la primera noche.
- **"Puerto Rico Objects"** (id 944204) + reconstrucción STK (id 955936): el metraje FLIR original y la reconstrucción de trayectoria del caso Aguadilla 2013 — se agregaron ambos a `aguadilla-2013`, que antes solo tenía una foto de contexto.
- **Video de la audiencia Scott Bray, 17 may 2022** (id 843593): la misma incursión de julio 2019 del caso `uss-russell-2019`, exhibida ante el Congreso, con lenguaje de resolución más categórico ("reclassified as unmanned aerial systems") que el ya citado en el caso — se agregó como documento y se amplió el texto.
- [x] id 843620 ("Navy 2021 Flyby video", exhibido junto al de USS Russell en la misma audiencia de Bray) → caso propio `navy-2021-flyby`.
- [x] id 944201 ("Mt. Etna Object", dic 2018, resuelto por la AARO como globo a 170 km de la caldera con confianza moderada) → caso propio `mt-etna-object-2018`.
- [x] id 960331 ("Al Taqaddum Object", hallado vía `q=AARO+video`; oct 2017, Irak, 17 min continuos resueltos por la AARO como racimo de globos con análisis de píxeles + geolocalización del aeróstato) → caso propio `al-taqaddum-balloons-2017`.

**Tercera pasada (`q=CIA/DOE/Army/NGA/NRO-UAP`, `q=unidentified anomalous phenomena`, `q=AARO video`, `q=Malmstrom/Skinwalker/balloon shootdown`)**: sin más hallazgos nuevos — los resultados fueron o bien contenido ya catalogado, o falsos positivos de keyword genérico (ej. "NRO-UAP" solo trae videos institucionales de la NRO sin relación). Se revisaron también los 27 casos del backlog visual E21 buscando sus nombres/eventos en DVIDS (Aguadilla ya cerrado arriba; jellyfish-iraq-2018 y afghanistan-isr-disc-2020 son metraje filtrado por Corbell/Knapp, nunca liberado oficialmente — sin mirror esperable en DVIDS; *corrección, oct 2026*: el de Afganistán sí estaba en DVIDS como DOW-UAP-PR055, 1007713, y su ficha se fusionó en `spherical-afghanistan-2020`). Barrido de DVIDS considerado agotado por ahora.
