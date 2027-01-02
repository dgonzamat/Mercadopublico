# Inventario de candidatos · casos UAP que faltan (4 dic 2026)

Pedido del dueño (4 dic 2026): un inventario como el de críptidos ([`inventario-criptidos.md`](inventario-criptidos.md)), con los casos OVNI/UAP famosos o bien documentados que no están en el archivo. Lo hicieron dos agentes en paralelo, uno para las Américas y otro para el resto del mundo, cruzando cada candidato con las 540 fichas de ese día (índice y `grep` por lugar, testigo y expediente) y con [`registros.md`](registros.md).

## Método

«Verificada: sí» quiere decir que la fuente se abrió desde el contenedor y contiene el episodio; «parcial», que existe y se abrió, pero no se leyó la parte que decide el caso (o el OCR no se lee y falta renderizar); «no», que solo la citan terceros y no se pudo abrir (se da el motivo). Regla de entrada de [`/proximo-caso`](../.claude/commands/proximo-caso.md) §1c (3 dic 2026): solo entra lo que testigos, prensa o una autoridad tomaron en su momento por un ovni; los virales recientes los cubre el barrido diario. El tier es una estimación a la baja con la regla de `CLAUDE.md` › Modelo de probabilidad citada; los S quedan provisionales hasta que el verificador compruebe la regla 1 (y la 11 con un solo sensor). La clase solo se nombra cuando una fuente la propone. **Toda conclusión de una tarjeta de Blue Book citada aquí sale del OCR y se confirma sobre la imagen antes de redactar; la tarjeta no es la resolución del caso** (`CLAUDE.md` › Evidencia).

Comprobación del orquestador (4 dic 2026), sobre una muestra de tres fuentes «sí»: Damon 1965 (la tarjeta dice «UNIDENTIFIED» en el OCR, mal leído), Hansard del 14 may 1991 sobre el Alitalia (existe y recoge la pregunta) y Nueva Delhi 1951 («Case listed as UNIDENTIFIED»). Las tres se sostienen.

**Fuentes primarias**: Project Blue Book en archive.org (`collection:project-blue-book`; la lista de «unknowns» de Don Berliner en nicap.org solo sirvió de guía), los expedientes DEFE 24 del Ministerio de Defensa británico (espejo de ufoscans.com, porque nationalarchives.gov.uk da 403), Hansard, las fichas del GEIPAN, las notas del FBIS en `archive.org/details/CIAUFO`, el archivo OVNI de la Aeronautica Militare, el expediente penal del paso Diátlov y comunicados oficiales.

**Relación con lo ya en curso**: Kirtland/Manzano 1980 (Américas, n.º 26) es el candidato que se descartó el 4 dic en `/proximo-caso` por no hallar el escaneo de la AFOSI; sigue igual. El Yukón 2023 (Américas, n.º 1) ya aparece como contexto en `lake-huron-2023`: decidir si va como ficha propia o como ampliación.

## Américas (27 candidatos)

### Tabla principal (27 candidatos, por prioridad)

| # | Candidato (lugar, fecha) | País | Fuente primaria (URL · verificada) | Clase probable | Tier estimado (regla) | Interés | Esfuerzo | Nota |
|---|---|---|---|---|---|---|---|---|
| 1 | Objeto derribado sobre el centro del Yukón, 11 feb 2023, 15:41 EST | CA | Declaración de la ministra Anand, `canada.ca/en/department-national-defence/news/2023/02/minister-anandprovides-an-important-national-security-update.html` · sí (WebFetch: «small, cylindrical object», ~40.000 pies, derribado por aviones asignados al NORAD; recuperación con las FF. AA. y la RCMP) | *humana_clasificada* o *mundano_natural* (globo); ninguna fuente abierta aquí fija el objeto | S (regla 7: radar del NORAD y cazas que lo siguen) | alto (el único derribo en espacio aéreo canadiense; CA tiene 11 fichas, ninguna después de 2001) | bajo | La ficha `lake-huron-2023` lo menciona como contexto, sin ficha propia. Decidir si va aparte o como ampliación. Curl a canada.ca da 000; WebFetch sí entra. **Hecha** (4 dic 2026): ficha propia `yukon-derribo-2023` (n.º 654), tier S por la regla 7 con la 1 y la 2, clase globo según la evaluación de Biden del 16 feb 2023. |
| 2 | Objeto sobre el hotel Bonaventure, Montreal, 7 nov 1990 | CA | Resumen del informe del agente François Lippe (policía de la Comunidad Urbana de Montreal) y del informe Haines y Guénette (1992) en `caelestia.be/montreal.html` · parcial (lo leído es un resumen escéptico de tercero; el parte policial y *La Presse* del 8 nov 1990 no se abrieron) | *mundano_natural* (luz reflejada en cristales de hielo de nubes altas, según caelestia.be) | S provisional (regla 1: dos fotos de 30 s de *La Presse* con cámara y lente conocidas, más policías y testigos identificados); si las fotos no coinciden, A (regla 2: parte policial del día) | alto (el caso canadiense más conocido; moneda de la Real Casa de la Moneda de 2020) | medio (falta el parte de la SPVM o la prensa del día) | **En espera** (11 dic 2026): ninguna fuente primaria de la época se pudo abrir; *La Presse* del 8 nov 1990 está en BAnQ, que bloquea el acceso automático; el parte de Lippé (exp. #25-901107-059) y el informe de Haines y Guénette (1992) no están en línea. Causa propuesta por caelestia.be: pilar de luz de las luces de la piscina en cristales de hielo. |
| 3 | Dos ayudantes del sheriff, Damon (Texas), 3 sep 1965, 23:00 | US | Blue Book `1965-09-9372331-Damon-Texas` · sí (OCR: tarjeta «UNIDENTIFIED» y relato de los dos ayudantes; Berliner los nombra: Billy McCoy y Robert Goode) | *indet* según la tarjeta; ninguna causa propuesta en lo leído | A o B (regla 8: los dos vieron juntos, un testimonio; regla 4 si hay parte oficial de esa semana, regla 10 si llega semanas después) | alto (clásico de las «unknowns» de Blue Book; policías como testigos) | bajo | Hay un segundo identificador, `1965-09-6978122-Damon-Texas-9915-`, casi vacío. **Hecha** (4 dic 2026): `damon-texas-1965` (n.º 655), tier A por el plazo (informe de primera mano a los tres días) y la regla 8, *sin_propuesta*: Blue Book descartó Antares por la subida vertical. |
| 4 | Foto de Shell Alpert, estación de la Guardia Costera de Salem (Massachusetts), 16 jul 1952 | US | Blue Book `1952-07-8580333-BEVERLYMASS` · sí (OCR: carta del 21 jul 1952 con la foto y el análisis del Photo Reconnaissance Laboratory, que no halla reflejos de los objetos en los autos) | *mundano_natural* (artefacto fotográfico o reflejo; el laboratorio lo insinúa por la falta de reflejos; Berliner: «photographed through window of photo lab») | A (regla 6, por analogía: foto de un operador institucional identificado, sin más testigos independientes) | alto (una de las fotos ovni más reproducidas) | bajo | Otros dos expedientes de Salem en julio de 1952: `1952-07-6982286-Salem-Massachusetts` y `1952-07-7274460-Salem-Massachusetts-1501-`; leerlos antes de redactar. **Hecha** (4 dic 2026): `salem-alpert-1952` (n.º 656), tier S (reglas 3, 11 y 5), clase reflejo en la ventana según el examen de Blue Book de octubre de 1963. |
| 5 | Persecución en Gloster Meteor y 150 militares en la base aérea de Gravataí (Porto Alegre), oct–nov 1954 | BR | Blue Book `1954-12-6962652-PortoAlegre-Brazil`, informe ATIC 212753 / IR-39-55 del agregado aéreo en Río · sí (OCR: un mayor de la FAB persigue el objeto en un Meteor; días después, 150 efectivos de la FAB en Gravataí ven dos objetos, separados en grupos) | sin propuesta en lo leído | B (regla 9: el agregado transmite el relato de un mayor sin nombre); A si aparece el expediente de la FAB en el Arquivo Nacional | alto (caso brasileño célebre; BR solo tiene 13 fichas) | medio | **Hecha**: creada como ficha 669 (`porto-alegre-1954`, 4 dic 2026), tier B, clase Venus como propuesta débil y discutida. El fondo OVNI del Arquivo Nacional (`BR DFANBSB ARX`, SIAN) exige cuenta gov.br; no se pudo consultar. |
| 6 | Vuelo VASP 169 (Fortaleza–São Paulo), comandante Gérson Maciel de Britto, 8 feb 1982 | BR | Relato en `ufology.patrickgross.org/htm/pp-sng1982.htm` (Gross) · no para la fuente primaria (el informe de Britto a VASP y lo del CINDACTA no se abrieron; SIAN pide cuenta gov.br; el artículo de *Journal of Scientific Exploration* de 2013 no cargó) | *mundano_natural* (Venus, propuesta de astrónomos según el resumen del artículo de JSE en los resultados de búsqueda) | A provisional (tripulación y pasajeros; el radar del CINDACTA es dudoso según Gross: primero no ve nada, luego «confirma») | alto (el caso de aviación más famoso de Brasil) | alto (sin documento oficial abierto) | Buscar en SIAN por «VASP», «169» o «PP-SNG» dentro del fondo ARX. |
| 7 | Interceptor F-89 y radar, Goose Bay (Labrador), 13 feb 1956 | CA | Blue Book `1956-02-7340519-GooseBay-Labrador` · sí (OCR: tarjeta «UNIDENTIFIED»; un objeto verde y rojo rodea al avión, contacto de radar, se apaga cuando el avión se acerca a 8 millas) | *indet* según la tarjeta | S (regla 3: radar de a bordo con su tripulación) | medio (hueco de CA en los 50; Berliner lo da como «unknown») | bajo | Berliner nombra al piloto Bowen y al operador de radar Crawford. **Hecha** (4 dic 2026): `goose-bay-f89-1956` (n.º 657), tier S (regla 7, radar de tierra y de los dos F-89 sobre el mismo blanco, y regla 2), *sin_propuesta*. |
| 8 | Tres blancos de radar GCA, base de Goose (Labrador), 13 sep 1951 (01:00 GMT del 14) | CA | Blue Book `1951-09-7009325-GooseAFB-Labrador` · sí (12 págs. leídas sobre la imagen, y la copia NARA NAID 28939635: tarjeta «UNIDENTIFIED», fuente «Radar Operators», tres objetos; IR-18-51 del NEAC, 11 oct 1951, e IR-231-51 del MATS, 31 oct 1951; plano de trayectorias; extractos de Grudge con fecha 10 sep y dos objetos) | instrumento/sensor_radar (calentamiento del radar planteado en el IR-18-51, discutido y no refutado) | A (reglas 3 y 11: registro del radar sin parte de sus operadores en plazo) | — | — | **Creada como ficha 653** (`goose-gca-1951`, 4 dic 2026). El OCR «4 Radar Operators» era falso: son dos operadores. |
| 9 | F-94 que no alcanza una luz, torre de Goose y tripulación de una aerolínea, Goose Bay, 2 may 1953 | CA | Blue Book `1953-05-6384753-GooseAFB-Labrador` y `1953-05-6384762-130Mi3WofGooseAFB-Labrador` · sí (13 pp. leídas sobre la imagen: mensaje de Pepperrell, SACINTSUM n.º 726, IR-27-53 e IR-28-53 del NEAC, hoja de trabajo del ATIC) | misid/astronómico/Luna para la capa del F-94 (hoja del ATIC, «Moon in the eastern sky»; dos pasos); el NEAC propuso fenómeno meteorológico | A (reglas 2, 4, 5 y 8; sin instrumento: el radar de a bordo y el de tierra no captaron el objeto) | — | — | **Creada como ficha 673** (`goose-f94-1953`, 4 dic 2026). Son dos episodios: el F-94 a las 03:05 GMT y la aerolínea a las 08:25 GMT, a unos 190 km. |
| 10 | Objeto ámbar que invierte el rumbo, North Bay (Ontario), 12 abr 1952 | CA | Blue Book `1952-04-6311977-NorthBayOntario-Canada` · sí (23 pp. leídas sobre la imagen: tarjeta «Unknown»; informe de la RCAF sin fecha, firmado por F. Spector; mensajes del agregado aéreo del 18 abr y 1 may; IR-168-52 del 7 may; informe semanal de la embajada; recortes de prensa) | sin propuesta (tasa base AARO FY2024) | B (regla 8: Rossell y McRae juntos, un testimonio; plazo y regla 10: el informe de la RCAF, sin fecha, llega a las tres semanas) | — | — | **Creada como ficha 660** (`north-bay-1952`, 4 dic 2026). Horas en conflicto: 20:30 (prensa), 21:30 (RCAF y tarjeta), 22:30 (agregado). |
| 11 | Esfera luminosa vista en siete departamentos de Uruguay (Rocha a Soriano), 7 jul 1958, 20:30; por la tarde (14:33) una tripulación de Air France avisó a Carrasco de una luminosidad, y a las 20:30 la vio un avión de Iberia | UY | Blue Book `1958-07-8850128-Uruguay` (5 pp.: tarjeta sin fecha; IR-71-58 del agregado aéreo en Montevideo, teniente coronel J. Craig Teller, 29 oct 1958, F-6, con la traducción del informe del CIOVI) · sí | *mundano_natural* (tarjeta de Blue Book: «Was Astronomical: Meteor»); el CIOVI concluyó que «was directed by an intelligence» | A (varios testigos identificados en 14 declaraciones anexas, archivadas aparte) | — | — | **Creada como ficha 651** (`uruguay-bola-luminosa-1958`, 4 dic 2026). GCAT: sin reentrada fechada el 7 jul 1958 (tres piezas de la cofia del Sputnik 3 con «1958?»). Incluye el caso de la familia en la carretera a Minas, km 76. |
| 12 | Foto del «disco» de la hacienda Iberia y Puerto Maldonado (Madre de Dios), 19 jul (1951 según la tarjeta) | PE | Blue Book `1951-07-7008029-LimaPeru` · sí (OCR: tarjeta «Other: HOAX», «Photos examined and determined to be […] hoax by Peruvian Air Force»; recorte de *El Comercio* con el relato de más de 300 testigos) | *mundano_natural* (fraude fotográfico, según la Fuerza Aérea del Perú en la tarjeta) | B (regla 6: foto sin operador identificado ni procedencia; los 300 testigos solo los da la prensa) | — | — | **Creada como ficha 681** (`puerto-maldonado-1951`, 5 dic 2026), con verificador independiente, parches contrastados y lectores ciegos; ver la ficha y docs/hallazgos-verificacion.md |
| 13 | Quince a veinte objetos de colores sobre el aeropuerto central de la Ciudad de México, 13 dic 1957, 9:35 | MX | Blue Book `1957-12-6970497-ColAnahuac-Mexico` · sí (tarjeta «Unknown», formulario, dos hojas de dibujos y carta del testigo del 14 dic; respuesta de la Fuerza Aérea del 15 ene 1958) | *mundano_natural* débil (globos, según una nota sin firma; otra nota propone nubes o remolinos de polvo) | B (un testigo identificado; los demás sin nombre; reglas 9 y 10) | medio (hueco de MX en los 50) | bajo | **Hecha**: anahuac-1957 (num 666). |
| 14 | Cilindro negro que corre sobre el agua del lago Erie junto a una lancha, 25 jul 1954 | CA | Blue Book `1954-07-8715116-LakeErie` · sí (6 pp. leídas sobre la imagen: tarjeta «Other: UNIDENTIFIED»; informe del FBI de Cleveland 62-1204, 4 nov 1954, enviado al ATIC por la OSI el 10 ene 1955; no hay informe propio del depósito) | *mundano_natural* (natural: «small form of tidal wave», Robert Hauser; propuesta débil, no refutada) | B (dos pasos: el aviso del 26 jul solo se conoce de segunda mano; primer testimonio el 21 sep) | — | — | **Creada como ficha 661** (`lago-erie-1954`, 4 dic 2026). País CA: el FBI sitúa la lancha en aguas canadienses, 1,5 millas al este de Middle Sister (Ontario). |
| 15 | Dos esferas naranjas sobre el mar, Mayagüez (Puerto Rico), 14 may 1952, entre las 19:00 y las 19:30 | PR | Blue Book `1952-05-9613512-Mayagnez-PuertoRico` · sí (4 pp. leídas sobre la imagen: tarjeta «Unknown»; IR-24-52 del ala de inteligencia del 55.º Ala de Reconocimiento Estratégico, 19 may 1952, capitán McAdams) | sin propuesta (tasa base AARO FY2024) | A (informe de primera mano a los 5 días; regla 8: cinco testigos desde el mismo risco, un testimonio) | — | — | **Creada como ficha 658** (`mayaguez-1952`, 4 dic 2026). Los nombres están tachados en el expediente; no se usan los de Berliner. |
| 16 | Jimmy Carter y miembros del Club de Leones, Leary (Georgia), 1969 | US | Formulario del International UFO Bureau (no de NICAP) firmado el 18 sep 1973, leído sobre la imagen de NARA; carta de Hewes del 14 sep 1973; UFO Investigator de NICAP (feb 1977), Enquirer (8 jun 1976) y hoja 78-1 de la NASA en NAID 6277769; AFCRL-70-0691 (lanzamientos de Eglin del 6 ene 1969) · sí | espacial/cohete (nube de bario de KAY, Justus 2016 y Sheaffer 2020); alternativa Venus (Sheaffer 1977, NASA 1978) | B (regla de plazo y regla 10) | — | — | **Creada como ficha 652** (`leary-carter-1969`, 4 dic 2026). Fecha: octubre de 1969 en el formulario; 6 ene 1969 según la sede del Club de Leones (Sheaffer); las dos en la ficha. |
| 17 | Objeto redondo y plateado, río Rogue cerca de Gold Beach (Oregón), 24 may 1949 | US | Blue Book 1949-05-6312945-RogueRiver-Oregon (tarjeta «AIRCRAFT» en formulario de 1963) + informes de la OSI 19D OSI 24-14 (20 jul, 28 jul y 9 ago 1949) y AF Form 112 de Ames (copias NICAP del microfilme) + SR14 caso X · sí | misid/aeronave débil (cometa de radar de la OSI; el «AIRCRAFT» de la tarjeta lo refuta el registro; el SR14 lo da como «good UNKNOWN») | B (cinco testigos juntos = un testimonio, regla 8; primer papel oficial a 20 días, Plazo y regla 10) | medio | bajo | **Hecha**: rogue-river-1949 (num 665). |
| 18 | Objeto «similar a un globo» a unos 55.000 pies sobre el norte de Colombia, 3 feb 2023 | CO | Comunicado 003/2023 de la FAC (4 feb 2023), `fac.mil.co/es/comunicados/comunicado-0032023` · sí; Ryder (3 feb), cancillería china (6 feb) y cancillería de Costa Rica vía Reuters/VOA (6 feb) | *adversaria* (globo; el Pentágono y China hablan de un globo chino sobre Latinoamérica sin nombrar a Colombia; China se disculpó con Costa Rica por el globo del 2 feb) | A (reglas 5 y 11) | — | — | **Creada como ficha 663** (`colombia-globo-2023`, 4 dic 2026). Sin visual alojable: exenta en `VISUAL_CERRADO_POR_LICENCIA`, barrido en registros. |
| 19 | Aterrizaje y cuatro seres, Venado Tuerto (Santa Fe), oct 1963 | AR | Blue Book `1963-10-9735589-VenadoTuerto-SantaFe-Argentina` · sí (OCR: tarjeta «insufficient data», «not investigated by AF»; traducción del relato del testigo, que dice que disparó) | sin propuesta | B (un solo testigo, sin documentación oficial argentina leída) | — | — | **Creada como ficha 682** (`monte-maiz-1963`, 5 dic 2026), con verificador independiente, parches contrastados y lectores ciegos; ver la ficha y docs/hallazgos-verificacion.md |
| 20 | Fragmentos de objetos caídos del cielo, Argentina, may–jun 1962 | AR | Blue Book `1962-06-8667478-Argentina` (77 KB de OCR, fuente «Dept of State», embajada en Buenos Aires) · parcial (la tarjeta dice «insufficient data» y menciona «Physical specimens»; el cuerpo del OCR no se lee bien) | sin propuesta; revisar GCAT por restos espaciales | B (relatos de prensa transmitidos por la embajada, regla 9) | medio | alto | **Creada como ficha 691** (`san-juan-fragmento-1962`, 11 dic 2026): el episodio central es el fragmento de San Juan del aerograma A-149; clase sin_propuesta tras dos pasos. |
| 21 | Objetos que sobrevuelan Guanarito (Portuguesa), 19 nov 1952 | VE | Blue Book `1952-11-9170034-Guanarito-Venezuela` · sí (2 pp.: tarjeta «Was Aircraft»; IR-172-52 del agregado Kirkpatrick, 20 nov 1952, fuente prensa local sin testigos con nombre) | *mundano_natural* (avión, según la tarjeta; la única confirmación venezolana del expediente es de agosto de 1952 y sobre otro avistamiento) | B (regla 9) | — | — | **Creada como ficha 662** (`guanarito-1952`, 4 dic 2026). Fecha corregida: 19 nov, no 9 nov (el «9» salía del identificador de archive.org). |
| 22 | Seis grupos de luces en formación, Ciudad Juárez y El Paso, 14–15 sep 1952 | MX/US | Blue Book `1952-09-6383354-ELPASO-TEXAS` · sí (OCR: tres civiles, un ingeniero; comentario «optical phenomena», «possibly») | *mundano_natural* (fenómeno óptico, propuesto en la tarjeta) | A (varios testigos; Berliner nombra al ingeniero R. J. Portis) | — | — | **Creada como ficha 675** (`el-paso-juarez-1952`, 4 dic 2026), con verificador independiente, parches contrastados y lectores ciegos; ver la ficha y docs/hallazgos-verificacion.md |
| 23 | Objeto con estela visto a mediodía en el interior de Uruguay (Sarandí del Yí, Rivera y un lugar tachado), 4 may 1958, 12:00–13:00 | UY | Blue Book `1958-05-7227300-Uruguay` · sí (22 pp. leídas sobre la imagen: tarjeta «4 May 58», 1300 local, 5 min, «Insufficient Data for Evaluation»; tres fichas del CIOVI e informe al Servicio de Inteligencia de la FAU; el OCR leía «95 mins» y «25 May 55») | sin propuesta | A (tres testigos independientes identificados ante el CIOVI; sin instrumento: la foto del fotógrafo no está en la copia) | medio (UY) | medio | **Creada como ficha 674** (`uruguay-cilindro-1958`, 4 dic 2026). El expediente incluye otro caso: piloto sobre Laguna del Sauce–Pan de Azúcar, 25 may 1958, pp. 7–15 (candidato a ficha). 1958-06-8846350 (5 jun 58, «Meteor») y 1962-09-7204222 (22 sep 62, «Probably balloon») son otros sucesos. |
| 23b | Piloto de un Piper ve un objeto con forma de trompo que se detiene y parte hacia el mar, entre Laguna del Sauce y Pan de Azúcar (Maldonado), sobre la base aeronaval Capitán Curbelo, 25 may 1958, 15:50 | UY | Blue Book `1958-05-7227300-Uruguay`, pp. 7–15 · sí (tarjeta «25 May 58», «Insufficient Data»; comentario «In all probability this was a meteor sighting, however without the duration this cannot be concluded»; ficha del piloto e informe del CIOVI con mapa; la ficha da «19 y 30» y la tarjeta, 1550 local) | astronómica (meteoro, la tarjeta) | B (un solo testigo) | medio (UY) | medio | **Creada como ficha 689** (`laguna-del-sauce-1958`, 11 dic 2026), con verificador independiente y parches contrastados. |
| 24 | Foto de un disco en la zona de la bahía de Guantánamo, 21 abr 1960, entre las 10:00 y las 12:00 | CU | Blue Book `1960-04-7812168-GuantanamoBay-Cuba` · sí (8 pp. leídas sobre la imagen: tarjeta «Prob Reflection»; hoja DD 95 del Ejército; nota de AFCIN-1B1 del 3 jun; carta del Ejército en el Caribe del 24 jun con la diapositiva; análisis del laboratorio del ATIC del 30 jun; carta del 8 jul; copia de la foto) | instrumento/película (reflejo de una lámpara en una ventana, laboratorio del ATIC) | B (precisiones 6 y 11: foto no publicada en su época, fotógrafo tachado y sin declaración propia; nadie vio el objeto) | — | — | **Creada como ficha 670** (`guantanamo-1960`, 4 dic 2026). Quien pidió el original fue la inteligencia del Ejército; el escaneo trae la foto, no los tres negativos de 4 × 5. |
| 25 | Objeto en forma de cigarro, Edmonton (Alberta), 18 jun 1959 | CA | Blue Book `1959-06-8406826-Edmonton-Alberta-Canada` · parcial (OCR casi ilegible; Berliner lo da como «unknown», testigos A. Cavelli y R. Blessin con prismáticos) | por fijar | A o B (dos testigos juntos, regla 8) | — | — | **Creada como ficha 683** (`artico-dew-1959`, 5 dic 2026), con verificador independiente, parches contrastados y lectores ciegos; ver la ficha y docs/hallazgos-verificacion.md |
| 26 | Luces sobre la zona de pruebas de Kirtland y el depósito de Manzano (Nuevo México), 8 ago–3 sep 1980 | US | Formulario de la AFOSI (Det 1700, 8 sep 1980) · no (solo transcripciones de CUFON y espejos de textfiles; no se halló el escaneo del FOIA) | sin propuesta; el caso se liga a Bennewitz y a desinformación de la AFOSI | A provisional (guardias identificados y documento oficial del mes), si el documento es auténtico | medio (muy citado; `dulce-schneider-1979` menciona a Bennewitz) | alto | La autenticidad del memorando del 14 ago 1980 está en discusión; un verificador debe hallar el escaneo. |
| 27 | Un objeto blanco visto con prismáticos por un sargento de la agregaduría, Santiago, 28 mar 1950 | CL | Blue Book `1950-03-9614453-Santiago-Chile` y otros dos de San Bernardo y Valparaíso · parcial (el OCR habla de «planet»; no se leyó la tarjeta) | *mundano_natural* probable (Venus, en el OCR del expediente) | A (testigo militar identificado con documentación oficial) | — | — | **Creada como ficha 676** (`santiago-1950`, 4 dic 2026), con verificador independiente, parches contrastados y lectores ciegos; ver la ficha y docs/hallazgos-verificacion.md |

### Descartados

| Candidato | Motivo |
|---|---|
| Coyame (Chihuahua), 25 ago 1974, choque con una avioneta | Sin fuente primaria: el relato de radar sale de un memorando de 1992 de un grupo ufológico y solo un blog cita un *Heraldo de Chihuahua* del 27 oct 1974; los dos gobiernos lo niegan. |
| «Charlie Redstar», Carman (Manitoba), 1975–1976 | Los partes a la RCMP solo constan en la obra de Rutkowski y de Grant Cameron; el buscador de Library and Archives Canada da 403 desde el contenedor. Reabrir si se consiguen los partes. |
| Base aérea Boiso Lanza (Uruguay), 1980 | La búsqueda no halló el caso ni un informe del CRIDOVNI; solo notas sobre la comisión. |
| Beverly (Massachusetts), 22 abr 1966 | Ningún identificador de `project-blue-book` lleva Beverly en 1966 (`1966-04-7102613-Salem-Mass` es otro suceso, «AIRCRAFT»); no está en la lista de Berliner. Pista sin expediente. |
| Arrey (Nuevo México), 24 abr 1949, Charles B. Moore | Berliner lo da como «unknown», pero no hay identificador con Arrey ni entre los 44 de abril de 1949; el expediente está en `ProjectBlueBook_1940s_case_files` (archive.org), según la tanda 32. |
| Informes de la CEFAE y el CIAE argentinos (2015–2024) | Se leen desde el 11 dic 2026 (red sin restricciones; la URL redirige a www.argentina.gob.ar). Casi todo son casos mundanos sin suceso célebre; salieron la **ficha 693** (`espiral-h2a-2017`, informe 2017) y la **694** (`rincon-del-doll-1991`, informe 2021). Campo de Mayo 1972, Bariloche 1995 y Aguadilla 2013 ya estaban. |

### Ya en el archivo

- Gimbal y GoFast (2015): `roosevelt-2014`.
- Derribos de febrero de 2023 (Alaska, Yukón, Hurón): `lake-huron-2023` y `chinese-balloon-montana-2023`; el Yukón con ficha propia, `yukon-derribo-2023`.
- Goose Bay, BOAC 1954: `boac-centaurus-1954`.
- Volcán de Fuego, 17 ene 1953 (la «unknown» de Guatemala de Berliner): `volcan-fuego-1953`.
- Canal de Panamá, 1958: `panama-canal-zone-1958`. Bermudas 1962: `bermudas-1962`. Paget 1949: `paget-bermudas-1949`.
- Trancas 1963: `trancas-1963`. Petare 1954: `petare-1954`. Bogotá, T-33, 1964: `bogota-t33-1964`. Cuba, MiG, 1967: `cuba-mig-1967`.
- Barra da Tijuca 1952: `barra-da-tijuca-1952`. Trindade 1958: `trindade-1958`. Colares/Operación Prato: `colares-1977`. Noche oficial de los ovnis 1986: `noite-oficial-1986`. Varginha: `varginha-1996`.
- Sunchubamba 1957 (el «Sudehobamba» de Blue Book): `sunchubamba-cajamarca-1957`. Lima 2019 (DIFAA): `lima-difaa-2019`.
- Falcon Lake, Shag Harbour, Clarenville, Carp, Yukón 1996: sus fichas homónimas. Campeche 2004 y Nimitz 2004: `campeche-2004`, `nimitz-2004`. Aguadilla 2013: `aguadilla-2013`.

### Límites de acceso

- `navair.navy.mil/foia` da 403 (curl y WebFetch). `loc.gov` (Chronicling America) no respondió en esta sesión (000), así que no se cotejó prensa de época.
- El SIAN del Arquivo Nacional (fondo `BR DFANBSB ARX`) exige iniciar sesión con gov.br.
- Library and Archives Canada da 403 al buscador; canada.ca solo entra por WebFetch.
- Varios OCR de Blue Book salen vacíos o ilegibles (El Mojan 1952, Puerto Ordaz 1953, Maracaibo 1960, Caracas 1961, Ramey 1960, Edmonton 1959): renderizar las páginas.

## Europa, Asia, África, Oriente Medio y Oceanía (22 candidatos)

### Tabla principal (22 candidatos, por prioridad)

| # | Candidato (lugar, fecha) | País | Fuente primaria (URL · verificada) | Clase probable | Tier estimado (regla) | Interés | Esfuerzo | Nota |
|---|---|---|---|---|---|---|---|---|
| 1 | Alitalia MD-80 (I-DAWC) y el «misil» sobre Lydd (Kent), 21 abr 1991, hacia las 20:00 GMT (21:00 hora de verano) | GB | DEFE 24/1953/1, https://www.ufoscans.com/raw/British%20UFO%20Files/defe-24-1953.pdf · **sí**, leído sobre la imagen: caso en pp. 65, 67–79, 81–91, 102 y 123 (partes del controlador y del supervisor, nueve fotos del radar, formulario del capitán, carta de cierre de HQ MATO del 16 jul 1991). Hansard, 14 may 1991 · **sí** | sin propuesta (el MoD descarta misil del Ejército y globo meteorológico; sin actividad espacial conocida) | A (prec. 4, 5 y 8; reglas 1 y 13: el eco se sitúa 10 NM detrás y es lento, no coincide con el cruce) | — | — | **Creada como ficha 650** (`lydd-alitalia-1991`, 4 dic 2026). Extracto de 16 pp. montado como `prueba`. El número de vuelo AZ284 no figura en las fuentes leídas. |
| 2 | Vuelo BA5061 (Boeing 737) en el descenso a Manchester-Ringway, 6 ene 1995, 18:48 | GB | Hansard, 18 dic 1996 (c661W) y 5 feb 1996 (c31W) · **sí**; informe del grupo de cuasicolisiones (JAWG, n.º 2/95 en la reproducción) en *UFO Times* n.º 40 (BUFORA, mar–abr 1996, pp. 6–8, archive.org) · **sí** (reproducción mecanografiada, no facsímil); parte del controlador de aproximación, DEFE 24/1961 p. 381, y nota del 30 ene, p. 380 · **sí**; *Daily Express*, 28 ene 1995 (BUFORA Newsfile n.º 27) · **sí** | sin propuesta (el grupo juzgó improbables ala delta, ultraligero y aeromodelos, sin pruebas de vuelo militar; causa «Unassessable») | A (prec. 4 y 8: llamada de la tripulación en la grabación de radio del mismo día; sin instrumento que registre el objeto, regla 1) | alto | — | **Creada como ficha** `manchester-ba5061-1995` (4 dic 2026). Los pilotos discrepan sobre las luces; la ficha recoge las dos lecturas. |
| 3 | Defensa antiaérea soviética sobre Pereslavl-Zalesski y Zagorsk, noche del 21 mar 1990 | RU | Nota del FBIS (CIA C05517677/C00200880), https://archive.org/download/CIAUFO/estimatedPubDateTakes12--foreignPressNote--fbPn91-003---ussrDoc_0005517677_text.pdf · **sí** (el comandante Tretiak cita el informe del coronel general Maltsev: luces pulsantes de 20:03 a 23:30 al noreste de Moscú, una fotografiada, señales ópticas y térmicas en las pantallas de los interceptores); nota FB PN 90-123 del 22 may 1990 («General Maltsev comments») y *Rabochaya Tribuna* (abr 1990) · **no** (no se localizaron) | sin propuesta | A (varios testigos independientes y documentación oficial de la época; según la misma nota, los radares de tierra no registraron el objeto, así que no hay instrumento que coincida: prec. 1) | alto (es el caso militar soviético que el propio mando hizo público) | medio | **Creada como ficha 687** (`pereslavl-1990`, 11 dic 2026); la FB PN 90-123 salió de The Black Vault (CIA C05516709). |
| 4 | Fenómeno en el cielo de Ivdel, 17 feb 1959 (expediente penal del paso Diátlov) | RU | Expediente penal, hoja 227 (carta del 16 mar 1959 de la jefa de la estación meteorológica de Ivdel, Piguzova, y la técnica Tokareva, al jefe de policía), escaneo y traducción en https://dyatlovpass.com/case-files-227?lid=1 · **sí** (6:50–7:05 hora local, «estrella» con cola que se convierte en una gran bola con halo, de sur a noreste) | sin propuesta (la tesis de un misil o cohete circula en la literatura; hay que hallar quién la propone y comprobar el lanzamiento) | B (prec. 8 y 10: dos observadoras juntas, y el informe llega un mes después) | — | — | **Creada como ficha 684** (`ivdel-1959`, 5 dic 2026), con verificador independiente, parches contrastados y lectores ciegos; ver la ficha y docs/hallazgos-verificacion.md |
| 5 | Los seis «platillos» falsos de Sheppey a Clevedon, 4 sep 1967 | GB | DEFE 24/1986/1 (MoD), página del espejo https://www.ufoscans.com/defe-24-1986-1-2/ · **parcial** (solo se leyó el resumen: el expediente documenta el engaño, llamado «Operation Aeneid», y las consultas posteriores); el expediente de 1967 de los Archivos Nacionales (publicado en mar 2011) · **no** (sin referencia confirmada) | mundano_natural · fraude (los fabricaron estudiantes del Royal Aircraft Establishment de Farnborough para su semana benéfica, según la BBC y The Guardian de 2011) | A (documentación policial y militar de la época, muchos testigos) | alto (es el engaño ovni británico más célebre; la policía y el Ejército volaron un «platillo») | medio | **Creada como ficha 688** (`sheppey-platillos-1967`, 11 dic 2026). La fuente de la época es el diario de operaciones del escuadrón 22 (AIR 27/3039), transcrito en DEFE 24/1986/1; «Operation Aeneid» no aparece en los papeles leídos. |
| 6 | La «cruz voladora» de Devon: dos policías la siguen de Holsworthy a Hatherleigh, 24 oct 1967 | GB | Hansard, 8 nov 1967, https://api.parliament.uk/historic-hansard/commons/1967/nov/08/unidentified-flying-object-north-devon · **sí**; memorando de W. P. Cassell, S4 (Air), 19 dic 1967, AIR 20/11612 f. 146 (2.ª página, reproducida por Ian Ridpath) · **sí**, leído sobre la imagen; The Times y Daily Mirror, 25 oct 1967 · **sí** (recortes en ianridpath.com) | misid astronómico (Venus): el memorando lo aplica expresamente a los policías, con la reserva de DI55 | B (prec. 8, 9 y 10; memorando a ocho semanas) | alto (caso de oleada de 1967, muy citado y recurrente en la prensa del suroeste) | medio | **Hecha**: creada como ficha 679 (`devon-cruz-1967`, 4 dic 2026). Visual: folio 146 como `documento`. AIR 20/11889 y 11890 (papeles de la cruz) no están digitalizados; el parte policial del día no se halló. |
| 7 | Kölmjärv (Norrbotten): un «cohete fantasma» cae en un lago, 19 jul 1946 | SE | Informes del Instituto de Investigación de la Defensa sueco (FOA): misión del 20–21 jul y trabajos del 20 jul al 10 ago 1946, escaneos en https://www.ufoscans.com/003171/ y https://www.ufoscans.com/000724/ · **parcial** (se leyeron los resúmenes y se bajó el escaneo 003171, de una página en sueco sin texto legible por máquina; falta renderizarlo y leerlo) | sin propuesta (los informes no hallaron restos metálicos; el FOA duda de que un proyectil de ~3 m llegara tan lejos) | A (prec. 5: informe militar de primera mano del día siguiente; testigo identificado, Knut Lindbäck, según la prensa) | alto (es el episodio más famoso de los cohetes fantasma, con búsqueda militar en el lago) | medio (sueco; rendir el escaneo) | **Creada como ficha 686** (`kolmjarv-1946`, 8 dic 2026), con verificador independiente, parches contrastados y revisión de la clasificación en dos pasos; ver la ficha y docs/hallazgos-verificacion.md |
| 8 | Globo blanco sobre Sendai, jun 2020 | JP | Ministerio de Defensa japonés, 14 feb 2023: los objetos con forma de globo de Kagoshima (nov 2019), Sendai (jun 2020) y Aomori (sep 2021) se presumen con fuerza globos de reconocimiento chinos · **no** (mod.go.jp y mofa.go.jp dan 403 desde el contenedor; Al Jazeera, 15 feb 2023, https://www.aljazeera.com/news/2023/2/15/japan-warns-china-of-airspace-violation-as-spy-balloons-suspected, leída: «strongly suspects» tres entradas desde 2019, sin nombrar Sendai) | adversaria (globo de vigilancia chino, según el Ministerio de Defensa) | A (prec. 12: muchas fotos civiles sin fotógrafos identificados ni expediente) | alto (fue el «ovni» más comentado de Japón en 2020 y volvió con el globo chino de 2023) | medio (fuentes en japonés; antes de redactar, citar dónde se le llamó ovni) | **Creada como ficha 692** (`sendai-globo-2020`, 11 dic 2026) sobre el comunicado del Ministerio de Defensa del 14 feb 2023 (leído en mod.go.jp desde el navegador) y Jiji, que lo sitúa en Sendai; Kagoshima 2019 y Aomori 2021 quedan en la misma ficha como contexto. |
| 9 | Luces azul verdosas alrededor de un helicóptero de la policía, Birmingham, 2 may 2008, 22:50 hora local (21:50 UTC en el informe) | GB | Informe Airprox 055/08 del UK Airprox Board, dentro de DEFE 24/2450/1, https://www.ufoscans.com/raw/British%20UFO%20Files/defe-24-2450-1.pdf, y en el Report Number 20 de la junta, pp. 226–227 · **sí**, leído sobre la imagen; cartas del MoD del 24 nov y 11 dic 2008 (pp. 39, 10), correo del Birmingham UFO Group (p. 13) y del Birmingham Mail citado (p. 41) | misid · aeronave (la junta: «unidentified ac» pequeña y probablemente no metálica; aeromodelo del piloto, objetado por la BMFA, no descartado) | A (prec. 4, 2 y 8; regla 1: los radares no muestran nada) | — | — | **Hecha**: west-midlands-2008 (num 667). Airprox como tarjeta de enlace (copyright del UKAB); extracto de 2 pp. con las cartas del MoD como `documento`. |
| 10 | Objeto en forma de cigarro sobre el aeródromo de Nueva Delhi (Safdarjung), 15 mar 1951, 10:20 | IN | Blue Book `1951-03-7007194-NewDelhi-India` · sí (7 pp. leídas sobre la imagen: tarjeta «UNIDENTIFIED»; IR-24-51 del capitán Tillotson, 26 mar 1951; declaración adjunta; télex TT-126 de mayo de 1952) | *mundano_natural* (avión, según la tarjeta; causa discutida, no refutada) | A (reglas 2 y 5; regla 8; en el límite del plazo) | — | — | **Creada como ficha 659** (`nueva-delhi-1951`, 4 dic 2026). La portada lista una declaración con nombre que el resto del informe tacha: no se usa. |
| 11 | Objeto seguido por radar y por dos pilotos de la Fuerza Aérea de Zimbabue, Bulawayo, 22 jul 1985 | ZW | BUFORA Bulletin n.º 21 (may 1986), informe de Cynthia Hind, https://www.ufoscans.com/bufora-bulletin-no-21-may-1986/ · **parcial** (se leyó la página: pilotos C. Cordy-Hedge y T. R. van Rooyen, contacto de radar; «evaluación oficial»: probable globo de la agencia espacial francesa) | mundano_natural · misid (globo estratosférico del CNES, según la evaluación que recoge el boletín) | A (S solo si aparece el registro del radar coincidente: prec. 1 y 3) | — | — | **Creada como ficha 685** (`bulawayo-1985`, 5 dic 2026), con verificador independiente, parches contrastados y lectores ciegos; ver la ficha y docs/hallazgos-verificacion.md |
| 12 | Trece luces sobre el cuartel de Tern Hill (Shropshire), 7 jun 2008, 23:03, filmadas por un cabo | GB | DEFE 24/2625/1 pp. 107-112, 120-122 y 143, y DEFE 24/2624/1 pp. 211-230 (ufoscans) · **sí** (correos del Ejército y del Ministerio; nota de la BBC del 25 jun y páginas de The Sun archivadas) | mundano_natural · misid (farolillos de una boda, según el gerente del hotel Tern Hill Hall; el Ministerio no investigó más el 26 jun 2008) | A (prec. 6; regla 8) | — | — | **Creada como ficha 664** (`tern-hill-2008`, 4 dic 2026). La guía de 2013 trae dos erratas: 6 jun por 7 jun y la portada de The Sun en 2009 por 25 jun 2008. |
| 13 | Una patrulla de Mirage IV seguida por un avión desconocido, Nancy, 15 oct 2004 | FR | GEIPAN, ficha 2004-10-01631, https://www.cnes-geipan.fr/fr/cas/2004-10-01631 · **sí** (clase D, «inexpliqué»; el jefe de patrulla vio un punto 15–20 s y lo tomó por un caza; los controladores no tenían traza) | sin propuesta (el GEIPAN no propone causa; el testigo habla de un caza, sin identificar) | A (prec. 4 y 8) | medio (uno de los tres casos aeronáuticos D del GEIPAN) | bajo (la ficha es corta y no trae documentos adjuntos) | Los otros dos D aeronáuticos ya están: `orange-caritat-1951` y `air-france-3532-1994`. **Descartado**: ya figuraba en «Descartados como caso propio (sep 2026)» de `docs/registros.md`; se redactó el 4 dic 2026 sin consultarlo y el dueño mantuvo el descarte (fuente de cuatro frases, sin parte ni documento). |
| 14 | Triángulo oscuro sobre Villers-lès-Luxeuil (Alto Saona), 26 nov 2019 | FR | GEIPAN, ficha 2019-11-50872, https://www.cnes-geipan.fr/fr/cas/2019-11-50872 · **sí** (clase D1; descarta solo el dron militar; el Robin DR400 queda con fiabilidad 0,45 y el Mirage 2000-5F con 0,275); informe de encuesta (41 pp., 20 ene 2025) y cuestionarios T1/T2 (R162, R163) · **sí** (leídos enteros) | misid aeronave/avión: Robin DR400, propuesta débil y no refutada | B (prec. 8 y 10) | medio | bajo | **Hecha**: villers-luxeuil-2019 (num 668). Sin visual por licencia (© CNES), exención en `VISUAL_CERRADO_POR_LICENCIA`. |
| 15 | Cierre del aeropuerto de Baotou (Mongolia Interior) por un objeto en el radar, 11 sep 2010, 20:00 | CN | China Daily, «Top 10 UFO sightings» (10 dic 2010) · **no** (la URL da 404); Shanghai Daily · **no** (pide inicio de sesión) | sin propuesta | A, o B si solo queda la prensa (la oficina de tráfico aéreo de Hohhot lo vio «en su equipo de vigilancia», según China Daily citada por terceros) | medio (tercer cierre de aeropuerto chino de 2010, tras Hangzhou) | medio | Dos versiones de la distancia (4 o 40 km); `hangzhou-2010` es el precedente de formato. |
| 16 | Un caza persigue un objeto sobre una escuela de vuelo militar de Hebei (Cangzhou), 19 oct 1998 | CN | *Hebei Daily* (1998), citado por la AFP · **no**; SCMP, https://scmp.com/article/435752/aliens-invade-china · **no** (403) | sin propuesta | B mientras no aparezca la nota del diario oficial | medio (el «único ovni confirmado» de China según la prensa occidental, fórmula sin fuente) | alto (fuentes en chino; la de Wikipedia habla de «sin imágenes de radar») | Solo entra si se lee la nota del *Hebei Daily* o su despacho de la AFP. |
| 17 | Estelas a unos 55.000 ft vistas por un piloto de F-84G de la Fuerza Aérea griega cerca de Volos, 13 nov 1958, 08:10 GMT | GR | Blue Book `1958-11-7202271-Volos-Greece` · sí (4 pp. leídas sobre la imagen: tarjeta; IR-702-58 del agregado adjunto Blitch, 26 nov 1958, B-3; hoja de análisis del ATIC) | aeronave (ATIC: «no doubt produced by an A/C»; el radar siguió al F-84G y no al desconocido) | B (reglas 9 y 10) | — | — | **Creada como ficha 671** (`volos-f84g-1958`, 4 dic 2026). La ficha 2 del informe es otro caso (20 nov, meteoro frente a Omán). GCAT sin caída fechada ese día. |
| 18 | Siete estelas sobre el mar de Tasmania vistas por un Electra de Qantas, 13 ene 1965, 18:45 | NZ | Blue Book `1965-01-8722540-41S167E-BetweenNewZealand-Australia-`, OCR en archive.org · **sí** (recorte de boletín con el *Herald* de Melbourne del 15 ene y el *Sun* de Sídney: capitán D. Shannon; la RAAF no tenía aviones en la zona) | mundano_natural (la RAAF lo atribuye a «ice crystals» o un fenómeno natural, según la prensa citada; dos oficiales de la RAAF hablaron de aviones militares) | B (el expediente solo trae prensa; A si aparece el parte de Qantas o de la RAAF) | — | — | **Creada como ficha 677** (`tasmania-qantas-1965`, 4 dic 2026), con verificador independiente, parches contrastados y lectores ciegos; ver la ficha y docs/hallazgos-verificacion.md |
| 19 | Ocho objetos «como un V2» sobre la estación Woodlands, Condamine (Queensland), 2 feb 1951 | AU | Blue Book `1951-02-7006289-Condamine-Queensland-Australia` · sí (IR-202-53 del agregado aéreo, 17 jul 1953, con dos entrevistas sin fecha de la inteligencia de la RAAF en Amberley) | aeronave (tarjeta de Blue Book: «Aircraft»; discutida) | B (reglas 8 y 10) | — | — | **Creada como ficha 672** (`condamine-1951`, 4 dic 2026). El informe es el IR-202-53, no el IR-202-55. |
| 20 | Avistamiento desde el aeropuerto de Londres, 1959, que llevó el tema al Comité Conjunto de Inteligencia | GB | Guía de los Archivos Nacionales, ago 2011, https://cdn.nationalarchives.gov.uk/documents/aug-2011-research-guide.pdf · **parcial** (cita la discusión del JIC de marzo de 1959 en CAB 159/31 y DEFE 24/2013/1; no describe el avistamiento) | sin propuesta | sin estimar (falta leer el episodio) | medio | alto | **Creada como ficha 690** (`londres-aeropuerto-1959`, 11 dic 2026) sobre Hansard del 11 mar 1959 (luz del 25 feb); que sea el avistamiento del JIC es una inferencia; DEFE 24/2013/1 pide cuenta en TNA. |
| 21 | Objeto pequeño junto a un helicóptero de la policía de Gales del Sur, jun 2008 | GB | Guía de los Archivos Nacionales de 2013, https://cdn.nationalarchives.gov.uk/documents/ufo-highlights-guide-2013.pdf · **sí** para la mención (avisado al aeropuerto de Cardiff; nada en radar; sin parte formal); DEFE 24/2624/1, pp. 200–210 · **parcial** (existe en el espejo, no leído) | sin propuesta | B (sin parte formal de la tripulación) | — | — | **Creada como ficha 678** (`gales-helicoptero-2008`, 4 dic 2026), con verificador independiente, parches contrastados y lectores ciegos; ver la ficha y docs/hallazgos-verificacion.md |
| 22 | Luces ovaladas sobre la base de Amendola (Foggia), 23 jun 1991, 22:00 y 22:30 | IT | Aeronautica Militare, «Archivio OVNI periodo 1991–2000», https://www.aeronautica.difesa.it/wp-content/uploads/2023/05/Archivio_OVNI_periodo1991-2000.pdf · **sí** (registros 2 y 3: un empleado de Defensa vía la 3.ª Región Aérea y personal de la Aeronautica; «catalogato come O.V.N.I.») | sin propuesta | A (documentación oficial con dos avisos separados) | bajo | bajo (registro tabular, sin relato) | **Descartado (22 dic 2026)**: la única fuente son dos filas de una tabla, sin relato. Útil sobre todo para enseñar el archivo oficial italiano; el caso famoso de Caselle 1973 no figura en él (ver Descartados). |

### Descartados

- **Mirage IV de Giraud y Abraham, Dijon–Luxeuil, 7 mar 1977**: la búsqueda en el GEIPAN de casos aeronáuticos militares de clase D devuelve solo Orange 1951, Coulommiers 1994 y Nancy 2004; el relato vive en patrickgross.org y agregadores. Pista hasta hallar su ficha GEIPAN con otra clase.
- **Capitán Júlio Guerra y su Chipmunk, Alenquer (Portugal), 2 nov 1982**: solo hay relatos de terceros (noufors.com); no se halló informe de la Fuerza Aérea portuguesa.
- **Aeropuerto de Caselle (Turín), 30 nov 1973**: solo prensa francesa de dic 1973 (según patrickgross.org) y blogs; no figura en el archivo de la Aeronautica, que empieza en 1991 en la parte abierta. **Reabierto: ficha 1057** (`caselle-1973`, 1 ene 2027), con los artículos del CISU.
- **Balwyn (Victoria), 1966, y otros expedientes de la RAAF**: la NAA no responde desde el contenedor (`recordsearch.naa.gov.au` 403, `naa.gov.au` sin respuesta).
- **Hastings (Nueva Zelanda), 1955**: los 15 volúmenes que publicó la NZDF en 2010 solo están en bibliotecas (respuesta OIA-2025-5610 de la NZDF, leída); la NZDF no guarda registros nuevos.
- **Drones de Gatwick, dic 2018**: por la regla de entrada; se informaron desde el principio como drones, no como objetos no identificados (no se abrió fuente).

### Ya en el archivo (no proponer)

- Rendlesham 1980 → `rendlesham-1980` (incluye Neatishead y la carta de Halt).
- Calvine 1990 → `calvine-1990`; Cosford 1993 → `cosford-1993`; Berwyn 1974 → `berwyn-mountain-1974`; Bonnybridge → `bonnybridge-1992`; Howden Moor → `howden-moor-1997`; Broad Haven → `broad-haven-1977`; Lakenheath-Bentwaters → `lakenheath-bentwaters-1956`; West Freugh → `west-freugh-1957`; Topcliffe (Mainbrace) → `mainbrace-1952`.
- Oleada belga y la foto de Petit-Rechain → `belgian-wave-1989`.
- Valensole → `valensole-1965`; Trans-en-Provence → `trans-en-provence-1981`; Cussac → `cussac-1967`; L'Amarante → `amarante-nancy-1982`; Air France 3532 → `air-france-3532-1994`; Orange-Caritat → `orange-caritat-1951`.
- Manises → `manises-1979`; Canarias 1976 → `canary-islands-1976`; Talavera → `talavera-la-real-1976`.
- Hessdalen → `hessdalen-1981`; cohetes fantasma → `ghost-rockets-1946` y `finland-ghost-rockets-1946`.
- Teherán 1976 → `tehran-1976`; Petrozavodsk → `petrozavodsk-1977`; Voronezh → `voronezh-1989`; Dalnegorsk → `dalnegorsk-1986`; Sasovo → `sasovo-1991`; Minsk-Aeroflot → `minsk-aeroflot-1984`; Kovalyonok → `kovalyonok-salyut6-1981`; Tunguska → `tunguska-1908`.
- Westall → `westall-1966`; Valentich → `valentich-1978`; Knowles → `knowles-nullarbor-1988`; Kaikōura → `kaikoura-1978`; padre Gill → `father-gill-1959`.
- Ariel School → `ariel-school-1994`; Kalahari → `kalahari-1989`; Fort Beaufort → `fort-beaufort-1972`.
- Fátima → `fatima-1917`; Núremberg → `nuremberg-1561`; Basilea → `basel-1566`; Utsuro-bune → `utsuro-bune-1803`.
- Hangzhou 2010 → `hangzhou-2010`; Hong Kong 2010 → `hong-kong-2010`; Kumburgaz → `kumburgaz-2007`; Emilcin → `emilcin-1978`; Kōfu → `kofu-japan-1975`.

### Resumen

22 candidatos: 15 con al menos una fuente «verificada: sí» que contiene el episodio (1, 2, 3, 4, 6, 9, 10, 12, 13, 14, 17, 18, 19, 21, 22; en 2, 6 y 21 esa fuente es Hansard o la guía de los Archivos Nacionales, no el expediente), 4 solo con fuente «parcial» (5, 7, 11, 20) y 3 solo con «no» (8, 15, 16). Países con 0–2 fichas que suben: Zimbabue, India (cuarta), Grecia (cuarta), Nueva Zelanda (mar). Casos con más fama: Lydd 1991, Manchester 1995, Pereslavl 1990, Ivdel/Diátlov 1959 y el engaño de 1967.

### Límites de acceso

- Archivos Nacionales británicos: `www.nationalarchives.gov.uk` da 403/405 (guías de 2009–2012 incluidas); `cdn.nationalarchives.gov.uk` sirve la guía de 2013 y la de ago 2011; la API de Discovery responde, pero los títulos DEFE 24/31 son mensuales y no nombran lugares. Los escaneos se leyeron en el espejo de ufoscans.com (su sitemap lista 197 expedientes DEFE/AIR).
- GEIPAN: con `curl`, cualquier URL con parámetros da 403 y la exportación CSV devuelve un fichero de prueba; WebFetch sí carga la búsqueda y las fichas.
- `mod.go.jp`, `mofa.go.jp`, `scmp.com`: 403. China Daily: 404. Shanghai Daily (`archive.shine.cn`): inicio de sesión. `web.archive.org` y `data.gouv.fr`: el túnel del proxy se cerró.
- NAA (Australia): 403 o sin respuesta. El informe del UK Airprox Board del primer semestre de 2008 (bluebook 20) da 404; el 055/08 se leyó dentro de DEFE 24/2450/1.

## Tanda del 21 dic 2026 (fuera de las tablas de arriba)

Clásicos con expediente abierto en `collection:project-blue-book` que faltaban en el archivo, y dos sucesos recientes. Con ficha (706-715): Fort Belvoir 1957, SOHO 2026, Emmett 1947, vuelo 139 de 1959, Loch Raven 1958, Redlands 1968, Sioux City 1951, Hokkaido 1952, Santa María (Azores) 1954 y el cohete del norte de Chile 2026.

La playa de Praia da Vitória (Terceira, 29 oct 1954) figura como contexto en `santa-maria-azores-1954`.

Segunda tanda del mismo día, con ficha (716-725): Bellefontaine 1952, silos de Minot 1966, Oak Ridge 1950, West Palm Beach (DesVergers) 1952, Tulsa 1965, Port Moresby 1953, Salt Lake City 1961, Longview 1949, Manila 1954 y Camp Hood 1949. Los críptidos 726-730 están en `inventario-criptidos.md`.

Tanda del 22 dic 2026, con ficha: Durban 1951 (732), Saigón 1952 (733), Miyako Jima 1961 (734) y Moses Lake 1953 (735, `1953-01-9543745`). Los críptidos 736-741 están en `inventario-criptidos.md`.

Segunda tanda del 22 dic 2026, con ficha: Presque Isle 1966 (742, `1966-07-8725147`), Temple 1966 (743, `1966-03-8674474`), South Hill 1967 (744, `1967-04-7455516`), base George 1952 (745, `1952-05-6314164`), Donnybrook 1966 (746, `1966-08-8280503`) y Nouasseur 1954 (747, `1954-03-6780601`). Los críptidos 748-751 están en `inventario-criptidos.md`.

Tanda del 23 dic 2026, con ficha: Minneapolis 1951 (752, `1951-10-7011244`), Cabo Ann 1950 (753, `1950-09-9616795`), Matador 1951 (754, `1951-08-7008697`), Port Austin 1953 (755, `1953-02-9553693`), Iwo Jima 1953 (756, `1953-06-6385428`) y Groenlandia 1952 (757, `1952-08-6382782`). Los críptidos 758-761 están en `inventario-criptidos.md`.

Segunda tanda del 23 dic 2026, con ficha: Terre Haute 1951 (762, `1951-10-7011055`), Yaak 1952 (763, `6383963`), Portland 1952 (764, `1952-09-6383395`), Lagarfljót 1954 (765, `1954-08-8726293`), Indian Lake 1954 (766, `1954-06-8714244`) y Teherán 1953 (767, `1953-05-6384827`). Los críptidos 768-771 están en `inventario-criptidos.md`.

Tercera tanda del 23 dic 2026, con ficha: Goose Bay 1948 (772, `1948-10-6387484`), Keflavik 1952 (773, `1952-03-6310730`), Los Álamos 1952 (774, `1952-07-8580642`), Casablanca 1952 (775, `1952-07-7482181`), Osceola 1952 (776, `1952-07-6989160`, `7274638` y `7274783`) y Columbus 1954 (777, `1954-06-8714073`). Los críptidos 778-781 están en `inventario-criptidos.md`.

Cuarta tanda del 23 dic 2026, con ficha: Continental Divide 1953 (782, `1953-01-9545247`), Artesia 1951 (783, `1952-01-6309903`), Holloman 1948 (784, `1948-04-9670311` y `9670313`), Tyndall 1961 (785, `1961-05-8684555`), Naha 1953 (786, `1953-02-9551193`) y Erding 1952 (787, `1952-10-9169463`). Los críptidos 788-791 están en `inventario-criptidos.md`.

Quinta tanda del 23 dic 2026, con ficha: Hickam 1949 (792, `1949-01-6792163`), Monte Hood 1949 (793, `1949-07-6311112`), Hermanas 1952 (794, `1952-08-8769346`), base Ladd 1952 (795, `1952-12-9170248`), Honshu 1953 (796, `1953-03-6384493`) y Miho 1954 (797, `1954-10-8727973`). Leídos y dejados fuera: Suwon (la Fuerza Aérea lo da por avión probable), Clark (estallido de artillería antiaérea) y Rapid City (bombas de destello). Los críptidos 798-801 están en `inventario-criptidos.md`.

Sexta tanda (24 dic 2026), con ficha: Sebago 1957 (803, `1957-11-7230993`), Selfridge 1950 (804, `1950-03-9613938` y `1950-03-9614079`), base Johnson 1951 (805, `1951-02-7006328`), Madison 1952 (806, `1952-12-9170289`), Misawa 1953 (807, `1953-01-9543791`) y Albany 1953 (808, `1953-01-9547171`). Vistos y no usados: Kyushu norte 1952 (`9169370`, la tarjeta lo da por astronómico) y Misawa 1949 (`6312961`). Los críptidos 809-812 están en `inventario-criptidos.md`.

Séptima tanda (24 dic 2026), con ficha: Nenana 1952 (813, `1952-01-6310218`), Guam 1952 (814, `1952-12-9170520`), Point Conception 1952 (815, `1952-03-6311121`), Fukuoka 1953 (816, `1953-04-6384545`), Mankato 1951 (817, `1951-11-6308664`) y Marruecos sep 1952 (818, `1952-09-6383498`). Vistos y no usados: Corea dic 1953 (`6779077`, la tarjeta lo da por globo) y Rabat sep 1952 (`6383128`, el escaneo deja leer un nombre tachado). Los críptidos 819-822 están en `inventario-criptidos.md`.

Octava tanda (24 dic 2026), con ficha: Twin Falls 1947 (823, `1947-08-9669453` y `9669482`), Andrews 1948 (824, `1948-11-6387703`), Luke 1953 (825, `1953-03-9556340`), Carswell 1953 (826), Baden 1965 (827) y Rumoi 1953 (828, `1953-03-9556159`). Los identificadores de Carswell y Baden no se anotan por privacidad. Vistos y no usados: Aguadulce 1953 (`9544357`, broma de prensa) y Harmon 1947 (`7272766`, solo fotos). Los críptidos 829-832 están en `inventario-criptidos.md`.

Novena tanda (24 dic 2026), con ficha: golfo de México 1952 (833, `1952-12-9170232`), Savannah River 1952 (834), Walnut Lake 1952 (835), Cayo Hueso 1950 (836, `1950-11-9618413`), Shreveport 1947 (837) y Madrid 1955 (838); los expedientes sin identificador dejan leer datos personales y no se enlazan. Vistos y no usados: Shemya 1949 (avión y meteoro), Hungnam oct 1952 (posible luz en tierra), mar del Japón mar 1952 (dos páginas), Tsushima sep 1952 (inversión), Marrakech ago 1952 (posible fallo de radar), Rapid City ago 1947 (probables aves), Laredo nov 1952 (meteoro probable), Las Vegas jul 1952, Udine 1958 (satélite), sureste de Japón may 1952 (nube) y Corea del Norte may 1952 (globo).

Décima tanda (25 dic 2026), con ficha: Davis-Monthan 1952 (843, `1952-05-6314114`), Lake City 1955 (844), Wayne City 1963 (845), Vins-sur-Caramy 1957 (846), Bornholm 1956 (847, `1956-08-7069816`) y Marville 1966 (848, `1966-08-8728893`); los expedientes sin identificador dejan leer datos personales y no se enlazan. Vistos y no usados: Canterbury (Nueva Zelanda) 1954 (`6960345`, globo), Pantelleria 1955 (`6967762`, datos insuficientes), Anaheim 1957 (`6778864`, fotos), Goose Bay nov 1952 (`9170460`, Venus), Naha jun 1953 (`6385328`), Ashiya 1952 (`6992385`), Blind River 1962 (`8684180`, satélite Echo), Dhahran 1953 (`6778710`) y Victoria West 1956 (`7340630`, bólido).

Undécima tanda (26 dic 2026), con ficha: Kirksville 1952 (853, `1952-07-7274433`), Dillon 1949 (854), McKinney 1956 (855), Hawái 1966 (856, `1966-06-8281866`), Gaylesville 1966 (857) y Bunker Hill 1959 (858); los expedientes sin identificador dejan leer datos personales y no se enlazan. Vistos y en reserva: Griffiss 1960 (`1960-02-6970327`, prueba del globo Echo), Pope 1950 (`1950-10-9617368`), Oak Ridge dic 1951 (`1951-12-6308828`), Cochise 1955 (`6965163`, `6967459`), Kyushu 1960 (`8601538`), océano Índico 1963 (`8662515`, posible etapa Agena), RC-121D 1961 (`8676162`), Colorado Springs 1952 (`8580661`) y Centerville 1952 (`6311056`).

Duodécima tanda (31 dic 2026), con ficha: Hollywood 1960 (870, archivado por error dentro del expediente de Griffiss), Oak Ridge K-25 (871, `1951-12-6308828`), Pope y Fort Bragg (872), Kyushu (873, `1960-11-8601538`), golfo de Guinea (874, `1960-08-7821660`) y Thetis (875). Los expedientes de archive.org de Hollywood, Pope y Thetis dejan leer datos personales y no se enlazan. Vistos y sin usar: Cochise 1955 (los dos son solo la tarjeta), Centerville y Colorado Springs 1952 y Pebble Beach. Griffiss 1960 pasó a la tanda siguiente.

Decimotercera tanda (31 dic 2026), con ficha: Carson Sink 1952 (880), Stuttgart, Arkansas 1950 (881, `1950-03-9614373`), Albuquerque 1951 (882), Griffiss 1960 (883, ensayo Shotput 3 del globo Echo), Canberra 1964 (884) y Huacalera 1957 (885, `1957-11-6782580-Argentina`). Los expedientes de archive.org de Carson Sink, Albuquerque, Griffiss y Canberra dejan leer datos personales y no se enlazan. Vistos y en reserva: Mountain Home 1949 (`1949-07-6310669`), Tooma 1954, Venado Tuerto 1963 y Pinecastle/Ocala 1978.

Decimocuarta tanda (31 dic 2026), con ficha: Edwards 1957 (890), Mountain Home 1949 (891), Eureka y Las Vegas 1962 (892), Solway Firth 1964 (893), Tombaugh en Las Cruces 1949 (894) y Pinecastle 1978 (895). Los expedientes de Edwards y Mountain Home dejan leer datos personales y no se enlazan. Venado Tuerto 1963 sale de la reserva porque ya tiene ficha (682, `monte-maiz-1963`). En reserva: Tooma 1954; Kera 1972 solo tiene fuentes débiles.

Decimoquinta tanda (31 dic 2026), con ficha: Eglin 2023 (900), Oregón 2017 (901), STS-75 1996 (902), Stralsund 1665 (903), San José de Valderas 1967 (904) y Alto Nanay 2023 (905). En reserva, sin leer a fondo: vuelo AA2292 en Nuevo México 2021, Robozero 1663, hombre con mochila propulsora en Los Ángeles 2020, Learjet y vuelo comercial en Arizona 2018, drones de Nebraska y Colorado 2019, Muddy River 1639, la luz de Colón 1492, Stanford (Kentucky) 1976, Carl Higdon 1974, Kelly Cahill 1993, Phobos 2 1989, Morristown 2009 (fraude) y Tooma 1954.

Decimosexta tanda (31 dic 2026), con ficha: Gemini 11 1966 (910), Apolo 16 1972 (911), Robozero 1663 (912), la luz de Colón 1492 (913), mochila propulsora de Los Ángeles 2020 (914) y drones de Colorado y Nebraska 2019 (915). En reserva, sin leer a fondo: el objeto que retrasó el aterrizaje del STS-115 (sep 2006, fotos de la NASA) y los que quedan de la lista anterior.

Decimoséptima tanda (31 dic 2026), con ficha: objeto junto al STS-115 2006 (920), vuelo AA2292 en Nuevo México 2021 (921), Muddy River 1639 (922), las grullas de Riccò en Palermo 1880 (923), el haz de Greenwich 1882 (924) y el gran meteoro de 1783 (925). Aparcado: Arizona 2018 (Learjet y AA1095), porque solo se halló el audio de la FAA difundido por The War Zone y ningún documento federal alojable. En reserva, sin leer a fondo: Stanford (Kentucky) 1976, Carl Higdon 1974, Kelly Cahill 1993, Phobos 2 1989, Morristown 2009 y Tooma 1954.

El inventario de ovnis no está agotado: al cruzar la lista de desconocidos de Blue Book de Don Berliner con los expedientes de archive.org quedan unos 325 sin ficha (cruce automático, sin revisar a mano). Candidatos sin leer a fondo: Rapid City (1947), Shreveport (1947), Ellenton (1952, `9613233`), mar del Japón (1952, `6310666`), Hungnam (oct 1952, `6383829`), Marrakech (ago 1952, `8771743`) y Shemya (1949, `6792974`).

## Barrido diario del 22 dic 2026

Candidatos sin ficha que el dueño pidió anotar. Los tiers son estimaciones sin verificar.

| Candidato | País | Fuente y estado | Tier estimado | Situación |
|---|---|---|---|---|
| Volumen como de humo blanco que dos trabajadores ven pasar desde su camioneta en una instalación de EE. UU. (el memorando lo sitúa en 2026; el listado oficial lo fecha el 18 jul 2005) | US | Memorando de la AARO `DOW-UAP-D276`, entrega 09 de PURSUE (11 dic 2026), https://www.war.gov/medialink/ufo/121126/release-09/documents/DOW-UAP-D276-MFR_Reviewed_UAP_Smoke.pdf · **no** (war.gov da 403 desde el contenedor y no se halló en el espejo de archive.org); listado en `/releases/09` | B (provisional) | **Recomendado**: redactar cuando se pueda leer el PDF |
| Estela de luces sobre Portugal y Galicia, 10 dic 2026, hacia las 22:00 | PT | La Fuerza Aérea la atribuye con alta probabilidad a una etapa de un cohete chino CZ-2F (NORAD 101513), según https://pplware.sapo.pt/informacao/forca-aerea-confirma-luzes-avistadas-nos-ceus-de-portugal-eram-restos-de-um-foguetao/ · **no** se leyó el comunicado original. Se trató como objeto no identificado en https://www.noticiasaominuto.com/tech/3097700/objeto-nao-identificado-avistado-no-ceu-em-portugal-viu-eis-as-imagens | A | En reserva |
| Objeto brillante visto en varios condados de Kenia, 18 dic 2026, hacia las 20:44 (17:44 UTC) | KE | Sin explicación oficial. La prensa lo atribuye a Starlink 5823, pero el GCAT (`satcat.tsv`, actualizado el 22 dic) lo da por reentrado a las 16:29 UTC en 1° S 153° O, sobre el Pacífico · **sí** para el GCAT. Se habló de ovni: https://k24.digital/lifestyle/technology/aliens-in-kenya-mysterious-bright-object-spotted-moving-across-night-sky-sparks-online-frenzy | B | En reserva hasta saber qué fue |

## Países sin ficha (29 dic 2026)

Pedido del dueño (29 dic 2026): buscar casos en los países que el archivo no cubre, partiendo por Ecuador, Paraguay y República Dominicana. Ese día había 654 fichas UAP (sin críptidos) y **87 de los 193 miembros de la ONU sin ninguna**, según el campo `country`:

- **América (10):** Antigua y Barbuda, Dominica, Ecuador, Granada, Guyana, Paraguay, República Dominicana, San Cristóbal y Nieves, Santa Lucía, San Vicente y las Granadinas.
- **Europa (17):** Albania, Andorra, Bielorrusia, Bosnia y Herzegovina, Croacia, Eslovaquia, Eslovenia, Estonia, Letonia, Liechtenstein, Lituania, Luxemburgo, Macedonia del Norte, Malta, Mónaco, Montenegro, San Marino.
- **Asia (17):** Armenia, Azerbaiyán, Baréin, Bután, Camboya, Catar, Emiratos Árabes Unidos, Georgia, Jordania, Kirguistán, Maldivas, Mongolia, Singapur, Sri Lanka, Tayikistán, Timor Oriental, Turkmenistán.
- **África (35):** Benín, Botsuana, Burundi, Cabo Verde, Camerún, Chad, Comoras, Congo (Brazzaville), Costa de Marfil, Eritrea, Esuatini, Etiopía, Gabón, Gambia, Guinea, Guinea-Bisáu, Guinea Ecuatorial, Lesoto, Liberia, Malaui, Mali, Mauricio, Mauritania, Mozambique, Namibia, Níger, República Centroafricana, Ruanda, Santo Tomé y Príncipe, Senegal, Seychelles, Sudán del Sur, Togo, Uganda, Yibuti.
- **Oceanía (8):** Islas Marshall, Islas Salomón, Nauru, Palaos, Samoa, Tonga, Tuvalu, Vanuatu.

Bielorrusia y Azerbaiyán tienen un caso de época soviética cada uno (Minsk 1984 y Transcaucasia 1955), con `country` SU. El caso de Monrovia (Liberia) ya está dentro de `kenema-monrovia-1963`.

### Candidatos de Ecuador, Paraguay y República Dominicana

Los tiers son estimaciones sin verificar, con la regla de `CLAUDE.md` › Modelo de probabilidad.

| # | Candidato (lugar, fecha) | País | Fuente (URL · verificada) | Clase probable | Tier estimado (regla) | Situación |
|---|---|---|---|---|---|---|
| P1 | Tres objetos redondos y metálicos sobre la boca del río Guayas, vistos desde el buque estadounidense *Santa Luisa*, 3 ago 1952, 15:00 | EC | Blue Book: página 2 de 2 del informe IR-60-52 del Mando Aéreo del Caribe, firmada por un sargento (M/Sgt.) de la misión de la USAF en Ecuador (nombre tachado), archivada por error en el expediente de Bellefontaine, `https://archive.org/details/xxxx-xx-6998302-BELLEFONTAINE-OHIO` (p. 14 del PDF) · **sí**, leída sobre la imagen. El índice de 1952 (`ProjectBlueBookIndexes`, p. 28) lista «Puna Island, Ecuador (CARD MISSING)» el 3 de agosto, sin evaluación · **sí** | sin propuesta | A provisional (dos testigos juntos, un testimonio, regla 8; falta la fecha del informe para el plazo) | **Ficha 868** (`guayas-puna-1952`, tier A, 29 dic 2026): apareció el expediente completo (mensaje, informe de dos hojas y croquis) en `http://www.project1947.com/fig/1952a.htm`; el informe es del 7 ago 1952. |
| P2 | «Platillos volantes sobre Asunción»: objeto ovalado de cola verde y naranja, visto desde Asunción, Areguá y Villa Hayes, 20 feb 1948, 07:00 | PY | Blue Book, incidentes 119, 119a y 119b, `https://archive.org/details/1948-02-9670030-ILLEGIBLE-119-` · **sí** (16 pp., diez leídas sobre la imagen y el resto por OCR: informe del agregado militar, mayor Samuel J. Skousen, 26 feb 1948, n.º R-62-48 o R-52-48; formularios; evaluación de Hynek; el recorte anexo no está en la copia) | *mundano_natural* (meteoro o bola de fuego lenta, según Hynek en el informe Grudge; Skousen ya lo sugirió) | B (regla 9: el agregado resume lo que publicó *La Tribuna*); A si aparece el artículo con testigos identificados | **Ficha 866** (`asuncion-1948`, tier B, 29 dic 2026): clase meteoro (Hynek). El original de archive.org deja leer el nombre de una testigo: no enlazarlo en el sitio. Pista: el informe R-189-47, otro caso paraguayo de 1947. |
| P3 | Objeto que se cruza con el vuelo 702 de LAP y acompaña a un Cessna 210 hasta el aeropuerto Silvio Pettirossi, 8 jun 1991, 18:00–19:22 | PY | Ramírez, *MUFON UFO Journal* 310 (feb 1994), pp. 8–10, `https://archive.org/details/MUFON_UFO_Journal_-_Skylook` (`1994_02.pdf`) · **sí** (OCR): entrevistas al piloto César Escobar, al copiloto de LAP Ángel David Farina y al controlador Aníbal Gavigan; cita al operador de radar José Chávez y un informe oficial del Ministerio de Defensa Nacional · **no** (el informe no se abrió) | sin propuesta | S provisional si aparece el informe oficial (radar con sus operadores, reglas 7 y 11); sin él, lo que hay es la investigación de un particular | **Ficha 865** (`luque-lap-1991`, tier S, 29 dic 2026): el informe oficial del 8 jun 1991 está en facsímil en Maidana, *Ovnis en el Paraguay* (2016), p. 231; Venus estaba en el rumbo 302 y la marca se fue por el 300. Sin consultar: Ramírez en *Revista UFO* (Brasil), oct 1993. |
| P4 | Globo luminoso que deja una faja de luz con tres cuerpos durante 25 minutos, río Paraguay, 5 jul 1846, 17:57 | PY | Diario del capitán de fragata brasileño Augusto Leverger, *Revista do Instituto Historico e Geographico Brazileiro* 25 (1862), pp. 185–186, `https://archive.org/details/instituto-historico-e-geografico-brasileiro-revista_1862_25_2-trimestre` · **sí** (OCR de dos ejemplares) | *mundano_natural* probable (la descripción encaja con la estela persistente de un meteoro; falta una fuente que lo proponga) | A (el oficial anota el fenómeno en su diario y el ministro de Brasil en Asunción lo vio aparte) | **Ficha 867** (`rio-paraguay-1846`, tier A, 29 dic 2026): clase natural; estela de meteoro como lectura más probable, sin fuente que la proponga. |
| P5 | Dos figuras cónicas con luces y un apagón, urbanización Los Ríos, Santo Domingo, 20 nov 1978, 21:30 | DO | Leonte Objío, *Stendek* 38 (dic 1979), pp. 20–22, `https://archive.org/details/Stendek_Vol_10_No_38_December_1979` · **sí** (OCR): cinco testigos entrevistados por separado, con nombres supuestos | sin propuesta | B (reglas 8 y 9: testigos juntos y sin identificar) | **Ficha 869** (`santo-domingo-los-rios-1978`, tier B, 29 dic 2026): sin consultar: Robiou Lamarche, *Manifiesto OVNI* (1979), pp. 459-461. |
| P6 | Cuatro objetos sobre la factoría de café de Barahona, 1 nov 1957, 06:30 | DO | *El Caribe* del 3 nov 1957 (Julio Lembert), citado por Scott Corrales en `https://inexplicata.blogspot.com/2010/08/ufos-in-1950s-caribbean-crisis-by-scott.html` · **parcial** (no se vio el recorte) | sin propuesta | B (prensa de la época con testigos nombrados) | En reserva hasta hallar *El Caribe*. La fecha no cuadra: el diario del día 3 dice «ayer» y Corrales anota el 1. |
| P7 | Objeto visto por varias personas, Barahona, 9 oct 1958 | DO | Índice de Blue Book de 1958, p. 15, caso 6098: «Multi», «Astro (METEOR)», `https://archive.org/details/ProjectBlueBookIndexes` · **sí** para el índice, **no** para el expediente (ningún identificador de archive.org lleva Barahona) | *mundano_natural* (meteoro, según el índice) | por fijar | En reserva: buscar el expediente en el microfilm de NARA. |
| P8 | Mayor Leonidas Enríquez, piloto de la Fuerza Aérea, dos objetos romboidales sobre Crucita (Manabí), 1998 | EC | `https://www.expreso.ec/buenavida/ovnis-ecuador-registros-oficiales-testigos-militares-revelan-encuentros-235688.html` · **parcial**: testimonio recogido por la CEIFO, comisión que funcionó entre 2005 y 2007 | sin propuesta | B (testimonio años después) | En reserva: falta el archivo de la CEIFO (412 registros, 44 analizados, según *Expreso*). |
| P9 | Militar que dispara a una luz en el destacamento El Tigre, 1995 | EC | La misma nota de *Expreso* y *El Universo* del 21 feb 2003, `https://www.eluniverso.com/2003/02/21/0001/8/9995A29570CD4F0399D8753C1115741A.html` · **parcial** | sin propuesta | B (testimonio años después) | En reserva. Las versiones no coinciden: un coronel solo en Loja, o cuarenta militares en el Oriente. |

Pistas sin fuente abierta: Asunción, feb 1963, un estudiante ve un objeto en el patio de un colegio (recorte en el expediente Blue Book `1963-02-9316772-Winslow-Arizona`, marcado «No Case»); jeep con cinco personas y tres objetos en el Chaco, 1965; seis objetos sobre Asunción, 24 jun 1967 (*Baltimore Sun*, 27 jun 1967, según Eberhart); buque soviético *Novokuznetsk* frente al golfo de Guayaquil, 15 jun 1978 (Stonehill y Mantle, 2020).

Descartados: vuelo de LAP sobre el Atlántico «antes de 1994» y Tañarandy 1998 (sin fecha exacta o sin documento); relatos de *Diario Libre* sobre República Dominicana entre 1972 y 1989 (testimonios recogidos en 2015, sin registro de la época). El Ercoupe N3808H, desaparecido el 28 jun 1980 tras avisar de un «weird object» en el canal de la Mona, volaba de Santo Domingo a San Juan, pero la posición publicada queda a unas 35 millas de Puerto Rico: por la regla de país sería PR; falta abrir el informe de la NTSB.

### Expedientes de Blue Book en otros países sin ficha

Salen de cruzar los 87 países con los 10.764 identificadores de `collection:project-blue-book` y con los índices anuales de 1947 a 1969. El cruce es por nombre de lugar: un expediente mal rotulado, como el de Ecuador, no aparece.

| Lugar y fecha | País | Expediente | Qué dice la tarjeta | Situación |
|---|---|---|---|---|
| Frente a Gabón, 22 ago 1960, 17:51 GMT | GA | `1960-08-7821660-NNWofLebreville-Africa` · **sí** | Tripulación de un C-124 ve estallar una bola naranja; nube durante 9 minutos; «Meteor», probable bólido | Con ficha: 874 `libreville-c124-1960` (la costa más cercana es la de Guinea Ecuatorial) |
| Antigua, sep 1966 | AG | `1966-09-8291088-Antigua` · **sí** | Estelas que caen al mar; «Astro (METEOR)», con la nota a mano «but insuff info» | En reserva: muy poca información |
| África Ecuatorial Francesa, 19 jul 1954 | CG | `1954-07-8715011-Fr-Eq-Africa` · **parcial** | «Insufficient data»; remite al informe de la CIA 00-W-30904, que sitúa el caso en Lékéti, Medio Congo | Descartado para esta lista: hoy es el Congo, que ya tiene ficha |

Descartado para Singapur: el expediente `1952-09-6382994-SINGAPORE-B-C-C` recoge una nota del *Straits Times*, pero el objeto se vio en Seremban y Batu Pahat, que hoy son Malasia.

### Los 78 países restantes (1 ene 2027)

Pedido del dueño (1 ene 2027): buscar casos para todos los países sin ficha y cubrirlos por tandas. De los 193 miembros de la ONU quedaban **78 sin ninguna ficha**, ni ovni ni críptido. Hay candidato para 77 de ellos: 60 con una pista sólida (**A**) y 17 con una débil (**B**), que puede no alcanzar para una ficha. Nauru sigue sin nada. Solidez y tier son estimaciones: falta cotejar cada fuente.

Los identificadores entre comillas invertidas se abren en `https://archive.org/details/<identificador>`; «OCR» significa que se leyó el texto extraído y no la imagen, así que toda fecha o cifra se coteja antes de citarla. CNEOS es la lista de bólidos de la NASA, con posición y energía medidas por sensores y sin testigos.

Se buscó país por país en unos 2.200 números y documentos descargados: `CIAUFO`, *Lumières dans la nuit*, *Flying Saucer Review*, MUFON, APRO, *Australian UFO Bulletin*, *Inforespace*, *UFO Afrinews* y la cronología de Eberhart; en CNEOS por coordenadas, y en la web. No abren desde el contenedor Papers Past, NUFORC ni BirdLife.


#### África

| # | Candidato (lugar, fecha) | País | Solidez | Fuente (URL · verificada) | Clase probable | Tier estimado (regla) | Situación |
|---|---|---|---|---|---|---|---|
| P10 | Cuatro discos durante unos 20 minutos, Bocaranga, 22 nov 1952, hacia las 22:00; el padre Carlos Maria, Lasimone y otros cuatro | CF | A | `CIAUFO` Doc_0005516158, informe 00-W-27452, que traduce *France-Equateur* · **sí** (OCR) | sin propuesta | A provisional (dos testigos identificados declaran por separado) | **Ficha 930** (`bocaranga-1952`, tier B, 1 ene 2027). |
| P11 | Objeto luminoso visto desde un carguero, Port-Gentil, 1 jun 1952, 02:40; capitán y primer oficial | GA | A | `CIAUFO` Doc_0005516152, informe 00-W-24108 · **sí** (OCR) | sin propuesta | B (regla 8; informe que traduce prensa) | **Ficha 931** (`port-gentil-1952`, tier B, 1 ene 2027). |
| P12 | Objeto en el cielo de Djougou, 11 oct 1953, 23:30 | BJ | A | `CIAUFO` Doc_0005516168, informe 00-W-29903, que traduce *Paris-Dakar* del 2 nov 1953 · **sí** (OCR) | sin propuesta | B (prensa) | **Ficha 932** (`djougou-1953`, tier B, 1 ene 2027). |
| P13 | Segundo celacanto, Anjouan, 20 dic 1952; Hunt y Ahamadi Abdallah (críptido) | KM | A | Smith, *Nature* 171 (17 ene 1953), pp. 99-101, `https://www.nature.com/articles/171099a0` · **parcial** (solo la ficha del artículo) | ordinaria (especie descrita) | S provisional (ejemplar analizado) | **Ficha 936** (`celacanto-anjouan-1952`, tier S, 1 ene 2027). El *Duquesne* en Mayotte (1974) no sirve: hoy es Francia |
| P14 | Objeto sobre Abiyán, 3 oct 1952, 01:30-02:00; tres personas de una familia | CI | A | `CIAUFO` Doc_0005516155, informe 00-W-24639, que traduce *La Côte d'Ivoire* del 8 oct 1952 · **sí** (OCR) | sin propuesta | B (regla 8, prensa) | **Ficha 956** (`abiyan-1952`, tier B, 1 ene 2027). Alternativa: Danané, 18 sep 1954, 20:30 |
| P15 | Objeto como un ala de paracaídas, Beira, 11 feb 1988; visto desde la torre a las 15:00 y por el comandante Simplício Pinto, de LAM, a las 18:09; radar militar según la torre | MZ | A | *UFO Afrinews* 3, pp. 16-17, `UFO_AFRINEWS03-150` · **sí** (OCR) | sin propuesta | A provisional (el radar solo consta de segunda mano) | **Ficha 957** (`beira-1988`, tier B, 1 ene 2027). Alternativa: bólido del 15 abr 2023, 6,5 kt (CNEOS), a unos 95 km de la costa |
| P16 | Objetos caídos en Soumankoï y otros puntos de Kankan, 28 dic 2024-1 ene 2025, recogidos por militares | GN | A | `https://guineenews.org/2024/12/29/soumankoi-kankan-un-engin-ressemblant-a-un-satellite-tombe-dans-un-champ/`; France 24 reproducido en `https://www.seneweb.com/fr/news/10/guinee-que-sait-on-des-objets-volants-non-identifies-retrouves-dans-la-region-de-kankan-_n_460664.html` · **sí**; vuelo del globo en `https://stratocat.com.ar/fichas-e/2024/HRL-20241217.htm` · **no** | *mundano_natural* (piezas de un globo estratosférico, según France 24) | A | **Ficha 959** (`soumankoi-2024`, tier A, 1 ene 2027). |
| P17 | Asteroide 2018 LA, seguido antes de caer, 2 jun 2018; cámaras y 23 meteoritos | BW | A | Jenniskens et al. 2021, `https://arxiv.org/abs/2105.05997` · **sí** | *mundano_natural* (asteroide) | S provisional | **Ficha 212** (`kalahari-1989`, tier B, 1 ene 2027); se usó la alternativa. 2018 LA se descartó porque nadie lo tomó por ovni. Alternativa: el supuesto ovni derribado en el Kalahari, 7 may 1989, bulo cuyo autor se retractó (*UFO Afrinews* 3, 5 y 22) · **sí** (OCR) |
| P18 | *Neospiza concolor*, ave que se daba por perdida, vista en el río Xufexufe, ago 1991 (críptido, taxón Lázaro) | ST | A | Sergeant, Gullick, Turner y Sinclair, *Bird Conservation International* 2(2), 1992 · **parcial** (solo el resumen) | ordinaria (especie descrita) | A provisional | **Ficha 961** (`picogordo-santo-tome-1991`, tier B, 1 ene 2027). |
| P19 | Bulbul de Liberia, Cavalla, 1981-1984: una especie que el ADN descartó (críptido) | LR | A | Collinson et al. 2017, *Journal of Ornithology*, `https://link.springer.com/article/10.1007/s10336-017-1477-0` · **parcial** (resumen) | ordinaria (variante de *Phyllastrephus icterinus*) | S (ejemplar con ADN publicado) | **Ficha 964** (`hipopotamo-pigmeo-1912`, tier S, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. El ovni de Monrovia ya está en `kenema-monrovia-1963` |
| P20 | Luz sobre Hann (Dakar), 3 jul 1952, 06:08; director técnico de la emisora | SN | A | `CIAUFO` Doc_0005516157, informe 00-W-25291 · **sí** (OCR) | *mundano_natural* (el propio redactor cree que fue un meteoro) | B (un testigo, prensa) | **Ficha 1033** (`dakar-1952`, tier B, 1 ene 2027) |
| P21 | Sombra de un objeto junto al avión Toucan n.º 358, Tessalit, 10 ago 1951, hacia las 13 h; navegante Claude Berthet y capitán Rochaix | ML | A | `LDLN_lumieres_dans_la_nuit_pdf_collection`, n.º 289-290 · **sí** (OCR) | sin propuesta | B (relato posterior) | **Ficha 1038** (`tessalit-1951`, tier B, 1 ene 2027). Alternativas: dos oficiales en Tessalit, 4 oct 1951, 02:00 (Michel, `truthaboutflying0000mich`); observación con teodolito a 40 km al sur, 1967, con la fecha discutida (LDLN 196) |
| P22 | Disco con un cilindro colgante, Yaundé, 28 oct o 1 nov 1954 (las fuentes difieren) | CM | A | `LDLN_lumieres_dans_la_nuit_pdf_collection`, n.º 257-258 · **sí** (OCR) | sin propuesta | B | **Ficha 1034** (`yaunde-1954`, tier B, 1 ene 2027). Alternativa: bólido del 25 may 2011, 4,1° N 14,0° E, 4,9 kt (CNEOS), dentro del país, A |
| P23 | Objeto sobre la playa de Lomé, 29 mar 1974, 01:45 | TG | A | `the-flying-saucer-review-ultimate-collection`, archivo 128.FSR (vol. 22, n.º 4) · **sí** (OCR) | sin propuesta | B | **Ficha 1037** (`lome-1974`, tier B, 1 ene 2027) |
| P24 | Objeto con cola y explosiones, Atar, 19-20 jun 1979 | MR | A | `LDLN_lumieres_dans_la_nuit_pdf_collection`, n.º 188, que cita *Courrier de Saône-et-Loire* · **sí** (OCR) | por cotejar con el GCAT | B | **Ficha 1039** (`tagant-cocodrilos-1993`, tier S, 1 ene 2027); se usó otro caso del país. Alternativas de CNEOS dentro del país, A: 18 abr 2016 (0,64 kt), 27 jun 2016 (1,1 kt) y 20 nov 2018 (1,1 kt) |
| P25 | Objeto sobre Niamey, 28 sep 1968, 23:50 | NE | A | `LDLN_lumieres_dans_la_nuit_pdf_collection`, n.º 106 · **sí** (OCR) | sin propuesta | B | **Ficha 1036** (`niamey-1968`, tier B, 1 ene 2027). Alternativa: bólido del 22 ene 2019, 18,0° N 6,5° E, 0,16 kt (CNEOS), A |
| P26 | Foto de un objeto tomada desde el Concorde durante el eclipse, sobre Chad, 30 jun 1973 | TD | A | La tiene la tanda 34 (fuente por anotar) | por fijar | por fijar | **Ficha 1035** (`concorde-eclipse-1973`, tier A, 1 ene 2027). Alternativas halladas por esa tanda, sin abrir aquí: Mbalkabra, 30 nov 1966, más de 2.000 personas (LDLN 89, que cita *L'Astronomie*, abr 1967, p. 169); dos esferas caídas en ago 1970 (Project Moon Dust); objeto ovoide en Fort-Lamy, 1950 (LDLN 153) |
| P27 | «Gambo», cadáver visto en Bungalow Beach, 1983, por Owen Burnham (críptido) | GM | B | `https://cfz.org.uk/2021/01/going-for-gambo` · **parcial** | por fijar | B (testimonio posterior) | **Ficha 1040** (`gambo-1983`, tier B, 1 ene 2027). El Ninki Nanka ya se buscó sin documento oficial |
| P28 | Cocodrilos de Cacheu, 2015: ADN de cocodrilo del Nilo, dado por desaparecido en África occidental (críptido, taxón Lázaro) | GW | A | *Scientific Reports*, 2025, `https://pmc.ncbi.nlm.nih.gov/articles/PMC12241385` · **no** (hallada por la tanda 34) | ordinaria (especie descrita) | por fijar | **Ficha 1041** (`cacheu-cocodrilos-2015`, tier S, 1 ene 2027). Alternativa: chimpancé de Cantanhez, «posiblemente extinto» y reencontrado (*Oryx* 30(1), 1996, pp. 74-80). No se halló ningún ovni |
| P29 | Lagarto gigante *Chioninia coctei*, dado por extinto, con una mandíbula hallada en 2005 (críptido) | CV | A | Mateo et al. · **no** (la tiene la tanda 34) | ordinaria (especie descrita) | por fijar | **Ficha 1042** (`lagarto-gigante-cabo-verde-2002`, tier S, 1 ene 2027). Alternativa débil: foto de un objeto en la isla de Sal, 2017 (`https://archivio.blitzquotidiano.it/foto-notizie/ufo-capo-verde-misterioso-oggetto-2773198`) |
| P30 | Objeto sobre Rivière Noire, 11 jun 1975; J. de Maroussem y siete testigos | MU | A | `LDLN_lumieres_dans_la_nuit_pdf_collection`, n.º 148 · **sí** (OCR) | sin propuesta | B (A si hay testigos independientes) | **Ficha 1018** (`touni-minwi-mauricio-1994`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. |
| P31 | Luz sobre Mahé, 3-4 abr 1978, unos 25 minutos; un ministro y el cónsul honorario alemán | SC | A | `LDLN_lumieres_dans_la_nuit_pdf_collection`, n.º 176 · **sí** (OCR) | sin propuesta | A provisional | **Ficha 1019** (`coco-de-mer-praslin-1768`, tier S, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Otro caso dos días antes: el *Mascareigne 2* |
| P32 | Piloto Don Nash sube a 14.000 pies tras un objeto, Basutolandia, 25 abr 1958 | LS | A | `the-flying-saucer-review-ultimate-collection`, vol. 4, n.º 4 (jul-ago 1958) · **sí** (OCR) | sin propuesta | B | **Ficha 1014** (`leribe-lesoto-1995`, tier B, 1 ene 2027); se usó la alternativa. El caso de Nash se descartó por falta de detalle. Alternativa: bulo de Madibamatso, 15 sep 1995 (*UFO Afrinews* 14, `UFO_AFRINEWS14-150`) |
| P33 | Lluvia de meteoritos de Mbale, 14 ago 1992 | UG | A | Jenniskens et al. 1994, *Meteoritics* 29, pp. 246-254, `https://openaccess.leidenuniv.nl/bitstream/handle/1887/6680/Metic_29_246_254.pdf` · **sí** | *mundano_natural* (meteoro) | A o S | **Ficha 1013** (`lukwata-uganda-1907`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Ovni alternativo: Kawango, oct 1954, ingeniero L. X. Pellissier (FSR vol. 1, n.º 5), B |
| P34 | Gran bola de fuego del sur de Malaui, 21 ene 1969: el sismógrafo de Chileka registró la explosión y nunca se halló el impacto | MW | A | Crow, *The Society of Malawi Journal* 36(1), 1983, pp. 16-32, `https://meteoritegallery.com/wp-content/uploads/2017/07/MalawiMeteorites.pdf` · **sí** (resumen leído) | *mundano_natural* (meteoro) | A o S (registro instrumental) | **Ficha 1017** (`bestia-dowa-malaui-2003`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. |
| P35 | Objeto sobre la base de Kagnew, Asmara, 21 ene 1957, 10:45; Woodruff, Haverly, Clewell, Dean y Fennell | ER | A | *The UFO Evidence* (NICAP, 1964), p. 29 · **no** (citado por Eberhart) | sin propuesta | A provisional si aparece el parte | **Ficha 1015** (`saladare-asmara-1970`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Abrir primero la fuente |
| P36 | Gustave, el cocodrilo del Ruzizi y el Tanganica (críptido); Patrice Faye | BI | B | *National Geographic*, 16 mar 2009, `https://www.nationalgeographic.com/adventure/article/serial-killer-croc-gustave-spotted-in-burundi` · **sí** | ordinaria (cocodrilo del Nilo) | B | **Ficha 1016** (`gustave-ruzizi-2002`, tier A, 1 ene 2027). Sin ovni hallado |
| P37 | Dos objetos sobre Juba durante dos días, fines de oct 2020; el viceministro de Información dijo que era un globo de internet de Google | SS | A | Eye Radio, 3 nov 2020, `https://www.eyeradio.org/drone-like-objects-above-juba-explained/` · **sí** | *mundano_natural* o humana (globo), según el Gobierno | B o A (testigos sin nombre, explicación oficial de la época) | **Ficha 1020** (`juba-globo-loon-2020`, tier B, 1 ene 2027). Alternativa: bólido del 8 sep 2015, 6,3° N 29,9° E, 0,074 kt (CNEOS) |
| P38 | Objeto visto desde el velero *Sheila II*, abr 1951, en aguas de Yibuti (posición por fijar) | DJ | B | Adrian Hayter, *Sheila in the Wind* (1959), p. 99 · **no** | sin propuesta | B (un testigo) | **Ficha 1021** (`sheila-hayter-yibuti-1951`, tier B, 1 ene 2027). |
| P39 | Caída del meteorito Dwaleni, cerca de Nhlangano, 12 oct 1970; explosiones y un silbido agudo, tres fragmentos recuperados | SZ | A | *Meteoritical Bulletin* 50, citado por el centro Buseck (Universidad Estatal de Arizona), `https://meteorites.asu.edu/meteorites/dwaleni` · **sí** | *mundano_natural* (meteorito) | A o S (ejemplares analizados) | Sin ficha por falta de fuente suficiente (tanda 35, 1 ene 2027): Dwaleni se contó como meteorito desde el principio. Detalle en `docs/registros.md`. Alternativa muy débil: relato anónimo de la mina Havelock, jun 1996 (`https://ufologie.patrickgross.org/rep/1996-havelock-sw0001.htm`) |

#### Europa

| # | Candidato (lugar, fecha) | País | Solidez | Fuente (URL · verificada) | Clase probable | Tier estimado (regla) | Situación |
|---|---|---|---|---|---|---|---|
| P40 | Objeto visto y detectado por radar entre los aeropuertos de Dubrovnik (HR) y Tivat (ME), 1975, 17:49-18:14; más de 20 testigos, entre ellos Bogosavljev y el periodista A. Zivanovic; el capitán de un DC-9, Roncevic, no vio nada | ME | A | `AFU_19751200_APRO_Bulletin_v24_n6`, pp. 3-4 · **sí** (OCR) | sin propuesta | A provisional (S si aparece la declaración del operador, regla 11) | **Ficha 935** (`tivat-dubrovnik-1975`, tier B, 1 ene 2027). Falta la fecha exacta |
| P41 | Cuerpo con tres esferas, observatorio de Ogre, 26 jul 1965, 21:25 o 21:35; Vitolnieks, Melderis y Vitolniece | LV | A | `LDLN_lumieres_dans_la_nuit_pdf_collection`, n.º 204; `Inforespace_No_17_1974`; *Australian UFO Bulletin*, dic 1993 · **sí** (OCR) | sin propuesta | B (regla 8: observaron juntos) | **Ficha 934** (`ogre-letonia-1965`, tier B, 1 ene 2027). |
| P42 | Esfera que pulsa junto a la carretera, Nemėžis, 25 jun 1996, 00:30; policías Pozera y Kraujalis | LT | A | `CIAUFO`, «POLICE OFFICERS SPOT UFO; RAPID REACTION FORCE ALERTED» (ITAR-TASS/FBIS) · **sí** (OCR) | sin propuesta | A provisional | **Ficha 933** (`nemezis-1996`, tier B, 1 ene 2027). |
| P43 | La «cría de dragón» de Valvasor, 1689 (críptido; proteo) | SI | A | La tiene la tanda 32 | ordinaria | por fijar | **Ficha 938** (`proteo-valvasor-1689`, tier B, 1 ene 2027). Alternativas: Gaberke, 11 feb 1977, Slavka Goršek (MUFON, sep 1977); bólido de Novo Mesto, 28 feb 2020, 0,31 kt (CNEOS) |
| P44 | Bólido y meteoritos de Košice, 28 feb 2010 | SK | A | Borovička et al. 2013; `https://meetingorganizer.copernicus.org/EPSC2012/EPSC2012-715.pdf` · **parcial**; CNEOS, 48,7° N 21,0° E, 0,43 kt · **sí** | *mundano_natural* (meteoro) | S provisional | **Ficha 980** (`dragones-carpatos-1672`, tier S, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. |
| P45 | Objeto sobre el pico de Enclar, Andorra la Vella, 17-22 jun 1967; más de 50 personas, Jaume Ros con telescopio | AD | A | `the-flying-saucer-review-ultimate-collection`, vol. 13, n.º 6 (Ribera) · **sí** (OCR) | sin propuesta; cotejar Venus y globos | A provisional | **Ficha 976** (`andorra-enclar-1967`, tier B, 1 ene 2027). |
| P46 | Objeto fotografiado en Zagreb, 23 nov 1967, 20:45; Farcich, Gradish y Fejzagich | HR | A | `MUFON_UFO_Journal_-_Skylook`, may 1974 · **sí** (OCR) | sin propuesta | A provisional | **Ficha 979** (`hraschina-1751`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Alternativas: Pula, 29 sep 1971, y Zadar, 30 sep 1971, que los militares atribuyeron a globos (*Inforespace* 1 y 3) |
| P47 | Objeto fotografiado por el club astronómico AAAK, Sarajevo, 8 oct 1971 | BA | A | *Inforespace* 1 y 3 · **sí** (OCR) | *mundano_natural* probable (globo) | A provisional | **Ficha 978** (`gornji-lajici-2007`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. |
| P48 | Fotos de un objeto sobre el Gran Puerto, 25 jun 1977; Raymond De Giovanni y Charles Mamo | MT | A | `MUFON_UFO_Journal_-_Skylook`, ene 1999, que cita *It-Torċa* y *Times of Malta* · **sí** (OCR) | sin propuesta | B (A si son independientes) | **Ficha 984** (`xemxija-1989`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Alternativa: el bergantín *Victoria*, 18 jun 1845 (British Association, 1861, p. 30), cuya posición queda lejos de Malta |
| P49 | El caso Lina: Liiduvere, verano de 1950, y Kaarnajärv, 20 jul 1968 | EE | A | `the-flying-saucer-review-ultimate-collection`, archivo 135.FSR (vol. 24, n.º 1) · **sí** (OCR) | sin propuesta | B | **Ficha 981** (`merivalja-objeto-1964`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. |
| P50 | Objeto visto por el militar Gëzim Dapi y cinco soldados, Bardhaj (Shkodër), 1 ago 1990 | AL | A | `https://top-channel.tv/2013/10/22/ufo-t-ne-shqiperi/` · **parcial** | sin propuesta | B (regla 8, relato de 2013) | **Ficha 975** (`seman-2007`, tier B, 1 ene 2027); se usó la alternativa. Alternativa: Seman, 6 mar 2007, guardacostas Admir Jemishaj |
| P51 | Triángulo sobre Minsk, 19 jul 2001; periodista Goldencov y Korotkina | BY | A | *Australian UFO Bulletin*, sep 2001 · **sí** (OCR) | sin propuesta | B | **Ficha 977** (`logoisk-2006`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. El caso de Minsk del 7 sep 1984 ya existe con `country` SU |
| P52 | Objeto sobre Bergem, 29 sep 1980 | LU | B | *Tageblatt*, 30 sep 1980, `https://ufologie.patrickgross.org/press/tageblatt30sep1980.htm` · **sí** | sin propuesta | B (prensa) | **Ficha 982** (`luxemburgo-1986`, tier A, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Alternativa: Kayl, 1 nov 1947 (URECAT-001781), relato posterior |
| P53 | Video de un objeto sobre Skopie, 21 abr 2004, 20:00, emitido por la televisión nacional | MK | B | *Australian UFO Bulletin*, jun 2004 · **sí** (OCR) | sin propuesta | B | **Ficha 983** (`karbinci-2012`, tier A, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Buscar la nota local |
| P54 | Objeto sobre el monte Titano, 14 may 2017, 10:15-10:40; unos 30 asistentes a un congreso de ovnis, entre ellos Claudio Balella | SM | B | Comunicado del CUN, `https://www.rinodistefano.com/docs/2017comunicato- UFO sorvolano San Marino.pdf` · **sí** | sin propuesta | B (regla 8) | **Ficha 947** (`san-marino-2017`, tier A, 1 ene 2027). |
| P55 | El príncipe Hans-Adam II cuenta un avistamiento de niño en el castillo de Vaduz | LI | B | `https://www.swissinfo.ch/ger/ufo-forschung_der-fuerst-von-liechtenstein-und-das-ufo--das-richtung-schweiz-verschwand/45769790` · **parcial**; Vallée, *Forbidden Science* · **no** | sin propuesta | B (un testigo, décadas después, sin fecha) | **Ficha 945** (`mauren-ufo-2017`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Otro posible: el círculo de Eschen, 2 jul 1992, obra confesada por tres estudiantes |
| P56 | Bola blanca, dic 1984, 18:30 | MC | B | `LDLN_lumieres_dans_la_nuit_pdf_collection`, n.º 259-260 · **sí** (OCR) | sin propuesta | B | **Ficha 946** (`monaco-1954`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Muy débil. Otro caso de LDLN ocurrió en Beausoleil, que es Francia |

#### Asia

| # | Candidato (lugar, fecha) | País | Solidez | Fuente (URL · verificada) | Clase probable | Tier estimado (regla) | Situación |
|---|---|---|---|---|---|---|---|
| P57 | Gusano de la muerte mongol, Andrews, 1926 (críptido) | MN | A | La tiene la tanda 32 | por fijar | B | **Ficha 937** (`gusano-mongol-andrews-1922`, tier B, 1 ene 2027). Alternativa: bólidos de CNEOS dentro del país (17 ago 2023, 0,31 kt; 10 ene 2025, 0,095 kt) |
| P58 | Objeto luminoso inmóvil sobre los plantaciones de té de Hewaheta, 17 jul 1971, 22:45; Abeywickrema, de Alwis, Dunuwille y Wijesinghe; el periodista Rex de Silva entrevistó a más de 50 | LK | A | `AFU_19710900_APRO_Bulletin_September-October` · **sí** (OCR) | sin propuesta | A (testigos independientes identificados) | **Ficha 962** (`hewaheta-1971`, tier B, 1 ene 2027). |
| P59 | Avión a baja altura sobre Kudahuvadhoo, 8 mar 2014, 06:15-08:00; Adam Saeed y otros; la policía investigó | MV | A | `https://maldivesindependent.com/society/kudahuvadhoo-islanders-spotted-low-lying-mystery-aircraft-in-hours-after-mh370-disappearance-80268` · **sí**; defensa dijo no tener registro de radar: `https://www.malaymail.com/news/malaysia/2014/03/19/maldives-defence-says-did-not-catch-mh370-on-radar/637965` · **no** | sin propuesta | A o B (testigos identificados, diez días después) | **Ficha 960** (`kudahuvadhoo-2014`, tier B, 1 ene 2027). |
| P60 | Objeto sobre el norte de la península, 6 o 7 feb 1988, 20-23 h | QA | A | `LDLN_lumieres_dans_la_nuit_pdf_collection`, n.º 291-292, que reproduce el *Tampa Tribune* del 9 feb 1988 y cita a la agencia QNA · **sí** (OCR) | sin propuesta | B | **Ficha 968** (`catar-1988`, tier B, 1 ene 2027). |
| P61 | Objeto sobre Hatta (Dubái), 5 jun 1997, 20:10; coronel Ali Al Sayed, jefe de Defensa Civil | AE | A | *Khaleej Times*, 10 jun 1997, en *Australian UFO Bulletin*, jun 1999 · **sí** (OCR) | sin propuesta | B (A si hay más testigos identificados) | **Ficha 969** (`dubai-1978`, tier B, 1 ene 2027); se usó la alternativa. Pistas libres: Dubái, 23 mar 1981 (Dhahi Khalfan, *Khaleej Times*), y dic 1989 (*Arab Times*, 21 dic 1989, p. 1). Alternativas: Abu Dabi, 23 nov 1978, 11 testigos, y Dubái, 2 dic 1978, foto de Abdullah Mohammed Salimeen (*APRO Bulletin* v. 27, n.º 7; MUFON, ene-feb 1979) |
| P62 | Objeto fotografiado, 24 jul 1956, hacia las 20:20; Dr. J. L. Bennet, *Straits Times* | SG | A | `the-flying-saucer-review-ultimate-collection`, vol. 2, n.º 6 · **sí** (OCR) | sin propuesta | B | **Ficha 972** (`singapur-bennet-1956`, tier B, 1 ene 2027). El expediente de Blue Book de 1952 es de Malasia |
| P63 | Superbólido del 23 jul 2008, con registros de cámara e infrasonido | TJ | A | Silber, `https://arxiv.org/abs/2405.04127` · **sí**; Konovalova et al. · **no** | *mundano_natural* (meteoro) | S provisional | **Ficha 973** (`pamir-hombre-nieves-1957`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. |
| P64 | Objeto posado en un paso de montaña junto a Atsavan, 4 ago 1991, 21:30-03:00 | AM | A | `CIAUFO` Doc_0005517731 (servicio Norutium, vía FBIS) · **sí** (OCR) | sin propuesta | B (testigos sin nombre) | **Ficha 965** (`atsavan-1991`, tier B, 1 ene 2027). |
| P65 | Objeto visto por un senador desde un tren, 4 oct 1955 | AZ | A | Ya publicado como `trans-caucasus-1955`, con `country` SU | — | — | **Ficha 966** (`balakan-kaptar-1959`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. |
| P66 | Dos objetos sobre Amán, noche del 16-17 feb 1975 | JO | B | `LDLN_lumieres_dans_la_nuit_pdf_collection`, n.º 144, que cita *Al Rai* · **sí** (OCR) | posible reentrada: cotejar con el GCAT | B | **Ficha 970** (`jafr-al-ghad-2010`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Alternativa por abrir: objeto caído en Aqaba, 2024 (`https://jordannews.jo/Section-109/News/Unidentified-Object-Falls-in-Aqaba-Border-Region-38374`) |
| P67 | Bola de fuego y caída del meteorito de Kunya-Urgench junto a un algodonal con trabajadores, 20 jun 1998, 17:30 | TM | A | `https://ui.adsabs.harvard.edu/abs/1999AstL...25..117M/abstract` · **no** (solo el título); `https://turkmenportal.com/en/news/63483-the-kunyaurgench-meteorite-stored-in-the-state-museum-of-turkmenistan-celebrates-the-25th-anniversary` · **sí**; *Meteoritical Bulletin* 83 · **no** | *mundano_natural* (meteorito) | S provisional (ejemplar analizado y testigos) | **Ficha 974** (`mary-1990`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Alternativa ovni: radar cerca de Krasnovodsk, 1985, capitán L. Valuev (MUFON, nov 2001), B, sin documento original |
| P68 | Video de una luz que se divide, Qurayyah, 17 oct 2003; Mohammed Jaffer Al Hajer y seis amigos | BH | B | `MUFON_UFO_Journal_-_Skylook`, nov 2003 · **sí** (OCR) | sin propuesta | B (regla 8) | **Ficha 967** (`barein-1979`, tier A, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Pista libre: 9 sep 2004. |
| P69 | Supuesto choque de un objeto en Shaitan Mazar, 28 ago 1991, tras un seguimiento por radar desde Mangyshlak | KG | B | `https://www.bradtguides.com/the-strange-tale-of-the-shaitan-mazar-ufo/` · **sí** (relato secundario) | sin propuesta | B (sin documento original) | **Ficha 971** (`shaitan-mazar-1991`, tier B, 1 ene 2027). Parte del relato ocurre en Kazajistán. Alternativas: Sosnovka y Frunze, 14 jul 1983 (*Inforespace* 78), bulo probable; luz del 9-10 jul 2018, que coincide con el lanzamiento de la Progress MS-09 (`https://kaktus.media/doc/376995_nlo_meteorit_chto_proletelo_v_nebe_nad_kyrgyzstanom.html` · **sí**) |
| P70 | Drones sin identificar sobre el noreste, Koh Nhek (Mondulkiri), jun 2023; el primer ministro ordena derribarlos | KH | A | `https://www.rfa.org/english/news/cambodia/drones-06272023172835.html`; `https://asianews.network/pm-hun-sen-orders-sky-net-drone-defence` · **no** (hallados, sin abrir) | humana (drones), según el Gobierno | A provisional | **Ficha 955** (`mondulkiri-drones-2023`, tier B, 1 ene 2027). |
| P71 | El migoi y el santuario de Sakteng (críptido) | BT | A | Véase el n.º 65 de `docs/inventario-criptidos.md` | sin propuesta | B | **Ficha 954** (`sakteng-pelo-2022`, tier B, 1 ene 2027). La muestra de pelo de Bután ya está en `sykes-pelos-anomalos-2014` |
| P72 | Objeto seguido durante horas desde el crucero holandés *Tromp*, mar de Timor, 26 feb 1942 | TL | B | Relato posterior citado por Eberhart · **no**; la posición está por fijar | sin propuesta | B (relato posterior) | Sin ficha por falta de fuente seria (tanda 38, 1 ene 2027): el *Tromp* navegaba probablemente frente a Australia. Alternativas: bólido del 4 ago 2015, a unos 52 km de la costa, 0,1 kt (CNEOS), A; HMAS *Adroit*, 11 abr 1978 · **no** |

#### Oceanía

| # | Candidato (lugar, fecha) | País | Solidez | Fuente (URL · verificada) | Clase probable | Tier estimado (regla) | Situación |
|---|---|---|---|---|---|---|---|
| P73 | Radar sigue un objeto junto a la cabeza de un Minuteman, Kwajalein, ago 1973; lo confirma el mayor Dallas Hoose | MH | A | `the-flying-saucer-review-ultimate-collection`, archivo 115.FSR (Reuters, *Evening Standard*, 9 jul 1974); *Australian UFO Bulletin*, nov 1974, pp. 2-3 · **sí** (OCR) | sin propuesta | A (regla 11: falta la declaración del operador) | **Ficha 963** (`kwajalein-1973`, tier B, 1 ene 2027). |
| P74 | Formación de objetos sobre Tulagi, 12 ago 1942; Stephen Brickner | SB | A | *CSI News Letter* 10, 1957 · **sí** (OCR) | sin propuesta | B (relato de 1957) | **Ficha 948** (`buena-vista-serpiente-marina-1935`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Alternativas: foto de Noro, 28 dic 1999 (*Australian UFO Bulletin*, mar 2000); USS *Helm*, ago 1942 (MUFON, jul 1983); bólido del 17 ago 2006, 0,7 kt, a 22 km de la costa (CNEOS). En reserva: el *Helena*, oct 1892 |
| P75 | Objeto visto durante 7-8 minutos por los pilotos de Vanair Norm Sanson y un canadiense, hacia el 9 ene 1996 | VU | A | *France Soir*, 16 ene 1996, `https://ufologie.patrickgross.org/press/francesoir16jan1996.htm` · **sí** | posible reentrada: cotejar con el GCAT | B | **Ficha 949** (`segond-monstruo-lanchas-1957`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. |
| P76 | Los huesos de «humanos diminutos» de Palaos, 2008, y su refutación (críptido; homínidos) | PW | A | Berger et al. 2008, *PLoS ONE*; Fitzpatrick, Nelson y Clark 2008, `https://pmc.ncbi.nlm.nih.gov/articles/PMC2516174` · **sí** la refutación | ordinaria (población de tamaño normal) | S provisional (restos analizados y publicados) | **Ficha 952** (`palaos-humanos-diminutos-2008`, tier S, 1 ene 2027). Mejor que el bólido del 6 feb 2017, a unos 450 km |
| P77 | Gallineta de Samoa (*Pareudiastes pacificus*), perdida desde el siglo XIX, con posibles avistamientos en Savai'i (críptido) | WS | B | BirdLife, `https://datazone.birdlife.org/species/factsheet/samoan-moorhen-pareudiastes-pacificus/text` · **no** (bloquea la descarga) | por fijar | B | **Ficha 953** (`punae-samoa-1984`, tier B, 1 ene 2027). Descartado el expediente de Blue Book `1961-05-8682157-1605S17130W-SAMOA-`: la posición (16° 05' S, 171° 30' O) queda más cerca de Samoa Americana (unos 207 km) que de Samoa (227 km) |
| P78 | Bólido del 21 abr 2012, 15,8° S 174,8° O, 0,46 kt, junto a las Niuas | TO | B | CNEOS, `https://ssd-api.jpl.nasa.gov/fireball.api?req-loc=true` · **sí** | *mundano_natural* (meteoro) | A (instrumento sin testigos) | **Ficha 950** (`niuafoou-apolo-12-1969`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Solo consta el dato del sensor |
| P79 | Bólido del 14 dic 2010, 4,9° S 175,5° E, 0,14 kt, al noroeste de Nanumea | TV | B | CNEOS, `https://ssd-api.jpl.nasa.gov/fireball.api?req-loc=true` · **sí** | *mundano_natural* (meteoro) | A (instrumento sin testigos) | **Ficha 951** (`funafuti-amanecer-1997`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Solo consta el dato del sensor; medir la distancia a Kiribati antes de asignar el país |
| P80 | **Sin candidato** | NR | — | Buscado en los archivos de revistas, CIA y Blue Book, en la web y en CNEOS; el bólido más cercano (30 jun 2019) queda a unos 294 km y más próximo a Banaba, Kiribati | — | — | Sin ficha por falta de fuente seria (tanda 38, 1 ene 2027): solo apareció una raya rara de 1941, reconocida como raya |

#### América

| # | Candidato (lugar, fecha) | País | Solidez | Fuente (URL · verificada) | Clase probable | Tier estimado (regla) | Situación |
|---|---|---|---|---|---|---|---|
| P81 | El Nondescript de Waterton, 1825 (críptido) | GY | A | La tiene la tanda 32 | por fijar | por fijar | **Ficha 939** (`nondescript-waterton-1825`, tier A, 1 ene 2027). Alternativa: cono visto por cientos en Georgetown, 5-6 jun 1961 (*British Guiana Chronicle*, FSR 46.FSR) |
| P82 | Restos hallados en Petit Tabac, Tobago Cays, 6 dic 2011, identificados como cofia de un Soyuz | VC | A | `https://www.searchlight.vc/front-page/2011/12/09/unidentified-objects-found-in-tobago-cays-marine-park/`, `https://www.searchlight.vc/news/2011/12/13/space-debris-from-galileo-satellite-launch/` · **sí**; fotos de la guardia costera: `https://www.iwnsvg.com/2011/12/07/in-pictures-coast-guard-releases-photos-of-russian-spacecraft-wreckage/` · **sí** | *mundano_natural* (resto espacial) | A | **Ficha 958** (`tobago-cays-2011`, tier A, 1 ene 2027). Alternativa: Bequia, 24 jul 2014, que la guardia costera cerró sin identificar (searchlight.vc, 31 jul 2014) |
| P83 | Objeto que aterriza en Conyers, San Cristóbal, 15 jul 2023, 21-23 h; la policía recoge evidencias | KN | A | `https://sknis.gov.kn/2023/07/16/police-investigate-unidentified-object-landing-in-conyers-st-kitts/` · **sí** | sin propuesta | A provisional | **Ficha 943** (`conyers-san-cristobal-2023`, tier B, 1 ene 2027). Buscar cómo terminó la investigación |
| P84 | Serpiente corredora de Antigua, dada por extinta y hallada en Great Bird Island (críptido, taxón Lázaro) | AG | A | *Oryx*, `https://resolve.cambridge.org/core/journals/oryx/article/five-years-of-conserving-the-worlds-rarest-snake-the-antiguan-racer-alsophis-antiguae/1F420894798801234A38E09B23C320A6` · **parcial** (resumen) | ordinaria (especie descrita) | A provisional | **Ficha 940** (`antigua-corredora-1965`, tier S, 1 ene 2027). Alternativas ovni: Blue Book `1966-09-8291088-Antigua` · **sí** (meteoro, muy poca información); meteoro del 9 nov 1839 (Greg, 1861) |
| P85 | Reinita de Semper (*Leucopeza semperi*), sin registro confirmado desde 1961 y con avistamientos dudosos (críptido) | LC | A | BirdLife, `https://datazone.birdlife.org/species/factsheet/sempers-warbler-leucopeza-semperi/text` · **no** (bloquea la descarga) | por fijar | B | **Ficha 944** (`santa-lucia-la-cosa-1994`, tier B, 1 ene 2027); se eligió otro caso del país, y este candidato queda libre. Alternativa: halo solar del 15 abr 2010, explicado por la oficina meteorológica |
| P86 | Petrel diablotín, redescubierto en Dominica en 2015 tras unos 150 años (críptido, taxón Lázaro) | DM | B | `https://www.birdscaribbean.org/2015/07/rediscovery-of-black-capped-petrels-on-dominica/` · **parcial** (hoy bloquea la descarga) | ordinaria (especie descrita) | A provisional (radar y observación) | **Ficha 941** (`dominica-diablotin-2015`, tier A, 1 ene 2027). El informe NUFORC 101480 no abre desde aquí |
| P87 | El primer ministro Eric Gairy dice haber visto dos ovnis en tres años, el segundo en 1978 desde un hotel de Granada | GD | B | Nota de prensa de nov 1978 transcrita en `https://ufologie.patrickgross.org/htm/nytun78.htm` · **sí**; acta de la ONU A/SPC/33/PV.35, `https://digitallibrary.un.org/record/673553/files/A_SPC_33_PV.35-EN.pdf` · **parcial**: en el texto extraído no aparece el avistamiento de Gairy | sin propuesta | B (un testigo) | **Ficha 942** (`granada-gairy-1975`, tier B, 1 ene 2027). Falta la fecha exacta |

#### Reparto por tandas

Las fichas reciben su número al publicarse, así que se citan por id. En `main` al 1 ene 2027: 75 de los 78 países. Tres quedan sin ficha por falta de fuente: Nauru, Timor Oriental y Esuatini.

- **32 (publicada):** CF, GA, BJ, LT, LV, ME, KM, MN, SI, GY.
- **33 (publicada):** CI, MZ, VC, GN, MV, BW, LK, MH, ST, LR.
- **34:** SN, CM, TD, NE, TG, ML, MR, GM, GW, CV.
- **35 (publicada):** UG, LS, ER, BI, MW, MU, SC, SS, DJ; sin ficha por falta de fuente: SZ.
- **36 (publicada):** AL, AD, BY, BA, HR, SK, EE, LU, MK, MT.
- **37 (publicada):** AM, AZ, BH, QA, AE, JO, KG, SG, TJ, TM.
- **38 (publicada):** SB, PW, WS, TO, TV, VU, BT, KH; sin ficha por falta de fuente: NR, TL.
- **39 (publicada):** AG, DM, GD, KN, LC, LI, MC, SM.

Fuera de los 78 miembros de la ONU, las tandas 40, 41, 42 y 43 publicaron 39 territorios y Estados no miembros (fichas 985-1012 y 1022-1032). Quedaron sin ficha por falta de fuente Niue, Anguila, San Bartolomé, Mayotte, Wallis y Futuna, Tokelau y Pitcairn; el detalle está en `docs/registros.md`.

## Cronología de Eberhart (1 ene 2027)

Pedido del dueño (1 ene 2027): recorrer entera la cronología de George Eberhart, *UFOs and Intelligence* (edición del 13 mar 2026, `https://archive.org/details/ufosand-intelligence`), filtrar por las políticas del corpus y traer aquí los casos que las cumplen, ordenados por país.

**Resultado del filtro: 805 casos de 84 países y territorios** (la validación de abajo dice cuántos quedan), más los del mar y los de lugar no revelado, que cuentan aparte en la tabla. Salen de 10.499 entradas. Tras quitar lo que no es un avistamiento, las oleadas y los casos con ficha, y juntar las entradas del mismo suceso, quedaron 2654 casos sin ficha fuera de Estados Unidos.

| Motivo por el que no entran | Casos |
|---|---|
| Solo citan libros o textos muy posteriores al suceso | 979 |
| Citan prensa, una revista o un expediente de la época, sin enlace al original o por medio de una transcripción | 488 |
| La fuente está en un sitio que no abre desde el contenedor (newspapers.com, HathiTrust, etc.) | 162 |
| Muy poca información, anteriores a 1700 o sin suceso real | 173 |
| Meteoros | 26 |
| Solo figuran en bases de relatos sin investigar (NUFORC y similares) | 21 |

**Cómo leerlo.** El número E identifica la entrada; la página del PDF, la fuente y el enlace están en [`inventario-eberhart.csv`](inventario-eberhart.csv). «Cumple» quiere decir que hay un enlace que responde a un documento oficial, a prensa o a una revista fechados hasta dos años después del suceso. **Lo decidió un programa por el tipo y la fecha de la fuente; no es una verificación del caso.** Solo en los cien primeros se comprobó que el texto de la fuente nombra a los testigos o el lugar, o se miró la página si era un escaneo; aun así nadie ha leído todavía cada expediente entero. En cinco de los cien la comprobación quedó a medias: E3496 (escaneo sin texto legible), E8377, E7712 y E7637 (coinciden pocas palabras) y E2209 (página de los Archivos Nacionales de EE. UU. sin leer el documento). La cronología tiene errores: todo dato se coteja en la fuente antes de redactar.

**Estados Unidos no está en la lista**: quedan unos 3.450 casos separados solo de forma automática, y es el país con más fichas. Nauru, Timor Oriental, Esuatini, Niue, Mayotte, Wallis y Futuna, Tokelau, Pitcairn, Anguila y San Bartolomé no tienen ninguna entrada.

**Enlaces de la cronología que han cambiado de sitio** (1 ene 2027): en `files.afu.se` hay que quitar `afudocs/` de la ruta; los números de *Flying Saucer Review* de ignaciodarnaude.com llevan a la portada y están en `archive.org/details/the-flying-saucer-review-ultimate-collection`; los del *MUFON UFO Journal* de projectaquarius.mufon.com, en `MUFON_UFO_Journal_-_Skylook`; y los de cia.gov, en `CIAUFO`. Responden con código 200 aunque no sirvan el documento, así que el código no basta. Antes de enlazar un expediente hay que mirar si deja leer datos personales.

### Validación contra el sitio (1 ene 2027)

Pedido del dueño: comprobar, antes de redactar, que ninguno de estos casos exista ya. Se compararon los 766 que nadie había trabajado (los otros 39 se comprobaron en la tanda 44 y al redactar las tandas 1 a 3) con las 953 fichas, los descartados, las reservas, los retirados, los perfiles de actores y el propio inventario: por fecha con tres días de margen, lugar, protagonistas y menciones dentro de otra ficha, y leyendo los cruces uno por uno. **Resultado: 725 no existen, 8 ya están, 29 son dudosos, 2 estaban repetidos y 2 no son sucesos.** Control: el mismo cruce encontró los diez casos de los otros 39 que se sabe que tienen ficha. Ninguno de los cien primeros que seguían pendientes resultó repetido. Lo que el cruce no puede ver es un suceso contado con otra fecha, otro lugar y sin nombres, así que cada redactor repite la búsqueda al empezar.

**Ya están en el sitio** (fuera de la lista):

- E3619 · 14 abr 1957 · Vins-sur- Caramy, Var, France → `vins-sur-caramy-1957`
- E8764 · 14 mar 1995 · San Petersburgo → `san-petersburgo-1995`
- E9776 · 2021 · Syria → `syria-instant-acceleration-2021`
- E10008 · 26 abr 2023 · Puerto Rico’s Rafael Hernández Airport → `aguadilla-2013`
- E5908 · 11 jun 1970 · Safi, Morocco → `islas-virgenes-ra-ii-1970`
- E10439 · 2–3 oct 2025 · Munich Airport → `european-drone-incursions-2025`
- E10428 · 25–26 sep 2025 · Schleswig-Holstein, Germany → `european-drone-incursions-2025`
- E10451 · 4 nov 2025 · Brussels Airport → `european-drone-incursions-2025`

E10008 figura en la cronología con el año 2023, pero es el video de Aguadilla de abril de 2013.

**Repetidos o que no son un suceso** (fuera de la lista): E5548 es el mismo suceso que E5601; E6971 es el mismo suceso que E6989; E7187 (reunión de Eric Gairy en la ONU) y E10048 (reunión del ejército de EE. UU. en Arabia Saudita) no son avistamientos.

**Dudosos** (siguen en la lista, marcados; no se redactan sin decidir antes si van en ficha propia o dentro de la que existe):

- E5685 → `petite-ile-reunion-1975`: la ficha lo resume en un párrafo como precedente.
- E7280 → `calama-f5-1978`: la ficha lo menciona y dice que es otro suceso.
- E6871 → `broad-haven-1977`: la ficha solo nombra la granja y el «hombre plateado».
- E4442 → `bahia-blanca-1962`: misma base y misma oleada, once días antes; la ficha no lo cuenta.
- E960 → `foo-fighters-1944`: mismo escuadrón y mismo mes; la ficha cuenta la serie, no este vuelo.
- E444 → `new-zealand-airships-1909`: misma oleada y mes; la ficha no nombra Kaitangata.
- E7896: descartado el 4 dic 2026 por falta de fuente; la cronología aporta una.
- E9869, E10011, E10124, E10192, E10260 → `al-taqaddum-balloons-2017`: tuvo ficha de catálogo, retirada el 15 oct 2026; hoy solo se cita la serie.
- E10425, E10429 → `european-drone-incursions-2025`: misma serie y fechas; la ficha no nombra el lugar.
- E8438, E8485, E8516, E8517, E8518, E8529, E8531, E8541 → `belgian-wave-1989`: relato de la misma oleada; la ficha no lo cuenta.
- E507, E509, E512, E516, E518, E521, E523 → `british-scareships-1909`: oleada de 1913, que la ficha solo menciona; daría una ficha, no siete.

**Conviene una sola ficha por pareja**, porque comparten testigo, lugar o serie: E7802 y E7803; E5706 y E5708; E6086 y E6088; E5432 y E5456; E6280 y E6296; E8542 y E8560; E6347 y E6352; E4706 y E4721; E5727 y E5780; E10281 y E10346.

**Ya figuraban como candidatos en este documento**: E8527 (candidato n.º 2 de Américas, en espera); E8686 (en reserva desde el 31 dic 2026); E838 (candidato P74); E6822 (alternativa de Eslovenia).

**País corregido** en 15: E3371 (Estados Unidos); E3006 (Estados Unidos); E5099 (Estados Unidos); E7940 (Estados Unidos); E549 (Canadá); E6550 (Canadá); E5998 (Venezuela); E6348 (Puerto Rico); E1012 (Micronesia); E824 (Países Bajos); E4590 (Portugal); E9003 (Dinamarca); E5145 (Perú); E4820 (En el mar); E7947 (En el mar). Los cuatro de Estados Unidos no corresponden a esta lista, que excluye ese país.

### Casos por país

Cuenta los 766 casos validados, sin los 39 ya trabajados; las entradas de esos 39 dicen su estado en la tabla siguiente y en el CSV. «Fuera» suma los que ya están, los repetidos y los que no son sucesos.

| País | Sin ficha | Dudosos | Fuera |
|---|---|---|---|
| Afganistán | 1 | — | — |
| Alemania | 15 | — | 2 |
| Antártida | 2 | — | — |
| Antigua Yugoslavia | 1 | — | — |
| Arabia Saudita | — | — | 1 |
| Argelia | 1 | — | — |
| Argentina | 31 | 1 | — |
| Australia | 56 | — | — |
| Austria | 3 | — | — |
| Bahamas | 1 | — | — |
| Barbados | 1 | — | — |
| Bélgica | 4 | 8 | 1 |
| Bermudas | 1 | — | — |
| Bolivia | 3 | — | 1 |
| Bosnia y Herzegovina | 1 | — | — |
| Brasil | 36 | — | — |
| Canadá | 119 | — | — |
| Chequia | 1 | — | — |
| Chile | 3 | 1 | — |
| China | 2 | — | — |
| Colombia | 4 | — | — |
| Corea del Norte | 1 | — | — |
| Corea del Sur | 2 | — | — |
| Costa de Marfil | 1 | — | — |
| Costa Rica | 1 | — | — |
| Cuba | 1 | — | — |
| Dinamarca | 7 | — | — |
| Egipto | 1 | — | — |
| Emiratos Árabes Unidos | 1 | — | — |
| Eslovenia | 2 | — | — |
| España | 18 | — | — |
| Estados Unidos | 4 | — | — |
| Filipinas | 1 | — | — |
| Finlandia | 7 | — | — |
| Francia | 34 | 2 | 1 |
| Gabón | 1 | — | — |
| Granada | — | — | 1 |
| Grecia | 2 | — | — |
| Guatemala | 1 | — | — |
| Guernesey | 1 | — | — |
| Haití | 1 | — | — |
| Hungría | 3 | — | — |
| India | 1 | — | — |
| Indonesia | 4 | — | — |
| Irán | 4 | — | — |
| Irlanda | 2 | — | — |
| Islandia | 1 | — | — |
| Islas Salomón | 1 | — | — |
| Italia | 33 | — | — |
| Japón | 10 | — | — |
| Kazajistán | 1 | — | — |
| Lituania | 2 | — | — |
| Madagascar | 1 | — | — |
| Malasia | 2 | — | — |
| Marruecos | — | — | 1 |
| México | 7 | — | — |
| Micronesia | 1 | — | — |
| Nepal | 1 | — | — |
| Noruega | 7 | — | — |
| Nueva Zelanda | 28 | 1 | — |
| Países Bajos | 2 | — | — |
| Pakistán | 1 | — | — |
| Panamá | 1 | — | — |
| Papúa Nueva Guinea | 2 | — | — |
| Perú | 5 | — | — |
| Polonia | 3 | 1 | — |
| Portugal | 6 | 1 | — |
| Puerto Rico | 8 | — | 1 |
| Reino Unido | 121 | 8 | 1 |
| Reunión | — | 1 | — |
| Rumania | 1 | — | — |
| Rusia | 3 | — | 1 |
| Siria | — | — | 1 |
| Sri Lanka | 1 | — | — |
| Sudáfrica | 12 | — | — |
| Suecia | 21 | — | — |
| Suiza | 3 | — | — |
| Tailandia | 3 | — | — |
| Taiwán | 1 | — | — |
| Turquía | 7 | — | — |
| Ucrania | 3 | — | — |
| Uruguay | 6 | — | — |
| Venezuela | 17 | — | — |
| Vietnam | 1 | — | — |
| Yemen | 1 | — | — |
| Zimbabue | 2 | — | — |
| En el mar | 12 | — | — |
| Lugar no revelado | — | 5 | — |
| **Total** | **725** | **29** | **12** |

### Los cien primeros, por país

La tanda indica el orden propuesto, de diez en diez: primero los países extensos con menos fichas; después, radar y aviación en países poco cubiertos. El tier se decide al redactar. «—» quiere decir que la cronología no da explicación.

| E | País | Fecha | Lugar | Suceso | Explicación conocida | Fuente | Tanda |
|---|---|---|---|---|---|---|---|
| E3284 | Afganistán | 24 ene 1956 | Takala, Baghlan | El agregado aéreo de EE. UU. transmite el «aterrizaje de un platillo» | **Ficha 1095** (`takala-1956`, tier B, 2 ene 2027) | [Blue Book](https://archive.org/details/1956-01-7340421-Afghanistan/page/n2/mode/1up) | 6 |
| E1958 | Alemania | 17 jun 1950 | Haselbach, Turingia | Oskar Linke y su hija dicen haber visto un disco en el suelo y dos figuras | **Ficha 1115** (`haselbach-1950`, tier B, 2 ene 2027) | [Journal of UFO History](https://files.afu.se/Downloads/Magazines/United%20States/Journal%20of%20UFO%20History%20%28Richard%20Hall%29/Journal%20of%20UFO%20History%20-%20Vol%202%20No%203.pdf) | 8 |
| E872 | Alemania | 26 may 1943 | Cerca de Essen | La tripulación de un bombardero Halifax ve un cilindro plateado y dorado | **Ficha 1116** (`essen-1943`, tier B, 2 ene 2027) | [BUFORA](https://www.bufora.org.uk/_files/ugd/4719c2_2550d9d953ee4167b9a7d714644511db.pdf) | 8 |
| E4429 | Alemania | 26 mar 1962 | Base de Ramstein | El capitán J. M. Lowery ve un objeto fino y cilíndrico muy veloz; consta como no identificado | **Ficha 1117** (`ramstein-1962`, tier A, 2 ene 2027) | [documento oficial, Black Vault](https://www.theblackvault.com/documentarchive/project-blue-book-ramstein-air-force-base-ufo-encounter-march-26-1962-unidentified/) | 8 |
| E4457 | Antártida | 7 jun 1962 | Estación Hallett | Una luz muy brillante vista desde la base; figura en los expedientes de la Fuerza Aérea | **Ficha 1123** (`hallett-1962`, tier S, 2 ene 2027); la ficha es del 7 de julio de 1962 y cuenta también la luz de junio | [documentos en NICAP](http://www.nicap.org/docs2/1962-06-07%20Hallett%20Station.pdf) | 10 |
| E4222 | Argentina | 3 jul 1960 | Villa General Belgrano, Córdoba | El capitán Hugo Niotti, de la Fuerza Aérea, fotografía un objeto oscuro junto al camino | **Ficha 1062** (`yacanto-1960`, tier A, 2 ene 2027) | [CUFOS](https://cufos.org/PDFs/CUFOS_Associate_Newsletter/AN1_8.pdf) | 1 |
| E4448 | Argentina | 22 may 1962 | Base Comandante Espora, Bahía Blanca | Una formación de aviones navales y la torre ven varios objetos durante 35 minutos | Ya está en `bahia-blanca-1962` | [UFO Investigator](https://cufos.org/PDFs/UFOI_and_Selected_Documents/UFOI/018%20OCT-NOV%201962.pdf) | 1 |
| E4444 | Argentina | 13 may 1962 | Ruta de Bahía Blanca a Jacinto Aráuz, La Pampa | Tres camioneros ven una hilera de luces en un campo que se eleva al acercarse | **Ficha 1063** (`jacinto-arauz-1962`, tier B, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201963%2007%2000%20-%20July.pdf) | 2 |
| E5648 | Argentina | 6 jun 1968 | Aeropuerto de Punta Arenas | El comandante Tiviroli, su copiloto y 18 pasajeros de un Avro de Aerolíneas Argentinas ven un objeto durante 5 minutos | **Ficha 1064** (`punta-arenas-1968`, Chile, tier B, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201968%2005%2000%20-%20May-June.pdf) | 2 |
| E5679 | Argentina | 22 jul 1968 | Mendoza | La enfermera Adela Casalvieri dice haber visto un objeto y figuras en el patio del hospital | **Ficha 1065** (`mendoza-1968`, tier B, 2 ene 2027) | [Flying Saucer Review](https://archive.org/download/the-flying-saucer-review-ultimate-collection/83.FSR.pdf) | 3 |
| E7093 | Argentina | 13 feb 1978 | San Justo, Santa Fe | A dos hombres se les detiene el auto ante una luz blanca y ven una figura alta | En reserva: sin fuente suficiente (docs/registros.md, tanda 45) | [prensa, UFO Newsclipping Service](https://files.afu.se/Downloads/Magazines/United%20States/UFO%20Newsclipping%20Service/UFO%20Newsclipping%20Service%20-%201978%2004%20-%20no%20105.pdf) | 3 |
| E7745 | Argentina | 3 abr 1981 | Santa Rosa, La Pampa | Unas 50 personas ven un objeto sobre la Escuela Agrotécnica | En reserva: sin fuente suficiente (docs/registros.md, tanda 45) | [prensa, UFO Newsclipping Service](https://files.afu.se/Downloads/Magazines/United%20States/UFO%20Newsclipping%20Service/UFO%20Newsclipping%20Service%20-%201981%2005%20-%20no%20142.pdf) | 3 |
| E7268 | Argentina | 23 sep 1978 | Sur de Bahía Blanca | Los corredores Acevedo y Moya dicen que su auto fue elevado durante un rally | **Ficha 1132** (`rally-bahia-blanca-1978`, tier A, 2 ene 2027) | [prensa, UFO Newsclipping Service](https://files.afu.se/Downloads/Magazines/United%20States/UFO%20Newsclipping%20Service/UFO%20Newsclipping%20Service%20-%201978%2011%20-%20no%20112.pdf) | 9 |
| E4611 | Argentina | 12 nov 1963 | A bordo del ARA Punta Médanos | La tripulación ve un objeto grande por la popa; se alteran los instrumentos | **Ficha 1134** (`punta-medanos-1963`, tier B, 2 ene 2027) | [UFO Investigator](https://cufos.org/PDFs/UFOI_and_Selected_Documents/UFOI/028%20AUG-SEPT%201965.pdf) | 9 |
| E6681 | Argentina | 14 jul 1976 | Aeropuerto de Viedma, Río Negro | Dos luces hacen maniobras durante dos horas sobre el aeropuerto | **Ficha 1133** (`viedma-1976`, tier B, 2 ene 2027) | [prensa, UFO Newsclipping Service](https://files.afu.se/Downloads/Magazines/United%20States/UFO%20Newsclipping%20Service/UFO%20Newsclipping%20Service%20-%201976%2008%20-%20no%2088.pdf) | 9 |
| E5628 | Argentina | principios may 1968 | Chascomús | El matrimonio Vidal dice haber aparecido en México tras una niebla | **Ficha 1135** (`chascomus-teletransportacion-1968`, tier B, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201968%2009%2000%20-%20September-October.pdf) | 9 |
| E5653 | Argentina | 14 jun 1968 | Villa Carlos Paz, Córdoba | María Elodia Pretzel dice haber visto una figura luminosa en el motel familiar | **Ficha 1136** (`villa-carlos-paz-1968`, tier B, 2 ene 2027) | [Flying Saucer Review](https://archive.org/download/the-flying-saucer-review-ultimate-collection/150.FSR.pdf) | 9 |
| E2767 | Australia | 10 may 1953 | Mackay, Queensland | El capitán B. L. Jones y su copiloto ven desde un DC-3 un objeto «como una cúpula de vidrio iluminada» | **Ficha 1068** (`mackay-dc3-1953`, tier A, 2 ene 2027) | [recorte de prensa](https://files.afu.se/Downloads/Topics/0%20-%20Countries/Australia/Cuttings/1953%2005%2017_Sunday%20Mail%20%28Australia%29%20-%20Ana%20Pilot%20To%20%27Drome_%E2%80%94.pdf) | 1 |
| E5697 | Australia | 22 ago 1968 | Zanthus, Australia Occidental | Dos pilotos ven un objeto grande con otros menores alrededor | **Ficha 1069** (`zanthus-1968`, tier B, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201969%2001%2000%20-%20January-February.pdf) | 1 |
| E4824 | Australia | 15 jul 1965 | Tidbinbilla, Canberra | Operadores de la torre de Canberra ven un objeto cerca de la estación que seguía al Mariner 4 | **Ficha 1070** (`canberra-aeropuerto-1965`, tier A, 2 ene 2027) | [CUFOS](https://files.afu.se/Downloads/Magazines/Australia/Australian%20CUFOS%20Journal/ACUFOS%20Journal%20vol%202%20no%202.pdf) | 2 |
| E7703 | Australia | 4 dic 1980 | Perth | Los controladores del aeropuerto informan de «discos plateados» durante la mañana | **Ficha 1056** (`perth-1980`, tier S, 1 ene 2027) | [prensa, UFO Newsclipping Service](https://files.afu.se/Downloads/Magazines/United%20States/UFO%20Newsclipping%20Service/UFO%20Newsclipping%20Service%20-%201981%2001%20-%20no%20138.pdf) | 3 |
| E4967 | Australia | 4 abr 1966 | Burkes Flat, Victoria | A Ronald Sullivan se le desvían los faros del auto hacia una luz junto al camino | **Ficha 1071** (`burkes-flat-1966`, tier B, 2 ene 2027) | [recorte de prensa](https://files.afu.se/Downloads/Topics/0%20-%20Countries/Australia/Cuttings/1966%2004%2012_The%20Canberra%20Times%20%28Australia%29%20-%20Flying%20Saucer%20Scare%20On%20Road.pdf) | 3 |
| E4800 | Australia | 24 may 1965 | Epsom, Queensland | Tres hombres ven un objeto luminoso en el suelo o cerca de él, junto al hotel Retreat | **Ficha 1124** (`epsom-hotel-retreat-1965`, tier B, 2 ene 2027) | [Panorama](https://files.afu.se/Downloads/Magazines/Australia/Panorama%20%28Stone%29/Panorama%20-%20Vol%2004%20No%2003%20-%201965.pdf) | 10 |
| E5852 | Australia | 31 ago 1969 | Norte de Nueva Gales del Sur | Cientos de personas ven un objeto alargado y un Canberra de la RAAF no lo alcanza | **Ficha 1127** (`darling-downs-1969`, tier A, 2 ene 2027); fue el 29 de agosto | [Australian Flying Saucer Review](https://files.afu.se/Downloads/Magazines/Australia/Australian%20Flying%20Saucer%20Review/Australian%20Flying%20Saucer%20Review%20-%201970%2007%20-%20no%202%20VUFORS.pdf) | 10 |
| E4594 | Australia | 19 sep 1963 | Wonthaggi, Victoria | Más de 140 vecinos ven un objeto naranja durante 25 minutos | **Ficha 1125** (`wonthaggi-1963`, tier A, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201964%2005%2000%20-%20May.pdf) | 10 |
| E6768 | Australia | 16 dic 1976 | Aeropuerto de Kalgoorlie | El meteorólogo Michael Winterborne ve dos veces un objeto blanco ovalado | **Ficha 1126** (`kalgoorlie-1976`, tier A, 2 ene 2027) | [prensa, UFO Newsclipping Service](https://files.afu.se/Downloads/Magazines/United%20States/UFO%20Newsclipping%20Service/UFO%20Newsclipping%20Service%20-%201977%2002-03%20-%20no%2094-95.pdf) | 10 |
| E7605 | Austria | 7 may 1980 | Macizo de Dachstein | Un avión de KLM ve una esfera gris y Austria envía tres Saab 105 | En reserva: sin fuente suficiente (docs/registros.md, tanda 44) | [Flying Saucer Review](https://archive.org/download/the-flying-saucer-review-ultimate-collection/149.FSR.pdf) | 5 |
| E8043 | Barbados | 12 abr 1984 | Aeropuerto Grantley Adams | El radar sigue un grupo de ecos y el Gobierno pone en alerta a la Fuerza de Defensa | **Ficha 1084** (`barbados-1984`, tier A, 2 ene 2027) | [notesfromthemargin.wordpress.com](https://notesfromthemargin.wordpress.com/2008/03/13/1984-ufos-place-barbados-defence-force-on-full-alert-this-really-happened/) | 4 |
| E6292 | Bolivia | 8 nov 1973 | La Paz | Un avión del Lloyd Aéreo Boliviano y un piloto militar ven un objeto luminoso | **Ficha 1085** (`la-paz-illimani-1973`, tier B, 2 ene 2027) | [MUFON UFO Journal](https://archive.org/download/MUFON_UFO_Journal_-_Skylook/1974_09.pdf) | 4 |
| E3506 | Brasil | 26 jul 1956 | Río de Janeiro | Dos discos sobre el portaaviones USS Franklin D. Roosevelt, atracado en el puerto | **Ficha 1074** (`roosevelt-rio-1956`, tier B, 2 ene 2027) | [documentos en NICAP](https://www.nicap.org/reports/58XXXXacc_fdr_rep.htm) | 1 |
| E3230 | Brasil | 21 nov 1954 | Paraíba do Sul | Tripulación y pasajeros del PP-ANM ven pasar bajo el avión una formación de discos | **Ficha 1075** (`paraiba-do-sul-1954`, tier B, 2 ene 2027) | [CRIFO Orbit](https://files.afu.se/Downloads/Magazines/United%20States/Orbit%20%28CRIFO,%20Leonard%20Stringfield%29/Orbit%20-%20Vol%201%20-%201954-1955.pdf) | 1 |
| E3496 | Brasil | 16 jul 1956 | Caraguatatuba, São Paulo | El abogado João de Freitas Guimarães cuenta que subió a una nave en la playa | **Ficha 1076** (`sao-sebastiao-1956`, tier B, 2 ene 2027) | [Archivo Nacional de Brasil](http://querepublicaeessa.an.gov.br/images/Ovni/BR_DFANBSB_ARX_0_0_0006_d0001de0001.pdf) | 2 |
| E5377 | Brasil | 30 jul 1967 | Frente a Garopaba, Santa Catarina | La tripulación del mercante argentino Naviero ve un objeto luminoso bajo el agua junto al barco | **Ficha 1077** (`naviero-1967`, tier B, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201967%2007%2000%20-%20July-August.pdf) | 2 |
| E4206 | Brasil | 13 may 1960 | Paracuru, Ceará | Más de cien personas ven un disco a baja altura sobre el centro | **Ficha 1078** (`paracuru-1960`, tier B, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201960%2009%2000%20-%20September.pdf) | 3 |
| E4334 | Brasil | 5 jun 1961 | Vía Anchieta, São Paulo | Dos patrulleros acuden a un avistamiento en la carretera a Santos | **Ficha 1079** (`via-anchieta-1961`, tier B, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201961%2007%2000%20-%20July.pdf) | 3 |
| E4933 | Brasil | 12 mar 1966 | Duque de Caxias, Río de Janeiro | Un guardia y diez empleados de la Fábrica Nacional de Motores ven una luz acercarse | **Ficha 1139** (`duque-de-caxias-1966`, tier B, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201966%2003%2000%20-%20March-April.pdf) | 9 |
| E5924 | Brasil | 30 ago 1970 | Represa de Funil, Itatiaia | El guardia Almiro Martins de Freitas ve una hilera de luces y queda con problemas de visión | **Ficha 1138** (`represa-funil-1970`, tier A, 2 ene 2027) | [prensa, UFO Newsclipping Service](https://files.afu.se/Downloads/Magazines/United%20States/UFO%20Newsclipping%20Service/UFO%20Newsclipping%20Service%20-%201971%2004%20-%20no%2024.pdf) | 9 |
| E4476 | Brasil | 17–19 ago 1962 | Duas Pontes, Diamantina | Un niño dice que dos esferas se llevaron a su padre, Rivalino Mafra da Silva | **Ficha 1137** (`duas-pontes-1962`, tier B, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201962%2009%2000%20-%20September.pdf) | 9 |
| E5773 | Brasil | 7 feb 1969 | Pirassununga, São Paulo | Tiago Machado y vecinos ven un objeto posado en un cerro | **Ficha 1140** (`pirassununga-1969`, tier B, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201969%2003%2000%20-%20March-April%201969.pdf) | 9 |
| E6003 | Brasil | 9 ago 1971 | De Pratinha a Sacramento, Minas Gerais | El comandante Vicente Lopes Buono dice que un objeto sigue a su avión 20 minutos | **Ficha 1141** (`pratinha-sacramento-1971`, tier B, 2 ene 2027) | [UFO Investigator](https://cufos.org/PDFs/UFOI_and_Selected_Documents/UFOI/065%20AUGUST%201971.pdf) | 9 |
| E9557 | Canadá | 22 dic 2016 | Sur de Goose Bay, Terranova | Tres aviones informan de un objeto, un piloto maniobra y despegan cazas CF-18 | **Ficha 1105** (`goose-bay-2016`, tier A, 2 ene 2027) | [CADORS, Transport Canada](https://wwwapps.tc.gc.ca/Saf-Sec-Sur/2/cadors-screaq/rd.aspx?cno%3d2016A1096%26dtef%3d%26dtet%3d2022-06-06%26otp%3d-1%26ftop%3d%253e%253d%26ftno%3d0%26ijop%3d%253e%253d%26ijno%3d0%26olc%3d%26prv%3d-1%26rgn%3d-1%26tsbno%3d%26tsbi%3d-1%26arno%3d%26ocatno%3d%26ocatop%3d1%26oevtno%3d%26oevtop%3d1%26evtacoc%3d3%26fltno%3d%26fltr%3d-1%26cars%3d-1%26acat%3d-1%26nar%3d%26aiddl%3d-1%26aidxt%3d%26optdl%3d-1%26optcomt%3d%26optseq%3d%26optxt%3d%26opdlxt%3dResults%2bwill%2bappear%2bin%2bthis%2blist%26mkdl%3d-1%26mkxt%3d%26mdldl%3d-1%26mdlxt%3d%26cmkdl%3dC%26cmkxt%3d%26rt%3dQR%26hypl%3dy%26cnum%3d2016A1096) | 7 |
| E9553 | Canadá | 19 sep 2016 | Costa norte de Columbia Británica | Un piloto de Air Canada Express informa de tres luces rojas por encima de su avión | **Ficha 1106** (`columbia-britanica-2016`, tier A, 2 ene 2027) | [CADORS, Transport Canada](https://wwwapps.tc.gc.ca/saf-sec-sur/2/cadors-screaq/rd.aspx?cno%3d2016P1783%26dtef%3d%26dtet%3d2021-07-27%26otp%3d-1%26ftop%3d%253e%253d%26ftno%3d0%26ijop%3d%253e%253d%26ijno%3d0%26olc%3d%26prv%3d-1%26rgn%3d-1%26tsbno%3d%26tsbi%3d-1%26arno%3d%26ocatno%3d%26ocatop%3d1%26oevtno%3d%26oevtop%3d1%26evtacoc%3d3%26fltno%3d%26fltr%3d-1%26cars%3d-1%26acat%3d-1%26nar%3d%26aiddl%3d-1%26aidxt%3d%26optdl%3d-1%26optcomt%3d%26optseq%3d%26optxt%3d%26opdlxt%3dResults%2bwill%2bappear%2bin%2bthis%2blist%26mkdl%3d-1%26mkxt%3d%26mdldl%3d-1%26mdlxt%3d%26cmkdl%3dC%26cmkxt%3d%26rt%3dQR%26hypl%3dy%26cnum%3d2016P1783) | 7 |
| E9555 | Canadá | 14 nov 2016 | Lago Ontario | Un avión de Porter esquiva un objeto y dos tripulantes resultan heridos | **Ficha 1107** (`lago-ontario-2016`, tier A, 2 ene 2027) | [CADORS, Transport Canada](https://wwwapps.tc.gc.ca/Saf-Sec-Sur/2/cadors-screaq/rd.aspx?cno%3d%26dtef%3d2016-11-14%26dtet%3d2016-11-30%26otp%3d2%26ftop%3d%253e%253d%26ftno%3d0%26ijop%3d%253e%253d%26ijno%3d2%26olc%3d%26prv%3d-1%26rgn%3d-1%26tsbno%3d%26tsbi%3d-1%26arno%3d%26ocatno%3d%26ocatop%3d1%26oevtno%3d%26oevtop%3d1%26evtacoc%3d3%26fltno%3d%26fltr%3d-1%26cars%3d-1%26acat%3d-1%26nar%3d%26aiddl%3d-1%26aidxt%3d%26optdl%3d-1%26optcomt%3d%26optseq%3d%26optxt%3d%26opdlxt%3dResults%2bwill%2bappear%2bin%2bthis%2blist%26mkdl%3d-1%26mkxt%3d%26mdldl%3d-1%26mdlxt%3d%26cmkdl%3dC%26cmkxt%3d%26rt%3dQR%26hypl%3dy%26cnum%3d2016O2991) | 7 |
| E3523 | Canadá | 27 ago 1956 | Fort Macleod, Alberta | El piloto R. J. Childerhose fotografía desde un F-86 una luz intensa junto a una tormenta | **Ficha 1108** (`fort-macleod-1956`, tier A, 2 ene 2027) | [documentos en NICAP](https://www.nicap.org/reports/560827alberta_report.pdf) | 7 |
| E2794 | Canadá | 30 jun 1953 | Estación de radar de Ramore, Ontario | Al menos diez militares ven un objeto naranja durante 20 minutos | **Ficha 1109** (`ramore-1953`, tier A, 2 ene 2027) | [Blue Book](https://archive.org/details/1953-06-6385545-Ramore-Ontario-Canada/mode/2up) | 7 |
| E8233 | Canadá | 16 may 1987 | De Toronto a Winnipeg | El capitán Rick Olsen y su copiloto siguen 4 minutos un eco enorme en el radar meteorológico de un Boeing 737 | **Ficha 1110** (`thunder-bay-737-1987`, tier B, 2 ene 2027) | [MUFON UFO Journal](https://archive.org/download/MUFON_UFO_Journal_-_Skylook/1987_10.pdf) | 7 |
| E4144 | Chequia | 16 nov 1959 | Checoslovaquia, hoy Chequia | A dos oficiales se les para el motor y una banda de luz pasa sobre un aeródromo militar | **Ficha 1090** (`checoslovaquia-aerodromo-1959`, tier B, 2 ene 2027) | [Flying Saucer Review](https://archive.org/download/the-flying-saucer-review-ultimate-collection/37.FSR.pdf) | 5 |
| E7333 | Chile | 16 dic 1978 | Calama | El radar detecta un objeto y salen tres F-5E, que ven un triángulo enorme | **Ficha 1060** (`calama-f5-1978`, tier B, 1 ene 2027) | [prensa, UFO Newsclipping Service](https://files.afu.se/Downloads/Magazines/United%20States/UFO%20Newsclipping%20Service/UFO%20Newsclipping%20Service%20-%201979%2008%20-%20no%20121.pdf) | 4 |
| E8131 | Chile | 17 ago 1985 | Zona central de Chile | Puntos luminosos filmados por la televisión, fotografiados por astrónomos y seguidos por radar | **Ficha 1061** (`santiago-1985`, tier S, 1 ene 2027) | [MUFON UFO Journal](https://archive.org/download/MUFON_UFO_Journal_-_Skylook/1986_06.pdf) | 4 |
| E8121 | China | 11 jun 1985 | Lanzhou | El vuelo CA 933 de Pekín a París se cruza con un objeto y el capitán Wang Shuting casi aterriza de emergencia | **Ficha 1072** (`ca933-mongolia-interior-1985`, tier B, 2 ene 2027) | [CUFOS](https://cufos.org/PDFs/CUFOS_Associate_Newsletter/AN6_3.pdf) | 1 |
| E8472 | China | 28 mar 1990 | Chongqing | Objeto de unos 20 metros con luces naranjas y verdes, según un cable de inteligencia que cita prensa de Hong Kong | En reserva: sin fuente suficiente (docs/registros.md, Australia y China, 2 ene 2027) | [documento oficial, Black Vault](https://documents.theblackvault.com/documents/ufos/dia3ufo.pdf) | 2 |
| E7643 | China | 24 ago 1980 | Changping, Gran Muralla | Tres excursionistas fotografían tres luces en forma de T invertida | **Ficha 1073** (`changping-1980`, tier B, 2 ene 2027) | [prensa, UFO Newsclipping Service](https://files.afu.se/Downloads/Magazines/United%20States/UFO%20Newsclipping%20Service/UFO%20Newsclipping%20Service%20-%201981%2003%20-%20no%20140.pdf) | 2 |
| E7712 | China | 27 dic 1980 | Lanzhou, Gansu | Unos obreros que patinan en el parque Yantan ven un triángulo rojo durante 7 minutos | En reserva: sin fuente suficiente (docs/registros.md, Australia y China, 2 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%207%20No.%206%20Nov.-Dec.%201982.pdf) | 3 |
| E7637 | China | ago 1980 | Universidad Tsinghua, Pekín | Dos estudiantes ven un objeto ovalado con luces que sube en vertical | En reserva: sin fuente suficiente (docs/registros.md, Australia y China, 2 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%207%20No.%206%20Nov.-Dec.%201982.pdf) | 3 |
| E6803 | Colombia | 21 ene 1977 | Aeropuerto El Dorado, Bogotá | La tripulación del HK-1273 de Avianca ve una luz intensa que el radar también capta | **Ficha 1059** (`bogota-hk1273-1977`, tier B, 1 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%202%20No.%207%20July%201977.pdf) | 4 |
| E2209 | Corea del Norte | 23 feb o 24 1952 | Sinuiju | El navegante de un B-29 ve un cilindro azulado bajo el avión | **Ficha 1096** (`sinuiju-b29-1952`, tier A, 2 ene 2027) | [Archivos Nacionales de EE. UU.](https://catalog.archives.gov/id/28940625?objectPage=7) | 6 |
| E2756 | Corea del Sur | 19 abr 1953 | Frente occidental de Corea | Cuatro observadores aéreos del Ejército ven un objeto blanco en forma de delta | **Ficha 1097** (`pork-chop-delta-1953`, tier A, 2 ene 2027) | [documentos en NICAP](http://www.nicap.org/docs/530419korea.pdf) | 6 |
| E2313 | Corea del Sur | 6 jun 1952 | Base de Kimpo, Seúl | Un suboficial del 77.º escuadrón australiano ve un objeto plateado | **Ficha 1098** (`kimpo-disco-1952`, tier B, 2 ene 2027) | [documentos en NICAP](http://www.nicap.org/docs/1952_06_05_KOR_KR-11_Kimpo-AFB_BB_Smith.pdf) | 6 |
| E3806 | Dinamarca | 21 nov 1957 | Gesten | El comerciante Hans Haugaard Hansen ve un triángulo a baja altura sobre un campo | **Ficha 1118** (`gesten-1957`, tier B, 2 ene 2027) | [Flying Saucer Review](https://archive.org/download/the-flying-saucer-review-ultimate-collection/29.FSR.pdf) | 8 |
| E6840 | Egipto | 9 mar 1977 | Lago Qarun | La tripulación del vuelo ET-701 de Ethiopian Airlines ve una formación de ocho luces | **Ficha 1086** (`lago-qarun-1977`, tier B, 2 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%202%20No.%205%20May%201977.pdf) | 4 |
| E5705 | España | 5 sep 1968 | Madrid | Miles de personas ven un objeto brillante y sale un F-104; el radar lo sigue a gran altura | **Ficha 1053** (`madrid-f104-1968`, tier S, 1 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201968%2009%2000%20-%20September-October.pdf) | 5 |
| E3443 | Francia | 17 feb 1956 | Aeropuerto de Orly, París | El radar sigue un eco del doble del tamaño de un avión | **Ficha 1055** (`orly-1956`, tier A, 1 ene 2027) | [Flying Saucer Review](https://archive.org/download/the-flying-saucer-review-ultimate-collection/18.FSR.pdf) | 8 |
| E7810 | Grecia | 12 nov 1981 | Chortiatis, Salónica | El radar de una base de la OTAN capta ecos sin identificar y salen seis cazas | **Ficha 1087** (`chortiatis-1981`, tier B, 2 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%207%20No.%201%20Jan.%201982.pdf) | 4 |
| E7659 | Haití | 22 sep 1980 | Sur de Haití | El vuelo 440 de Pan Am casi choca con un objeto en forma de cigarro | **Ficha 1128** (`haiti-pan-am-440-1980`, tier B, 2 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Nov.-Dec.%201980%20%28Frontiers%20of%20Science%29.pdf) | 10 |
| E3088 | India | 15 sep 1954 | Kadori, Manbhum | El gerente de una mina y cientos de vecinos ven bajar un disco sobre tres aldeas | **Ficha 1066** (`kadori-1954`, tier B, 2 ene 2027) | [CRIFO Orbit](https://files.afu.se/Downloads/Magazines/United%20States/Orbit%20%28CRIFO,%20Leonard%20Stringfield%29/Orbit%20-%20Vol%201%20-%201954-1955.pdf) | 1 |
| E5466 | India | 13 oct 1967 | Laitkor, Meghalaya | Vecinos ven un objeto giratorio con luces que baja hacia un arroyo | **Ficha 1067** (`shillong-1967`, tier B, 2 ene 2027) | [UFO Investigator](https://cufos.org/PDFs/UFOI_and_Selected_Documents/UFOI/039%20NOV-DEC%201967.pdf) | 2 |
| E6844 | Indonesia | 10 mar 1977 | Campo petrolero Arjuna, mar de Java | Diez tripulantes de dos petroleros ven un objeto del tamaño aparente de la Luna | En reserva: un solo párrafo, sin otra fuente (2 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%203%20No.%202%20Feb.%201978.pdf) | 10 |
| E6770 | Islandia | 18 dic 1976 | Volcán Mælifell | El radar de un avión de Flugfélag Íslands capta un eco a gran velocidad, sin contacto visual | En reserva: sin fuente suficiente (docs/registros.md, tanda 47) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%202%20No.%203%20March%201977.pdf) | 4 |
| E6301 | Italia | 30 nov 1973 | Aeropuerto de Caselle, Turín | Riccardo Marano y otros pilotos ven una luz de varios colores; el comandante del aeródromo dice verla en el radar | **Ficha 1057** (`caselle-1973`, tier A, 1 ene 2027) | [Flying Saucer Review](https://archive.org/download/the-flying-saucer-review-ultimate-collection/113.FSR.pdf) | 5 |
| E7015 | Italia | 27 oct 1977 | Elmas, Cagliari | Un disco naranja sigue a tres helicópteros del Ejército más de 5 minutos | **Ficha 1093** (`elmas-1977`, tier A, 2 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%203%20No.%204%20April%201978.pdf) | 5 |
| E7308 | Italia | 8 nov 1978 | San Benedetto del Tronto, Adriático | Tres pescadores ven una esfera salir del mar y otro barco capta un objeto sumergido | **Ficha 1094** (`san-benedetto-1978`, tier A, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201978%2012%2000%20-%20Vol%2027%20No%206.pdf) | 5 |
| E3090 | Italia | 17 sep 1954 | Roma, Ciampino | Cientos de personas y personal militar ven un «cigarro» sobre la ciudad | **Ficha 1054** (`ciampino-1954`, tier A, 1 ene 2027) | [CRIFO Orbit](https://files.afu.se/Downloads/Magazines/United%20States/Orbit%20%28CRIFO,%20Leonard%20Stringfield%29/Orbit%20-%20Vol%201%20-%201954-1955.pdf) | 8 |
| E7223 | Japón | 17 ago 1978 | Nemuro, Hokkaido | Varios radares siguen un eco lento y salen dos F-4E | **Ficha 1099** (`nemuro-radar-1978`, tier B, 2 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%203%20No.%209%20Sept.%201978.pdf) | 6 |
| E1298 | Japón | 1 jul 1947 | Base de Chitose, Hokkaido | El radar sigue un eco que invierte el rumbo varias veces; memorando de la Fuerza Aérea de 1947 | **Ficha 1100** (`chitose-radar-1947`, tier B, 2 ene 2027) | [documentos en NICAP](http://www.nicap.org/docs/26sept1947letter.pdf) | 6 |
| E2579 | Japón | 28 sep 1952 | Isla de Tsushima | Un radar capta seis veces ecos detrás de aviones propios | Anomalía atmosférica, según la tarjeta de Blue Book. **Ficha 1101** (`tsushima-radar-1952`, tier A, 2 ene 2027) | [documentos en NICAP](http://www.nicap.org/docs2/1952-09-28%20TsuShima-Japan-min.pdf) | 6 |
| E6722 | Lituania | 10 sep 1976 | Sobre Lituania | La tripulación del vuelo BE 831 de Moscú a Londres ve una luz cegadora e inmóvil; informe de la CIA | **Ficha 1088** (`lituania-vuelo-831-1976`, tier B, 2 ene 2027) | [archivos de la CIA](https://archive.org/download/CIAUFO/AerialObservationOfIntenseSourceOfLightDoc_0005515703.pdf) | 4 |
| E4048 | Noruega | 12 mar 1959 | Bergen | Varios vecinos ven cinco objetos cruzar de norte a sur; nota de prensa en los archivos de la CIA | **Ficha 1119** (`bergen-1959`, tier B, 2 ene 2027) | [archivos de la CIA](https://archive.org/download/CIAUFO/UfosObservedOverNorwayDoc_0005516086.pdf) | 8 |
| E6862 | Países Bajos | 14 abr 1977 | Maastricht | La tripulación del vuelo SR-798 de Swissair ve cuatro destellos y el radar de tierra sigue un eco junto al avión | **Ficha 1092** (`maastricht-swissair-1977`, tier B, 2 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%202%20No.%206%20June%201977.pdf) | 5 |
| E4414 | Países Bajos | 29 ene 1962 | Este de los Países Bajos | Un piloto de F-86 ve un objeto que también captan su radar y la torre | En reserva: sin fuente suficiente (docs/registros.md, tanda 44) | [UFO Investigator](https://cufos.org/PDFs/UFOI_and_Selected_Documents/UFOI/017%20AUG-SEPT%201962.pdf) | 5 |
| E6729 | Portugal | 19 sep 1976 | Aeropuerto de Lisboa | Un Boeing 707 de TAP casi choca con un objeto; un controlador lo ve, sin radar | **Ficha 1091** (`lisboa-tap-1976`, tier B, 2 ene 2027) | [prensa, UFO Newsclipping Service](https://files.afu.se/Downloads/Magazines/United%20States/UFO%20Newsclipping%20Service/UFO%20Newsclipping%20Service%20-%201976%2011-12%20-%20no%2091-92.pdf) | 5 |
| E4823 | Portugal | 12 jul 1965 | Portugal | Una mujer ve un objeto de madrugada; la prensa habla de relojes detenidos | **Ficha 1120** (`matosinhos-1965`, tier B, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201965%2009%2000%20-%20September-October.pdf) | 8 |
| E8047 | Reino Unido | 19 abr 1984 | Aeropuerto de Anglia Oriental | Tres controladores ven un objeto acercarse a una pista y marcharse | **Ficha 1111** (`anglia-oriental-1984`, tier B, 2 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%2011.%20No.%202%20March-April%201986.pdf) | 7 |
| E7296 | Reino Unido | 23 oct 1978 | Leicestershire y Warwickshire | Unas 200 personas ven un objeto triangular; el radar no registra nada | **Ficha 1112** (`leicestershire-1978`, tier A, 2 ene 2027) | [prensa, recortes de APCIC](https://files.afu.se/Downloads/Magazines/United%20States/APCIC%20clipping%20service/APCIC%20-%20Vol%2004%20No%2002%20-%201979.pdf) | 7 |
| E4613 | Reino Unido | 20 nov 1963 | Mar del Norte, frente a Blyth | El capitán y tres tripulantes del carbonero Thrift ven una luz roja que desaparece; el radar capta dos ecos y no hallan restos | **Ficha 1113** (`girdle-ness-thrift-1963`, tier B, 2 ene 2027) | [Flying Saucer Review](https://archive.org/download/the-flying-saucer-review-ultimate-collection/58.FSR.pdf) | 7 |
| E3807 | Reino Unido | 21 nov 1957 | Silpho, Yorkshire del Norte | Tres personas ven caer un objeto y se recupera un disco metálico pequeño | **Ficha 1114** (`silpho-1957`, tier B, 2 ene 2027) | [bbc.com](https://www.bbc.com/news/uk-england-york-north-yorkshire-43005961) | 7 |
| E8441 | Rusia | 24 dic o 25 1989 | Cheliábinsk | El piloto Vladímir Kuzmin ve un objeto gris en forma de cigarro desde un L-29 durante más de 8 minutos; después le aparece una erupción en la cara | **Ficha 1080** (`cheliabinsk-l29-1989`, tier B, 2 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%2016%20No.%202%20March-April%201991.pdf) | 1 |
| E8506 | Rusia | 2 sep 1990 | Península de Kola, Múrmansk | La defensa aérea sigue una esfera grande y la derriba | **Ficha 1081** (`murmansk-globo-1990`, tier A, 2 ene 2027) | [archivos de la CIA](https://archive.org/download/CIAUFO/Airship-likeUfoSightedOverMurmanskDoc_0005516711.pdf) | 1 |
| E8765 | Rusia | 14 mar 1995 | San Petersburgo | Serie de avistamientos en una tarde, uno de ellos con radar | **Ficha 1058** (`san-petersburgo-1995`, tier A, 1 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%2020%20No.%205%20Winter%201995.pdf) | 2 |
| E8377 | Rusia | 6 jun 1989 | Konantsevo, Vólogda | Unos escolares dicen que una esfera aterriza en un prado y que aparece una figura sin cabeza | **Ficha 1082** (`konantsevo-1989`, tier B, 2 ene 2027) | [Flying Saucer Review](https://archive.org/download/the-flying-saucer-review-ultimate-collection/195.FSR.pdf) | 2 |
| E7622 | Rusia | 14 jun 1980 | Moscú | Mucha gente ve una enorme herradura rojiza en el cielo | **Ficha 1083** (`moscu-1980`, tier B, 2 ene 2027) | [Flying Saucer Review](https://archive.org/download/the-flying-saucer-review-ultimate-collection/202.FSR.pdf) | 3 |
| E7281 | Sudáfrica | 2 oct 1978 | Reserva de Groendal | Cuatro estudiantes ven un objeto plateado en el suelo y tres figuras | **Ficha 1129** (`groendal-1978`, tier B, 2 ene 2027) | [Southern UFO News](https://files.afu.se/Downloads/Magazines/South%20Africa/Southern%20UFO%20News%20%28Contact%29/Southern%20UFO%20News%20-%20No%2008%20-%201979.pdf) | 10 |
| E4866 | Sudáfrica | 16 sep 1965 | Carretera de Pretoria a Bronkhorstspruit | Dos policías ven un objeto posado en la carretera que deja el asfalto quemado | **Ficha 1130** (`silverton-bronkhorstspruit-1965`, tier B, 2 ene 2027) | [UFO Investigator](https://cufos.org/PDFs/UFOI_and_Selected_Documents/UFOI/028%20AUG-SEPT%201965.pdf) | 10 |
| E6099 | Sudáfrica | 12 nov 1972 | Rosmead | Tres soldados ven una luz sobre un depósito y aparece dañada una cancha de tenis | **Ficha 1131** (`rosmead-1972`, tier A, 2 ene 2027) | [APRO Bulletin](https://files.afu.se/Downloads/Magazines/United%20States/APRO%20Bulletin/APRO%20Bulletin%20-%201973%2001%2000%20-%20January-Februari.pdf) | 10 |
| E4189 | Suecia | 6 mar 1960 | Norrtälje | Esse Jansson busca un satélite y fotografía una luz en el cielo | **Ficha 1121** (`norrtalje-1960`, tier A, 2 ene 2027) | [Weltraumbote](https://files.afu.se/Downloads/Magazines/Switzerland/Weltraumbote/Weltraumbote%20-%20No%2060-61%20-%201961.pdf) | 8 |
| E9015 | Suecia | 27 jul 1999 | Lago Backsjön, Värmland | Varios vecinos ven un objeto en forma de cohete caer al agua | **Ficha 1122** (`backsjon-1999`, tier A, 2 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%2025%20No.%203%20Fall%202000.pdf) | 8 |
| E2987 | Tailandia | may 1954 | Base de Korat | El capitán Uthai Lunayatjata y un alumno ven un objeto en un vuelo de instrucción | **Ficha 1102** (`korat-1954`, tier B, 2 ene 2027) | [CRIFO Orbit](https://files.afu.se/Downloads/Magazines/United%20States/Orbit%20%28CRIFO,%20Leonard%20Stringfield%29/Orbit%20-%20Vol%202%20-%201955-1956.pdf) | 6 |
| E7863 | Turquía | 24 may 1982 | Marmaris, Muğla | Muchos turistas ven una luz naranja detenida 5 minutos sobre el mar | En reserva: una sola carta, testigos sin nombre (2 ene 2027) | [IUR](https://cufos.org/PDFs/IUR%20issues/IUR%20Vol.%208.%20No.%201%20Jan.-Feb.%201983.pdf) | 5 |
| E6646 | Venezuela | 15 mar 1976 | Aeropuerto Simón Bolívar, Maiquetía | El radar sigue dos objetos sobre las pistas | **Ficha 1089** (`maiquetia-1976`, tier B, 2 ene 2027) | [prensa, UFO Newsclipping Service](https://files.afu.se/Downloads/Magazines/United%20States/UFO%20Newsclipping%20Service/UFO%20Newsclipping%20Service%20-%201976%2004-05%20-%20no%2084-85.pdf) | 4 |
| E5287 | Vietnam | 17 abr 1967 | Saigón | Un militar de inteligencia ve cinco objetos ovalados en formación; informe del mismo día | **Ficha 1103** (`saigon-1967`, tier A, 2 ene 2027) | [documentos en NICAP](http://www.nicap.org/docs2/670417Saigon_docs.pdf) | 6 |
| E6341 | Yemen | 8 feb 1974 | Al Mukalla | Tres hombres ven tres objetos grandes desde el techo de una mezquita | **Ficha 1104** (`al-mukalla-1974`, tier B, 2 ene 2027) | [Flying Saucer Review](https://archive.org/download/the-flying-saucer-review-ultimate-collection/114.FSR.pdf) | 6 |

### El resto, por país y prioridad

Dentro de cada país van primero los casos con documento oficial, radar, tripulaciones o varios testigos. El lugar se extrajo de la entrada en inglés y puede fallar. Donde la propia cronología da una explicación, se anota.

**Alemania (12)**

- E525 · 13 mar 1913 · lugar sin extraer · airminded.org · posible invención
- E5179 · 26 ene 1967 · Heidelberg, Germany · APRO Bulletin
- E7936 · 26–27 abr 1983 · the Nuremberg Observatory · JUFOF · globo
- E8647 · 16 dic 1992 · Leipzig, Germany · JUFOF
- E10346 · 12 ene 2025 · Manching, Bavaria, Germany · thedebrief.org
- E6309 · 10 dic 1973 · the Bavarian Alps, Germany · Flying Saucer Review
- E10281 · 3–4 dic 2024 · Ramstein- Miesenbach, Germany · theguardian.com
- E5894 · 9 abr 1970 · Schemmerhofen, Baden-Württemberg, Germany · Flying Saucer Review
- E8435 · 5 dic o 12 1989 · Aachen, Germany · IUR
- E7943 · 24 may 1983 · Jüchen, Germany · JUFOF
- E8463 · 21 feb 1990 · lugar sin extraer · IUR
- E10230 · 8 ago 2024 · Brunsbüttel, Germany · twz.com

**Antártida (1)**

- E7365 · 6 ene 1979 · Antarctic · IUR

**Antigua Yugoslavia (1)**

- E5551 · 3 ene 1968 · Belgrade, Yugoslavia · Saucer Scoop

**Argelia (1)**

- E6743 · finales oct 1976 · lugar sin extraer · IUR

**Argentina (27)**

- E4750 · ene 1965 · San Rafael, Mendoza, Argentina · Flying Saucer Review
- E6113 · 30 dic 1972 · Tres Arroyos, Buenos Aires · Flying Saucer Review
- E4442 · 11 may 1962 · Bahía Blanca, Argentina · APRO Bulletin · **dudoso**: `bahia-blanca-1962`
- E4545 · 7 feb 1963 · Alberti, Buenos Aires, Argentina · Flying Saucer Review
- E5670 · 2 jul 1968 · Sierra Chica, Buenos Aires, Argentina · Flying Saucer Review
- E5750 · finales dic 1968 · Patagonia · CUFOS
- E7344 · 28 dic 1978 · Arroyito, Córdoba, Argentina · prensa, UFO Newsclipping Service
- E6088 · 27 sep 1972 · Santa Isabel, Cordoba, Argentina · Stendek
- E1897 · 18 mar 1950 · lugar sin extraer · Cuadernos de Ufologia · posible invención de prensa
- E8291 · 3 mar 1988 · General Belgrano, Buenos Aires, Argentina · IUR
- E6478 · 4 ene 1975 · Bahía Blanca, Argentina · APRO Bulletin · posible fraude
- E4474 · 2 ago 1962 · Corrientes, Argentina · UFO Investigator
- E5663 · 29 jun 1968 · San Luis del Palmar, Corrientes, Argentina · Flying Saucer Review
- E6043 · 16 mar 1972 · General Rodriguez, Buenos Aires, Argentina · Flying Saucer Review
- E4706 · 14 sep 1964 · the San Miguel Observatory, Buenos Aires, Argentina · Flying Saucer Review
- E4710 · 20 sep 1964 · Caleta Olivia, Santa Cruz · Ovnis - Un desafio a la ciencia
- E5986 · 24 may 1971 · Mendoza, Argentina · Data Net
- E6076 · 28 ago 1972 · Bahía Blanca, Buenos Aires, Argentina · Flying Saucer Review
- E4073 · 20 may 1959 · lugar sin extraer · APRO Bulletin
- E6086 · 21 sep 1972 · Santa Isabel, Córdoba, Argentina · Stendek
- E6278 · 28 oct 1973 · Bahía Blanca, Argentina · APRO Bulletin
- E4721 · 14 nov 1964 · Buenos Aires, Argentina · APRO Bulletin
- E6171 · jun 1973 · Orense, Buenos Aires, Argentina · Flying Saucer Review
- E4542 · 17 ene 1963 · Entre Ríos · Flying Saucer Review
- E7366 · 13 ene 1979 · Loreto, Santiago del Estero, Argentina · Flying Saucer Review
- E5700 · 1 sep 1968 · Mendoza, Argentina · Flying Saucer Review
- E9120 · 6 sep 2002 · Sampacho, Cordoba, Argentina · UFO-Nytt

**Australia (52)**

- E6498 · 26 feb 1975 · Lake Sorell, Tasmania · ufohistoryfiles.com
- E6642 · 7 mar 1976 · lugar sin extraer · prensa, UFO Newsclipping Service
- E7570 · 7 feb 1980 · Stirling, South Australia · prensa, UFO Newsclipping Service
- E2910 · 1 ene 1954 · Doncaster East, Melbourne, Victoria · recorte de prensa
- E2909 · ene 1954 · Harts Range, Northern Territory, Australia · recorte de prensa
- E6837 · 2 mar 1977 · Port Neill, South Australia · recorte de prensa
- E4637 · 21 feb 1964 · Para Hills, South Australia · UFO Investigator
- E3721 · 16 oct 1957 · Mentone, Victoria, Australia · recorte de prensa
- E6021 · 25 dic 1971 · Tooligie, South Australia · recorte de prensa
- E6165 · 23 may 1973 · Mount Gambier, South Australia · prensa, UFO Newsclipping Service
- E4966 · 2 abr 1966 · Balwyn, Victoria · APRO Bulletin
- E5297 · 29 abr 1967 · Mount Newman, Western Australia · Australian Flying Saucer Review
- E5632 · 10 may 1968 · Coogee Beach, New South Wales, Australia · Spacelink
- E4311 · 10 mar 1961 · Bowna, New South Wales · Australian Flying Saucer Review
- E4920 · 20 ene 1966 · lugar sin extraer · Panorama
- E5975 · 2 abr 1971 · West Kempsey, New South Wales, Australia · Flying Saucer Review
- E6532 · jul 1975 · Hobart Airport, Cambridge, Tasmania · ACOS Bulletin new
- E1223 · 5 feb 1947 · Lock, South Australia · recorte de prensa
- E2777 · 24 may? 1953 · the Garden Point Mission · prensa, Trove
- E2942 · mar? 1954 · Alice Springs, Northern Territory · recorte de prensa
- E5815 · 22 may 1969 · Glenorchy, Tasmania · UFO Investigator
- E1943 · 24 may? 1950 · Mount Gambier, South Australia · prensa, Trove
- E385 · 20 nov 1902 · Adelaide Observatory · prensa, Trove
- E4049 · 13 mar 1959 · Mannum, South Australia · Australian Saucer Record
- E6156 · 30 abr 1973 · lugar sin extraer · Flying Saucer Review
- E492 · 25 oct 1910 · Minderoo Station, Western Australia · prensa, Trove
- E3784 · 8 nov 1957 · Canberra, Australia · IUR
- E6775 · 19 dic 1976 · Aquinas College, Salter Point, Western Australia · Australian UFO Bulletin
- E497 · 5 may 1911 · lugar sin extraer · prensa, Trove
- E1235 · may 1947 · Gogeldrie, New South Wales · prensa, Trove
- E5485 · 30 oct 1967 · Western Australia · Australian Flying Saucer Review
- E6636 · 21 feb 1976 · Maydena, Tasmania · Australian UFO Bulletin
- E6638 · finales feb 1976 · Kettering, Tasmania · CUFOS
- E7382 · 9 feb 1979 · Cowley Beach, Queensland · MUFON UFO Journal
- E487 · 21 ene 1910 · Milbong, Queensland, Australia · recorte de prensa
- E4826 · 19 jul 1965 · Vaucluse, New South Wales · UFO Investigator
- E7047 · 9 dic 1977 · Kununurra, Western Australia · ACOS Bulletin new
- E7117 · 29 mar 1978 · Albury, New South Wales, Australia · MUFON UFO Journal
- E8833 · 22 may 1996 · Tasmania, Australia · UFO Investigator
- E9046 · 5 ago 2000 · Old Noarlunga, South Australia · IUR
- E4642 · 13 mar 1964 · Tilley Swamp, South Australia · UFO Investigator
- E7212 · 5 ago 1978 · Lake Sorell, Tasmania · Australian UFO Bulletin
- E9235 · 27 ago 2005 · Lenah Valley, Tasmania · IUR
- E6733 · 25 sep 1976 · Mildura, Victoria, Australia · Australian UFO Bulletin
- E7663 · 30 sep 1980 · Rosedale, Victoria, Australia · Australian UFO Bulletin
- E8274 · 14 dic 1987 · Launceston, Tasmania · Australian UFO Bulletin
- E8834 · 29 may 1996 · lugar sin extraer · UFO Investigator
- E8915 · 24 jun 1997 · Lachlan, Tasmania · IUR
- E8986 · 6 nov 1998 · Childers, Queensland · IUR
- E6815 · 3 feb 1977 · Seven Mile Beach, Tasmania, Australia · UFO Investigator
- E8686 · 8 ago 1993 · the Dandenong Foothills of Victoria, Australia · IUR
- E5401 · 24 ago 1967 · Wodonga, Victoria, Australia · APRO Bulletin

**Austria (3)**

- E6280 · 28 oct 1973 · Bad Traunstein, Austria · Flying Saucer Review
- E6296 · 17 nov 1973 · Ulltichschlag, Austria · Flying Saucer Review
- E7170 · 26 jun o 27 1978 · Vienna, Austria · IUR

**Bahamas (1)**

- E10329 · 23 dic 2024 · Miami, Florida · nbcmiami.com

**Bélgica (12)**

- E7007 · 17 oct 1977 · Uccle, Belgium · IUR
- E8438 · 12 dic 1989 · Jupille-sur-Meuse, Belgium · Inforespace · **dudoso**: `belgian-wave-1989`
- E8485 · 4 may 1990 · Stockay, Liège, Belgium · IUR · **dudoso**: `belgian-wave-1989`
- E8541 · 6 ene 1991 · Spontin, Belgium · IUR · **dudoso**: `belgian-wave-1989`
- E6863 · 17 abr 1977 · La Louvière, Hainaut, Belgium · IUR
- E8531 · 9 dic 1990 · Belle-Vue, Belgium · IUR · **dudoso**: `belgian-wave-1989`
- E6336 · 24 ene 1974 · lugar sin extraer · Inforespace
- E8516 · 21 oct 1990 · Rachamps, Belgium · IUR · **dudoso**: `belgian-wave-1989`
- E8517 · 23 oct 1990 · Athus, Belgium · IUR · **dudoso**: `belgian-wave-1989`
- E8518 · 23 oct 1990 · Pepinster, Belgium · IUR · **dudoso**: `belgian-wave-1989`
- E8529 · 22 nov 1990 · Fleurus, Belgium · IUR · **dudoso**: `belgian-wave-1989`
- E6331 · 7 ene 1974 · Warneton, Belgium · LDLN

**Bermudas (1)**

- E6660 · 23 abr 1976 · the Atlantic · APRO Bulletin

**Bolivia (2)**

- E5655 · 16 jun y 19 1968 · El Choro, Poopó, Bolivia · Flying Saucer Review
- E5601 · 10 mar 1968 · lugar sin extraer · Flying Saucer Review

**Bosnia y Herzegovina (1)**

- E8585 · 19 sep 1991 · lugar sin extraer · IUR

**Brasil (31)**

- E5427 · 14 sep o 17 1967 · Belo Horizonte, Brazil · MUFON UFO Journal
- E3841 · 16 dic 1957 · Chrockatt de Sá, Minas Gerais, Brazil · SPACE
- E6163 · 22 may 1973 · the State of São Paulo, Brazil · APRO Bulletin
- E8955 · 2 ene 1998 · São Paulo, Brazil · UFO Newsletter
- E5727 · 2 oct 1968 · Lins, São Paulo, Brazil, Turíbio Pereira · Flying Saucer Review
- E5830 · 26 jun 1969 · Ibiúna, São Paulo, Brazil · Flying Saucer Review
- E4994 · 8 may 1966 · Ipameri, Goiás, Brazil · Saucer News
- E5789 · 11 mar 1969 · Campinas, São Paulo, Brazil · memoria.bn.gov.br
- E6711 · principios sep 1976 · São Paulo, Brazil · IUR
- E7901 · 29 nov 1982 · Botucatú, São Paulo, Brazil · prensa, UFO Newsclipping Service
- E3857 · 2 ene 1958 · Bahia, Brazil · APRO Bulletin
- E5780 · 26 feb 1969 · lugar sin extraer · Flying Saucer Review
- E4936 · 16 mar 1966 · Ipanema, Brazil · APRO Bulletin
- E5954 · 25 ene 1971 · Florianópolis, Santa Catarina, Brazil · LDLN
- E3880 · 19 feb 1958 · Porteiro Ortiz, Mato Grosso do Sul, Brazil · APRO Bulletin
- E6313 · 19 dic 1973 · Sidrolândia, Mato Grosso do Sul, Brazil · SBEDV
- E3881 · 24 feb 1958 · Santo Antônio de Jesus, Bahia, Brazil · APRO Bulletin
- E4607 · 31 oct 1963 · Iguape, São Paulo, Brazil · APRO Bulletin
- E5638 · 17 may 1968 · Caconde, São Paulo, Brazil · APRO Bulletin
- E5698 · 25 ago 1968 · Lins, São Paulo, Brazil · SBEDV
- E5669 · 1 jul 1968 · the Faculdade de Medicina de Botucatu, São Paulo, Brazil · Flying Saucer Review
- E4937 · 17 mar 1966 · Barra da Tijuca, Rio de Janeiro, Brazil · APRO Bulletin
- E5556 · 17 ene 1968 · Brasília, Brazil · APRO Bulletin
- E5825 · 17 jun 1969 · Ibiúna, São Paulo, Brazil · Flying Saucer Review
- E3226 · 13 nov 1954 · Urai, Paraná, Brazil · APRO Bulletin
- E4884 · 22 oct 1965 · Canhotinho, Pernambuco, Brazil · Flying Saucer Review
- E5395 · 13 ago 1967 · the Estancia de Santa Maria, Ignácio da Souza · APRO Bulletin
- E5953 · 23 ene 1971 · lugar sin extraer · Flying Saucer Review
- E5809 · 4–9 may 1969 · Matozinhos, Minas Gerais, Brazil · Flying Saucer Review
- E6979 · 15 sep 1977 · Paciência, Rio de Janeiro, Brazil · APRO Bulletin
- E4925 · 25 feb 1966 · Quipapá, Pernambuco, Brazil · SBEDV

**Canadá (113)**

- E9966 · 29 ene 2023 · Yellowknife, Northwest Territories · CADORS, Transport Canada
- E5785 · 4 mar 1969 · Ottawa, Ontario · files.afu.se
- E5721 · 29 sep 1968 · Vancouver Island, British Columbia · Canadian UFO Report
- E6698 · 6 ago 1976 · Gaspésie National Park, Quebec · documentos en NICAP
- E5216 · 26 feb 1967 · Shallow Lake, Ontario · Saucers, Space & Science
- E9104 · 11 dic 2001 · lugar sin extraer · IUR
- E557 · 14 feb 1915 · Brockville, Ontario · timesmachine.nytimes.com
- E7804 · 8 oct 1981 · Kelsey Bay, Vancouver Island, British Columbia · documentos en NICAP
- E9976 · 12 feb 2023 · Quebec · CADORS, Transport Canada
- E9119 · 13 ago 2002 · Cow Bay, Nova Scotia · IUR
- E6048 · 24 abr 1972 · Willow Point, British Columbia · prensa, UFO Newsclipping Service
- E8527 · 7 nov 1990 · lugar sin extraer · caelestia.be
- E8920 · jul 1997 · Sault Ste · IUR
- E1313 · 3 jul 1947 · Charlottetown, Prince Edward Island · documentos en NICAP
- E8687 · 12 ago 1993 · North Lethbridge, Alberta · IUR
- E1297 · 1 jul 1947 · North Bedeque, Prince Edward Island · documentos en NICAP
- E9298 · 17 oct 2007 · Mactaquac, New Brunswick · ufohistoryfiles.com
- E9542 · 15 abr 2016 · Toronto, Ontario · CADORS, Transport Canada
- E9655 · 17 nov 2018 · Calgary, Alberta · CADORS, Transport Canada
- E1290 · 29 jun 1947 · Ottawa, Ontario · documentos en NICAP
- E5327 · 31 may 1967 · Beausejour, Manitoba · APRO Bulletin
- E5778 · 19 feb 1969 · Lebel-sur-Quévillon, Quebec · files.afu.se
- E1424 · 10 jul 1947 · Stephenville Crossing, Newfoundland · IUR
- E5550 · 2 ene 1968 · Whitehorse, Yukon Territory, Canada · UFO Investigator
- E6407 · 16 ago 1974 · Port Coquitlam, British Columbia · Canadian UFO Report
- E543 · 3 sep 1914 · Petrolia, Ontario · prensa, Canadiana
- E5007 · 1 jun 1966 · Clarkson, Ontario · UFO Investigator
- E5465 · 13 oct 1967 · Mirror, Alberta · APRO Bulletin
- E7802 · 2 oct 1981 · Victoria, British Columbia · Flying Saucer Review
- E10398 · 2 jul 2025 · Rich Valley, Alberta · ctvnews.ca
- E539 · 13 ago 1914 · Sweaburg, Ontario · prensa, Canadiana
- E8416 · 1 nov 1989 · La Ronge, Saskatchewan · IUR
- E588 · 6 jul 1916 · Windsor, Ontario · prensa, Canadiana
- E6503 · 18 mar 1975 · Waterdown, Ontario · UFO Investigator
- E8911 · 8 jun 1997 · Treherne, Manitoba · IUR
- E8409 · 11 oct 1989 · Centennial Park, Langenburg, Saskatchewan · IUR
- E5671 · 2 jul 1968 · Wooler, Ontario · Flying Saucer Review
- E7103 · 11 mar 1978 · L’Île-Perrot, Quebec · IUR
- E8407 · 9 oct 1989 · lugar sin extraer · IUR
- E8863 · 15 oct 1996 · Trois Rivières, Quebec · IUR
- E9005 · 5 mar 1999 · Kimberley, British Columbia · IUR
- E1974 · 2 jul 1950 · lugar sin extraer · s3.us-west-1.wasabisys.com
- E6219 · 6 oct 1973 · St · APRO Bulletin
- E8371 · 30 may 1989 · Winnipeg, Manitoba · IUR
- E8942 · 17 nov 1997 · Winnipeg, Manitoba · IUR
- E6347 · 10 mar 1974 · lugar sin extraer · prensa, UFO Newsclipping Service
- E8897 · 30 mar 1997 · Whitehorse, Yukon · IUR
- E574 · 5 feb 1916 · Montreal, Quebec · prensa, Canadiana
- E5631 · 4 may 1968 · Seal Island, Nova Scotia · APRO Bulletin
- E6352 · 23 mar 1974 · Boshkung Lake, Ontario · prensa, UFO Newsclipping Service
- E9039 · 30 mar 2000 · Little Fox Lakes, Yukon Territory · IUR
- E544 · 8–10 sep 1914 · Springbank, Ontario · prensa, Canadiana
- E4950 · 25 mar 1966 · Saanich Inlet, British Columbia · Flying Saucer Review
- E5071 · 21 sep 1966 · Summerside, Prince Edward Island, Canada · UFO Investigator
- E5432 · 18 sep 1967 · Mount Burke, Alberta · APRO Bulletin
- E5603 · 11 mar 1968 · Marshalltown, Nova Scotia · Saucers, Space & Science
- E5810 · 11 may 1969 · Chapeau, Quebec · Saucers, Space & Science
- E5886 · 1 ene 1970 · Duncan, British Columbia · cbc.ca
- E9109 · 15 mar 2002 · Dartmouth, Nova Scotia · IUR
- E9158 · 11 ago 2003 · New Westminster, British Columbia · IUR
- E5399 · 23 ago 1967 · lugar sin extraer · APRO Bulletin
- E5423 · 11 sep 1967 · Kincardine, Ontario · Saucers, Space & Science
- E5456 · 7 oct 1967 · the Raspberry Ridge Lookout Station · APRO Bulletin
- E5714 · 18 sep 1968 · Ste · Canadian UFO Report
- E6293 · 8 nov 1973 · Embrun, Ontario · APRO Bulletin
- E7672 · 8 oct 1980 · lugar sin extraer · APRO Bulletin
- E7889 · 18 oct 1982 · Halifax, Nova Scotia · CUFOS
- E8825 · 12 mar 1996 · Trout Lake, Northwest Territories, Canada · IUR
- E5310 · 7 may 1967 · Edmonton, Alberta · APRO Bulletin
- E5858 · 10 oct 1969 · Kazabazua, Quebec · Saucers, Space & Science
- E5859 · 12 oct 1969 · Murdochville, Quebec · Saucers, Space & Science
- E6821 · 10 feb 1977 · Southville, Nova Scotia · IUR
- E7743 · 21 mar 1981 · Toronto, Ontario · CUFOS
- E7756 · 16 may 1981 · Kamloops, British Columbia · IUR
- E7803 · 5 oct 1981 · Victoria, British Columbia · Flying Saucer Review
- E8851 · 17 ago 1996 · Riding Mountain National Park, Manitoba · IUR
- E8884 · 22 feb 1997 · lugar sin extraer · IUR
- E4183 · 22 feb 1960 · Sarnia, Ontario · UFO Investigator
- E5340 · 13 jun 1967 · Caledonia, Ontario · Saucers, Space & Science
- E5463 · 11 oct 1967 · Aldersyde, Alberta · APRO Bulletin
- E5584 · 19 feb 1968 · Bengough, Saskatchewan · UFO Investigator
- E5992 · 7 jun 1971 · Rosedale, Alberta · Canadian UFO Report
- E6297 · 18 nov 1973 · Tracy, Quebec · UFO Quebec
- E6995 · 1 oct 1977 · Libau, Manitoba · IUR
- E7124 · 2 abr 1978 · Calgary, Alberta · IUR
- E7590 · 13 abr 1980 · Halifax, Nova Scotia · CUFOS
- E8411 · 13 oct 1989 · Langenburg, Saskatchewan · IUR
- E8918 · 28 jun 1997 · Blind River, Ontario · IUR
- E8941 · 13 nov 1997 · Lac La Biche, Alberta · IUR
- E8946 · 8 dic 1997 · lugar sin extraer · IUR
- E8947 · 14 dic 1997 · Vancouver, British Columbia · IUR
- E8949 · 22 dic 1997 · Halifax, Nova Scotia · IUR
- E9067 · 5 ene 2001 · Whitehorse, Yukon Territory · IUR
- E9091 · 12 ago 2001 · Victoria, British Columbia · IUR
- E9143 · 12 feb 2003 · Vancouver, British Columbia · IUR
- E9147 · 3 mar 2003 · Houston, British Columbia · IUR
- E9156 · 6 ago 2003 · North Bay, Ontario · IUR
- E9166 · 8 dic 2003 · Houston, British Columbia · IUR
- E9197 · 17 sep 2004 · Sault Ste · IUR
- E4527 · 30 nov 1962 · Lethbridge, Alberta · APRO Bulletin
- E6395 · 25 jun 1974 · St · APRO Bulletin
- E7131 · 9 abr 1978 · Toronto, Ontario · IUR
- E7522 · 14 nov 1979 · Killaly, Saskatchewan · CUFOS
- E8399 · 15 sep 1989 · lugar sin extraer · IUR
- E8410 · 12 oct 1989 · Winnipeg, Manitoba · IUR
- E8412 · 16 oct 1989 · Langruth, Manitoba · IUR
- E8413 · 16 oct 1989 · Langenburg, Saskatchewan · IUR
- E8847 · 17 jul 1996 · Langruth, Manitoba · IUR
- E8921 · 3 jul 1997 · Nojack, Alberta · IUR
- E8926 · 4 ago 1997 · Hadashville, Manitoba · IUR
- E9141 · 31 ene 2003 · Villeneuve, Alberta · IUR
- E6550 · 30 ago? 1975 · Little Britain, Ontario · prensa, UFO Newsclipping Service
- E549 · 21 oct 1914 · London, Ontario · prensa, Canadiana

**Chile (4)**

- E7280 · oct? 1978 · Mejillones, Chile · caelestia.be · **dudoso**: `calama-f5-1978`
- E9007 · 2 abr 1999 · Puerto Natales, Tierra del Fuego, Chile · IUR
- E4827 · 20 jul 1965 · Chañaral, Atacama, Chile · LDLN
- E5174 · finales ene 1967 · Riachuelo, Osomo, Chile · UFO Chile

**China (2)**

- E9412 · 11 oct 2010 · Taiyuan, Shaanxi, China · agoracosmopolitan.com
- E9413 · 13 oct 2010 · the Qinling · beforeitsnews.com

**Colombia (4)**

- E5835 · 4 jul 1969 · Anolaima, Colombia · APRO Bulletin
- E6612 · 1976 · El Banco, Magdalena, Colombia · Flying Saucer Review
- E5577 · 12 feb 1968 · Orocué, Colombia · APRO Bulletin · pieza del Apolo 5
- E7414 · 9 may 1979 · Choconta, Colombia · IUR

**Costa de Marfil (1)**

- E384 · 28 oct 1902 · the North Atlantic · paperspast.natlib.govt.nz

**Costa Rica (1)**

- E7008 · 20 oct 1977 · San José, Costa Rica · IUR

**Cuba (1)**

- E3973 · sep o oct 1958 · Guantanamo Bay Naval Base, Cuba · documentos en NICAP

**Dinamarca (6)**

- E6672 · 21 jun 1976 · Ringsted, Zealand, Denmark · IUR
- E6494 · 19 feb 1975 · lugar sin extraer · MUFON UFO Journal
- E8791 · 29 sep 1995 · lugar sin extraer · UFO Investigator
- E5302 · may 1967 · Holbæk, Denmark · Saucer Scoop
- E5169 · 18 ene 1967 · Zealand, Denmark · UFO Investigator
- E9003 · 3 feb 1999 · the North Sea · IUR

**Emiratos Árabes Unidos (1)**

- E8796 · 27 nov 1995 · Dubai, United Arab Emirates · prensa, UFO Newsclipping Service

**Eslovenia (2)**

- E6822 · 11 feb 1977 · Gaberke, Slovenia · MUFON UFO Journal
- E6816 · 4 feb 1977 · Senožeti, Slovenia · MUFON UFO Journal

**España (18)**

- E7689 · 11 nov 1980 · Barcelona, Maella, Palma de Mallorca · Flying Saucer Review
- E5421 · 10 sep 1967 · Reus, Tarragona, Spain · Flying Saucer Review
- E7440 · 25 jul 1979 · Turís, Valencia, Spain · IUR
- E6757 · 19 nov 1976 · Madrid, Spain · IUR
- E5898 · 11 may 1970 · Morón de La Frontera, Seville, Spain · Stendek
- E4867 · 17 sep 1965 · lugar sin extraer · APRO Bulletin
- E6357 · 27 mar 1974 · Málaga, Spain · Flying Saucer Review
- E6355 · 26 mar 1974 · Valdehijaderos, Salamanca, Spain · Flying Saucer Review
- E6832 · 22 feb 1977 · Valencia · Stendek
- E6350 · 20 mar 1974 · El Castillo · Stendek
- E6706 · 15 ago 1976 · lugar sin extraer · Flying Saucer Review
- E5920 · 16 ago 1970 · Burriana, Castellón, Spain · Stendek
- E6538 · 17 jul 1975 · Villaester de Abajo, Pedrosa del Rey, Valladolid, Spain · Flying Saucer Review
- E6703 · 11 ago 1976 · La Linea de Concepción, Spain · Flying Saucer Review
- E5919 · 16 ago 1970 · Matalascañas, Seville, Spain · Stendek
- E7293 · mediados oct 1978 · Jaraba, Zaragoza, Spain · Flying Saucer Review
- E6392 · 14 jun 1974 · Medellín, Badajoz, Spain · Flying Saucer Review
- E6645 · 14 mar 1976 · Llíria, Valencia, Spain · LDLN

**Estados Unidos (4)**

- E7940 · 20 may 1983 · Canadian, Texas · IUR
- E5099 · 15 oct 1966 · Newfoundland, New Jersey · IUR
- E3371 · 11 ago 1955 · Cairo, Illinois · APRO Bulletin
- E3006 · 1 jun 1954 · Boston, Massachusetts · Flying Saucer News

**Filipinas (1)**

- E6880 · 1 may 1977 · Mudeng, Philippines · IUR

**Finlandia (7)**

- E6763 · principios dic 1976 · Oulu, Finland · IUR
- E5951 · 3 ene 1971 · Saapunki, Kuusano, Finland · Flying Saucer Review
- E5957 · 5 feb 1971 · Kinnula, Finland · Flying Saucer Review · broma confesada
- E5282 · 11 abr 1967 · Kokkola, Finland · Flying Saucer Review
- E5284 · 12 abr 1967 · lugar sin extraer · Flying Saucer Review
- E7209 · 3 ago 1978 · Nurmijärvi, Finland · IUR
- E7428 · 19 jun 1979 · Rauma, Finland · Flying Saucer Review

**Francia (36)**

- E2885 · 9 dic 1953 · Saint-Émilion, Gironde, France · archivos de la CIA
- E6745 · 24 oct 1976 · Hobling, Moselle, France · Ufologia
- E6354 · 23 mar 1974 · Albiosc, Alpes-de-Haute- Provence, France · documentos en NICAP · posible fraude
- E6549 · 29 ago 1975 · Muret, Haute-Garonne, France · LDLN
- E9507 · 5–20 oct 2014 · Blaye, Gironde · theguardian.com
- E960 · 23 dic 1944 · Haguenau, France · United States · **dudoso**: `foo-fighters-1944`
- E6311 · 13 dic 1973 · the Chaîne · the-independent.com
- E6380 · 20 may 1974 · Landévennec, Finistère, France · IUR
- E3129 · 5 oct 1954 · Loctudy, Finistère, France · content.time.com
- E6791 · 1 ene 1977 · Valence, Drôme, France · IUR
- E6709 · 22 ago 1976 · Dossenheim-sur-Zinsel, Bas-Rhin, France · LDLN
- E9037 · 10 ene 2000 · Sézanne, Marne, France · IUR
- E5921 · 18 ago 1970 · lugar sin extraer · Flying Saucer Review
- E3216 · 5 nov 1954 · La Roche-en-Brénil, Côte · LDLN
- E5775 · 16 feb 1969 · Bignoux, Vienne, France · Flying Saucer Review
- E5914 · 25 jul 1970 · Jabreilles-les-Bordes, Haute-Vienne, France · LDLN
- E7386 · 18 feb 1979 · Mur-de-Barrez, Aveyron, France · LDLN
- E10098 · 18 nov 2023 · lugar sin extraer · uapcheck.com
- E3130 · 5 oct 1954 · Mertrud, Haute Marne, France · content.time.com · probable fraude
- E5970 · 29 mar 1971 · Draguignan, Var, France · Flying Saucer Review
- E10425 · 22 sep 2025 · Mourmelon-le-Grand, Marne, France · euronews.com · **dudoso**: `european-drone-incursions-2025`
- E4277 · 9 dic 1960 · the Château · Ouranos
- E6597 · 8 dic 1975 · Le Palais-sur-Vienne, Haute-Vienne, France · LDLN
- E925 · verano (hemisferio norte) 1944 · La Verchère, Saône-et-Loire, France · LDLN
- E3174 · 17 oct 1954 · Cier-de-Rivière, Haute-Garonne, France · LDLN
- E3175 · 17 oct 1954 · Corbières, Alpes-de-Hautes-Provence, France · LDLN
- E4272 · 19 nov 1960 · Rouen, France · Flying Saucer Review
- E6074 · 12 ago 1972 · Taizé, Saône-et-Loire, France · Flying Saucer Review
- E3086 · 14 sep 1954 · Saint-Prouant, Vendée, France · IUR
- E3124 · 3 oct 1954 · Bressuire, Deux-Sèvres, France · OVNI Presence · fraude
- E5788 · 11 mar 1969 · Saint-Julien, Côtes-du-Nord · LDLN
- E6018 · 14 nov 1971 · Lachapelle, Lot-et- Garonne, France · Flying Saucer Review
- E3177 · 18 oct 1954 · Gelles, Puy-de-Dôme, France · LDLN
- E3483 · verano (hemisferio norte) 1956 · Vitry-lès-Nogent, Haute-Marne, France · LDLN
- E6261 · 19 oct 1973 · Draguignan, Var, France · Flying Saucer Review
- E6670 · 11 jun 1976 · the Pont · MUFON UFO Journal

**Gabón (1)**

- E4620 · 25 dic 1963 · Libreville, Gabon · LDLN

**Grecia (1)**

- E4032 · feb 1959 · Digeliotika, Greece · APRO Bulletin

**Guatemala (1)**

- E6997 · 5 oct 1977 · Guatemala City, Guatemala · IUR

**Guernesey (1)**

- E10067 · 13 sep 2023 · lugar sin extraer · guernseypress.com

**Hungría (3)**

- E8250 · 23 ago 1987 · Hajdúböszörmény, Hungary · IUR
- E8213 · 9 ene 1987 · Józsa · IUR
- E8260 · 14 sep 1987 · Debrecen, Hungary · IUR

**India (1)**

- E7134 · mediados abr 1978 · Mumbai, India · IUR

**Indonesia (3)**

- E6991 · 27 sep 1977 · Wowoni Island, Sulawesi, Indonesia · IUR
- E6883 · 3 may 1977 · Jakarta, Indonesia · IUR
- E6928 · 6 jul 1977 · lugar sin extraer · IUR

**Irán (4)**

- E7188 · 16 jul 1978 · Tehran, Iran · IUR
- E7148 · 13 may 1978 · Shiraz, Iran · CUFOS
- E7286 · 8 oct 1978 · Lake Urmia, Iran · CUFOS
- E7656 · 12 sep 1980 · Bojnord, North Khorasan, Iran · IUR

**Irlanda (2)**

- E4900 · 26 dic 1965 · Cappoquin, County Waterford, Ireland · Flying Saucer Review
- E7119 · 31 mar 1978 · Dublin, Ireland · IUR

**Islas Salomón (1)**

- E838 · 12 ago 1942 · the Solomon Islands · Civilian Saucer Intelligence

**Italia (31)**

- E7263 · 17 sep 1978 · Torrita di Siena, Italy · Flying Saucer Review
- E4543 · 4 feb 1963 · Piove di Sacco, Padua, Italy · Saucer News · fraude
- E6399 · 10 jul 1974 · Pavia, Italy · MUFON UFO Journal
- E7334 · 20 dic 1978 · Bellaria, Rimini, Italy · Notiziario UFO
- E5962 · 23 feb 1971 · Piedmont, Italy · Notiziario UFO · posible cohete experimental
- E7311 · 12 nov 1978 · Rome, Italy · prensa, UFO Newsclipping Service
- E4533 · 18 dic 1962 · Milan, Italy · BUFORA - 1959-1963 LUFORO BULLETIN Vols.1 to 4
- E4541 · 11 ene 1963 · San Pietro Vernotico, Italy · News Fortiane
- E7254 · 7 sep 1978 · Sassello, Savona, Italy · IUR
- E5065 · 5 sep 1966 · Venice, Italy · Flying Saucer Review
- E6299 · 24 nov 1973 · Susa, Turin, Italy · Notiziario UFO
- E6961 · 13 ago (approximately) 1977 · lugar sin extraer · IUR
- E7258 · 13 sep 1978 · lugar sin extraer · Flying Saucer Review
- E7178 · 4 jul 1978 · the Parco · IUR
- E6333 · 18 ene 1974 · lugar sin extraer · APRO Bulletin
- E8094 · 9 oct 1984 · Florence, Italy · Flying Saucer Review
- E7259 · 14 sep 1978 · Italy · IUR · probable meteoro
- E4331 · 3 jun 1961 · Savona, Italy · Flying Saucer Review
- E7343 · 26 dic 1978 · Cigagna, Genoa, Italy · Notiziario UFO
- E7946 · 5 jun 1983 · Varzi, Pavia, Italy · IUR
- E3222 · 11 nov (or 14) 1954 · lugar sin extraer · APRO Bulletin
- E7283 · 7 oct 1978 · San Cataldo, Sicily, Italy · LDLN
- E8093 · 8 oct 1984 · Prata di Principato Ultra, Avellino, Italy · LDLN
- E6294 · mediados nov 1973 · Istrana Air Base, Veneto · Flying Saucer Review
- E7138 · 27 abr 1978 · Rome, Italy · IUR
- E7247 · 2 sep 1978 · Alessandrio, Piedmont, Italy · Notiziario UFO
- E3227 · 14 nov 1954 · Forli, Italy · APRO Bulletin
- E7146 · 10 may 1978 · Clavarazza, Genoa, Italy · IUR
- E7328 · 12 dic 1978 · Ancona · Notiziario UFO
- E8948 · 14 dic 1997 · Terni, Umbria, Italy · Strange Daze
- E7298 · 25 oct 1978 · San Donato di Tagliacozzo, Abruzzo, Italy · IUR

**Japón (7)**

- E2259 · 22 abr 1952 · Naha Air Base on Okinawa, Japan · documentos en NICAP
- E4791 · 18 mar (or 21) 1965 · Hiroshima, Japan · UFO Investigator
- E8384 · 6 jul 1989 · Hakui, Ishikawa Prefecture, Japan · IUR
- E3471 · 1 may 1956 · Tokyo, Japan · Flying Saucers
- E3705 · 4 oct 1957 · Ichinoseki, Iwate Prefecture, Japan · Flying Saucer Review
- E5204 · 13 feb 1967 · Tokyo, Japan · APRO Bulletin
- E3622 · 19 abr 1957 · Tokyo, Japan · SPACE

**Kazajistán (1)**

- E7865 · 1 jun 1982 · lugar sin extraer · Flying Saucer Review

**Lituania (1)**

- E10441 · 5 oct 2025 · Vilnius, Lithuania · bbc.com

**Madagascar (1)**

- E7229 · 21 ago 1978 · Fort-Dauphin · prensa, recortes de APCIC

**Malasia (2)**

- E5642 · 27 may 1968 · Kuala Lumpur, Malaysia · Flying Saucer Review
- E3930 · 2 jun 1958 · lugar sin extraer · Space Probe

**México (7)**

- E5201 · 11 feb? 1967 · Oaxaca State, Mexico · APRO Bulletin
- E3834 · 11 dic 1957 · Mexico City · APRO Bulletin
- E6045 · 19 mar 1972 · Santa Maria Acuexcomac, Puebla, Mexico · MUFON UFO Journal
- E4694 · 9 ago 1964 · the Cerro Viejo, Sonora, Mexico · APRO Bulletin
- E6164 · 22 may 1973 · Tierra Blanca, Veracruz, Mexico · Flying Saucer Review
- E7151 · 15 may 1978 · lugar sin extraer · IUR
- E9194 · 28 ago 2004 · Tapachula, Chiapas, Mexico · IUR

**Micronesia (1)**

- E1012 · 3 may 1945 · Micronesia · United States

**Nepal (1)**

- E7797 · 26 sep 1981 · the Himalayas · IUR

**Noruega (6)**

- E3028 · 30 jun 1954 · lugar sin extraer · Flying Saucer Review
- E7023 · 1 nov 1977 · Nybygda, Ringerike, Norway · APRO Bulletin
- E5933 · 29 oct 1970 · Helleland, Rogaland, Norway · Scandinavian Newsletter
- E7887 · 14 oct 1982 · Alta, Troms · Nordic UFO Newsletter
- E3234 · 23 nov 1954 · Torpo, Viken County, Norway · Civilian Saucer Intelligence
- E3065 · 20 ago 1954 · Mosjøen, Norway · Flying Saucer Review

**Nueva Zelanda (29)**

- E444 · 11 jul 1909 · Kaitangata · paperspast.natlib.govt.nz · **dudoso**: `new-zealand-airships-1909`
- E3405 · 1 nov 1955 · Waitara, New Zealand · ufocusnz.org.nz
- E5325 · 30 may 1967 · Palmerston North, New Zealand · APRO Bulletin
- E5853 · 4 sep 1969 · Ngatea, New Zealand · nzherald.co.nz
- E7515 · 27 oct 1979 · lugar sin extraer · CUFOS
- E4464 · 9 jul 1962 · lugar sin extraer · APRO Bulletin
- E7125 · 2 abr 1978 · Henderson, New Zealand · Australian UFO Bulletin
- E9277 · 8 mar 2007 · lugar sin extraer · ufocusnz.org.nz
- E5563 · 24 ene 1968 · Island Bay, New Zealand · Saucer Scoop
- E611 · 12 ago 1918 · Durie Hill, Whanganui, New Zealand · paperspast.natlib.govt.nz
- E3082 · 9 sep 1954 · Nelson, New Zealand · CRIFO Orbit
- E7105 · 12 mar 1978 · Kawerau, New Zealand · Australian UFO Bulletin
- E612 · 13 ago 1918 · lugar sin extraer · paperspast.natlib.govt.nz
- E5708 · 10 sep 1968 · Taradale, New Zealand · APRO Bulletin
- E609 · 1 mar 1918 · Tahunanui Beach, Nelson, New Zealand · paperspast.natlib.govt.nz
- E5748 · 18 dic? 1968 · Wairakei, New Zealand · Flying Saucer Review
- E3901 · 9 abr 1958 · Nelson, New Zealand · Space Probe
- E5706 · 6 sep 1968 · Taradale, New Zealand · APRO Bulletin
- E4720 · 9 nov 1964 · Kailoa Station, Gisborne, New Zealand · APRO Bulletin
- E4892 · 13 nov 1965 · South Island, New Zealand · Flying Saucer Review
- E7043 · 6 dic 1977 · Tatapouri Point, New Zealand · IUR
- E2779 · 30 may 1953 · Palmerston North, New Zealand · APRO Bulletin
- E5865 · 30 oct 1969 · Waipukurau Aerodrome, New Zealand · Flying Saucer Review
- E6851 · 22 mar 1977 · Wellington, New Zealand · IUR
- E7104 · 11 mar 1978 · the Waimata Valley, New Zealand · IUR
- E4140 · 3 nov 1959 · lugar sin extraer · Flying Saucer Review
- E9278 · 16 mar 2007 · Tauranga, New Zealand · ufocusnz.org.nz
- E9460 · 19–20 mar 2013 · Warkworth, New Zealand · ufocusnz.org.nz
- E7042 · 2 dic 1977 · the Waimata Valley of New Zealand · IUR

**Países Bajos (1)**

- E824 · 25 mar 1942 · the Zuiderzee · thedebrief.org

**Pakistán (1)**

- E502 · 17 feb 1912 · the Arabian Sea · eresources.nlb.gov.sg

**Panamá (1)**

- E7165 · 17 jun 1978 · Balboa, Panama · IUR

**Papúa Nueva Guinea (2)**

- E992 · 19 mar 1945 · the Admiralty Islands · documentos en NICAP
- E914 · jun 1944 · Torokina Beach, Bougainville Island, Papua New Guinea · ufocusnz.org.nz

**Perú (5)**

- E5390 · 6 ago 1967 · lugar sin extraer · APRO Bulletin
- E6257 · 19 oct 1973 · Cocachacra, Peru · UFO Research Newsletter · posible fraude
- E6718 · 8 sep 1976 · lugar sin extraer · IUR
- E7342 · 25 dic 1978 · the Caynarachi River, San Martín · prensa, UFO Newsclipping Service
- E5145 · 30 dic 1966 · the Pacific · UFO Investigator

**Polonia (4)**

- E156 · 23 mar 1892 · Warsaw, Poland · timesmachine.nytimes.com
- E10429 · finales sep 2025 · NATO Falcon Autumn · united24media.com · **dudoso**: `european-drone-incursions-2025`
- E7489 · 5 sep 1979 · Sztum, Poland · Flying Saucer Review
- E6814 · 2 feb 1977 · Gostyń, Poland · IUR

**Portugal (5)**

- E7896 · 2 nov 1982 · Serra de Montejunto and Torres Vedras, Portugal · IUR · **dudoso**
- E6337 · 26 ene 1974 · Lisbon, Portugal · APRO Bulletin
- E4821 · 9 jul 1965 · Santa Maria Island · APRO Bulletin
- E6702 · 10 ago 1976 · Albufeira, Portugal · Flying Saucer Review
- E4590 · 14 sep 1963 · Oporto, Portugal · Flying Saucer Review

**Puerto Rico (8)**

- E9108 · 20 feb 2002 · lugar sin extraer · IUR · probable aeróstato
- E8338 · 28 dic 1988 · Cabo Rojo, Puerto Rico · MUFON UFO Journal
- E6077 · ago–oct 1972 · San Juan and Ponce · Flying Saucer Review
- E6329 · 3 ene 1974 · Bayamón, Puerto Rico · Awareness
- E6972 · 4 sep 1977 · Corozal, Puerto Rico · Flying Saucer Review
- E6714 · 1 sep 1976 · Aguada, Puerto Rico · IUR
- E8552 · 31 mar 1991 · Palmarejo, Puerto Rico · Ufologist, The
- E6348 · 13 mar 1974 · San Juan, Puerto Rico · MUFON UFO Journal

**Reino Unido (125)**

- E7563 · 13 ene 1980 · London, England · Probe Report
- E9763 · 1 sep 2020 · Leeds Airport, England · airproxboard.org.uk
- E8421 · 11 nov 1989 · London · api.parliament.uk · probable meteoro
- E4572 · 22 jul 1963 · Parr, St · Flying Saucer Review
- E3723 · 21 oct 1957 · RAF Gaydon · Flying Saucer Review
- E6833 · 23 feb 1977 · West Yorkshire, England · Northern UFO News
- E8247 · 4 ago 1987 · Exmouth, Devon, England · prensa, UFO Newsclipping Service
- E2850 · 9 oct 1953 · RAF Bawdsey · APRO Bulletin
- E3334 · 25 may 1955 · lugar sin extraer · Flying Saucer News
- E6882 · 3 may 1977 · Hainault · Flying Saucer Review
- E7348 · 31 dic 1978 · the North York Moors, England · Northern UFO News · reentrada de un cohete
- E9877 · principios feb 2022 · lugar sin extraer · westerntelegraph.co.uk
- E5480 · 26 oct 1967 · Ringstead Bay, Dorset, England · UFO Investigator
- E7363 · 4 ene 1979 · lugar sin extraer · Earthlink
- E568 · 4 sep 1915 · lugar sin extraer · Northern UFO News
- E6602 · 19 dic 1975 · Redditch, Worcestershire, England · Northern UFO News
- E6965 · 28 ago 1977 · Windermere, Cumbria, England · Northern UFO News
- E7246 · 1 sep 1978 · Llanerchymedd, Anglesey, Wales · Flying Saucer Review
- E8045 · 15 abr 1984 · Llangernyw, North Wales · IUR
- E8050 · 22 abr 1984 · Saltfleet, Lincolnshire, England · Northern UFO News
- E3538 · 22 sep 1956 · lugar sin extraer · Flying Saucer Review
- E4795 · 24 abr 1965 · Scoriton · BUFORA · fraude
- E572 · 31 ene 1916 · Romford, Essex, England · UFO Brigantia
- E2937 · 15 feb 1954 · the Lake District, England · Flying Saucer News · probable fraude
- E3690 · 1 sep 1957 · Porthcawl, Bridgend County, Wales · Flying Saucer Review
- E6654 · 2 abr 1976 · Bury, Greater Manchester, England · Flying Saucer Review
- E563 · finales jun 1915 · Ashburton, Devon, England · Northern UFO News
- E3372 · 16 ago 1955 · Bradford, West Yorks, England · Flying Saucer News
- E7914 · 19 ene 1983 · Swansea · prensa, UFO Newsclipping Service
- E509 · 17 ene 1913 · lugar sin extraer · airminded.org · **dudoso**: `british-scareships-1909`
- E4447 · 21 may 1962 · lugar sin extraer · UFO Investigator
- E7374 · 26 ene 1979 · Denbigh, Wales · Northern UFO News
- E7472 · 27 ago 1979 · Yateley, Hampshire, England · Flying Saucer Review
- E8137 · 27 sep 1985 · Long Clawson, England · prensa, UFO Newsclipping Service
- E10390 · 19 may 2025 · lugar sin extraer · sentinel-news.org
- E6951 · 3 ago 1977 · Thaxted, Essex, UK · BUFORA
- E8273 · 9–10 dic 1987 · Nottingham, England · Northern UFO News
- E8682 · 26 jun 1993 · Hartcliffe, Bristol, England · IUR
- E521 · 21 feb 1913 · the Church Fenton · airminded.org · **dudoso**: `british-scareships-1909`
- E3037 · 8 jul 1954 · Orrell, Greater Manchester, England · Flying Saucer News
- E5489 · 6 nov 1967 · Sopley, Hampshire, England · Spacelink
- E6133 · 9 feb 1973 · lugar sin extraer · prensa, UFO Newsclipping Service
- E6666 · 11 may 1976 · lugar sin extraer · Northern UFO News
- E8757 · 2 ene 1995 · Brancepeth Castle, County Durham, England · prensa, UFO Newsclipping Service
- E9659 · 19–21 dic 2018 · West Sussex, England · thesun.co.uk
- E4006 · 28 dic 1958 · Portglenone, County Antrim, Northern Ireland · APRO Bulletin
- E4617 · 10 dic 1963 · Shropshire, England · Northern UFO News
- E7404 · 19 abr 1979 · Croy, Inverness, Scotland · prensa, UFO Newsclipping Service
- E5892 · 28 mar 1970 · Warminster, Wiltshire, England · Flying Saucer Review · fraude
- E6004 · 16 ago 1971 · lugar sin extraer · Flying Saucer Review
- E6189 · 12 ago 1973 · Broxburn, West Lothian, Scotland · Awareness
- E6904 · 6 jun 1977 · Barnard Castle, Teesdale, England · Flying Saucer Review
- E4419 · feb 1962 · Mosborough, Sheffield, England · Flying Saucer Review
- E4570 · 16 jul 1963 · Charlton, Wiltshire, England · Flying Saucer Review
- E5854 · 6 sep 1969 · Reading, England · Flying Saucer Review
- E5368 · 10 jul 1967 · Whippingham Primary School, Isle of Wight, England · Flying Saucer Review
- E5479 · 26 oct 1967 · Hook, Hampshire, England · Flying Saucer Review
- E7666 · oct 1980 · Perthshire, Scotland · CUFOS · posible fraude con un globo
- E8560 · 26 abr 1991 · Warrington, Cheshire, England · IUR
- E8690 · 2 sep 1993 · West Manchester, England · IUR
- E5418 · 6 sep 1967 · Meir, Stoke-on-Trent, England · IUR
- E8684 · ago 1993 · Rhyl, Clwyd, Wales · IUR
- E6705 · 14 ago 1976 · Lake District National Park, Cumbria, England · Northern UFO News
- E8983 · 18 oct 1998 · Sandwell Valley, West Midlands, England · prensa, UFO Newsclipping Service
- E507 · 4 ene 1913 · Dover, England · airminded.org · **dudoso**: `british-scareships-1909`
- E523 · 25 feb 1913 · Hornsea, Yorkshire, England · airminded.org · **dudoso**: `british-scareships-1909`
- E3596 · 15 feb 1957 · Wardle, Lancashire, England · Flying Saucer Review
- E6495 · 23 feb 1975 · Orpington, Greater London, England · BUFORA
- E7380 · 8 feb 1979 · Broad Hinton, Wiltshire, England · prensa, UFO Newsclipping Service
- E8657 · 19 ene 1993 · Ellastone, West Midlands, England · prensa, UFO Newsclipping Service
- E8678 · 14 may 1993 · Ashbourne, England · prensa, UFO Newsclipping Service
- E8824 · 9 mar 1996 · Gallows Corner, Romford, East London, England · prensa, UFO Newsclipping Service
- E512 · 27 ene 1913 · Stretford, Greater Manchester, England · airminded.org · **dudoso**: `british-scareships-1909`
- E516 · 2 feb 1913 · East Croydon, England · airminded.org · **dudoso**: `british-scareships-1909`
- E518 · 5 feb 1913 · Newport, Cardiff · airminded.org · **dudoso**: `british-scareships-1909`
- E3531 · 7 sep 1956 · The Loup · Flying Saucer Review
- E3803 · 16 nov 1957 · Birmingham, England · Flying Saucer Review
- E4612 · 16 nov 1963 · Saltwood, Kent, England · Flying Saucer Review
- E5044 · 15 ago 1966 · Wood Green, London, England · Flying Saucer Review
- E5180 · 28 ene 1967 · Studham Lower School, Bedfordshire, England · Flying Saucer Review
- E5738 · 20 nov 1968 · Hanbury, Staffordshire, England · BUFORA
- E7316 · 22 nov 1978 · Church Stowe, Northamptonshire, England · Northern UFO News
- E8720 · mar 1994 · Bestwood Village, Nottinghamshire, England · prensa, UFO Newsclipping Service
- E8967 · 5 jun 1998 · Llanidloes, Powys, Wales · prensa, UFO Newsclipping Service
- E8969 · 26 jun 1998 · Stourbridge, England · prensa, UFO Newsclipping Service
- E963 · 1945 · Sheffield, Yorkshire, England · Northern UFO News
- E6603 · 28 dic 1975 · Gateshead, Durham, England · Northern UFO News
- E6871 · 22 abr 1977 · Milford Haven, Pembrokeshire, Wales · prensa, UFO Newsclipping Service · **dudoso**: `broad-haven-1977`
- E7175 · 3 jul 1978 · Louth, Lincolnshire, England · Northern UFO News
- E7290 · 8 oct 1978 · Lowton, England · Northern UFO News
- E8823 · 1 mar 1996 · Southport, Merseyside, England · prensa, UFO Newsclipping Service
- E8837 · 4 jun 1996 · Cornwall, England · Northern UFO News
- E9006 · 24 mar 1999 · Brinsley, Nottinghamshire · prensa, UFO Newsclipping Service
- E4421 · 9 feb 1962 · lugar sin extraer · Flying Saucer Review
- E4622 · 27 dic 1963 · Epping, Essex, England · Flying Saucer Review
- E4907 · 7 ene 1966 · Wilmslow, Cheshire, England · Flying Saucer Review
- E7542 · 11 dic 1979 · Bolton, Greater Manchester, England · Flying Saucer Review
- E4780 · 12 feb 1965 · Bath, Somerset, England · Flying Saucer Review
- E5033 · 22 jul 1966 · Llandrindod Wells, Powys, Wales · Flying Saucer Review
- E5484 · 27 oct 1967 · Winchester, Hampshire, England · Awareness
- E5827 · 19 jun 1969 · Bircham Newton, Norfolk, England · Flying Saucer Review
- E5940 · 20 nov 1970 · Scunthorpe, England · South Lincs UFO Study Group
- E6801 · 21 ene 1977 · Bridlington, Yorkshire, England · Flying Saucer Review
- E6841 · 9 mar 1977 · Nelson, Lancashire, England · Flying Saucer Review
- E6905 · 6 jun 1977 · Waltham Abbey, Essex, England · Flying Saucer Review
- E6942 · finales jul 1977 · Newbiggin-by-the-Sea, Northumberland, England · Flying Saucer Review
- E7009 · 20 oct 1977 · Bromley, Kent, England · IUR
- E7649 · 6 sep 1980 · Hampshire, England · Probe Report
- E3304 · 11 mar 1955 · Bexleyheath, London, England · Flying Saucer Review
- E4898 · 15 dic 1965 · lugar sin extraer · Flying Saucer Review
- E5623 · 27 abr 1968 · Brislington, Bristol, England · Flying Saucer Review
- E5988 · 25 may 1971 · Odstone, Leicestershire, England · Flying Saucer Review
- E6954 · 4 ago 1977 · Teddington · IUR
- E7080 · 27 ene 1978 · Frodsham, Cheshire, England · Flying Saucer Review
- E7707 · 6 dic 1980 · Poole, Dorset, England · Flying Saucer Review
- E8046 · 18 abr 1984 · Suffolk, England · IUR
- E8542 · feb 1991 · Warrington, Cheshire, England · IUR
- E4343 · 4 jul 1961 · Ryde, Isle of Wight, England · Flying Saucer Review
- E4713 · 7 oct 1964 · lugar sin extraer · Flying Saucer Review
- E4781 · 14 feb 1965 · Dover, England · Flying Saucer Review
- E5296 · 28 abr 1967 · Brixham, Devon, England · UFO Investigator
- E8051 · 25 abr 1984 · Blairgowrie, Scotland · IUR
- E6804 · finales ene 1977 · Shoreditch, Hackney, London · Flying Saucer Review
- E6753 · 14 nov 1976 · Winchester, England · Flying Saucer Review
- E6989 · finales sep 1977 · Parkstone, Poole, Dorset, England · Flying Saucer Review

**Reunión (1)**

- E5685 · 31 jul 1968 · La Plaine · Flying Saucer Review · **dudoso**: `petite-ile-reunion-1975`

**Rumania (1)**

- E6340 · 8 feb 1974 · Vălenii de Munte, Romania · APRO Bulletin

**Rusia (3)**

- E5562 · 23 ene 1968 · Kaluga, Russia · Saucer Scoop
- E10001 · 4 abr? 2023 · Saint Petersburg, Russia · newsweek.com
- E8932 · 17 sep 1997 · lugar sin extraer · republicworld.com

**Sri Lanka (1)**

- E4172 · 18 ene 1960 · Kollupitiya, Colombo, Sri Lanka · Flying Saucer Review

**Sudáfrica (9)**

- E3734 · 1 nov 1957 · Krugersdorp, Gauteng, South Africa · Flying Saucer Review
- E7362 · 4 ene 1979 · Krugersdorp, Gauteng, South Africa · Afrinews
- E3462 · 7 abr 1956 · Rosetta, KwaZulu-Natal, South Africa · Flying Saucer Review
- E6541 · 31 jul 1975 · Loxton, Northern Cape, South Africa · prensa, UFO Newsclipping Service
- E5955 · 26 ene 1971 · Bredasdorp, Western Cape, South Africa · prensa, UFO Newsclipping Service
- E8768 · 10 abr 1995 · Merweville, South Africa · Afrinews
- E6066 · 11 jul 1972 · Cyrildene, Johannesburg, South Africa · Flying Saucer Review
- E4618 · 14 dic 1963 · Parys, South Africa · Flying Saucer Review
- E6391 · 14 jun 1974 · Hattingspruit, KwaZulu-Natal, South Africa · MUFON UFO Journal

**Suecia (19)**

- E9023 · 11 nov 1999 · Tomelilla, Skåne, Sweden · IUR
- E9873 · 17 ene 2022 · Forsmark, Sweden · bbc.com
- E5896 · 29–30 abr 1970 · Lake Anten, Västra Götaland, Sweden · Flying Saucer Review
- E6861 · 10 abr 1977 · Flykälen, Jämtland, Sweden · prensa, UFO Newsclipping Service
- E1228 · 21 mar 1947 · lugar sin extraer · timesmachine.nytimes.com
- E5922 · 29 ago 1970 · Enebacken, Sweden · Flying Saucer Review
- E7805 · 15 oct 1981 · Hällefors, Sweden · Nordic UFO Newsletter
- E6764 · 5 dic 1976 · Sollefteå, Västernorrland, Sweden · UFO Information
- E3677 · 5 ago 1957 · Gotland, Sweden · APRO Bulletin
- E5232 · 5 mar 1967 · Lövåsen, Vilhelmina, Sweden · APRO Bulletin
- E5256 · 22 mar 1967 · Tjuvkil, Västra Götaland, Sweden · Sokaren
- E6617 · 7 ene 1976 · Undersåker, Jamtland, Sweden · UFO-Nytt Kalmar-Öland
- E4889 · 5 nov? 1965 · Luleå, Sweden · Flying Saucer Review
- E5979 · 30 abr 1971 · Åsenhöga, Gnosjö, Sweden · Flying Saucer Review
- E6010 · 20 sep 1971 · Öjebyn, Sweden · GICOFF-Information
- E7834 · 2 feb 1982 · Skövde, Sweden · IUR
- E8718 · 15 feb 1994 · Grillby, Sweden · AFU Newsletter
- E5400 · 23 ago 1967 · Östergötland, Sweden · APRO Bulletin
- E4002 · 20 dic 1958 · Helsingborg, Sweden · APRO Bulletin

**Suiza (3)**

- E4845 · 3 ago 1965 · Vignelz, Canton Bern, Switzerland · Flying Saucer Review
- E8515 · 14 oct 1990 · Zürich, Switzerland · IUR
- E7905 · 21 dic 1982 · Orbe, Vaud, Switzerland · CUFOS

**Tailandia (2)**

- E501 · 24 ago 1911 · the Gulf of Thailand · eresources.nlb.gov.sg
- E5791 · 14 mar 1969 · Thailand · UFO Investigator

**Taiwán (1)**

- E7764 · 12 jun 1981 · lugar sin extraer · CUFOS

**Turquía (6)**

- E1583 · principios may 1948 · Adapazari, Sakarya · Blue Book
- E7857 · 23 abr 1982 · Ankara, Turkey · IUR
- E7815 · 15 dic 1981 · Aksaray · IUR
- E7817 · 21 dic 1981 · Aksaray, Turkey · IUR
- E7832 · 15 ene 1982 · Havsa, Edirne · IUR
- E7866 · 3 jun 1982 · Demirköy, Kirklareli, Turkey · IUR

**Ucrania (3)**

- E8378 · 24 jun 1989 · Kyiv, Ukraine · IUR
- E8379 · 30 jun 1989 · Kyiv, Ukraine · IUR
- E8382 · 4 jul 1989 · Kyiv, Ukraine · IUR

**Uruguay (6)**

- E6693 · 1 ago 1976 · Tacuarembó, Uruguay · prensa, UFO Newsclipping Service
- E6867 · 19 abr 1977 · Rocha, Uruguay · prensa, UFO Newsclipping Service
- E7383 · 13 feb 1979 · lugar sin extraer · prensa, UFO Newsclipping Service
- E6828 · 18 feb 1977 · Salto, Uruguay · APRO Bulletin
- E7393 · 2 mar 1979 · Rivera, Uruguay · IUR
- E6740 · 19 oct 1976 · Paso de Los Toros, Durazno, Uruguay · IUR

**Venezuela (16)**

- E3609 · 23 mar 1957 · lugar sin extraer · APRO Bulletin
- E3291 · 10 feb 1955 · Caracas, Venezuela · APRO Bulletin
- E4327 · 22 may 1961 · Santa Teresa del Tuy, Venezuela · APRO Bulletin
- E5013 · 11 jun 1966 · Coro, Falcón State, Venezuela · APRO Bulletin
- E3844 · 18 dic 1957 · Caracas, Venezuela · APRO Bulletin
- E3257 · 16 dic 1954 · San Carlos, Venezuela · APRO Bulletin
- E4290 · ene 1961 · lugar sin extraer · APRO Bulletin
- E3433 · 18 ene? 1956 · Los Caracas, Venezuela · CRIFO Orbit
- E3451 · 4 mar 1956 · La Guaira, Venezuela · APRO Bulletin
- E4865 · 15 sep 1965 · lugar sin extraer · APRO Bulletin
- E5385 · 4 ago 1967 · lugar sin extraer · UFO Investigator
- E5402 · 25 ago o 27 1967 · Catia La Mar, Vargas, Venezuela · UFO Investigator
- E4909 · 8 ene 1966 · Valencia, Venezuela · APRO Bulletin
- E4919 · 19 ene 1966 · Acarigua, Venezuela · APRO Bulletin
- E5384 · 3 ago 1967 · Caracas, Venezuela · APRO Bulletin
- E5998 · 7 jul 1971 · San Juan · Flying Saucer Review

**Zimbabue (2)**

- E7788 · 15 ago 1981 · Mutare, Zimbabwe · MUFON UFO Journal
- E6537 · 15–16 jul 1975 · Bulawayo, Zimbabwe · MUFON UFO Journal

**En el mar (12)**

- E4257 · 25 sep 1960 · lugar sin extraer · documentos en NICAP
- E9184 · primavera (hemisferio norte) 2004 · lugar sin extraer · thedebrief.org
- E8166 · 26 feb 1986 · London, England · IUR · meteoro o basura espacial
- E1986 · 4 ago 1950 · the North Atlantic · archivos de la CIA
- E3048 · 28 jul 1954 · Cape Cod, Massachusetts · timesmachine.nytimes.com
- E6527 · 23 jun 1975 · lugar sin extraer · BUFORA
- E3465 · 13 abr 1956 · the Pacific Ocean · Akualele Research Group
- E7879 · 17 sep 1982 · the South Atlantic · UFO Research Australia Newsletter
- E7232 · 23 ago 1978 · the Indian Ocean · IUR
- E8879 · invierno (hemisferio norte) 1997 · the South Pacific · IUR
- E7947 · 6 jun 1983 · Cape May, New Jersey, Eggé · Pursuit - SITU
- E4820 · 6 jul 1965 · the North Atlantic Ocean · Flying Saucer Review · posible reentrada del Kosmos 69

**Lugar no revelado (5)**

- E10192 · 16 may 2024 · the Middle East · dvidshub.net · **dudoso**: `al-taqaddum-balloons-2017`
- E9869 · 2022 · the US Africa Command · dvidshub.net · **dudoso**: `al-taqaddum-balloons-2017`
- E10011 · 9 may 2023 · the Middle East · dvidshub.net · **dudoso**: `al-taqaddum-balloons-2017`
- E10124 · 2024 · the US Africa Command · dvidshub.net · **dudoso**: `al-taqaddum-balloons-2017`
- E10260 · 31 oct 2024 · the Middle East · dvidshub.net · **dudoso**: `al-taqaddum-balloons-2017`
