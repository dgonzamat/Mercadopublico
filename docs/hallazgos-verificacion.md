# Hallazgos de la verificación independiente

Registro versionado de lo que halló el verificador independiente en cada ficha nueva. Existe porque esos informes vivían solo en la sesión que los pedía y desaparecían con ella: el bucle de aprendizaje del repo (`probe-hits.jsonl`, `/learn`) solo veía lo que una sonda mecánica frena, y lo que más falló en las fichas lo atrapó un lector que abrió la fuente.

Lo usan `/nuevo-caso` (paso 0.5 antes de redactar, paso 5c al cerrar) y `/blindar` (candidatos).

## Regla de cierre

- Una **categoría** con filas en **dos o más de las últimas cinco fichas** es candidata a `/blindar`.
- Con una sola ficha, vale una línea de `/learn`.
- Si la categoría **no se puede vigilar con una sonda** (atribución, omisiones), pasa a la lista de comprobación del paso 0.5 de `/nuevo-caso`.
- Cada fila dice si `npm run caso:check` **habría marcado** el hallazgo. Una categoría que `caso:check` no marca nunca tras cinco fichas no merece sonda: se retira esa regla.

Categorías: **atribución** (quién dijo o hizo qué; de qué fecha es el documento que lo recoge) · **omisión** (algo del mismo documento que matiza la ficha) · **ausencia** (una frase «no consta», «nadie halló» sin la búsqueda que la respalde) · **cifra/hora** (un dato desplazado o mal medido) · **léxico/voz** (vocabulario de España, voz del redactor) · **clasificación** (tier, clase o reparto) · **nombre** (autor, cargo o seudónimo mal escrito) · **lectura** (lo que halla el lector sin fuentes del paso 5d: persona sin presentar, recuento o fecha que no cuadra, contradicción aparente).

Toda ficha nueva desde el `num` 529 necesita al menos una fila aquí; si el verificador y el lector no hallan nada, una fila con la categoría «sin hallazgos». Lo exige `audit-consistency.mjs` (E63), que lee la primera columna de la tabla.

## Registro

Conteo hecho a mano a partir de los informes de los verificadores (17-18 nov 2026); es aproximado: una fila agrupa hallazgos parecidos de la misma ficha.

| Ficha | Categoría | Hallazgo (una línea) | ¿`caso:check` lo marca? |
|---|---|---|---|
| andreasson-ashburnham-1967 | atribución | «Recordaron siempre» las luces: no consta para Waino, y Betty confirmó su recuerdo solo más tarde | no |
| andreasson-ashburnham-1967 | atribución | La fecha se fijó con los registros y el testimonio juntos; la ficha decía que primero el testimonio | no |
| andreasson-ashburnham-1967 | atribución | Klass habla de ufólogos «crédulos»; la ficha decía «los ufólogos» | no |
| andreasson-ashburnham-1967 | cifra/hora | «Al menos trece sesiones» eran 14; el programa de Bozo acababa una hora antes de la hora dada | no |
| andreasson-ashburnham-1967 | omisión | Cinco seres en la carta de 1975; condición de Hynek; opinión del hipnotista; admisión de Fowler | no |
| moody-alamogordo-1975 | atribución | La carta se escribió al día siguiente del suceso (no el 20 de agosto, fecha en que la recibió APRO) | no |
| moody-alamogordo-1975 | atribución | La predicción de contacto se atribuyó al jefe de los seres; en la carta es de Moody, sin decir quién se lo dijo | no |
| moody-alamogordo-1975 | ausencia | «Ni el polígrafo ni la regresión llegaron a hacerse»: solo consta lo de la regresión | no |
| moody-alamogordo-1975 | ausencia | «No consta una retractación» | sí |
| moody-alamogordo-1975 | cifra/hora | «A las tres semanas»: el boletín solo dice septiembre | no |
| moody-alamogordo-1975 | omisión | Lo que añade el Mammoth (hospital, radiación, historial perdido) y el «recuerdo programado» de Lorenzen | no |
| moody-alamogordo-1975 | léxico/voz | «Coche» en las descripciones de documentos | sí |
| cergy-pontoise-1979 | cifra/hora | Las 4:15 son la hora de los testigos, no del aviso (5:00); 3 °C a las 4:00, no 4 °C | no |
| cergy-pontoise-1979 | atribución | La radiactividad la midió la gendarmería, no el GEPAN; la llamada a RTL es de las 6:40 y N'Diaye dijo 5:30 | no |
| cergy-pontoise-1979 | atribución | Rémi vio a dos personas subir al auto; la ficha decía «no tres» | no |
| cergy-pontoise-1979 | ausencia | «Nunca se retractaron» y «no se ha visto el periódico» | parcial |
| cergy-pontoise-1979 | léxico/voz | «Pisos», «vaqueros», «rueda de prensa» | sí |
| cergy-pontoise-1979 | omisión | La confesión de Prévost también la recogen Vallée y la Encyclopedia of Occultism and Parapsychology | no |
| aveley-1974 | atribución | La hipnosis la organizó la revista (Bowen, por medio de Finch), no Collins | no |
| aveley-1974 | atribución | La frase de Bowen es de junio de 1978 y no habla de Aveley; estaba puesta en el editorial de agosto | no |
| aveley-1974 | ausencia | «Collins revisó la prensa local y no halló avistamientos»: el texto dice que la prensa no sirvió como fuente | no (la regla actual no ve «no halló») |
| aveley-1974 | cifra/hora | Las 22:10 son la hora en que ya llamaban ovni a la luz, no la de cuando Kevin la señaló | no |
| aveley-1974 | omisión | Recuerdos conscientes previos a la hipnosis, avistamientos anteriores de John, «nadie les sugirió una abducción» | no |
| aveley-1974 | clasificación | Explicación convencional 0,56 → 0,52 | no |
| adamski-desert-center-1952 | atribución | «Fraude que se sabe que son»: lo dijo un oficial de prensa de la Fuerza Aérea, no la OSI | no |
| adamski-desert-center-1952 | atribución | El dictamen sobre «un niño de diez años con una Brownie» era de las fotos de platillos, no del encuentro | no |
| adamski-desert-center-1952 | ausencia | «No se conserva la placa»: Adamski cuenta que se la devolvieron el 13 de diciembre | no (la regla actual no ve «no se conserva») |
| adamski-desert-center-1952 | omisión | El FBI dio el caso por cerrado; Marshall lo llamó «oportunista» | no |
| adamski-desert-center-1952 | cifra/hora | El cigarro apareció unos minutos después del avión, no justo detrás | no |
| adamski-desert-center-1952 | nombre | Marc Hallet, no «Michael» | no |
| puddy-moorooduc-1972 | omisión | La nota de la RAAF recoge que el agente Cox contó que Beale vio una luz azul «en términos parecidos» a los de Puddy; la ficha decía que nadie describió algo parecido | no |
| puddy-moorooduc-1972 | atribución | El segundo suceso tiene tres fechas (martes 25 en los formularios, 27 en el boletín de 1972, «lunes» en la nota del oficial); la ficha daba el 25 por cerrado | no |
| puddy-moorooduc-1972 | ausencia | «La RAAF descartó helicópteros y aviones»: la nota solo dice que ningún helicóptero militar operaba y que consultó a la DCA; las preguntas de causa quedaron en blanco | no (marcó la frase ya reescrita, falso positivo) |
| puddy-moorooduc-1972 | cifra/hora | El resumen daba 21:15 (hora del aviso a la policía) como hora del suceso; el formulario dice 21:00 con diez minutos de margen | no |
| puddy-moorooduc-1972 | cifra/hora | «Otros tres vecinos» (son cuatro personas de otras localidades) y «a otras horas» (la franja de Davis incluye las 21:15) | no |
| puddy-moorooduc-1972 | atribución | Magee firma el relato de 1980 y Norman escribe aparte; el texto de 1997 es otro, no una reimpresión | no |
| puddy-moorooduc-1972 | atribución | Frases de Little y Stapleton (vía Basterfield) sin decir de quién eran; el mensaje varía entre fuentes | no |
| puddy-moorooduc-1972 | ausencia | «Sin documento de la época» sobre el tercer episodio: el informe de Little y Stapleton no está fechado | no |
| puddy-moorooduc-1972 | omisión | El segundo formulario llegó a la RAAF el 17 de agosto; Magee escribe «creo que no lo devolvió», no «no lo devolvió» | no |
| puddy-moorooduc-1972 | atribución | «Primera publicación del caso» no se puede verificar; «el hombre de la vaca, único testigo del primer tramo» es del segundo suceso | no |
| puddy-moorooduc-1972 | omisión | Magee (1997) dice que los tres episodios fueron en 1972 aunque los sitúa seis meses después de julio | no |
| puddy-moorooduc-1972 | léxico/voz | «Sin capa de texto» (herramienta del redactor), «Lo que sostiene este caso es que existió» (fórmula), citas en inglés sin glosar, siglas sin explicar | no |
| puddy-moorooduc-1972 | extensión | Prosa de 11.085 caracteres antes de los arreglos y 12.771 después; E52 frenó a más de 12.000 y se recortó el tercer episodio | sí, pero lo vio E52, no `caso:check` |
| puddy-moorooduc-1972 | lectura | Basterfield, Little y Stapleton citados sin presentar; el resumen da la persecución por hecho; «esa noche» sin día; la radio «la mañana del 25» sin explicar qué implica | no |
| puddy-moorooduc-1972 | atribución | PoC ronda 2 (brief fijo): el boletín de 1972 sí cuenta la persecución («I've been chased by a flying saucer», l. 298; la luz «remained in position above her», l. 318-320) y la ficha decía que no; Magee 1997 se pregunta si la hipnotizaron «they» (l. 963-967), no deja el origen abierto | no |
| puddy-moorooduc-1972 | atribución | El texto de 1972 no lleva firma: lo escribe Judith Magee en primera persona (l. 305-306); el de Magee es «Copyright © 1996», presentado en 1997 | no |
| puddy-moorooduc-1972 | cifra/hora | Los formularios de Beale y Toal están firmados el 31-7 y el 1-8 (r098, r101); el 25 es la fecha del avistamiento | no |
| puddy-moorooduc-1972 | omisión | Llamadas fallidas de la RAAF (r105), «presencia» en el auto (Little y Stapleton), boceto del platillo (r095), «could have moved» frente a «could not open the doors»; en la revisión de clase, el formulario de los Beale dice «PINKISH GLOW» (r096) y la ficha solo recogía la luz azul que contó Cox | no |
| puddy-moorooduc-1972 | ausencia | «La RAAF no halló aviones»: vale para la primera noche (p030 «Nil»); en el segundo suceso los apartados 32 y 33 tienen solo una diagonal (r102) | no |
| puddy-moorooduc-1972 | lectura | PoC ronda 2, lectores Opus ES y EN 6/10: ya sin personas sin presentar; quedan referentes ambiguos («su informe», «she addressed… 1995», «him»), las dos cronologías del segundo suceso sin cuadrar con la radio, el relato omitía el «followed car» del formulario (p027, punto 21) y «quedó sin responder» (p031: ninguna opción marcada) | no |
| cergy-pontoise-1979 | lectura | «Dos amigos» en el resumen frente a «los tres» en el relato; siete u ocho días; Vallée, Bouchon y «otro autor» sin presentar; «la versión de la visita del GEPAN», nunca contada | no |
| adamski-desert-center-1952 | lectura | Keyhoe, Moseley, los Baker, el memorando de 1956 y la declaración del 17 de marzo sin presentar; un párrafo sin sujeto; el FBI «nunca investigó» sin comentar | no |
| moody-alamogordo-1975 | lectura | Walton, los Hill, Klass, McQuiston y el Mammoth sin presentar; «dos semanas» frente a «un par de meses»; una frase de 85 palabras | no |
| aveley-1974 | lectura | «Tres horas» frente a unas 2 h 40 entre las horas dadas; la hermana recogida esa noche sin explicar; Creighton y Randles sin presentar | no |
| andreasson-ashburnham-1967 | lectura | Fowler sin presentar en el resumen; Bozo (16:30-17:30) frente a las 18:35 sin decir qué implica; «primary loop cutoff» sin traducir | no |
| ghana-accra-1987 | atribución | Piloto 18 nov 2026: el `summary` daba a todos los testigos del diario el rumbo hacia el golfo; el IIR (p. 2, §1) dice «over southeastern Ghana and the Gulf of Guinea briefly between 2300 and 2400 hours GMT» y «in the vicinity of Accra», sin dirección; el rumbo es solo del piloto (p. 2, §2) | no |
| ghana-accra-1987 | omisión | Se perdía «briefly» (p. 2, §1), «yellowish» y «apparently not aware of any sound» (p. 3) | no |
| ghana-accra-1987 | atribución | Cita de la DIA no literal: «STRONG SUGGEST SPACE DEBRIS FROM ATMOSPHERIC GRIDLOCK» (p. 6, §1, con la broma incluida); «Harmonics Convergence» (p. 6) | no |
| ghana-accra-1987 | atribución | La nota (p. 5) es un mensaje aparte seis minutos después del informe («R 201418Z» frente a «R 201412Z», p. 1): lo tachado es una identidad, no un nombre; «el comandante» sin «de Ghana» en el documento (p. 3) | no |
| ghana-accra-1987 | atribución | Yukón 1996 lo identificó el analista Ted Molczan (2012), que sí calculó la hora; la ficha no decía quién | no |
| ghana-accra-1987 | ausencia | «El resumen ocupa una frase» (son dos, p. 2, §1) y «el último» párrafo (tras el tercero sigue otro tachado, p. 6) | no |
| ghana-accra-1987 | léxico/voz | Fórmula «no es X, es Y» dos veces en párrafos seguidos; E57 marcó cuatro enlaces a otros casos usados como sustantivo | parcial (E57; la fórmula no) |
| ghana-accra-1987 | omisión | APLICADO tras repetirlo un segundo agente (18 nov 2026: 23:07–23:17 UTC con J2, una sola pasada descendente al día, zona en la sombra de la Tierra, así que solo pudo verse incandescente); `posterior` sin cambios. Con el GCAT, la única pasada norte-sur del día de la etapa 1987-064B sobre Accra cae hacia las 23:00–23:45 UTC, la hora de los testigos. Es un cálculo del verificador; por el método de dos pasos otro agente debe repetirlo antes de tocar `posterior` o `classBasis` | no |
| ghana-accra-1987 | proceso | País nuevo: faltaban `COUNTRY_EN` (`lib/i18n-geo.ts`) y `regions.ts`, que el redactor no podía editar según el brief; E50/E35 habrían roto el build | sí (E50, E35) |
| agoncillo-1978 | omisión | Piloto: el índice de Ballester marca Albacete (20/7/1978) como «Adicional», que él define como avistamiento nuevo sin informe desclasificado (bo.pdf p. 4); la ficha lo dejaba como relación abierta. Procede de los libros de Pegaso (p. 3) | no |
| agoncillo-1978 | atribución | «Las tres declaraciones coinciden» en luces blancas y rumbo constante: el soldado no dice «blancas» y «dirección E./W.» está en la narración del jefe, no en cada declaración; «constante» no figura (expediente 780720, escrito 681, p. 3) | no |
| agoncillo-1978 | atribución | «Pensaron en un avión y solo les extrañó el silencio»: el escrito es un condicional, «extrañándoles de que en el caso de que fuese un avión, no hiciese ruido notable» (p. 3); el «solo» lo añadía la ficha, en whyMatters y en classBasis | no |
| agoncillo-1978 | atribución | «Guard Corps» traducía mal «Cuerpo de Guardia» (la guardia del puesto, resumen del MOA, p. 2): era una simplificación, no una versión opuesta | no |
| agoncillo-1978 | cifra/hora | Ballester: el cuerpo del artículo es de «Valencia, 13 de octubre de 2016» (bo.pdf p. 6); la adenda es de diciembre de 2017 (p. 8) | no |
| agoncillo-1978 | omisión | `evidence` listaba dos de las tres diferencias del resumen del MOA; la tercera es la que más pesa (p. 2 frente a p. 3) | no |
| agoncillo-1978 | léxico/voz | Fechas en inglés con el día delante («20 Jul 1978»), calco «is known» y título EN con «silent» que el ES no tiene | no |
| agoncillo-1978 | atribución | La causa de que difieran las formas (cuántas luces distingue cada uno) es razonamiento del redactor escrito como hecho; pasa a «puede depender» | no |
| agoncillo-1978 | ausencia | NO APLICADOS, opcionales: nombre del autor del resumen del MOA (Rocamora, solo en la tabla de Ballester, p. 10) y la poda de fórmulas y repeticiones de whyMatters (mantenimiento, `/redaccion` §9) | no |
| clarenville-1978 | léxico/voz | Piloto: «Random Island» en el `summary` ES rompe el build (E7: inglés descriptivo en `name`/`summary`); el brief le prohibió correr la auditoría y lo halló el verificador | sí (E7) |
| clarenville-1978 | licencia | La p. 286 del PDF alojado es un recorte de Canadian Press, no del Gobierno de Canadá; la frase de licencia era falsa para esa página. Se quita del extracto (5 págs.) | no |
| clarenville-1978 | licencia | DECIDIDO el 18 nov 2026 por el dueño (alojar y fijar criterio en `docs/registros.md`): alojar el extracto de RG 77 se aparta del precedente de `docs/registros.md` (Falconbridge, Shag Harbour, barrido del NRC: material de la Corona, solo enlace); los términos de LAC exigen citar la URL de LAC y no hay certeza de que cubran copias de un tercero | no |
| clarenville-1978 | cifra/hora | El télex de la RCMP (p. 269) da la llamada de la señora Lethbridge a Defensa «AT 0500 HOURS», una hora después de la ventana militar 02:00–04:00 NDT; McNamara copia esa ventana como «04:30 to 06:30 ast» (p. 287) | no |
| clarenville-1978 | omisión | Parte de la RCMP de Happy Valley-Goose Bay, 4-12-1978 (parte 14, p. 16): en la zona de Clarenville hubo «a number of sightings» y la gente veía «all sorts of objects which were later identified as stars» | no |
| clarenville-1978 | atribución | La nota de McNamara (p. 287) agrupa tres informes (192, 198 y 199, este de Gander); «most likely Jupiter» sigue a «the first two reports» | no |
| clarenville-1978 | cifra/hora | Júpiter a 16–31° de altura (+15°) y acimut 80–97° con las efemérides del verificador; la ficha daba 33°, 17° y 99° | no |
| clarenville-1978 | ausencia | «Ninguno de los que guarda el archivo del NRC» abarcaba más de lo leído; acotada a los partes, télex y recortes de 1978 sobre el caso | no |
| clarenville-1978 | atribución | McNamara sin presentar («del NRC»); «el parte termina diciendo» la fiabilidad (es el párrafo 2, el 3 es el envío del télex a Ottawa, p. 271) | no |
| clarenville-1978 | extensión | Tras los arreglos, dos párrafos pasaron de 900 caracteres (939 y 1.010); se partieron | sí (E59) |
| clarenville-1978 | omisión | APLICADO tras repetirlo un segundo agente (18 nov 2026: IGRF −26,2° en Gander; de Gander a Random Island, 145,5° verdaderos ≈ 171,7° magnéticos y 60,3 NM; Sirio a 139–144° verdaderos de 05:20 a 05:45 UTC); el `classBasis` ya no cuenta el rumbo como objeción y el `posterior` no cambia. Con la declinación de 1978 (~26° O) el rumbo 165–170° del télex coincide con el de Gander a Random Island o, si es magnético, apunta a Sirio. Es un cálculo del verificador (IGRF y PyEphem); otro agente debe repetirlo antes de rebajar la objeción del `classBasis` | no |
| blenheim-1959 | omisión | Piloto: «la copia publicada no muestra qué se reveló» era falso. El anexo 15A (p. 214) es un dibujo de agosto de 1959 de un hombre de pie con casco, traje plateado, manopla y «DARK SHEATH» en el brazo izquierdo, y la minuta del 6-3-1979 (p. 31, párr. 3) dice que la clasificación subió tras contar ella que un hombre bajó y le gritó en un idioma extranjero, que el oficial creyó ruso | no |
| blenheim-1959 | omisión | La ficha daba por buena la reserva de 1959; la misma minuta (p. 31, párr. 2-3 y p. 32, párr. 6) dice que solo hubo garantía en 1960, que en 1959 se le dijo «to keep her information to herself» y que la respuesta a Clarkson se redactó «realising that it was not strictly accurate» | no |
| blenheim-1959 | atribución | «El cuartel general daba el asunto por cerrado»: la carta del 20 de agosto se envió «for evaluation by Headquarters Intelligence Staff» (p. 191, párr. 9), el director de Inteligencia anotó el 28-8 una carta anónima «You have talked» (p. 187) y la carta de 1960 cita una respuesta del cuartel general del 1-9-1959 (p. 179); el `summary` invertía el orden | no |
| blenheim-1959 | atribución | La llamada a la policía no menciona los pinos (p. 221); solo la declaración (p. 219) | no |
| blenheim-1959 | omisión | La inmovilidad y el ocupante que cambia ya están en las notas del 23 de julio: «observer attracted towards them but did not move ???» y «hardly have had enough room to stand» (p. 205, 7a y 7d) | no |
| blenheim-1959 | atribución | «Probably allergic» es del memorando del 1-3-1979 (p. 33), no del resumen adjunto; el informe del médico no está en la copia | no |
| blenheim-1959 | cifra/hora | La declaración dice «about 25 to 6» (5:35, p. 219) y la llamada 5:40 (p. 221): el margen con los avisos de Holdaway es de 35 a 70 minutos | no |
| blenheim-1959 | atribución | «Firmó una declaración»: la copia (pp. 219-220) no lleva firma; el firmante «McGlymont» no es legible (se lee «McClymont»); «en el momento» frente a «justo después del suceso» (p. 206, párr. 13); la carta de 1960 cita una carta «del 25 de agosto», la del 20 es solo la única con esa referencia | no |
| blenheim-1959 | léxico/voz | RECHAZADO por el contraste con la fuente: el verificador leyó «an extremely worried person» (p. 191, párr. 8) como descripción de la testigo; la frase describe a Jennings, sujeto de los tres predicados («has spent considerable private time…, is convinced that Mrs. Moreland is genuine, and is an extremely worried person»). La propuesta de `classBasis` que la usaba se reescribió sin ella | no |
| blenheim-1959 | cifra/hora | NO APLICADO, opcionales: Holdaway tomó primero la luz por los faros de un coche (p. 201 y recorte p. 184, sin contrastar con la imagen), la carta anónima y detalles de las notas del 23 de julio y de 1979 | no |
| blenheim-1959 | extensión | Con los arreglos la prosa ES pasó de 12.000 y un párrafo de 908 caracteres; se recortó lo secundario (una frase del marido, años, ciudad, nombre del grupo) y se partieron los párrafos | sí (E52 y E59) |
| ghana-accra-1987 | lectura | Piloto, lectores Opus ES 7/10 y EN 7/10: dos puntos y coma encadenados (introducidos al aplicar un arreglo), «Six minutes after… sender blacked out» sin explicar, «he / his / the other man» de la nota, «traded a light» en el resumen | no |
| agoncillo-1978 | lectura | Piloto, ES 7/10 y EN 6/10: «accidental» sin explicar, papeleo de números de escrito, «nombre y empleo» frente a nombres borrados sin reconciliar, frase larga del «guardhouse», sigla MOA con nombre en español | no |
| clarenville-1978 | lectura | Piloto, ES 5/10 y EN 5/10: la ventana horaria del télex (tres cláusulas, McNamara antes de presentarlo, ambos introducidos al aplicar arreglos), «at the time» sin hora, «rumbo» y «verdadero o magnético» sin explicar, Chester fuera de la lista de testigos | no |
| blenheim-1959 | lectura | Piloto, ES 6/10 y EN 6/10: «partly missing» sin explicar, «did not move ???» con paréntesis confuso, «un grupo civil de platillos» sin contexto, «5 de marzo» sin año, correspondencia de 1979 pesada | no |
| caioba-seahorse-1980 | cifra/hora | Tanda 539–542, brazo A. MEDIA: el oficio del II COMAR es del 29, no del 23 de diciembre de 1980 (ARX.0.0.201, p. 1, manuscrito, mirado a 500 ppp: «Recife, 29 Dez 80»); en 8 cadenas | no |
| caioba-seahorse-1980 | omisión | MEDIA: el técnico de radar dijo «Os radares não pegam alvos aéreos» (p. 13) y la ficha usaba el radar de la Teche como prueba | no |
| caioba-seahorse-1980 | omisión | MEDIA: el capitán Silva declaró que lee sobre platillos voladores y cree en ellos (p. 15: «gosta de ler sobre disco-voador e acredita neles»), que el investigador usa para descartarlo | no |
| caioba-seahorse-1980 | omisión | MEDIA: Ivan estimó en el momento una altura de 60 m (p. 7: «estimou sua altura em 60 m»); la ficha daba los 50–60 m del mensaje solo como «inverdad» | no |
| caioba-seahorse-1980 | omisión | MEDIA: la luz de las 18:50 estaba en la marcación del faro de São Roque (p. 23) y la torre de Fangueiro recordaba al faro de Teresa Pança (p. 24, canal de São Roque) | no |
| caioba-seahorse-1980 | omisión | MEDIA: Ivan temía perder el empleo (p. 23), Buckum eludió firmar con viajes repentinos (p. 32) y el investigador preguntó «engano ou proposital?» por el error de 83 millas (p. 34, mirado en imagen; el OCR lee 33) | no |
| caioba-seahorse-1980 | cifra/hora | BAJA: viento de 14–15 nudos en los METAR de Natal a la hora del suceso (p. 23: «2100Z 130/15… 2200Z 130/14»); 10 nudos es la cifra del investigador | no |
| caioba-seahorse-1980 | cifra/hora | BAJA (6): Luna «totalmente ou quase totalmente» tapada (p. 29); faltan dos figuras del extracto (pp. 37 y 38); «Buchum» no aparece en el informe (solo Buckum y una vez Fuchum); «Olha gente» antes de que el objeto se fuera (p. 15); Fangueiro embarcó como marinero en Salvador el 07/08/1980 (p. 18, imagen); frase de la fecha de Scarpati ambigua. Coma en inglés tras el año | no |
| caioba-seahorse-1980 | proceso | Los números de hallazgo del archivo de parches no coinciden con los del informe desde el 12; los parches 5, 6 y 13 crearon una frase de 73 palabras, un párrafo de 931 caracteres y un «He said» ambiguo, corregidos por el orquestador | sí (frase y párrafo) |
| caioba-seahorse-1980 | lectura | Lectores Opus ES 6/10 y EN 6/10. Deuda: «Según su cálculo» sin sujeto; quién transmitió la posición de las 83 millas y su relación con el télex de «tierra firme»; «el canal» sin explicar (nacido de los parches 5 y de su reubicación); «el mismo técnico» lejos de su presentación (nacido del parche 2); dos faros confundibles (parche 5); la portada de septiembre; las «12 millas» con dos sentidos; la circular de 1978 sin emisor; la Luna a 24°. Corregidos los cinco primeros con la fuente (pp. 7, 9, 10, 13, 26, 34); sin tocar los cuatro últimos | no |
| aalborg-haesum-1976 | atribución | Tanda 539–542, brazo A. MEDIA: la luz de las 23:10 que el FTK aceptó como meteoro es la del cuestionario militar, no «de otro observador» (carta de SUFOI de 20-8-1983, p. 186: «Også oplysningerne fra O. H. Christiansen om fænomenet, der blev observeret kl. 23.10A (se bilag nr. 3…)») | no |
| aalborg-haesum-1976 | cifra/hora | MEDIA: el resumen daba al cuestionario «unos diez minutos»; el cuestionario solo da «2246A (7-8 MIN OMKRING DETTE TIDSPUNKT)» (p. 194, imagen) y los 10 minutos son del formulario del sargento (p. 192: «fra kl. 22.40 til kl. 22.50») | no |
| aalborg-haesum-1976 | omisión | MEDIA: «recuerda a un avión»; la tabla de SUFOI anota «højfrekvent summen (ikke motorlyd, som fra f. eks. fly)» (p. 203) | no |
| aalborg-haesum-1976 | atribución | MEDIA: no consta quién atendió la llamada; la carta de SUFOI del 30-5-1983 (p. 189) dice que la conversación «fortsatte… under det meste af observationen» y el sargento escribe «talte jeg med vagthavende officer» (p. 193, imagen) | no |
| aalborg-haesum-1976 | ausencia | MEDIA: «Esa última solo se vio desde la oficina de operaciones»; el cuestionario solo da esa oficina como testigo (p. 195), y la carta de diciembre de 1977 no pregunta por Gandrup, Støvring y Hestrup Enge: dice que esos informes «tyder på bekræftelse» (p. 200) | no |
| aalborg-haesum-1976 | omisión | BAJA (3): la carta de agosto de 1983 dice que los aviones fueron «sendt af sted for at se på objektet» (p. 186); el sargento marcó unos 15° al aparecer y desaparecer la luz (p. 193, imagen, casillas 33–34), lo que sube la altura calculada a unos 6 km; el diario ligó la luz rápida al Báltico («Østersøen(?)», p. 203) | no |
| aalborg-haesum-1976 | nombre | BAJA: «LARSEN» y «O. H. Christiansen» no están tachados (pp. 194 y 186); el formulario del fabricante ocupa las pp. 196–197 | no |
| aalborg-haesum-1976 | extensión | Tras los parches 4 y 7, tres párrafos pasaron de 880 caracteres; partidos sin cambiar palabras | sí |
| aalborg-haesum-1976 | lectura | Lectores Opus ES 5/10 y EN 5/10. Deuda: «60 grados al sur» sin decir que es altura; «Por último» ante una hora anterior; Frejlev frente a la guardia en la base; los «15 grados» sin presentar (nacido del parche 7); el párrafo de quién atendió la llamada (parche 4); «los dos testigos principales» sin nombrar; «los 10 y los 12 a 15 minutos» (frase del parche 1); 22:30 frente a 22:46. Corregidos los siete primeros con la fuente (pp. 189, 192, 193, 194); el último lo explica el margen del cuestionario | no |
| anapolis-2001 | omisión | Tanda 539–542, brazo B. MEDIA: los radares del COPM perdieron el blanco a las 14:45 «antes de que nadie viera nada», pero el formulario de Paracatu da inicio a las 16:00 Z (13:00 local) y «estão avistando a mais de duas horas» (ARX.0.0.602, p. 1, imagen) | no |
| anapolis-2001 | cifra/hora | MEDIA: las 15:50 son la hora de la alerta, no del despegue («Exatamente às 15:50 P foi acionado o ALEDA. Durante o táxi…», ARX.0.0.603); el informe abre con «por volta das 15:00 P» | no |
| anapolis-2001 | cifra/hora | MEDIA: Navarro supo del objeto hacia las 15:00 por la torre; el operador de la torre sitúa su avistamiento «por volta das 15:20» (ARX.0.0.603) | no |
| anapolis-2001 | cifra/hora | BAJA: desde Paracatu el punto del radar queda entre 23 y 27° al norte de 260°, no «unos 20°» (cálculo del verificador, repetido por el orquestador: 283–287°) | no |
| anapolis-2001 | atribución | BAJA (4): el formulario de Catalão dice «várias pessoas» pero anota un observador (601, imagen); el objeto «desapareceu com a aproximação da aeronave», no al virar; el operador de la torre es «3S Tadeu» (603); «F-103» sin explicar y «unas hora y media» | no |
| anapolis-2001 | lectura | Lectores Opus ES 6/10 y EN 6/10. Deuda: dos «que» encadenados; las 35 millas sin presentar; 180–250 km, más de 200 y más de 160 km sin decir desde dónde; 260° sin situar; la cabecera 06; las 14:45 y la espera de veinte minutos frente a las 15:50; la frase del fax del 3 de abril (nacida del parche 2). Corregidos los cuatro primeros con la fuente (603: «em torno de 25 a 35 nm»); la espera y las 15:50 son del propio informe | no |
| odense-kalundborg-1991 | atribución | Tanda 539–542, brazo B. MEDIA: «La Fuerza Aérea danesa anotó»: la nota del dorso no lleva firma y nada la atribuye a la Fuerza Aérea; el anverso acaba en «VEND.» (p. 24, imagen) | no |
| odense-kalundborg-1991 | omisión | MEDIA: el GCAT da más reentradas el 18 y el 19 de enero (1990-115D/E/F del Kosmos-2120, 1991-005B del Tsiklon-2) y fechas en UTC; la ficha nombraba dos. La nota de la fuente, sin parche del verificador, la alineó el orquestador | no |
| odense-kalundborg-1991 | atribución | MEDIA: «el paso se vio también en Checoslovaquia»: el informe de la CTK (FBIS) no menciona Dinamarca; el enlace es un cálculo de la ficha | no |
| odense-kalundborg-1991 | atribución | BAJA (5): el FBIS es «UNCLAS 2C» y fue aprobado para su publicación, no desclasificado (imagen); «og større» tras «más rápido que un avión de línea» (p. 24); Lemvig fuera de la llave «samme tid» y seguido de un tachón (p. 25); «21/1» es la fecha de la línea (p. 25); los «fragmentos» del título vienen del informe de Moravia, no de los formularios daneses | no |
| odense-kalundborg-1991 | lectura | Lectores Opus ES 8/10 y EN 7,5/10. Deuda: la llave de Lemvig (nacida del parche 106); «y más grandes» sin comparación (parche 105); «la letra del formulario» (parche 101); «fechas en hora universal y sin hora» (parche 102); Uherský Brod sin presentar; la lista de satélites (parche 102). Corregidos los cinco primeros; la lista de satélites queda | no |
| belo-horizonte-1985 | omisión | Prueba de una ficha con el flujo nuevo (campo «añade»). ALTA: la ficha daba el radial 090 del registro por contradicho; el final de la grabación lo respalda (ARX.0.0.250, p. 5: «BH está à sua esquerda 8 milhas, 9 horas» y «o Pico da Piedade está agora à sua posição 03 horas»; p. 6: «…madamente 05 milhas ao norte deste obstáculo») | no |
| belo-horizonte-1985 | atribución | MEDIA: el oficio del SRPV-RJ del 21-1-1986 va al jefe del Estado Mayor del III COMAR y su anexo lista solo el registro de Confins y la transcripción n.º 06 (p. 2); el despacho del 15 de abril remite el legajo al Estado Mayor de la Aeronáutica | no |
| belo-horizonte-1985 | cifra/hora | BAJA (4): «posição de uma hora» (adelante y algo a la derecha, p. 5); el informe sí lleva la fecha del suceso («30 Nov 85 às 2200P», p. 7); el legajo tiene la transcripción, no la grabación (p. 2: «Transcrição de Gravação»); en la tasa base faltaban los 118 casos que la AARO resolvió antes de los 174 (informe FY2024, p. 3) | no |
| belo-horizonte-1985 | atribución | BAJA (3): «desarmado» no aparece en el legajo; la comparación con la boca de un globo describe el sector bajo del foco mayor (p. 7), no «una de las luces»; «treis pontas», no puntos (p. 5) | no |
| belo-horizonte-1985 | léxico/voz | BAJA (2): «General Air Command» (COMGAR); una frase de 49 palabras partida en dos | sí (frase) |
| belo-horizonte-1985 | proceso | Los tres parches con «añade»: true fueron a evidence y classBasis; el script no desvió ninguno. El parche 1 dejó en la prosa «encaja con el final de la grabación» sin decir qué cuenta ese final, porque el dato fue a evidence: los dos lectores no pudieron situarlo. El parche 6 dejó un párrafo EN de 886 caracteres | sí (párrafo) |
| belo-horizonte-1985 | lectura | Lectores Opus ES 6/10 y EN 6/10. Deuda: la frase de la dirección (nacida del parche 1); «tres imágenes distintas, la de la luz tres veces»; «dos puntos» frente a «tres puntas»; los radiales sin explicar; «cuenta dos detalles de otro modo»; las fechas de los oficios (9 y 16 de diciembre, 21 de enero, 15 de abril); la circular de 1978; 7 frente a 4 millas; el Pico da Piedade a 4.430 pies; si el pasajero vio algo. Corregidos los cinco primeros con la fuente (pp. 5 y 7); los demás quedan | no |
| belo-horizonte-1985 | lectura | Prueba del editor que solo recorta (sin ver los informes de lectura): prosa de 7.096 a 5.972 caracteres (ES) y de 7.251 a 6.149 (EN); quitó trámites de archivo, radiales, horas y alturas secundarias. Lectores nuevos: ES 7 defectos (antes 9), EN 9 (antes 10), notas 6 y 6 (igual). Siguen: «dos puntos» frente a «tres puntas», la dirección sin geografía, la frase de las fotos (escrita por el orquestador; corregida), el pasajero, millas y horas | no |
| belo-horizonte-1985 | lectura | Prueba de reordenar «Qué pasó» por el suceso (una versión clara según la grabación y un párrafo final con lo que difiere), sin añadir hechos: lectores nuevos ES 8 y EN 10 defectos, notas 6 y 6, igual que antes. No se publica: se queda la versión del editor. Lo que queda son ambigüedades de la propia fuente (dos puntos o tres puntas, sur o este, millas), que el texto no puede resolver sin añadir ni quitar hechos | no |
| furstenfeldbruck-1948 | atribución | Prueba de salud del flujo (ficha 544). ALTA: la anotación a mano de la ficha del ATIC se daba como «not Balloon»; ampliada, se lee igual de bien «Prob Balloon» (p. 1: trazo de P, «ro», «b» con lazo cerrado), y la ficha deja las dos lecturas. Sesgaba el resumen hacia «no resuelto» | no |
| furstenfeldbruck-1948 | omisión | ALTA, fuera del legajo: faltaba la versión publicada de Ruppelt (1956, cap. 3), con un telegrama que no está en el expediente: 22:00, 200–600 mph, eco a 900 mph que sube a 50.000 pies y el capitán diciendo que su objeto «was now in that area». Entra en evidence y sources; no cambia el tier ni la clase (globo) | no |
| furstenfeldbruck-1948 | ausencia | MEDIA: «Los documentos no dan la hora de esas llamadas» y «a qué hora captó el objeto»: el comentario del Servicio Meteorológico Aéreo (p. 3) sitúa el primer eco «at which time» del avistamiento; la ausencia vale solo para el informe de la base | no |
| furstenfeldbruck-1948 | atribución | MEDIA: «La Fuerza Aérea no lo resolvió» no lo dice ningún documento; el índice de Hynek pone el 222 entre globos o aviones comunes (p. 9). Pasa a «Las revisiones de 1949 no coincidieron» | no |
| furstenfeldbruck-1948 | léxico/voz | BAJA (2): «se calcularon» por «se estimaron» y EN «measure» por «estimate» (p. 7: «could not be estimated»); «es decir» de relleno | no |
| furstenfeldbruck-1948 | proceso | 16 parches, 14 contrastados con las pp. 1, 3 y 7 y con Ruppelt en Wikisource, 0 rechazados, 0 desviados; Ruppelt entró a mano (el script no añade ítems). Tras los parches, un párrafo ES de 889 caracteres, bajo el límite de 900 | sí (párrafo) |
| furstenfeldbruck-1948 | lectura | Lectores Opus ES 6/10 y EN 6/10. Defectos de redacción, 4 en los dos idiomas, corregidos y contrastados (pp. 3, 4 y 7): «la segunda» carencia sin referente claro; «hora prevista de lanzamiento» sin decir de qué; el incidente de Fargo sin decir qué aporta; «se estimaron… no poder estimar». Contradicciones de la fuente, declaradas y no corregidas: «1 possibly 2» frente a un objeto; cielo despejado con niebla a ras del suelo; las dos lecturas de 1949. Además, repeticiones (la velocidad, tres veces) y, en EN, sintaxis de traducción. Criterio de 0 defectos: no se cumple | no |
| las-vegas-patio-2023 | cifra/hora | Ficha 545, caso viral con las lecciones de la 544 en el encargo. MEDIA: la distancia del meteoro (270–300 km, 80 km de altura) salía del evento antiguo de la AMS, que mezcla informes («split»: true) y fija la altura final por defecto; el visor nuevo da la solución como «weak» con alturas «prior». Pasa a «más de 220 km», marcado como cálculo propio | no |
| las-vegas-patio-2023 | atribución | MEDIA (2): Roder habló en NewsNation (Banfield, abril de 2024) de «two beings», no «al menos dos», que es de un Fox posterior; Fox («At least 21 people») no contradice los 23 informes de la AMS | no |
| las-vegas-patio-2023 | omisión | MEDIA: el classBasis decía que ninguna fuente propone causa para los seres; NewsNation recoge a Ben Hansen y a un experto británico: la sombra de una linterna de la familia | no |
| las-vegas-patio-2023 | atribución | Orquestador, tras leer KLAS (403 al verificador; leído con un agente de lectura web): KLAS dice que un ser «climb behind the controls of a large frontloader»; tres notas de Fox, que se escondía «behind a forklift». La ficha da las dos versiones. «Casa de una planta» no lo dice ninguna fuente: KLAS dice «ranch-style home» | no |
| las-vegas-patio-2023 | léxico/voz | BAJA (4): «no hallaron nada» por «ningún ovni» (lo que dijo la policía); una traducción que convertía «said they saw» en «vio»; fecha de la fuente de NewsNation; mayúsculas de «Air Force» | no |
| las-vegas-patio-2023 | proceso | 18 parches (16 contrastados con las copias del verificador), 0 rechazados, 0 desviados. El redactor no vio los videos de la LVMPD (captcha de YouTube) ni leyó KLAS sin resumen automático: de ahí el error de la máquina. Corrigió una premisa falsa del encargo (lo de Roder era de 2024) | no |
| las-vegas-patio-2023 | lectura | Lectores Opus ES 7/10 y EN 7/10 (544: 6 y 6). Defectos de redacción, corregidos y contrastados: la distancia en tres unidades que no cuadraban («cientos de millas» en el resumen frente a «más de 220 km», nacido del parche 1); «un cálculo hecho para este caso» sin autor; cuatro personas en el césped frente a dos hermanos y su padre (Motherboard y KLAS); las cámaras que temía la familia frente a las que puso la policía; el episodio del auto, que parecía contar lo que dijeron sus ocupantes; el 10 de junio sin año. Contradicciones de la fuente, declaradas: fecha de la llamada, 38 minutos o media hora, cargadora o carretilla, aviso infundado frente a fuentes policiales que creen a la familia. Se repiten el aviso infundado y la distancia del meteoro. Criterio de 0 defectos: no se cumple (6, frente a 4 en la 544) | no |
| 1998-ky26-2026 | omisión | Ficha 546, caso viral (Avi Loeb). MEDIA (2): el tamaño se daba como discrepancia entre JAXA (unos 30 m) y el estudio (11 m), pero la página de la misión de JAXA ya da 11 m y solo su comunicado de junio da 30; la prosa citaba del preprint de septiembre solo «no puede ser concluyente» y callaba que sus autores dicen que los resultados dan «mucho peso» a la hipótesis de Fobos 1 | no |
| 1998-ky26-2026 | atribución | MEDIA (2): el resumen decía que Loeb propuso en noviembre lo que propusieron cuatro autores el 31 de mayo de 2026; el título citado de ESO era el de su video (eso2515a), no el del comunicado | no |
| 1998-ky26-2026 | atribución | BAJA (5): las imágenes de Bolin son solo de Keck (Gemini dio un espectro); «según Farnocchia» por «según el estudio de…»; los dos encendidos de Fobos 1 son una condición del cálculo, no algo de lo que dependa la hipótesis; el «porque» añadido a Hainaut; el crédito de ESO va literal | no |
| 1998-ky26-2026 | léxico/voz | BAJA (5): autores sin presentar (Iniciativa para Estudios Interestelares); «que se citan más abajo» remite a la maqueta; una frase larga partida; meses abreviados en EN; faltaban las posiciones de 2002 | sí (frase) |
| 1998-ky26-2026 | proceso | 39 parches: 33 aplicados y 6 desviados por «añade». De los desviados, el orquestador aplicó a mano 4 (la cita cortada y la presentación de los autores, que son correcciones y no datos nuevos) y dejó en evidence el de 2002. Al partir el párrafo que creció pasó de 1.053 a dos párrafos bajo 900 | sí (párrafo) |
| 1998-ky26-2026 | lectura | Lectores Opus ES 7/10 y EN 6/10. Defectos de redacción, corregidos y contrastados (nc.txt y sbdb.json): «esa segunda fecha» sin decir cuál; «un cálculo hecho para este caso» (también en la 545: los lectores lo leen como nota interna); «curvas de luz» sin explicar; 260 mediciones frente a 124 sin decir de quién es cada cuenta; «no es un objeto recién aparecido» con una cláusula que no se seguía; el empuje fuera del plano de los estudios frente al A2 del catálogo, que nadie conciliaba. En EN, además, Torifune sin presentar y «ahead of». No hay contradicciones de la fuente sin declarar. Se repiten Hayabusa2 en 2031 y la explicación térmica. Criterio de 0 defectos: no se cumple (6) | no |
| leibnitz-1960 | atribución | Ficha 547, primera con el flujo congelado. MEDIA: «conjeturas escritas sin haber examinado la foto»; la ficha del ATIC (p. 1, campo 11) dice «No analysis made of negative» y comenta la foto («not very clear»): vieron la foto, no analizaron el negativo | no |
| leibnitz-1960 | omisión | MEDIA (2): «platillo» no nace en las notas mecanografiadas: el teletipo (p. 2) dice que el diario lo presentó como «A REAL FLYING SAUCER» y el cable de UPI (p. 4) cita al fotógrafo con «flying saucer»; el relato atribuía al recorte de la p. 8 el texto del de Fitch, cuando es otro texto (moto, 50 pies, 6 o 7 segundos, «Source: IAPA - Sep 63» a mano), y omitía el recorte «UAO PHOTOGRAPHED IN VIENNA» (p. 6) | no |
| leibnitz-1960 | atribución | BAJA (4): ficha del ATIC fechada «1960» cuando no lleva fecha; Ballester «pidió su opinión» a Bertotti, no «se la pasó»; «brillante» por «luminoso» («GLOWING»); la moto del resumen no estaba en el relato | no |
| leibnitz-1960 | proceso | 19 parches, los tres MEDIA contrastados con las pp. 1 y 8 del expediente; 0 rechazados, 0 desviados. Queda sin fuente citada que el mayor Friend dirigiera Blue Book (dato histórico conocido, no está en el expediente) | no |
| leibnitz-1960 | lectura | Lectores Opus ES 6/10 y EN 7/10. Defectos de redacción, corregidos y contrastados con las pp. 6 a 8: la cuenta de las notas mecanografiadas no cuadraba («tres notas… dos… las otras dos»: son tres distintas, una copiada en dos hojas); «a 50 pies» sin decir si era altura o distancia; «IAPA» sin explicar. Contradicciones de la fuente, declaradas: hora, duración, altura y distancia según cada versión. Se repiten el negativo que no llegó (cuatro veces) y el veredicto del ATIC. Criterio de 0 defectos: no se cumple (3) | no |
| furstenfeldbruck-1948 | proceso | Revisión de clasificación con dos agentes (18 nov 2026), pendiente porque la versión de Ruppelt entró después del verificador: mundano 0,50→0,44, indet 0,32→0,38, probability 40→46; la clase (globo con luz) se mantiene por ser propuesta discutida, no refutada. El verificador añadió que la base no solo omite las cifras del telegrama: da 40.000 pies y ninguna velocidad (p. 7, §1b) | no |
| las-vegas-patio-2023 | ausencia | Revisión de clasificación con dos agentes (18 nov 2026): reparto sin cambios. ALTA del verificador: el classBasis del corrector decía «no se conoce una propuesta» para los seres, y Fox News (9 may 2024), citada en la ficha, recoge que algunos lo llaman engaño (Knapp lo niega); otra Fox (28 may 2024) entra en sources | no |
| courcelles-1965 | omisión | Ficha 548. MEDIA: la casilla 11 de la ficha de la Fuerza Aérea (p. 1) dice «Speed that of ECHO II» y «No specific object identification attempted»: el analista ya tenía delante el Echo II y la ficha no lo recogía. MEDIA: la cita del manuscrito decía «Depuis ce phénomène»; el original (p. 4) dice «le», añadido sobre la línea | no |
| courcelles-1965 | ausencia | MEDIA: «El caso apenas circula fuera del archivo» se apoyaba en una búsqueda; se quita. caso:check no la marcó (no está en su lista de patrones) | no |
| courcelles-1965 | cifra/hora | BAJA (4): «minas de carbón al norte» es el nombre de la mina (Courcelles-Nord, p. 3); la tercera cifra del año de nacimiento se parece más a un 4 (1945); la órbita del Echo 2 en el GCAT es de febrero de 1964 y el umbral de iluminación depende de la dirección; el testigo estaba dentro, con el codo en el marco, no «asomado» | no |
| courcelles-1965 | proceso | 14 parches, los dos MEDIA de hecho contrastados con las pp. 1 y 4 del expediente; 0 rechazados, 0 desviados. El redactor halló dos errores de la traducción de la Fuerza Aérea frente al manuscrito («9h54» por «0h54»; «pude volver a dormirme» por «no pude») | no |
| courcelles-1965 | lectura | Lectores Opus ES 7/10 y EN 7/10. Defectos de redacción, corregidos: el hueco entre 500 y 700 km sin explicar y «cielo del oeste» sin decir que es el de la ventana; las cifras de la hora «escritas sobre otras» sin decir qué consecuencia tienen; el Echo 1 descartado por sus 47° sin explicar por qué; el sexo del testigo («étudiant» frente a «Miss») sin decir cuál vale. Contradicciones de la fuente, declaradas: los dos errores de la traducción. Se repiten la hora y la descripción del objeto. Criterio de 0 defectos: no se cumple (4) | no |
| st-gallen-1963 | cifra/hora | Ficha 549. ALTA: «escrito tres días después del segundo avistamiento»; la carta es del 16 y el avistamiento del 14 (p. 2): dos días. BAJA (3): «Explosion took place at 2004» con la última cifra ilegible en el borde (p. 1); la fecha a mano de la hoja, «5 Feb 64» o «6 Feb 64», con las dos lecturas en todos los campos; la sombra del crepúsculo a unos 23 km y no 25 | no |
| st-gallen-1963 | atribución | MEDIA: «testigos sin nombre» y «vecinos sin identificar», cuando la hoja de información (p. 4) dice «Mr Schelling»; lo tachado es la firma de la carta. BAJA: el sello del 19 de agosto es de la sección de correo de la NASA («…SA Mail Sec.», p. 3), no de «una oficina de correo» | no |
| st-gallen-1963 | omisión | MEDIA: el franqueo dice «…fred. Schelling & Co.» y la ficha lo recortaba; la misma página de Gross dice que Berliner anotó los nombres de los testigos al leer los expedientes, y la ficha daba a entender que inventó las iniciales. BAJA: «5X brightness» de la ficha de registro frente a «5 times as big» de la carta | no |
| st-gallen-1963 | clasificación | MEDIA: «ninguna fuente propone una causa», cuando la carta dice que vieron «somekind of a missile or satelite» y la ficha de registro lo copia; la clase `sin_propuesta` se mantiene porque el GCAT refuta esa propuesta, y el `classBasis` lo dice ahora | no |
| st-gallen-1963 | proceso | 40 parches: 39 aplicados, los de hecho contrastados con las pp. 1 a 4 del expediente y el GCAT (auxcat.tsv, Agena D 1412); 1 rechazado, la licencia de la carta de una empresa privada, por coherencia con las demás cartas de particulares de Blue Book (se lleva a la revisión de la 556) | no |
| st-gallen-1963 | lectura | Lectores Opus ES 7/10 y EN 6/10. Defectos de redacción, corregidos: la suma de los seis minutos sin hacer; la hora GMT y el horario de verano en una frase densa; las casillas «Other» y «Unknown» sin decir que significan lo mismo; «Mr Schelling» con el nombre tachado y legible a la vez sin explicar; el cálculo del crepúsculo sin conclusión; «mal impresa» sin decir qué se lee; lo tachado contado tres veces; título EN de lectura ambigua; «carried as unidentified», «by a calculation made for this case» y «the letter says otherwise», poco naturales | no |
| taichung-1958 | cifra/hora | Ficha 550. ALTA: «antes de marzo de 1958» en resumen, relato y por qué importa; el legajo no fecha el hallazgo y la única fecha es la del informe, el 11 de marzo (pp. 1-2): «antes del 11 de marzo». La crítica a UFOScans por fechar el hallazgo en marzo era errónea tal como estaba escrita | no |
| taichung-1958 | atribución | MEDIA: la nota de Gregory dice que se procesaba «where such action is deemed warranted» y cita lo que presenta como norma federal (pp. 5-6); la ficha lo daba sin la condición. BAJA: «pidió prestado» por «was loaned to this office» (p. 2); «mecanismo corriente», adjetivo que la evaluación no usa | no |
| taichung-1958 | ausencia | MEDIA: «la versión que más circula en internet» sin fuente que lo sostenga; pasa a «una versión que circula». caso:check no la marcó | no |
| taichung-1958 | omisión | BAJA (3): el número de inventario de la Fuerza Aérea y el informe rotulado «Rocket Hoax» entre los anexos de Gregory (p. 6); la casilla de fotos marcada «No» en la ficha de registro frente a las siete fotos del informe (p. 1); el asunto «BLITZ EVALUATION» de la carta (p. 2) | no |
| taichung-1958 | clasificación | MEDIA (solo lectura): el tier A frente a la precisión 9 (relato del hallazgo de segunda mano, sin testigos identificados). Se mantiene A por el examen del objeto en el ATIC, documentado en la época, como en sisaket-scout-1965; decisión del orquestador, avisada al dueño | no |
| taichung-1958 | proceso | 24 parches, todos aplicados; los de hecho contrastados con las pp. 1, 2, 5 y 6 del expediente. El encargo del orquestador decía «Was Balloon», leído en el OCR: la «n» de «Taiwan» invade la casilla «Probably Balloon» sin marcarla, y el redactor lo corrigió sobre la imagen | no |
| taichung-1958 | lectura | Lectores Opus ES 7/10 y EN 6,5/10. Defectos de redacción, corregidos: el número de inventario sin explicar; «ficha de resumen» y «ficha de registro» sin distinguir; la casilla del globo, detalle sin interés para el lector; «actuar en otro medio» y «trip-and-reset» opacos; «high-velocity entry» parafraseado, ahora literal; «Inclosure» sin glosa; «coordinated with Arnold»; la frase de la norma federal con demasiadas subordinadas; el gerundio suelto «Taking the parts apart»; la objeción de la fecha a UFOScans mal explicada; «ningún documento dice que cayera del cielo» repetido | no |
| jebal-lebanon-1963 | atribución | Ficha 551. MEDIA: el mensaje de la FTD del 3 de junio «firmado por» el coronel de Jonckheere; en el bloque de emisión (p. 9) firma otra persona por él: «emitido a nombre de». MEDIA: la versión de UFOScans descrita de más («no menciona» el comentario de la ficha, que sí cita; no dice que la evaluación quedó inconclusa por la marcha de los testigos) | no |
| jebal-lebanon-1963 | cita | MEDIA: «no se oía nada aunque soplaba un viento fuerte» invertía la hoja de George (p. 4): «[no] sound (the wind was blowing strongly)»; el viento podía tapar un ruido. BAJA: «height» por «altitude and azimuth», que es un ángulo | no |
| jebal-lebanon-1963 | omisión | MEDIA: «los cuatro observadores… aunque el informe hablaba de cinco» se leía como un error; el informe (p. 7) dice «four other professors». BAJA: la comparación del brillo con la estrella más brillante y las nubes en el horizonte (respuestas 2 y 10 de George, p. 3) | no |
| jebal-lebanon-1963 | ausencia | BAJA: «las 14 páginas no contienen esas dos respuestas»; la p. 2 no tiene rótulo ni autor conocido: «ningún cuestionario rotulado de esos dos testigos». caso:check no la marcó | no |
| jebal-lebanon-1963 | proceso | 18 parches, todos aplicados; los de hecho contrastados con las pp. 4 y 9 del expediente y la página de UFOScans. El OCR inventaba «Probably Balloon»; el encargo pidió leer la ficha sobre la imagen y la casilla marcada es «Was Aircraft» | no |
| jebal-lebanon-1963 | lectura | Lectores Opus ES 7/10 y EN 7/10. Defectos de redacción, corregidos: «los cuatro observadores» sin explicar; «a las dos horas»; la zona horaria B con referente ambiguo; la nota 6 de fiabilidad; la nota de desclasificación sin interés; el cohete Nike sin decir por qué se descarta; los dos objetos del dibujo sin resolver; la desaparición sobre sus cabezas frente al apagado en el horizonte sin señalar; «Por qué importa» con cinco párrafos y cierre en UFOScans; el olvido del testigo contado dos veces; «By a calculation made for this case» | no |
| volcan-fuego-1953 | atribución | Ficha 552. MEDIA: «el informe anota» que no había más tráfico aéreo, cuando en la p. 6 va dentro de lo que contó el testigo («He did advise…»). BAJA: «se paró» por «almost stopped» (pp. 3 y 5); «sin aletas» por «without its rear elevators or rudders» | no |
| volcan-fuego-1953 | omisión | MEDIA: «Only one object was observed» (p. 5) responde a la nota «More than one» del margen (p. 2) y la ficha no lo decía. BAJA: «24 with a driver and conductor» sin aclarar si cuentan; la carta de envío tiene sello de fecha, ilegible, no «sin fecha visible» | no |
| volcan-fuego-1953 | cifra/hora | MEDIA: el nombre «tachado en la copia publicada», cuando el apellido queda a la vista dos veces (pp. 5 y 6). BAJA: «18 km» también puede leerse 13; «Venus, el único planeta visible de día», con Júpiter a 47° y magnitud −2,4; «lo que encaja con el brillo dorado», interpretación sin fuente | no |
| volcan-fuego-1953 | ausencia | MEDIA (3): «no habló con nadie de la Fuerza Aérea», «ningún instrumento registró nada» y «llegó solo por boca de él» afirmadas como hechos. caso:check marcó después tres formas impersonales («no consta…») y se reescribieron sin afirmación de ausencia | sí (ausencia) |
| volcan-fuego-1953 | proceso | 28 parches, todos aplicados; los de hecho contrastados con las pp. 5 y 6. El extracto del redactor pesaba 2,2 MB y se recomprimió a 1,2 MB (gris, 1.300 px de ancho, JPEG q55), comprobado legible | no |
| volcan-fuego-1953 | lectura | Lectores Opus ES 7/10 y EN 7/10. Defectos de redacción, corregidos: la distancia «que termina en 10 km» sin decir qué mide (es la del autobús a la capital); la altura del autobús dada después de usarla; «las dos anteriores»; el salto al «cuerpo del informe» a mitad de frase; el tráfico aéreo atribuido dos veces en la misma frase; la corrección a Berliner sobre «went straight up», que parecía contradecir el relato; «el caso descansa» repetido; el cierre en un foro, ahora en el descarte del avión; «By a calculation made for this case» y «blacked out» | no |
| jakarta-1963 | omisión | Ficha 553. MEDIA: el argumento de la Luna omitía que en la madrugada del 1 de septiembre, la fecha de la ficha, la Luna también estaba baja en el oeste (89 %, se ponía hacia las 3:30); a favor del 27 de agosto solo queda la fase. MEDIA: la ficha de registro (p. 1) copia «Too slow for meteor» y a mano concluye «Meteor most likely due to duration». BAJA: falta en la lista de reentradas el 1963-017D (30 ago) | no |
| jakarta-1963 | atribución | MEDIA: «demasiado rápido para un avión… demasiado lento para un meteoro» es la descripción del testigo en el apartado A(6) del mensaje (p. 3), no un juicio de la oficina del agregado. MEDIA: «corresponde tanto a un bólido como a una reentrada», sin fuente; es el comentario de la ficha, «could indicate either a meteor or decay». BAJA: «estudiante estadounidense», inferencia; la marca en «Air-Visual» puede venir del rumor de Garuda | no |
| jakarta-1963 | cifra/hora | BAJA: «27WTZ» descrito como ilegible, cuando se lee pero no tiene sentido («Date garbled»); «la interpretó como 01 Sep» por «la registró»; el contraste lunar recalculado (el verificador daba la puesta hacia las 4:00; el cálculo del orquestador, hacia las 3:30, que es la que queda) | no |
| jakarta-1963 | proceso | 36 parches, todos aplicados; los dos del argumento lunar en whyMatters llevaban «añade» y entraron por decisión del orquestador, porque corrigen una omisión; contrastados con la ficha de registro (p. 1) y un cálculo propio con ephem | no |
| jakarta-1963 | lectura | Lectores Opus ES 7/10 y EN 6,5/10. Defectos de redacción, corregidos: el párrafo de la Luna, que un parche había vuelto confuso («la noche del 1… la madrugada del propio día 1»); «la media luna, más que su posición»; la trayectoria que bajaba y desaparecía «a la misma altura»; el guisante sin referencia; «27WTZ» y «grupo de fecha y hora» sin explicar; la lista de reentradas que tapaba la conclusión; «1963-35D» frente a «1963-035D»; las lluvias de meteoros sin conclusión | no |
| port-au-prince-1962 | atribución | Ficha 554. MEDIA: «la carta y el informe de la misión hablan de una noche oscura»; solo Curtis lo dice (p. 13, «The night was dark and clear, there was no moon»), la carta dice «On the evening of August 30» (p. 15). BAJA: Friend «anotó a mano» por su firma manuscrita; «a veces» por «often»; el cargo de Neill (OSD/ISA) mal traducido en inglés | no |
| port-au-prince-1962 | cifra/hora | MEDIA: las horas de Gordon (p. 14, «0723?5», «080003?») tenían una sola lectura, GMT, con Venus en el cielo; si son locales, como sugieren las del 30 de agosto en el mismo informe («301?35», «301?55»), Venus se había puesto a las 20:14. Ahora van las dos. BAJA: Venus a 7° y a 7,5° a las 19:50 en la misma ficha | no |
| port-au-prince-1962 | omisión | BAJA: la nota final de la carta (p. 2) certifica solo los apartados 2 a 5 y llama estimaciones al 6 y al 7, donde están la descripción, los diez minutos quieto, los cinco segundos y la salida a las 19:55; el classBasis decía que la carta no explicaba la salida en cinco segundos, cuando la FTD da la regla general | no |
| port-au-prince-1962 | proceso | 25 parches, todos aplicados; los de hecho contrastados con las pp. 13-15. El verificador rehízo las efemérides y confirmó todas las cifras del redactor (Venus a 11,0° y 254,4° a las 19:35; declinación de la FTD igual a la del teodolito; Espiga a 3,9′). El cálculo propio no cuadra con Venus a la hora del informe | no |
| port-au-prince-1962 | lectura | Lectores Opus ES 6/10 y EN 6/10. Defectos de redacción, corregidos: «Por qué importa» enterraba la idea central (la altura no cuadra con Venus) entre coordenadas y cerraba en la ficha de registro y UFOScans; se reescribió para abrir con ella y cerrar con lo que no encaja; ascensión recta y declinación sin explicar; «el texto hace coincidir»; «subirla al ponerse»; la Luna puesta sin decir para qué; «el anteojo bastaba para verlos separados» sin antecedente; el segundo ingeniero frente a los dos amigos; «8 a 10» sin unidad; «the one visible side» | no |
| trinidad-1957 | cifra/hora | Ficha 555. ALTA: «un objeto a cuatro millas» y «sus cifras del tamaño no cuadran»; la pregunta 21 (p. 4) dice «¼ mile», y con un cuarto de milla los 55 pies cuadran con la distancia y con los 50 a 100 pies; la cifra estaba además atribuida a otras páginas. BAJA: «a algunas millas de la costa», cifra ilegible (p. 8); «templada» por «Warm» | no |
| trinidad-1957 | omisión | MEDIA: «sobre la ciudad» presentado como un dato sin apoyo, cuando el dibujo del testigo (p. 4) lleva la trayectoria hasta Puerto España; solo el «valle» no tiene apoyo. La ficha quedaba inflada a favor del misterio: indet bajó de 0,21 a 0,15 (probability 25 → 19), decisión del orquestador | no |
| trinidad-1957 | clasificación | MEDIA: la comparación de las luces dibujadas con las luces de posición de un avión era lectura del redactor con una norma actual (14 CFR 25.1385), sin fuente de 1957 y sin lo que favorece al avión (ángulo, faro anticolisión); se quitó la comparación y la fuente | no |
| trinidad-1957 | atribución | BAJA (4): «detrás de ellos» por «behind me» (p. 8); «possibly» antes de «inter-stellar», palabra ilegible; «un avión ligero que maniobra», cuando la casilla 11 dice «a/c»; «R.A.F. and Civil air staff» sin presentar la R.A.F. | no |
| trinidad-1957 | proceso | 27 parches, todos aplicados; los de hecho contrastados con las pp. 4 y 8 (pregunta 21, el dibujo y la pregunta 27). El encargo del orquestador daba el 24 de marzo, del OCR; la tarjeta dice 22 | no |
| trinidad-1957 | lectura | Lectores Opus ES 7/10 y EN 7/10. Defectos de redacción, corregidos: «detrás de él, al sur» con la lancha hacia el este, sin situar el objeto respecto al testigo; «el Bonaire» leído como la isla; «primera vez… ovnis distintos»; «a quarter» sin moneda; la conversión GMT en una frase densa sin consecuencia; el desajuste de las luces, que el lector no podía entender sin la norma retirada (se quitó); los 80° sin decir de dónde salen; «El caso apenas circula fuera del archivo», afirmación sin fuente que caso:check no marcó; «By a calculation…», «It checks» | no |
| nicosia-1965 | atribución | Ficha 556. ALTA: la ficha decía que la tarjeta de Blue Book funde el teodolito y las tres estaciones («como si el teodolito hubiera mirado desde los tres lugares»); la casilla 11 (p. 1) lo dice en dos frases separadas, y la fusión venía de la paráfrasis de la propia ficha. Lo que la tarjeta omite es «SIMULTANEOUSLY» (p. 3) | no |
| nicosia-1965 | cifra/hora | BAJA (3): «entre los más altos que se habían lanzado», sin fuente para el récord vigente en 1965; «muy por encima de los aviones de la época», falso por el X-15 (más de 100 km en 1963): «en servicio»; «dos reenvíos y una corrección» cuando la cadena tiene más | no |
| nicosia-1965 | proceso | 13 parches, todos aplicados; el ALTA contrastado con la casilla 11 de la p. 1. La hora de la tarjeta (06/1554Z) es la del envío del mensaje británico, no la del suceso (14:15Z): tercer dato clave de la serie que el OCR o un resumen dieron mal, tras el «globo» de 550 y 551 y la fecha de 555. caso:check dejó cuatro ausencias que se reescribieron en forma positiva | no |
| nicosia-1965 | lectura | Lectores Opus ES 7/10 y EN 6/10. Defectos de redacción, corregidos: una frase de ausencia (de la reescritura del orquestador) que citaba «las tres páginas» y «la ficha» antes de presentarlas; la altura dada como dato a favor del globo y luego como su dificultad sin decirlo; el viento contrario sin decir si apoya o no el globo; la Battle Flight que confirma la altura sin decir si despegó; la marca de 1972 sin conclusión; la cadena de reenvíos con copias y sellos; «el 5 y el 6 de julio»; 48 frente a 48,5 km | no |
| laos-1966 | atribución | Ficha 557. MEDIA: las páginas atribuidas al mensaje del 29 de marzo estaban mal y el extracto omitía la única con su fecha («290717Z MAR», p. 3); se rehízo el extracto con las págs. 1, 3, 4, 5 y 6. BAJA: «urgente» no está en la fuente; el mensaje respondía a una petición del Mando del Pacífico, no se escribió para corregir el parte; «lo firmó el general», sin firma en el mensaje; «Blue Book atribuyó a un meteoro» cuando la tarjeta no razona su conclusión | no |
| laos-1966 | cifra/hora | MEDIA: el 18 de marzo es una deducción (la tarjeta dice «18 April 66») y la ficha no lo decía; confirmado en la imagen de la p. 3. BAJA: «casi las 05:00» eran las 05:00 exactas; el dígito dudoso de la altura descrito distinto de la imagen; la caída del GCAT del 18 de marzo lleva signo de duda | no |
| laos-1966 | omisión | BAJA: el matiz temporal del testimonio del capitán («dos veces antes») | no |
| laos-1966 | proceso | 30 parches, todos aplicados; los MEDIA contrastados en la imagen de la p. 3 | no |
| laos-1966 | lectura | Lectores Opus ES 6/10 y EN 6/10. Los dos tropezaron en la misma frase de tres relojes (zona H, GMT, Laos), la cuadrícula «XD 25485» con su zona 48, el acimut sumado al rumbo y el «REPORTED OR DEGRIFFED»; el ES releyó dos veces la H tomada por Z. Se quitaron de la prosa la cuadrícula y el minuto dudoso (siguen en `evidence`), se explicó que Laos va una hora por detrás de la zona H y para qué sirve la puesta del Sol, y se reescribieron el acimut y la H por Z. Repetía «como si se consumiera» tres veces | no |
| uzundzhovo-1957 | atribución | Ficha 558. MEDIA: «la tarjeta reconoce que no se pudo verificar» cuando dice «Although difficult to check from the ZI»; el «Cannot check» más tajante solo está en el borrador a mano (p. 3); confirmado en la imagen de la tarjeta. BAJA: Burt era agregado aéreo adjunto (el agregado, Daniel, solo aprobó); «avión blanco teledirigido» sale del borrador, y la lista de la tarjeta («illuminated drome A/C… etc.») queda abierta; «borrador», inferencia razonable | no |
| uzundzhovo-1957 | lectura de imagen | MEDIA: «la trayectoria hacia el aeródromo» que no muestra el croquis (línea de trazos sin flecha, calco de la carta 322C); confirmado en la p. 5. BAJA: «over and slightly to the side» traducido con «o»; las marcas a mano de la p. 4 sin mencionar | no |
| uzundzhovo-1957 | omisión | BAJA: el «No motor noise» del mismo informe, que pesa contra el dron igual que contra la manga; la CIA sin fecha de información en la prosa; el nombre «Major Nejat» y la calificación «B-2» (a `evidence`); Saturno en la efeméride | no |
| uzundzhovo-1957 | proceso | 24 parches, todos aplicados; los MEDIA contrastados en la tarjeta y el croquis. Un párrafo pasó de 900 caracteres tras los parches (E59) y se partió | no |
| uzundzhovo-1957 | lectura | Lectores Opus ES 7/10 y EN 7/10. Los dos tropezaron en el párrafo de las zonas horarias (IANA, «una hora más al oeste») y en «sin la fecha de su información»; el ES, en la frase de Venus y Júpiter con cuatro orientaciones; el EN, en «es una probabilidad». Se reescribieron las cuatro y se partió la frase de 72 palabras del cálculo del recorrido | no |
| seremban-1952 | cifra/hora | Ficha 559. MEDIA: «la hora y el primer dígito del día no se leen»; ampliada, la tarjeta parece dar el 5 y «approx noon». Contrastado en la imagen: casi ilegible, así que la ficha dice «parece» en los dos datos (el verificador daba la hora por leída) | no |
| seremban-1952 | omisión | BAJA: la entrada de la crónica («There was excitement in two towns… today»), que pone Batu Pahat el mismo día | no |
| seremban-1952 | atribución | BAJA: «Myers solo da el 5», como si fechara el suceso, cuando no da fecha del avistamiento; «archivado ahí por error», inferencia sin documento; «la firma «Seremban, jueves»», traducida dentro de comillas y con «firma» por «data» | no |
| seremban-1952 | proceso | 16 parches, todos aplicados; un párrafo pasó de 900 caracteres (E59) y se partió | no |
| seremban-1952 | lectura | Lectores Opus ES 6/10 y EN 7/10. Los dos tropezaron en la efeméride (PyEphem, «Luna llena», «20 grados del Sol»), en el párrafo de la tarjeta (sujeto en el párrafo anterior y lista de formulario) y en la «fecha de la información»; los dos vieron una tensión entre «cruzaba el cielo» y la estela que «se quedó» diez minutos. Se reescribieron las tres frases y se añadió que la crónica no aclara si la estela estuvo quieta. Los dos notaron que el resumen inicial adelanta casi todo el relato | no |
| nadi-fiji-1962 | omisión | Ficha 560. MEDIA: la casilla 10 de la tarjeta (p. 1) resume «another a/c which extinguished lights when asked to identify»; el mensaje (p. 3) solo dice que el vuelo encendió sus luces de aterrizaje; la ficha no lo recogía. BAJA: el reparto en Washington (108 copias, con JCS, CIA, NSA y DIA, p. 2) | no |
| nadi-fiji-1962 | ausencia | MEDIA: «sin radar que lo registrara»; el mensaje solo no menciona ninguno. caso:check no la marcó | no |
| nadi-fiji-1962 | cifra/hora | BAJA (4): «unos quince mandos» por los trece de la línea INFO (p. 2); «la tarjeta no lleva fecha» cuando trae «8 May 1962»; «2:07 p.m.» en inglés; la posición a 447 km de Cantón, no 500 (se deja «unos 500», que sale de la velocidad supuesta) | no |
| nadi-fiji-1962 | clasificación | BAJA (solo lectura): «un avión militar no aparecería», razonamiento sin fuente y único apoyo del 0,18 de humana_clasificada; se suaviza a «podía no figurar». País: Kiribati por la regla de país (tierra más cercana, islas Fénix), no Fiyi; decisión del orquestador | no |
| nadi-fiji-1962 | proceso | 19 parches, todos aplicados; el MEDIA de omisión contrastado con la casilla 10 de la p. 1 | no |
| nadi-fiji-1962 | lectura | Lectores Opus ES 7/10 y EN 6/10. Criterio nuevo (los dos lectores, o uno que tuvo que releer): «35 minutos» sin «de vuelo»; «archivó como avión no identificado» frente a «lo cerró como avión»; la puesta del Sol a las 5:29 de Greenwich, que parecía al revés, ahora en hora local; la sombra de la Tierra a 3.700 km; el párrafo final que repetía la discusión de la hora; «settles which». Sin tocar: «aircraft… their», que es cita literal | no |
| budapest-1947 | ausencia | Ficha 561. MEDIA: el resumen decía «no hay testigos con nombre, hora ni lugar exacto» y el relato cuenta después que Hall (1999) nombra un testigo; ahora «la tarjeta no nombra testigos». MEDIA: «los datos que pedía no llegaron nunca», sin fuente; ahora «no figuran en ninguna de las tres hojas». BAJA: «lo poco que se sabe está en tres hojas»; «no se conoce de dónde sacó Hall ese testigo», sin haber consultado el libro de Hall | no |
| budapest-1947 | omisión | MEDIA: la misma cronología trae otra entrada de Budapest, el 14 de mayo de 1947 (esfera que «seemed to be burning», Phenomena n.º 35, 1997); va en la nota de la fuente. No cambia la clase | no |
| budapest-1947 | atribución | BAJA: Bloecher «lo excluye por ser extranjero» (el motivo lo ponen Hobana y Weverbergh); «la misma página» de Grudge cuando son dos copias físicas distintas; «cientos de avisos» suecos, que eran miles; un «eso» de referente ambiguo | no |
| budapest-1947 | proceso | 18 parches, todos aplicados; el verificador confirmó el «#38» en la imagen y en Grudge | no |
| budapest-1947 | lectura | Lectores Opus ES 6/10 y EN 6/10. Los dos tropezaron en «dejó fuera uno» de Bloecher (¿séptimo o uno de los seis?), en la fecha de Bloecher sin la conclusión que la justifica y en el Proyecto 364 sin explicar; el ES, en la descripción «escasa» que no está y en la frase del formulario de 1963; el EN, en «apart from 3.b», en «el sentido fuerte» y en un «hacia el 10 de junio» atribuido a la tarjeta, que da la fecha exacta. Se corrigieron todos. Los dos notaron que el resumen adelanta el relato y que el testigo de Hall, lo más llamativo, llega al final | no |
| rangun-1965 | atribución | Ficha 562. MEDIA: la prosa daba como hecho que el objeto 1286 de la tarjeta era «la esclusa de la Vosjod 2» (la tarjeta solo da el número; la identificación sale del GCAT) y decía que «nada tiene que ver con Cosmos 57» tras presentar Cosmos 57 como prueba de esa nave; «una unidad de inteligencia» para Fort Belvoir, sin fuente. BAJA: el classBasis atribuía «esclusa» a la tarjeta | no |
| rangun-1965 | cifra/hora | BAJA: 80° de azimut apuntan «casi al este», no al «este-noreste»; «en los días previos al 26» por «hasta el 26»; «(sep 1963)» se leía como fecha de la tarjeta y es la edición del formulario | no |
| rangun-1965 | proceso | 18 parches, todos aplicados (2 desviados a `evidence`). E52: el resumen EN quedó en 369 caracteres; se amplió | no |
| rangun-1965 | lectura | Lectores Opus ES 6/10 y EN 6/10 (tanda de prueba: resumen corto y formularios a `evidence`). Los dos notaron que el resumen repetía la escena del primer párrafo; se reescribió para plantear la pregunta (meteoro o reentrada). Los dos tropezaron en el azimut corregido a elevación con «cierta cifra», en la frase de la Vosjod 2 con cinco incisos, en «el primer día de ese intervalo apenas se lee» y en el párrafo de la versión de internet, que perdió a los dos; se condensó a dos frases. El EN no entendió «segunda mano» | no |
| karachi-1961 | cifra/hora | Ficha 564. ALTA: «como lo describieron los oficiales» del cielo calculado; a las 22:30Z de la tarjeta el mango de la Osa Mayor queda unos 30° fuera de la línea del cénit a la Polar, y la trayectoria encaja hacia las 18–20Z; la hora de la tarjeta queda en duda (las conclusiones de satélite y Líridas se sostienen a esas horas). Cálculo rehecho por el verificador; no contrastado por el orquestador | no |
| karachi-1961 | atribución | MEDIA: «se apagan poco a poco» cuando la fuente dice «LIGHT INTENSITY OF ALL THREE REMAINED CONSTANT»; la hipótesis del agregado remitía a un mensaje anterior (AFCIN-1B1-62370) que no está en el legajo; «es propia» en la nota del GCAT. BAJA: «alargadas como cigarros» por «SLIGHTLY»; «calcularon» por «ESTIMATED»; «PyEphem» en la prosa | no |
| karachi-1961 | omisión | MEDIA: «ONE ZERO DEGREES DOWN … FROM STRAIGHT UP OVER HEAD», que fija la longitud del recorrido de la que depende el argumento del satélite | no |
| karachi-1961 | proceso | 19 parches, todos aplicados; añadida a mano la frase de la hora en duda que proponía el verificador | no |
| karachi-1961 | lectura | Lectores Opus ES 7/10 y EN 7/10. Los dos tropezaron en la hora «deformada» del télex, en la pulgada sin referencia, en las luces «escalonadas a 45 grados» y en el párrafo de las Líridas y el mango de la Osa Mayor, que perdió a los dos; se reescribieron. Repetía «el caso muestra cómo» al principio y al final | no |
| taichung-1957 | léxico/voz | Ficha 565. MEDIA: «como una estrella fugaz» entre comillas cuando la fuente dice «A WHITE SHOOTING LIKE OBJECT» y «WHITE SHOOTING LIGHT»; «hacia» citado sin estar en la fuente | no |
| taichung-1957 | atribución | MEDIA: «para sus superiores» (Alaska y la defensa aérea no eran su cadena de mando); BAJA: «el gobierno» nacionalista cuando el mensaje dice «Chinese Nationalist sources»; quedaba un «gobierno aliado» en whyMatters que el orquestador corrigió después | no |
| taichung-1957 | omisión | MEDIA: el resumen prometía «ver cuáles tienen explicación»; el verificador proponía añadir la conclusión de Blue Book, que la regla de la tanda saca del resumen: solo se quitó la promesa. BAJA: el orden horario del mensaje, que pesa contra leer las 11:54 como GMT; la tasa base de la AARO sin los 118 casos | no |
| taichung-1957 | proceso | 18 parches aplicados (el 3 modificado por la regla de la tanda). E52: el resumen bajó de 400 caracteres tras los parches; se amplió | no |
| taichung-1957 | lectura | Lectores Opus ES 6/10 y EN 7/10. Los dos tropezaron en el párrafo de Venus que «deshacía» su afirmación (rumbo de 225 grados), en las 11:54 sin la hora convertida, en el «material blanco» que bajaba «sin luz», en las «seis millas» sin referencia y en las cifras con M que quedaban colgando; se reescribieron y las M salieron de la prosa. Los dos notaron que «las horas permiten comparar con el cielo» se decía tres veces | no |
| bengasi-1959 | cifra/hora | Ficha 563. MEDIA: la Luna «del lado opuesto al que miraba el soldado» cuando estaba a acimut 250°, a unos 65° del noroeste que dio. BAJA: «Marte, poco brillante» con magnitud 0,45; «algunas etapas de cohete» en órbita cuando solo quedaba la del Vanguard TV-4; el Sputnik 3 «casi siempre» bajo 1.000 km (unos dos tercios); el último punto del arco «casi en la vertical» frente a los ~75° medidos | no |
| bengasi-1959 | atribución | MEDIA: «fotocopias de las páginas 255 a 262», cuando nada dice que lo sean y el lomo rasgado igual en cuatro hojas sugiere hojas arrancadas; redacción neutra. BAJA: «lo recibió Blue Book» de una nota sin firma; «sin analizarlo» cuando NICAP cita una reevaluación de CUFOS/Aldrich; la nota de NICAP sin decir que es la cronología del sitio web | no |
| bengasi-1959 | ausencia | BAJA: «el único registro del suceso» por «el único registro conocido» | no |
| bengasi-1959 | proceso | 30 parches, 28 aplicados; los MEDIA contrastados con los datos del propio redactor (acimut de la Luna, dirección del formulario). No se aplicó el 12: añadía la ciudad del testigo, dato personal | no |
| bengasi-1959 | lectura | Lectores Opus ES 7/10 y EN 7/10. Los dos tropezaron en los grados «from true North» contados hacia el este u oeste, en las páginas 255 a 262 de un libro sin título (¿cómo rellena un soldado un libro?) y en la sombra de la Tierra a 1.000 km; se reescribieron. El EN, además, en «más rotunda que el legajo» y «la etiqueta describe ese vacío». Los dos notaron que el acompañante, los siete meses y las cincuenta veces se cuentan tres veces | no |
| uruguay-luces-starlink-2026 | atribución | Ficha 566. MEDIA: «luces en movimiento hacia el sur, el sureste y el suroeste» cuando EFE dice «observadas en los sectores sur, sureste y suroeste» (dónde se veían, no su rumbo); BAJA: «funciona desde 1979» por «fue creada el 7 de agosto de 1979» (fau.mil.uy, noticia 242) | no |
| uruguay-luces-starlink-2026 | ausencia | MEDIA: «las notas de prensa de esos días no aportan datos en su contra», sobre una superficie que no se enumera (Subrayado y Telenoche sin abrir), pasa a «no se conoce un análisis publicado que la contradiga»; MEDIA: «ese cotejo no figura» se leía como que la comisión no cotejó, y Cadena del Mar dice que contrastó «trayectorias orbitales y horarios» | no |
| uruguay-luces-starlink-2026 | omisión | MEDIA: faltaba Montevideo Portal (21 ene 2026): vecinos de Las Flores fotografiaban las luces y Marcelo Umpiérrez publicó fotos; también faltaba el «¿Será así?» con que Cadena del Mar abre y cierra su nota | no |
| uruguay-luces-starlink-2026 | clasificación | MEDIA: tier B → A por la regla 12 (muchas fotos civiles publicadas, sin fotógrafos identificados ni expediente publicado); segundo paso con otro agente; posterior y classBasis sin cambio | no |
| uruguay-luces-starlink-2026 | cifra/hora | BAJA: las órbitas de 97,28° no pasan «sobre todas las latitudes» (llegan a ~82,7°): «casi todas» | no |
| uruguay-luces-starlink-2026 | lectura | ES 6/10 (lector ciego) y 6/10 (lector con CLAUDE.md, A/B del pendiente L1). Corregido: «de bajas a medianas» suelto, «y al sol», la frase de latitudes (los dos), «En mayo» sin año (ciego no lo situó), «si la emisora se refería a ese episodio» (releída por el lector con reglas). Anotado sin tocar (mantenimiento): repeticiones (el cotejo ×3, 25 reportes/nueve departamentos/fechas, qué es la CRIDOVNI), el párrafo de la AARO como añadido, sin hora de ningún reporte de 2026 | no |
| ube-f86d-1956 | lectura | ALTA: la ficha veía contradicción entre «radar a las 10» y «visual a las 2»; en el télex (2.B y 2.D) son los primeros contactos de cada uno, a 20 y a 8 millas, y al desaparecer los dos están a las 12 | no |
| ube-f86d-1956 | cifra/hora | MEDIA: la nota de Hoffman no tiene fecha (Blue Book p. 9, «DATE:» en blanco); solo la de Gregory es del 20 dic 56 | no |
| ube-f86d-1956 | omisión | MEDIA: faltaba que el caza «could not close further» de 5 millas (D205 p. 1; télex 2.D) | no |
| ube-f86d-1956 | atribución | MEDIA: lo de Vladivostok no fue una respuesta a las FEAF sino una nota interna de Miley del 20 dic (Blue Book p. 7) | no |
| ube-f86d-1956 | omisión | MEDIA: la forma difiere entre fuentes («round on top, flat on bottom» en el télex y la tarjeta; «circular on the bottom» en el informe de febrero) | no |
| ube-f86d-1956 | omisión | BAJA: dos puntos de Hoffman omitidos (la velocidad descarta aviones, incluido el B-57; el tiempo raro afectaría también lo visto) | no |
| ube-f86d-1956 | atribución | BAJA: «PILOT ESTIMATED» se refiere a la velocidad, no al rumbo; el télex da además al caza 330° a 270° | no |
| ube-f86d-1956 | léxico/voz | BAJA: «justo donde el radar lo situaba» intensifica el «in the proper location» del informe | no |
| ube-f86d-1956 | atribución | BAJA: la conclusión de Gregory era preliminar («at this phase of the evaluation») | no |
| ube-f86d-1956 | omisión | BAJA: la nota del expediente de Blue Book omitía la foto (p. 2) y la ficha Keyhoe-1960 (p. 3) | no |
| ube-f86d-1956 | omisión | BAJA: 43.ª (télex) frente a 41.ª División Aérea (informe de febrero) sin comentar | no |
| ube-f86d-1956 | clasificación | BAJA: el error de lugar de Gregory no deshace el globo (Tsushima y Corea siguen al oeste, de donde venía el viento); el orquestador quitó esa objeción del classBasis al recortarlo bajo 700 | no |
| ube-f86d-1956 | lectura | ES 6/10 (lector ciego). Corregido: posiciones de reloj leídas como horas, «a unas 50 millas» sin referente (la estación de tierra), frase elíptica de las 7 y 12 millas, frase de las coordenadas de Gregory (detalle a evidence), «parte alta de la pantalla» sin explicar (quitada) | no |
| fontana-goc-1956 | atribución | MEDIA: «demasiado separadas para luces de ala» era lo que informó la testigo de La Jolla, no un juicio del télex (D207 p. 4: «REPORTED THAT THE LIGHTS WERE TO FAR APART…»); en classBasis y whyMatters | no |
| fontana-goc-1956 | atribución | MEDIA: la ficha asignaba «observador jefe» y «ayudante» al marido y a la esposa; el télex dice «ASST AND CHIEF OBS» sin precisar cuál era cada uno (D207 p. 2, 6.A) | no |
| fontana-goc-1956 | atribución | BAJA: la cola «como la de un reactor con posquemador» es del relato de los testigos que transcribe el télex, no una comparación del télex (D207 pp. 3-4) | no |
| fontana-goc-1956 | clasificación | BAJA: el radar fuera de servicio no se opone a la explicación de avión; solo deja el caso sin corroborar (classBasis; clase sin cambio) | no |
| fontana-goc-1956 | ausencia | BAJA: «no hay manera de saber» la grafía del apellido; solo los dos télex no lo permiten | no |
| fontana-goc-1956 | cifra/hora | BAJA: el télex da dos horas para el primer aviso, 0225Z (parte 1) y 0223Z (parte 4); se añadió la segunda en evidence | no |
| fontana-goc-1956 | cifra/hora | BAJA: lecturas de la descripción de D207: la tarjeta pone «1,1and2» (no «1, land2») y el télex cierra en «23/18ØØZ» (no un dígito ilegible) | no |
| fontana-goc-1956 | omisión | BAJA: faltaban en la descripción de D211 la fecha local de la tarjeta (21 ago), el grupo fecha-hora M 242240Z, los sellos del 27 ago y el lugar del observador (orquestador, comprobado sobre la imagen) | no |
| fontana-goc-1956 | lectura | ES 7/10 (lector ciego). Corregido: «en la misma calle» colgando, sujeto implícito del télex, la frase abstracta de los 115 nudos, Departamento de Guerra y PURSUE sin presentar | no |
| agoura-kelly-johnson-1953 | atribución | MEDIA: el ES daba a Thoren la frase «Look out, there's a flying saucer»; según su memorando la dijo Wimmer (D206 p. 9), y «Hey, look at the flying saucer!» es de Wimmer (p. 11) | no |
| agoura-kelly-johnson-1953 | atribución | MEDIA: Colman no rechazó la nube por el contorno sino por el paralaje entre el rancho y el avión (D206 p. 12) | no |
| agoura-kelly-johnson-1953 | omisión | MEDIA: «ninguno sabía a qué distancia estaba»: Wimmer la estimó en 50 o 60 millas o más y Thoren en siete, «probablemente mucho mayor» (pp. 9, 11); pasa a «nadie la midió» | no |
| agoura-kelly-johnson-1953 | omisión | MEDIA: faltaba que Althea Johnson también estudió el objeto entre las 17:00 y las 17:05 (p. 6); a evidence | no |
| agoura-kelly-johnson-1953 | atribución | MEDIA: Johnson no descartó la nube al ver el movimiento: ya lo tenía por «saucer» cuando pasaron tres minutos sin moverse ni deshacerse (p. 6) | no |
| agoura-kelly-johnson-1953 | atribución | MEDIA: «Johnson envió las cinco al ATIC» chocaba con Putt («refused to forward it», p. 2); pasa a «firmó una carta para enviar» | no |
| agoura-kelly-johnson-1953 | cifra/hora | BAJA: «diez años después»: entre dic 1953 y la edición SEP 63 del formulario van nueve años y nueve meses | no |
| agoura-kelly-johnson-1953 | omisión | BAJA: faltaba la posición que da Wimmer («vicinity of Long Beach or Santa Ana», p. 11); a evidence | no |
| agoura-kelly-johnson-1953 | omisión | BAJA: la descripción del documento omitía notas a lápiz de las pp. 6, 7, 15 y 2 | no |
| agoura-kelly-johnson-1953 | léxico/voz | BAJA: comillas simples en dos `name_en` de las fuentes | no |
| agoura-kelly-johnson-1953 | cifra/hora | BAJA: «1700 local time» en evidence_en; «5:00 p.m.» | no |
| agoura-kelly-johnson-1953 | léxico/voz | BAJA: cita de Putt en inglés sin glosa en ES | no |
| agoura-kelly-johnson-1953 | lectura | EN 7/10 (lector ciego). Corregido: «Phil Colman himself» sin presentar, «four Lockheed men» frente a cinco a bordo, «remains to be seen» por la contradicción Putt/carta, la esposa como observadora (D206 p. 6), las 5:05 sin situar, Departamento de Guerra y PURSUE | no |
| bolido-sur-california-1957 | atribución | MEDIA: el télex de Ventura transmite una sola valoración (el centro ADCC dice que el monte Wilson creía que era un meteoro), no dos (D210 p. 15, punto 11) | no |
| bolido-sur-california-1957 | atribución | MEDIA: «LOOKED LIKE HUGE METEOR» no se atribuye al piloto en ningún télex (pp. 6, 8); con nombre solo Heryford («suggest meteors», p. 10) | no |
| bolido-sur-california-1957 | lectura | MEDIA: «la vieron seis personas» chocaba con la duda de la hora del marinero, que la propia ficha plantea; pasa a «avisaron de una luz así» | no |
| bolido-sur-california-1957 | ausencia | MEDIA: «nadie calculó una trayectoria» en classBasis; forma impersonal | sí |
| bolido-sur-california-1957 | atribución | BAJA: la nota a mano dice «Note comments of Director», en singular (p. 6) | no |
| bolido-sur-california-1957 | omisión | BAJA: la copia de archive.org también tacha el nombre del marinero | no |
| bolido-sur-california-1957 | cifra/hora | BAJA: la altura es un rango inicial («EST 50,000 TO 75,000 FEET TOWARD GROUND»), no un descenso de 50.000 a 75.000 | no |
| bolido-sur-california-1957 | cifra/hora | BAJA: el literal es «SANTA PAULAM», no «SANTA PAULA» | no |
| bolido-sur-california-1957 | omisión | BAJA: los dos cazas de North Island salieron «earlier» (p. 15) | no |
| bolido-sur-california-1957 | lectura | BAJA: «su director de Inteligencia» podía leerse como el del ATIC; era el del cuartel general de la Fuerza Aérea | no |
| bolido-sur-california-1957 | lectura | BAJA: el título decía «seis testigos ven cruzar» con la misma duda de la hora; pasa a «seis personas avisan» | no |
| bolido-sur-california-1957 | lectura | EN 6/10 (lector ciego). Corregido: entradilla críptica sobre la hora del marinero, «five people» frente a «six», «below his line of sight» (30° bajo la horizontal, télex), frase con demasiados incisos, párrafo de la etapa del Sputnik 1 colgando, orden de los cazas, Departamento de Guerra y PURSUE | no |
| middle-east-two-contrasts-2026 | ausencia | ALTA: «no se distinguen las dos áreas» era falso en parte: de los s. 39 a 53 se ve un punto claro fijo; el círculo y los bloques de compresión eran lecturas sin fuente y salen de la prosa | no |
| middle-east-two-contrasts-2026 | léxico/voz | MEDIA: «se acerca» por «zooms in» sugería que la plataforma se acercaba | no |
| middle-east-two-contrasts-2026 | cifra/hora | MEDIA: faltaba el corte del s. 21,7 y los fondos lisos son negros o casi blancos, no grises | no |
| middle-east-two-contrasts-2026 | atribución | MEDIA: «es el tipo de informe que acaba en ese archivo» mezclaba lo publicado con lo que tiene la AARO; el informe solo dice que 42 casos fueron al archivo por falta de información | no |
| middle-east-two-contrasts-2026 | léxico/voz | BAJA: «destello» por «glare» (deslumbramiento) | no |
| middle-east-two-contrasts-2026 | cifra/hora | BAJA: evidence perdía el «generally» de la fuente | no |
| middle-east-two-contrasts-2026 | atribución | BAJA: PR169 descrito como «un punto claro»; la AARO dice «an area of contrast» | no |
| middle-east-two-contrasts-2026 | clasificación | MEDIA: adversaria 0,10 no se sostenía (informe FY24 p. 2: «None of these resolved cases substantiated advanced foreign adversarial capabilities»); vuelve a 0,05 y mundano a 0,50, como las hermanas; contrastado por el orquestador en la fuente | no |
| middle-east-two-contrasts-2026 | lectura | ES 5,5/10 (lector ciego). Corregido: frase de la fecha del 1 de enero, «pudo recibir más datos», cierre sobre la falta de datos, «revisión hecha para este caso», frase rota de los cortes, octava entrega sin situar. Sin tocar: repeticiones y sensación de inventario | no |
| middle-east-ir-contrast-2020 | atribución | MEDIA: el comentario de la AARO en PR45 habla de acercarse a «the source of the detection», no al «objeto»; la ficha le atribuía más de lo que dijo | no |
| middle-east-ir-contrast-2020 | atribución | MEDIA: los 174 casos son de todo el informe FY2024 (p. 2), no de Oriente Medio, y «sobre todo» no está en la p. 2 (lo respalda la p. 13) | no |
| middle-east-ir-contrast-2020 | clasificación | BAJA: la tasa base de 57 informes es de may 2023–jun 2024 y el classBasis no lo decía | no |
| middle-east-ir-contrast-2020 | omisión | BAJA: hay un segundo blanqueo de la imagen hacia el segundo 15 | no |
| middle-east-ir-contrast-2020 | léxico/voz | BAJA: «second-by-second description» frente a «por tramos» en ES | no |
| middle-east-ir-contrast-2020 | cifra/hora | BAJA: «ese mismo 1 de enero» inexacto: PR115 lleva 01.01.2019 | no |
| middle-east-ir-contrast-2020 | léxico/voz | BAJA: ranking sin fuente («lo mínimo que puede traer un informe de la serie») | sí |
| middle-east-ir-contrast-2020 | léxico/voz | BAJA: voz del redactor en EN («The record tells us little») | sí |
| middle-east-ir-contrast-2020 | lectura | EN 5/10 (lector ciego). Corregido: frase rota con el enlace al otro clip, descripción fotograma a fotograma (detalle a evidence), códigos PR45/PR115 en la prosa, «Gulf of America» sin situar, los 174 casos sin total, octava entrega. Sin tocar: repeticiones; contradicción de la fuente ya declarada | no |
| middle-east-eoir-track-2023 | omisión | ALTA: la ficha describía un punto que recorre los bordes de la pantalla y sugería tensión con la AARO; los fotogramas lo muestran desde el primer cuadro y luego dentro del rectángulo central, en línea con «generally within the center of the frame» | no |
| middle-east-eoir-track-2023 | cifra/hora | BAJA: la coincidencia entre Date Taken y creation_time solo sugiere la fecha de preparación del archivo; lo que descarta 2026 es el «in 2023» de la descripción | no |
| middle-east-eoir-track-2023 | omisión | BAJA: la nota del informe FY24 omitía el deslumbramiento de sensores EO/IR (p. 10) | no |
| middle-east-eoir-track-2023 | lectura | EN 6,5/10 (lector ciego). Corregido: trayectoria imposible de seguir (detalle a evidence), frase sobre el movimiento propio frente al del sensor, etiqueta AARO112026 sin situar, año fiscal de 13 meses, 118 y 174 sin total, entregas sin fecha. Sin tocar: repeticiones y párrafo de metadatos | no |
| la-jolla-1949 | atribución | MEDIA: «la única evaluación oficial no se escribió para ella»: el índice de 1949 la nombra («Whitton, Selby · AIRCRAFT»); lo que describe solo Glendale es la tarjeta 372 | no |
| la-jolla-1949 | ausencia | MEDIA: «ningún instrumento registró el objeto» y «nada midió la distancia» pasan a lo comprobable: el legajo no contiene registro instrumental | sí |
| la-jolla-1949 | cifra/hora | BAJA: el resumen convertía la posición («in the direction of San Diego») en un rumbo | no |
| la-jolla-1949 | omisión | BAJA: el aviso telefónico decía «flying over her home» y su relato lo sitúa a cuatro millas al sureste | no |
| la-jolla-1949 | omisión | BAJA: el cuestionario de Glendale lleva la anotación «A/C» y el de La Jolla no | no |
| la-jolla-1949 | cifra/hora | BAJA: la descripción del documento enumeraba 16 de las 17 páginas | no |
| la-jolla-1949 | lectura | ES 7/10 (lector ciego). Corregido: referente ambiguo de la evaluación, cadena de llamadas, 11.º Distrito Naval y 18.º Distrito de la OSI sin situar, números 372 y 372A, «las dos copias» sin presentar. Sin tocar: repeticiones; contradicciones de la fuente ya declaradas | no |
| palos-verdes-1965 | ausencia | MEDIA: «nadie anotó hacia dónde miraban»: los tres papeles de la época sitúan el objeto sobre Catalina (D208 pp. 1, 4, 5); solo falta el azimut numérico | no |
| palos-verdes-1965 | clasificación | MEDIA: el registro refuta Marte (Catalina a 173–213°, Marte a 246–248° y 15–17° de altura a la hora de los partes; la nota de 260° corresponde a la hora errónea de la tarjeta; dos objetos). Segundo paso con otro agente: pasa a sin_propuesta, mundano 0,58 e indet 0,35 | no |
| palos-verdes-1965 | omisión | MEDIA: el chico contestó que no podía estimar la velocidad y que la cabeza de un fósforo tapaba «The whole object» (pp. 9-10) | no |
| palos-verdes-1965 | cifra/hora | BAJA: la línea del saludo de la carta de Quintanilla está tachada, no ausente | no |
| palos-verdes-1965 | atribución | BAJA: «se consultó a un hombre» está en pasiva; no dice quién llamó ni cómo | no |
| palos-verdes-1965 | cifra/hora | BAJA: el literal es «Traviling back and forth» | no |
| palos-verdes-1965 | lectura | BAJA: el resumen hablaba de «la nota» y de «esa hora» sin presentarlas | no |
| palos-verdes-1965 | cifra/hora | BAJA: posición de la nota mecanografiada en la tarjeta | no |
| palos-verdes-1965 | atribución | BAJA: el extracto lo remite la oficina administrativa a nombre del teniente Ruane | no |
| palos-verdes-1965 | atribución | BAJA: el parte dice «round object, red, white and blue flashing lights», no «luz redonda» | no |
| palos-verdes-1965 | léxico/voz | BAJA: el título no decía lo mismo en ES y EN | no |
| palos-verdes-1965 | cifra/hora | BAJA: la tarjeta dice «Civilians», no «fuente civil» | no |
| palos-verdes-1965 | lectura | ES 6/10 (lector ciego). Corregido: la tarjeta en el resumen sin presentar, cuentas de husos horarios, el hombre consultado sin presentar, la nota del formulario sin situar, referente de «la nota», recuento de páginas. Sin tocar: repeticiones; contradicciones de la fuente ya declaradas | no |
| abingdon-1957 | omisión | MEDIA: la nota del analista junto a los croquis tiene una palabra añadida encima de «Definitely same object» que parece «not»; la ficha citaba solo «all 3 diff». El verificador lo leyó «not» con seguridad y el redactor no: van las dos cosas | no |
| abingdon-1957 | cifra/hora | MEDIA: el avión iluminado por el sol a más de 6.000 m solo vale para las 17:35; cinco minutos después hacían falta unos 12.000 m | no |
| abingdon-1957 | atribución | MEDIA: Cooms no negó que el objeto fuera una estela: dijo que su cola no se parecía a una (p. 6) | no |
| abingdon-1957 | omisión | BAJA: Cooms no dio rumbo y el analista lo anotó al margen | no |
| abingdon-1957 | omisión | BAJA: la forma de rombo de Mast está también en el texto mecanografiado (p. 8) | no |
| abingdon-1957 | omisión | BAJA: Booth sacó a su esposa y, con probabilidad, a un hijo (p. 6); a evidence | no |
| abingdon-1957 | omisión | BAJA: Booth dice que el objeto «seemed to maintain its position» mientras bajaba | no |
| abingdon-1957 | cifra/hora | BAJA: la tarjeta dice «Often considerable traffic», no «mucho tráfico» | no |
| abingdon-1957 | cifra/hora | BAJA: la nota de la p. 2 dice «Airline/airports» | no |
| abingdon-1957 | lectura | EN 6/10 (lector ciego). Corregido: rumbo, recuento de testigos de la casa de Cooms, testigo tachado, 17:30 frente a 17:35, la comprobación imposible del Sputnik 1. Sin tocar: duraciones de la fuente, siglas y repeticiones | no |
| abingdon-1957 | atribución | MEDIA (cotejo con D204): la ficha decía que cada testigo dibujó su croquis; el informe solo dice «was discribed and illustrated as follows» (p. 9) | no |
| abingdon-1957 | omisión | MEDIA (Blue Book): la tabla del analista pone «NE» junto a Booth, contra su entrevista (noroeste), y resume «N-NE» | no |
| abingdon-1957 | omisión | MEDIA (Blue Book): faltaba la nota a lápiz junto al rumbo de Cooms, que parece decir «Disappeared to the N, E…» | no |
| abingdon-1957 | proceso | MEDIA: el classBasis apoyaba el rumbo de Mast en un cálculo propio cuando el informe dice «which would be a Northerly direction» (p. 8) | no |
| abingdon-1957 | atribución | BAJA: las alturas de 6.000 y 12.000 m no decían que salen de la hora y la posición | no |
| abingdon-1957 | lectura | BAJA: la descripción del visor de Blue Book situaba las notas «Dusk» y «Clues» junto a Cooms; están junto a Booth | no |
| abingdon-1957 | lectura | ES 7/10, EN 6,5/10 (lector ciego, tras el cotejo con D204). Corregido: «según un cálculo hecho para este caso» ×3, la defensa de 17:30/17:35, «apunta hacia el mismo lado», jerga de elementos orbitales, «la señorita», St. Paul sin situar. Sin tocar: la cadena CIC→OSI→Langley | no |
| white-sands-1957 | atribución | ALTA: el mensaje del ATIC del 10 nov no propone la Luna para la segunda patrulla: repite por teléfono los datos del escuadrón con las patrullas numeradas al revés (pp. 19 y 30); y los soldados vieron la Luna a la vez que la luz (p. 6) | no |
| white-sands-1957 | clasificación | ALTA: segundo paso con otro agente: la Luna cubre solo la primera luz; la segunda queda sin propuesta (Venus refutada) y su masa va a lo ordinario por tasa base: mundano 0,68, indet 0,21, probability 25 | no |
| white-sands-1957 | atribución | MEDIA: Barlow miraba hacia la zona de impacto oeste, que no contradice a Venus; la refutación es por la hora | no |
| white-sands-1957 | atribución | MEDIA: los datos de Venus y de la puesta de la Luna salen de registros meteorológicos, no de LaPaz (p. 8) | no |
| white-sands-1957 | omisión | MEDIA: ningún testigo da la dirección de la primera luz; el «west» de la tarjeta sale del azimut de la Luna, así que usarlo como corroboración es circular | no |
| white-sands-1957 | omisión | MEDIA: la luz de la segunda patrulla «appeared blurred and fuzzy» (pp. 6, 14) | no |
| white-sands-1957 | cifra/hora | BAJA: el índice dice «DR. MENSEL'S EVALUATION» y la página impresa da la Luna «roughly half full» (estaba al 84 %) | no |
| white-sands-1957 | léxico/voz | BAJA: muletilla «es decir» | sí |
| white-sands-1957 | cifra/hora | BAJA: «la siguieron» por «viewed»; las estrellas visibles en el télex frente a «no stars» de Toy; Barlow la vio varias veces; el ATIC evaluó a Stokes «UNRELIABLE» | no |
| white-sands-1957 | lectura | ES 6/10 (lector ciego). Corregido: «hacia la puerta sur», «esa misma noche» para la patrulla de la tarde, el párrafo del ATIC, el relato «idéntico» frente a declaraciones juradas distintas, Sirio. Sin tocar: códigos de archivo y repeticiones | no |
| kearney-schmidt-1957 | omisión | MEDIA: el mismo legajo trae el veredicto de engaño («The incident was adjudged a Hoax», p. 45; «obviously a "hoax"», p. 17); el classBasis solo daba la alucinación | no |
| kearney-schmidt-1957 | omisión | MEDIA: el jefe de policía dijo ver también las marcas de las patas (télex de la OSI del 7 nov, p. 22) | no |
| kearney-schmidt-1957 | atribución | MEDIA: fue el fiscal del condado quien dijo que la lata del maletero estaba «partly filled», no «a medio llenar» (p. 50) | no |
| kearney-schmidt-1957 | léxico/voz | BAJA: fórmula vacía sobre la salud mental; el diagnóstico está tachado y la prensa citó a los psiquiatras | no |
| kearney-schmidt-1957 | cifra/hora | BAJA: el rotor se cambió diez días antes según el informe y «day before» según el mensaje del ATIC | no |
| kearney-schmidt-1957 | lectura | EN 8/10 (lector ciego). Corregido: medidas del casco, recuento de motivos, el verbo borroso, dirección del argumento, la lata «partly full». Sin tocar: la condena sin fecha (ya declarada) y repeticiones | no |
| kearney-schmidt-1957 | cifra/hora | BAJA (cotejo con D192): «el resumen de la primera página» ya no casa con el visor oficial, que abre con dos hojas de trámite; es la primera página del informe | no |
| kearney-schmidt-1957 | léxico/voz | BAJA: la cita literal reproduce la errata «definitley» sin marcarla; se añade [sic] | no |
| sunchubamba-cajamarca-1957 | clasificación | ALTA: tier S → A: teodolito de una empresa privada y operador con el nombre tachado en Blue Book (precisión 6); la capa de texto de PURSUE D202 lo nombra (John F. Withrow) y apunta a la Sra. Hildebrand como testigo del 7 nov, pero solo por OCR; decisión del orquestador, conservadora | no |
| sunchubamba-cajamarca-1957 | atribución | ALTA: la reserva sobre la dirección es del 28 oct y de las 12:51 del 29; a las 13:39 da «moving slowly to approximately 300°-310°» (BB p. 3) | no |
| sunchubamba-cajamarca-1957 | atribución | MEDIA: «un movimiento hacia el noroeste que las tablas no muestran» no lo dice ninguna fuente, y las tablas no lo contradicen | no |
| sunchubamba-cajamarca-1957 | atribución | MEDIA: el 28 oct ya usó el teodolito Zeiss; «esta vez» sugería otro instrumento | no |
| sunchubamba-cajamarca-1957 | cifra/hora | MEDIA: a las 17:39 GMT la Luna estaba unos 3° más baja de lo medido; la conversión UTC−5 se sostiene | no |
| sunchubamba-cajamarca-1957 | cifra/hora | BAJA: Venus se ponía algo más de tres horas después del Sol, no tres y media | no |
| sunchubamba-cajamarca-1957 | cifra/hora | BAJA: las coordenadas sitúan el observatorio a unos 34 km de Cajamarca, no a 35 millas | no |
| sunchubamba-cajamarca-1957 | cifra/hora | BAJA: el telegrama de Andahuaylas es del 29 oct y el expediente trae solo la primera hoja del IR-350-57 | no |
| sunchubamba-cajamarca-1957 | atribución | BAJA: «durante nuestra estancia», sin decir cuántos días | no |
| sunchubamba-cajamarca-1957 | omisión | MEDIA: la ficha decía que no se podía saber si el observador era Schnell; la capa de texto de la copia de PURSUE lo nombra (Withrow): se dice, con la reserva de que no se cotejó sobre la imagen | no |
| sunchubamba-cajamarca-1957 | lectura | ES 7,5/10 (lector ciego). Corregido: frase del 28 oct, frase de la Luna y la hora GMT, «minuto a minuto» frente a 48 + 10 lecturas, jerga «capa de texto», el día equivocado del memorando. Sin tocar: códigos y repeticiones | no |
| sunchubamba-cajamarca-1957 | atribución | MEDIA (cotejo con D202): la ficha daba por hecho que Withrow «no es» el Schnell de Deffebach; D202 atribuye las observaciones a «qualified weather observers» (p. 4) y D200 dice que Schnell dirigía una estación en la zona (p. 3): no se puede cerrar | no |
| sunchubamba-cajamarca-1957 | proceso | BAJA: dos documentos del visor sin `license` | no |
| aawsap-skinwalker-2008 | cifra/hora | ALTA (documentos de la entrega 08): D188 no da por positivas «todas las reseñas de los 26»: solo se reseñaron 13 (p. 1, «highlighted… are the ones that were reviewed») | no |
| aawsap-skinwalker-2008 | atribución | MEDIA: D185 no es una respuesta de la DIA a Reid, sino un dictamen para la oficina de Programas Especiales del subsecretario de Inteligencia | no |
| aawsap-skinwalker-2008 | atribución | MEDIA: en la carta de Reid (D183), la «protección extraordinaria» la requerirían los avances futuros, no los hallazgos | no |
| aawsap-skinwalker-2008 | ausencia | MEDIA: «la diferencia no cambió el resultado» no lo dice ninguna fuente; se quita | no |
| aawsap-skinwalker-2008 | cifra/hora | MEDIA (perfil reid): el dinero llegó en la ley suplementaria del año fiscal 2008 a propuesta de Reid e Inouye (D186), no en 2007 con Stevens | no |
| washington-dc-1952 | omisión | MEDIA: la descripción de D026 omitía que Tauss veía probable que también los menos de 100 sin explicar se explicaran con información completa | no |
| aawsap-skinwalker-2008 | atribución | BAJA: tres matices de D186 y D188 (Burgess «sugirió», D188 sin firma y «apparently», nada marca D186 como «final») | no |
| aawsap-skinwalker-2008 | lectura | MEDIA (D172, informe de diez meses de BAASS): «cada una con otra forma»; los seis vieron cuatro formas: 2 rectángulos, 2 círculos, un óvalo y un rombo (p. 161) | no |
| aawsap-skinwalker-2008 | omisión | MEDIA (D172): faltaba la explicación ordinaria del propio parte, un visor nocturno grande en trípode, probada y juzgada improbable (pp. 160–161) | no |
| aawsap-skinwalker-2008 | lectura | MEDIA (D172): la descripción del documento repetía el error de las formas | no |
| aawsap-skinwalker-2008 | atribución | BAJA (D172): las huellas «de intrusos» se daban como hecho; el informe lo infiere («leading us to believe», «likely», p. 161) | no |
| aawsap-skinwalker-2008 | léxico/voz | BAJA (D172): el ES perdía «a tiempo completo» frente al EN, y la comparación con Bigelow lo necesita (p. 4) | no |
| aawsap-skinwalker-2008 | atribución | MEDIA (D172, pp. 488–490, 22 nov): «según fuentes que no nombra»; es el propio informe el que afirma que EE. UU. guarda el material y dice que lo saben contactos suyos | no |
| aawsap-skinwalker-2008 | omisión | MEDIA (D172, p. 490): la búsqueda de tejido «EBE» era condicional («under the hypothesis that biological material… has been recovered») y se daba como objetivo sin condición | no |
| aawsap-skinwalker-2008 | cifra/hora | BAJA (D171 frente a D172, p. 3): los planos de la bóveda en junio según D171 y en mayo según D172; se escriben las dos | no |
| aawsap-skinwalker-2008 | omisión | BAJA: las pp. 488–490 no se citaban y la nota decía que el extracto traía todas las páginas citadas | no |
| ube-f86d-1956 | cifra/hora | BAJA: D198 escribe «ZZONJAIN (Phonetic)» y el vacío se forma en parte de la superficie | no |
| detroit-dome-object-1958 | atribución | BAJA: en D197 el Mando de Defensa Aérea es el origen, no el destinatario; la regla de testimonio único no está en el documento | no |
| tremonton-film-1952 | cifra/hora | BAJA: D025 sí lleva «1952» escrito a mano en las pp. 1 y 11 | no |
| levelland-1957 | atribución | ALTA (documento D191 de la entrega 08): el informe de campo no deja el caso sin causa: baraja cuatro causas convencionales (fuego de San Telmo, rayo en bola con nubes nimbo, gas quemado reflejado, combinación) y lo remite «unresolved» por falta de conocimiento de esos fenómenos (p. 19); el caso del sargento va «as a possible explanation» | no |
| levelland-1957 | cifra/hora | MEDIA: el sargento da 02/2335 en el formulario y 2350–2355 en su declaración, con relámpagos cerca de Anton (pp. 11-12) | no |
| levelland-1957 | atribución | MEDIA: la Parte Tres vio «just a streak of light one time», no una luz oval que iluminó el pavimento; el verificador la identifica con el sheriff Clem por inferencia, y no se publica | no |
| levelland-1957 | omisión | MEDIA: los otros testigos de la prensa no se encontraron (p. 17); el investigador entrevistó a seis | no |
| levelland-1957 | cifra/hora | MEDIA: del 4 al 6 nov es la fecha de recogida de la cabecera, no la duración de la investigación | no |
| levelland-1957 | omisión | MEDIA: Saucedo se dijo barbero y al principio lo tomó por un rayo; motivos del «cannot be relied upon» (p. 19) | no |
| levelland-1957 | omisión | BAJA: Underwood (profesor de Matemáticas y Astronomía) admitió que un rayo podía parar un auto; los globos «not likely to be in the area»; cielo cubierto e inversión | no |
| levelland-1957 | cifra/hora | BAJA: seis relatos y cinco declaraciones firmadas | no |
| levelland-1957 | omisión | MEDIA: la prosa no decía que el informe final de la unidad remitió el caso sin resolver tras barajar causas convencionales; añadido al párrafo de Barth | no |
| orogrande-stokes-1957 | clasificación | ALTA: la clase «natural/óptico» descansaba solo en la conclusión del oficial de D194, legible solo en el OCR; por la regla del dueño no decide la clase: pasa a sin_propuesta (mundano 0,72, indet 0,18, probability 23) con la tasa base de la AARO | no |
| orogrande-stokes-1957 | omisión | MEDIA: Stokes dijo que él y otros científicos tenían su propia teoría, que no explicó, y que el objeto «had nothing to do with missile work» (teletipo, p. 33) | no |
| orogrande-stokes-1957 | atribución | MEDIA: el télex dice «AF investigators», sin identificarlos con el 1006.º AISS | no |
| orogrande-stokes-1957 | atribución | MEDIA: el OCR no rebaja los diez autos de la prensa: habla de un primer auto y de dos conductores con los que habló | no |
| orogrande-stokes-1957 | atribución | BAJA: retractación en pasiva y sin decir ante quién; las patrullas de White Sands son del mensaje del 10, no del 8; la cifra de 500 pies es de Stokes; «under examination» ambiguo | no |
| orogrande-stokes-1957 | cifra/hora | BAJA: el teletipo y el despacho de UP son del mismo día; los diez autos están en la p. 25, el Daily News dice «several other cars» | no |
| orogrande-stokes-1957 | ausencia | BAJA: «no hay otra copia en Blue Book» pasa a forma impersonal | sí |
| orogrande-stokes-1957 | léxico/voz | BAJA: «diligent» suelto en la prosa en español | sí |
| orogrande-stokes-1957 | omisión | BAJA: el OCR dice que nadie más informó de un avistamiento así | no |
| orogrande-stokes-1957 | lectura | ES 7/10 (lector ciego). Corregido: fecha del mensaje del ATIC, dirección del objeto, «cuando volvió al auto», distancias y alturas sin unidad (informe: 3 a 5 millas del primer auto), sujeto de Kearney, Orogrande sin situar, «único testigo identificado», quién retiró lo de la quemadura. Sin tocar: repeticiones; edad y número de autos de las fuentes | no |
| orogrande-stokes-1957 | lectura | MEDIA (cotejo con el escaneo de D194): la emisora de El Paso no «se oía mal»; el informe dice «gives good reception in a rather spotty area» (p. 2) | no |
| orogrande-stokes-1957 | atribución | MEDIA (D194): el informe no da los nombres de los dos conductores; los anotó Stokes y no se los encontró (p. 3) | no |
| orogrande-stokes-1957 | omisión | BAJA (D194): faltaba que Stokes lo describió «sharply outlined», sin cambiar de forma ni parpadear (p. 3), que pesa contra el fenómeno óptico | no |
| orogrande-stokes-1957 | cifra/hora | BAJA (D194): «capa alta que cubría casi todo el cielo» exageraba el «broken high overcast» (p. 3) | no |
| orogrande-stokes-1957 | atribución | BAJA (mensaje del ATIC, 10 nov 1957): la fuente del camión parado de Kearney no es «un granjero» sino «another source in area» | no |
| orogrande-stokes-1957 | lectura | ES 6/10, EN 7/10 (lector ciego, tras el cotejo con D194). Corregido: la radio «se oía bien… varios puntos sin señal», Kearney sin situar, párrafo de recapitulación, ATIC definido dos veces, la hora al principio. Sin tocar: siglas de la unidad y del informe | no |
| white-sands-1957 | cifra/hora | BAJA (hallado al verificar orogrande-stokes-1957): la p. 3 del informe FY2024 de la AARO dice «prosaic objects», no «conventional objects»; la cita del classBasis no era literal. También en palos-verdes-1965 | no |
| kirtland-afb-1957 | cifra/hora | ALTA (documento D195 de la entrega 08, leído por su texto digital): la fecha «8 Nov 57» está en la cabecera revuelta y no se sabe a qué campo pertenece; D195 puede ser la carta del 8 nov o el informe del 13 que cita McDonald. Se quita la fecha y se devuelve a McDonald su «carta» | no |
| kirtland-afb-1957 | atribución | MEDIA: D195 cita el radar «N-16 Surface» de la estación de Kirtland, no la unidad de aproximación de la CAA; «la misma declaración» pasa a «una declaración parecida» | no |
| kirtland-afb-1957 | omisión | BAJA: McDonald dice que Shere no consultó al personal de radar y D195 sí registra una consulta; y la meteorología de D195 difiere del techo alto de Condon. Sin tocar en la prosa | no |
| kirtland-afb-1957 | atribución | BAJA: solo los puntos b y c de la cita de McDonald son legibles en D195 | no |
| kirtland-afb-1957 | léxico/voz | BAJA: comillas simples en el name_en de la fuente | no |
| kirtland-afb-1957 | lectura | MEDIA (cotejo con D195): el informe de 1957 cuenta la llamada al radar tras el primer avistamiento, sin hora; «al principio» y «la diferencia decide qué siguió el radar» exageraban el contraste con McDonald | no |
| kirtland-afb-1957 | omisión | MEDIA (McDonald 1969): la ficha decía que la parada no consta en 1957, pero McDonald escribe que el interrogatorio de 1957 la hacía durar «rather more than a minute» | no |
| kirtland-afb-1957 | atribución | MEDIA: el informe del 13 nov no es «la versión más cercana al suceso»; el télex del 6 y el mensaje de la 34.ª División del 8 son anteriores | no |
| kirtland-afb-1957 | atribución | MEDIA (McDonald 1969): quien había muerto era la persona que Kaser «thought was actually on the CPN-18», y el informe de 1957 sí recoge un eco | no |
| kirtland-afb-1957 | atribución | BAJA: Condon no nombra el radar de aproximación de la CAA | no |
| kirtland-afb-1957 | atribución | BAJA: la altura del búnker (15–20 pies) es estimación de McDonald por sus fotos aéreas, no de la FAA | no |
| kirtland-afb-1957 | léxico/voz | BAJA: «Drumhead» y «Área D» parecían dos lugares; McDonald los identifica («Area D (Drumhead Area…)») | no |

**Lectura (18 nov 2026, tras la sexta ficha):** de 42 filas, `caso:check` habría marcado 4 (ninguna de Puddy; sus avisos eran falsos positivos) y 2 más con la regla ampliada. Las categorías **atribución, omisión, cifra/hora y ausencia** aparecieron en las cinco últimas fichas (Moody a Puddy): el paso 0.5 y el autochequeo **no las redujeron**. El léxico (3 de 5) sí era mecánico y pasó a E62. Puddy es una ficha más difícil que las anteriores (tres episodios, manuscritos de la RAAF, tres versiones de los investigadores), así que no es un experimento limpio: la comparación solo valdrá con tres fichas más.

**Predicciones del redactor antes del verificador** (guardadas antes del informe): acertó dónde estaba el riesgo en atribución (Magee frente a Basterfield), en la omisión de Cox y Beale y en la hora de las 21:15; falló en las tres frases de ausencia que marcó (el verificador las halló correctas: «la evaluación no responde», «nadie entrevistó al hombre de la vaca») y no vio tres hallazgos graves: las tres fechas del segundo suceso, el «descartó» y el recuento de testigos. Saber dónde está el riesgo no basta para hallar el error.

**Auditoría de prosa de las seis (18 nov 2026, `/auditar-prosa`):** con el verificador en verde, cuatro lectores Opus sin fuentes y un editor no aprobaron ninguna: cuatro a reescribir (Puddy, Cergy, Adamski, Moody) y dos a retocar. Personas sin presentar en las seis y recuentos que no cuadran en cinco. El verificador no tenía por qué verlo: no son errores de hecho. Por eso el paso 5d de `/nuevo-caso` pone la prueba del lector antes de fusionar.
| sts115-objeto-2006 | omisión | MEDIA: el informe final habla también de restos que se alejaban tras la prueba de mandos (p. 16) | no |
| sts115-objeto-2006 | privacidad | ALTA: el PDF recortado conservaba ocultas las páginas quitadas, con teléfonos de personal; sustituido antes de publicar | no |
| sts115-objeto-2006 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| aa2292-nuevo-mexico-2021 | cifra/hora | MEDIA: el avión más cercano estaba a 31 km en la llamada y a 15 un minuto después | no |
| aa2292-nuevo-mexico-2021 | omisión | MEDIA: Mick West miró otros dos aviones además del Learjet | no |
| aa2292-nuevo-mexico-2021 | privacidad | ALTA: los PDF de la FAA y el FBI conservaban ocultas las cartas con la dirección del solicitante; sustituidos antes de publicar | no |
| aa2292-nuevo-mexico-2021 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| muddy-river-1639 | atribución | MEDIA: Savage habla de quienes contaron y oyeron el relato, no de los testigos (1825, pp. 290-291) | no |
| muddy-river-1639 | omisión | MEDIA: Savage da crédito al relato | no |
| muddy-river-1639 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| palermo-ricco-1880 | atribución | MEDIA: Riccò no nombra a Bonilla (L'Astronomie, 1887, p. 66) | no |
| palermo-ricco-1880 | cifra/hora | MEDIA: el ejemplo del «ave de medio metro» contradecía la identificación como grullas | no |
| palermo-ricco-1880 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| greenwich-haz-1882 | clasificación | ALTA: tier S a A: dos lecturas a ojo de espectroscopio, sin registro conservado (precedentes: ladakh-itbp-2012, nicosia-1965) | no |
| greenwich-haz-1882 | omisión | ALTA: Flinders Petrie y otros lectores de Nature lo tenían por un meteoro (21 dic 1882, p. 173) | no |
| greenwich-haz-1882 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| gran-meteoro-1783 | atribución | MEDIA: casi todas las alturas que usó Blagden eran estimaciones a ojo (pp. 210-213) | no |
| gran-meteoro-1783 | cifra/hora | MEDIA: la Luna roja en Bruselas fue contraste de color, no intensidad (p. 208) | no |
| gran-meteoro-1783 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| moha-moha-1890 | omisión | ALTA: había dos niñas y un joven con la testigo (Saville-Kent, p. 326) | no |
| moha-moha-1890 | omisión | MEDIA: hipótesis de 1891 del editor y «dangerous turtle», nombre que apoya la tortuga (France, 2017) | no |
| moha-moha-1890 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| silver-lake-serpiente-1855 | atribución | MEDIA: solo dos de los cuatro jóvenes vieron el arco (Roberts, pp. 188-189) | no |
| silver-lake-serpiente-1855 | omisión | MEDIA: faltaba en la clase lo que pesa contra los animales corrientes: cercanía y luz de día | no |
| silver-lake-serpiente-1855 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| furia-infernal-linneo-1728 | atribución | ALTA: cita latina mal leída por el OCR, «maturae» por «naturae» (Rudolphi, p. 171) | no |
| furia-infernal-linneo-1728 | omisión | MEDIA: Solander dice que se extrajo gran parte del gusano; Gilibert afirmó haber hallado otro | no |
| furia-infernal-linneo-1728 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| megalonyx-jefferson-1797 | omisión | MEDIA: parte de los huesos los aportó un visitante de la cueva (Jefferson, p. 247) | no |
| megalonyx-jefferson-1797 | atribución | MEDIA: «casi con seguridad» no lo dice la fuente sobre la cueva Haynes (Babcock, 2024) | no |
| megalonyx-jefferson-1797 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| atsavan-1991 | atribución | MEDIA: el papel habla de «testigos», no de vecinos; la agencia de origen no consta como armenia; el título prudente es del mensaje, no de Interfax | no |
| atsavan-1991 | clasificación | MEDIA: el classBasis decía más que su fuente; ahora cita lo que dijo Tretiak en 1990 | no |
| atsavan-1991 | ausencia | BAJA: «todo lo que se sabe cabe en dos párrafos» pasa a «el único registro conocido» | no |
| atsavan-1991 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| mary-1990 | atribución | ALTA: Lebedev no presentó el traslado al Ártico como un misterio; son versiones posteriores las que lo unen a la destitución | no |
| mary-1990 | cifra/hora | MEDIA: la biografía de Kurkchi se contradice sobre dónde sirvió entre 1984 y 1987 | no |
| mary-1990 | atribución | MEDIA: la identidad del coronel se deduce de tres coincidencias, no la afirma ninguna fuente | no |
| mary-1990 | omisión | MEDIA: el teniente coronel no pudo confirmar ni desmentir el artículo; lo que matizan Holm y el veterano sobre la unidad | no |
| mary-1990 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| shaitan-mazar-1991 | omisión | MEDIA: el hijo de Svechkov dio a entender que hubo dos expediciones a sitios distintos; Subbotin discrepaba de quienes hablaban de invención | no |
| shaitan-mazar-1991 | cifra/hora | MEDIA: hora del radar y altura del lugar varían según la versión | no |
| shaitan-mazar-1991 | atribución | MEDIA: el papel de Bogatov, de Svechkov y de la mujer que acompañó a Bachurin | no |
| shaitan-mazar-1991 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| balakan-kaptar-1959 | omisión | ALTA: hay una tercera versión de Porshnev (revista Prostor, 1968) con fecha y disparo; Koffmann estaba apostada cerca | no |
| balakan-kaptar-1959 | omisión | ALTA: el profesor Vitt opinó que el nudo de la crin lo ató una persona; Koffmann anotó que ya no quedaban hienas | no |
| balakan-kaptar-1959 | ausencia | MEDIA: «no hubo sangre ni huellas»: las versiones solo no lo mencionan | no |
| balakan-kaptar-1959 | cifra/hora | BAJA: la luna salió poco después de la puesta del sol, no antes | no |
| balakan-kaptar-1959 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| pamir-hombre-nieves-1957 | atribución | MEDIA: los tres meses en el valle, el oso y el nombre «Ivanov» vienen de un relato de 2012, no del informe | no |
| pamir-hombre-nieves-1957 | atribución | MEDIA: la cita de Nesmeyánov quitaba «en esta etapa» | no |
| pamir-hombre-nieves-1957 | omisión | MEDIA: Pronin sí describió el lugar con detalle; llegaron declaraciones en contra que Porshnev no consideró prueba | no |
| pamir-hombre-nieves-1957 | cifra/hora | BAJA: la comisión tuvo tres vicepresidentes | no |
| pamir-hombre-nieves-1957 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| barein-1979 | cifra/hora | MEDIA: la hora del lanzamiento era la de la separación; son las 11:10 GMT según la tabla de lanzamientos del GCAT | no |
| barein-1979 | cifra/hora | MEDIA: el objeto se ve unos cinco minutos desde un lugar; el plano de la órbita pasa a las 23:30 | no |
| barein-1979 | atribución | MEDIA: «pareció detenerse»; la prensa de 2017 no da hora | no |
| barein-1979 | ausencia | MEDIA: los informes de las comisiones no se conocen, que no es lo mismo que no existir | no |
| barein-1979 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| catar-1988 | atribución | ALTA: uno de los dos «profesores de la universidad» era maestro de ley islámica en la enseñanza pública | no |
| catar-1988 | atribución | ALTA: ninguna fuente contiene la supuesta confusión de fechas de una versión francesa | no |
| catar-1988 | cifra/hora | MEDIA: las llamadas fueron el lunes 8; lo visto, el domingo 7 | no |
| catar-1988 | ausencia | MEDIA: «Al Raya» no se pudo consultar; las ausencias van en forma impersonal | no |
| catar-1988 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| dubai-1978 | omisión | MEDIA: en 1989 la policía no confirmó ni negó la persecución | no |
| dubai-1978 | atribución | MEDIA: según las versiones, el fotógrafo quería retratar las luces de la fiesta | no |
| dubai-1978 | ausencia | MEDIA: el parte policial y el análisis de la foto no se conocen, sin afirmar que falten | no |
| dubai-1978 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| jafr-al-ghad-2010 | atribución | ALTA: el pánico lo afirman los funcionarios citados por la AP, no la agencia | no |
| jafr-al-ghad-2010 | ausencia | MEDIA: «nadie vio nada» pasa a forma impersonal; no consta cuántos alumnos faltaron | no |
| jafr-al-ghad-2010 | atribución | MEDIA: un solo bloguero, y su frase era condicional | no |
| jafr-al-ghad-2010 | cifra/hora | BAJA: la nota original no da la hora del aterrizaje | no |
| jafr-al-ghad-2010 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| singapur-bennet-1956 | atribución | ALTA: las frases de Bennet vienen de dos resúmenes de 1956; el original del Straits Times no se ha consultado | no |
| singapur-bennet-1956 | atribución | ALTA: una revista dice que se publicaron «las fotos» y la otra que una sola | no |
| singapur-bennet-1956 | omisión | MEDIA: las tres descripciones de la foto no coinciden | no |
| singapur-bennet-1956 | cifra/hora | MEDIA: el punto del mapa caía unos 720 m al sur del barrio | no |
| singapur-bennet-1956 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |

## Revisión de las fichas 547–556 (19 nov 2026, decisión del dueño)

Regla: solo cambia lo que se repite en al menos 3 de las 10 fichas. Notas de los lectores Opus: entre 6 y 7 en todas (media 6,7).

- **Adoptado · inventarios y cálculos en prosa** (`/redaccion` §3.11): los lectores perdieron el interés en cadenas de reenvíos, sellos y coordenadas en seis fichas (549, 550, 551, 553, 554, 556).
- **Adoptado · «un cálculo hecho para este caso»** (`/redaccion` §7): cinco fichas con lectores que preguntaron quién hizo el cálculo (549, 551, 552, 554, 556). Era la propuesta en espera desde la 545.
- **Adoptado · difusión sin fuente** (`caso:check`, aviso «difusión»): «la versión que más circula», «apenas circula», en 548, 549, 550 y 555. En el corpus el patrón salta en 3 fichas anteriores (chulucanas-2001, hangzhou-2010, pretoria-mamelodi-1996), que quedan para revisar contra su fuente.
- **Adoptado · encargo sin datos del OCR** (`/nuevo-caso`): 550, 551, 555 y 556.
- **Archivado · fuente leída por resumen automático**: no se repitió desde la 545.
- **En espera · filtro de casos virales en `/proximo-caso`**: las 10 fichas fueron de Blue Book; se mide en la próxima que salga de un viral.
- **Sin umbral · parches que empeoran la redacción**: 553 (parche del verificador) y 556 (reescritura del orquestador). Dos de diez; se sigue anotando.

## Deuda detectada por el PoC (sin tocar)

`npm run caso:check -- --all` sobre el corpus de 433 fichas (18 nov 2026): léxico de España en 58 pares ficha-palabra (`coche` en 42, `rueda de prensa` en 10, `móviles` en 4, `aparcado` en 2); medido de nuevo por apariciones fuera de comillas son 128 en 50 fichas, y `móvil` da falsos positivos («piezas móviles», «blancos móviles» de un radar), afirmaciones de ausencia en 262 frases, párrafos de 880 a 900 caracteres en 70 y cifras de tres o más dígitos que no coinciden entre ES y EN en 107. Los números de ausencia y de cifras incluyen mucho ruido (frases que cuentan lo que dice una fuente): no son deuda hasta revisarlos. El léxico sí es deuda real, porque la guía `/redaccion` lo prohíbe.
| iss-bola-de-fuego-africa-2026 | cifra/hora | MEDIA (GCAT S68838, ODate 2026 Apr 27): la órbita de 157–169 km es la del día de la caída, no la de inserción (184×217 en launch.tsv); «quedó en una órbita muy baja» pasa a «el 27 su órbita iba ya de 157 a 169 km» | no |
| iss-bola-de-fuego-africa-2026 | cifra/hora | MEDIA (EOL ISS074-E-540224, «Time taken 22:41:18 GMT»): la 540214 no es la última foto publicada; pasa a «la foto principal del artículo del Earth Observatory» | no |
| iss-bola-de-fuego-africa-2026 | omisión | BAJA (Earth Observatory, créditos: «lens artifacts have been removed»): las descripciones de los visuales omitían que la NASA quitó artefactos de la lente | no |
| iss-bola-de-fuego-africa-2026 | cifra/hora | BAJA: «30 a 40 segundos» copiaba el pie del EO, pero las horas impresas del tríptico (22:39:47, 22:40:28, 22:40:57) dan 41 y 29 s; pasa a «en 70 segundos» | no |
| iss-bola-de-fuego-africa-2026 | atribución | BAJA (EO: «docked safely on April 27 as planned»): la ficha atribuía a la NASA un motivo para la fecha del acoplamiento que la NASA no da | no |
| iss-bola-de-fuego-africa-2026 | atribución | BAJA: «brilló 68 segundos sobre Melbourne» decía más que la ficha enlazada (dos cámaras de la DFN la siguieron 68 s) | no |
| iss-bola-de-fuego-africa-2026 | omisión | BAJA (Live Science: «more likely to be the Soyuz rocket»): la nota no decía que Live Science atribuye a la NASA una preferencia que el EO no expresa | no |
| iss-bola-de-fuego-africa-2026 | omisión | BAJA (EOL 540224, 22:41:18 GMT, 15,0 N 4,7 E): faltaba en `evidence` la hora de la foto acreditada a Williams | no |
| iss-bola-de-fuego-africa-2026 | léxico/voz | BAJA: la nota de la fuente de X sugería que la publicación de X y la de Instagram eran la misma | no |
| iss-bola-de-fuego-africa-2026 | lectura | lector ciego ES (Opus, nota 6,5): releyó cuatro frases y se corrigieron (las dos horas finales de la serie, 22:41:16 frente a 22:41:31, sin situar; «la órbita iba de 157 a 169 km»; «la del lanzamiento hacia ella»; «deja el límite de una buena foto a la vista»). Anotados sin tocar: repeticiones entre la entrada y el relato, y el párrafo del lanzamiento como bajón de interés | no |
| plesetsk-medusa-2026 | ausencia | ALTA (kirov-portal.ru, pie: «Фото:Алексея Сыкчина»): la ficha decía que el portal no daba el nombre del fotógrafo de Bobino; y «filmó» iba más allá de «Съёмка». Se quita la ausencia y el nombre va a `evidence` | no |
| plesetsk-medusa-2026 | omisión | MEDIA (AiF-Kazán): el artículo liga a Progress solo las luces de Kazán, Innópolis, Altái y Kazajistán, y las de Perm y los Urales a «Bion-M n.º 2»; «no dio con el cohete correcto» exageraba el error, probado solo para el 17 | no |
| plesetsk-medusa-2026 | atribución | MEDIA (RussianSpaceWeb: «Soon thereafter, authorities in the Tyumen Region…»): la zona de Uvat no estaba en los mismos avisos que Komi y el Pacífico | no |
| plesetsk-medusa-2026 | cifra/hora | MEDIA (ficha victoria-soyuz-reentrada-2023): la que cayó sobre Australia fue la tercera etapa (Blok-I), no «la etapa superior», que en esta ficha es la Fregat | no |
| plesetsk-medusa-2026 | omisión | BAJA (Defense Magazine): atribuye la explicación al Ministerio, cuyo comunicado no menciona las luces; va a la nota de la fuente | no |
| plesetsk-medusa-2026 | cifra/hora | BAJA (RussianSpaceWeb, pie: «last update: November 9, 2026»): la fuente se fechaba solo el 18 sep | no |
| plesetsk-medusa-2026 | atribución | BAJA (Gazeta Metro): el título citado era el `<title>` HTML y la identificación la toma de RBK y Fontanka | no |
| plesetsk-medusa-2026 | léxico/voz | BAJA: «Esa mañana» en `classBasis` no tenía fecha a la que remitir; pasa a «la mañana del 18 de septiembre» | no |
| plesetsk-medusa-2026 | lectura | lector ciego EN (Opus, nota 7): releyó la frase de Zak sobre el aviso de 24 horas (sintaxis rota) y vio contradicción entre «days earlier» y «24 hours before»; se corrigieron las dos. Anotados sin tocar: exceso de horas de publicación, repeticiones de la hora de McDowell y la duda de si el Sol ilumina el gas dos horas después del ocaso (el párrafo anterior lo explica) | no |
| uagadugu-1962 | atribución | MEDIA (mensaje Moon Dust, 1962-10-8726195 p. 2: «METAL PIECE THAT FELL… NIGHT OF 7-8 OCT 62, IVORY COAST IR 1497987»): no dice qué pieza, y IR 1497987 figura en las dos tarjetas; la ficha asignaba la fecha a la segunda pieza | no |
| uagadugu-1962 | omisión | MEDIA (tarjeta 8725974: «submitted for analysis»; Moon Dust: «REQUEST IMMED REPLY»): en diciembre al menos una pieza ya no estaba en manos voltenses, y «seguía pidiendo» no tiene apoyo | no |
| uagadugu-1962 | omisión | MEDIA (tarjetas 8725974 y 8726195, casillas 4 y 9: «Ground-Visual», «falling», «fell to ground»): la ficha no recogía la observación visual desde tierra | no |
| uagadugu-1962 | cifra/hora | MEDIA (GCAT, DDate): para una caída la noche del 7 al 8 solo cuentan las reentradas del 8 (FTV 1154 y restos de Kosmos 9); la etapa soviética S00270 cayó el 6 | no |
| uagadugu-1962 | atribución | BAJA (telegrama 115: «suggest explosion, have been subjected to intense heat and burning»): «quemadas como por una explosión» fundía dos observaciones | no |
| uagadugu-1962 | léxico/voz | BAJA: coma tras el año en fechas EN («October 5, 1962, and») | no |
| uagadugu-1962 | omisión | BAJA: la tarjeta y el mensaje dicen Uagadugú y el telegrama da coordenadas a unos 180 km; la ficha no lo comentaba | no |
| uagadugu-1962 | atribución | BAJA (tarjeta 1962-08-8716045): la línea de `docs/registros.md` fundía la casilla «Was Astronomical» con la nota manuscrita «meteorite»; se cita el comentario literal | no |
| uagadugu-1962 | lectura | lector ciego ES (Opus, nota 6): releyó «con ellas» (coordenadas), «la pieza que antes se había descrito» (el telegrama dice «Unit previously referred to», sin decir quién; se reescribió impersonal tras mirar la imagen), la frase larga del mensaje de diciembre y «las tarjetas resuelven la duda»; corregidas. Anotados sin tocar: la hora de las 3 p. m., los números IR y la densidad del final | no |
| lusaka-1960 | cifra/hora | MEDIA (nota DS-14 de Green, «June 7, 1960»): llegar a Blue Book tomó 18 días, no «casi un mes»; y la RRAF era la fuerza aérea de la Federación, no de una colonia | no |
| lusaka-1960 | cifra/hora | MEDIA (telegrama 335, «0355Z … 0358Z»; AMS, ≥11 km/s): un error de «un par de minutos» no basta; haría falta casi tres minutos | no |
| lusaka-1960 | atribución | MEDIA (AMS FAQ, respuesta a «Can a meteorite dropping fireball be observed all the way to impact»): los 15–20 km son de bólidos que dejan caer meteoritos, no de todos | no |
| lusaka-1960 | clasificación | BAJA: el `classBasis` usaba los «3 sec» de la tarjeta como apoyo sin decir que su origen se desconoce | no |
| lusaka-1960 | omisión | BAJA (carta del 16 jun, párr. 5: «If a more comprehensive study… is desirable, or required, it is suggested»): la petición de datos era condicional | no |
| lusaka-1960 | atribución | BAJA (hojas 4–5, «OFFICIAL FILE COPY»): Nicholas Post no firmó; su nombre va mecanografiado bajo «FOR THE COMMANDER» | no |
| lusaka-1960 | cifra/hora | BAJA (GCAT S00035 y S00034, S00037–42): la tercera etapa se separó el 15 de mayo, no el 18; las piezas del 18 reentraron entre sep 1960 y sep 1962 | no |
| lusaka-1960 | léxico/voz | BAJA: «el Pentágono lo había remitido a él» era ambiguo; el original es «The Pentagon has referred me to you» | no |
| lusaka-1960 | lectura | lector ciego ES (Opus, nota 7): no pudo situar las 5:55 locales frente a las 03:55 de Greenwich (el huso UTC+2 no tiene fuente primaria); se cambia por «poco antes del amanecer». Anotados sin tocar: la frase abstracta sobre las cifras del telegrama, «por el comandante» y el enlace a Karachi | no |
| zanderij-1962 | cifra/hora | BAJA (tarjeta, casilla 10: «Fast moving lighted object. Thought possibly satellite. No noise and no lights. First believed object to be a star. Object following a parabolic course. Not on airlane.»): son seis frases, no cinco | no |
| zanderij-1962 | léxico/voz | BAJA (carta, firma: «( sgt.1st.class NAFS )»): la cita llevaba espacios que el original no tiene | no |
| zanderij-1962 | cifra/hora | BAJA (GCAT): «unos 80 satélites y cuerpos de cohete, sin contar los fragmentos» dejaba fuera también 53 objetos tipo C (piezas desprendidas); se precisa el alcance | no |
| zanderij-1962 | léxico/voz | BAJA: la falta de duración se repetía en cuatro sitios; se quita una | no |
| zanderij-1962 | omisión | BAJA, rechazado por el orquestador: el verificador proponía glosar «PQ» con las letras militares de huso (P = UTC −3, Q = UTC −4), sin fuente en `sources`; no se añade una inferencia propia | no |
| zanderij-1962 | lectura | lector ciego EN (Opus, nota 6): releyó la frase de las cuatro horas, «its Universal Time», el remite del campamento Príncipe Bernardo (sin función, se quita) y la lógica de «airlanes»; corregidas, y se dice que el expediente no explica «PQ». Anotado sin tocar: repetición y dos párrafos técnicos densos | no |
| kenema-monrovia-1963 | cifra/hora | ALTA (SAO Special Report 156, Solomon 1964, pág. 23: elementos de 1963 47A): el cálculo propio de trayectoria del redactor suponía la rama ascendente y ponía la etapa sobre el Sahara al norte; con la órbita medida, la etapa entra por el oeste hacia las 19:22 y sale por el sureste, coherente con la carta y el mensaje de Monrovia. Se añade el SAO a `sources` | no |
| kenema-monrovia-1963 | omisión | MEDIA (tarjeta de Kenema, casilla 10: «SEE MONROVIA CASE FOR … LAUNCH DATA»): la ausencia de comprobación vale solo para las hojas conservadas; los datos a los que remite la tarjeta no están | no |
| kenema-monrovia-1963 | atribución | BAJA: «copió la hora del despegue como si fuera la de la observación» atribuía un motivo que ninguna hoja da | no |
| kenema-monrovia-1963 | atribución | BAJA (Monrovia: «Many reports received»): «pudo alarmar a dos ciudades» exageraba; la alarma consta solo en Kenema («havoc») | no |
| kenema-monrovia-1963 | cifra/hora | BAJA (GCAT auxcat 485 × 1774 km): «480 a 1.780 km» no redondeaba bien; pasa a 490 y 1.770 | no |
| kenema-monrovia-1963 | atribución | BAJA, resuelto por el orquestador: «el nombre que el presidente Johnson dio a Cabo Cañaveral» y «Hector Quintanilla dirigía entonces Blue Book» no tenían fuente en `sources` (la Orden Ejecutiva 11129 renombra las instalaciones, no el cabo); se reducen a lo que dicen las hojas | no |
| kenema-monrovia-1963 | atribución | BAJA, sin parche: «agregado de EE. UU.» es inferencia (la cabecera dice «ATTACHE - MONROVIA») y la carta del 19 dic es una copia sin firma | no |
| kenema-monrovia-1963 | lectura | lector ciego ES (Opus, nota 7): releyó «la carta que resume en la hora», el condicional escondido del curso «W» y «a entre 700 y 1.000 km»; corregidos. Anotados sin tocar: la firma de Quintanilla sin contexto, los 1.150 km frente a los 180 km entre ciudades y la flecha de enlace | no |
| suva-1963 | cifra/hora | MEDIA (acta, apdo. 3: «2 or 3 seconds» y «approximately eight seconds to move from his bedroom to the lounge window»): Pickford no lo tuvo a la vista diez segundos; el paso duró al menos unos diez y volvió a verlo a los ocho | no |
| suva-1963 | cifra/hora | MEDIA (Fiji Times: HMS Cook «off Round Island… northern Yasawa Group»): los 180 km eran a Suva, no a Beqa (unos 200 km); la cota mínima de altura se mantiene | no |
| suva-1963 | clasificación | MEDIA (acta, hoja 2: «9 APR 63» a la izquierda del bloque de firma, sin tapar): la fecha del acta queda asentada y con ella el tier A (6 días); el redactor la daba por dudosa | no |
| suva-1963 | atribución | MEDIA (acta firmada «(Sgd) F. Rowe … Air Intelligence Officer»): el informe no lo dejó Pickford, es un acta de la base que recoge su relato | no |
| suva-1963 | léxico/voz | BAJA: «testigos de varias islas»: todos los de tierra estaban en Viti Levu; el otro era un buque | no |
| suva-1963 | cifra/hora | BAJA: «At 3 a.m.» está en el apartado 2 (NARRATIVE), no en el primero | no |
| suva-1963 | léxico/voz | BAJA: la firma se citaba compuesta; se citan sus trozos literales | no |
| suva-1963 | cifra/hora | BAJA: «Apr 3, 1963» encabeza el recorte del East Anglian Times con la fecha del suceso; no es la fecha de la nota | no |
| suva-1963 | léxico/voz | BAJA (aerograma: «streamers were emitted»): «chispas» no traducía bien; pasa a «estelas» | no |
| suva-1963 | lectura | lector ciego ES (Opus, nota 6): releyó «entonces colonia británica» (parecía el buque), la frase de tres fuentes y tres horas, «ganó cerca de la mitad de su brillo», «rastro aparente» y el cierre «cabe en un catálogo»; corregidas. Anotados sin tocar: el recuento de testigos y los 180 frente a 200 km (son distancias distintas) | no |
| mayaguana-1963 | clasificación | ALTA (tarjeta, casilla 11: «Possibility of satellite or missile not ruled out but substantiating data not available at this time»): la tarjeta deja abierto también un satélite tras la consulta a NORAD; la ficha solo respondía al misil. Va a la revisión de clase en dos pasos | no |
| mayaguana-1963 | cifra/hora | ALTA: el rumbo de los testigos es hacia dónde vieron bajar la luz, no la trayectoria; la comparación con la inclinación del Blok-I no lo descarta | no |
| mayaguana-1963 | cifra/hora | MEDIA (GCAT S00521, tipo R3): el Blok-I es la tercera etapa, no «la etapa superior» | no |
| mayaguana-1963 | omisión | MEDIA (tarjeta «2,550 mph» frente al teletipo «2,5__»): la discrepancia de velocidad no estaba en la prosa | no |
| mayaguana-1963 | atribución | BAJA: el número de estación sale del mensaje («STATION NUMBER 6, OF AMR»), no de Cleary | no |
| mayaguana-1963 | atribución | BAJA (Cleary: «Pan American World Services and RCA»): eran dos compañías; «la compañía que operaba la estación» era inexacto | no |
| mayaguana-1963 | cifra/hora | BAJA (mensaje «22/1929Z JAN»): es la fecha de salida; la llegada a Blue Book no está fechada | no |
| mayaguana-1963 | ausencia | BAJA: los diez lanzamientos de enero de 1963 sin día en el GCAT salieron de White Sands o Kapustin Yar; salvedad añadida en `evidence` | no |
| mayaguana-1963 | clasificación | segundo paso de la revisión de clase: el satélite que deja abierto la tarjeta es propuesta débil, no refutada (el misil y el meteorito sí lo están); pasa de `sin_propuesta` a misid/espacial/satélite, probability 22 → 19; el segundo paso añade en contra que la etapa soviética reentrada ese día figuraba en el catálogo de NORAD | no |
| mayaguana-1963 | lectura | lector ciego ES (Opus, nota 7): releyó el «descartaron los satélites conocidos» frente a «no se excluía un satélite», la frase que mezclaba etapa y sonda, la del rumbo y el «locally» entre paréntesis; corregidas | no |
| belgrado-1954 | clasificación | ALTA (Gross, página del despacho de Belgrado: epígrafe «Meteor saucers over Europe, 1954»): la ficha decía que ninguna fuente proponía causa; el compilador archiva el propio despacho bajo meteoros, y la misma página trae relatos de bólido. Va a la revisión de clase en dos pasos | no |
| belgrado-1954 | omisión | MEDIA (tportal.hr, Benić 2011: «u uzročno-posljedičnoj korelaciji s invazijom vanzemaljaca na medije»): propone una causa social para este suceso que la ficha omitía | no |
| belgrado-1954 | atribución | MEDIA (Blue Book, hojas 1 y 2: «Followed immediately after considerable publicity by French press»): el documento da la secuencia, no la causa; la idea del contagio era del redactor | no |
| belgrado-1954 | atribución | MEDIA (folletín: «u ono vreme dopisnik»): no dice que Knežević anotara aquello en 1954 | no |
| belgrado-1954 | omisión | MEDIA (La Croix, 27 oct 1954: «often in formations»): la formación ya está en la prensa de 1954; el contraste con 2021 estaba mal planteado | no |
| belgrado-1954 | cifra/hora | BAJA: las cifras del folletín pasaban al indicativo sin atribución | no |
| belgrado-1954 | cifra/hora | BAJA: no hay despacho de Praga; la noticia de Radio Praga llega en uno de Viena | no |
| belgrado-1954 | léxico/voz | BAJA: la divergencia de fechas de la primera noticia no decía qué implica | no |
| belgrado-1954 | ausencia | BAJA: «todo lo que se conserva del caso en ese archivo» afirmaba más que la copia digitalizada vista | no |
| belgrado-1954 | clasificación | segundo paso de la revisión de clase: el epígrafe de Gross es una propuesta débil, no refutada; pasa de `sin_propuesta` a misid/astronómico/meteoro, `indet` 0,16 → 0,13 y probability 22 → 18; nuevo `classBasis` | no |
| belgrado-1954 | lectura | lector ciego EN (Opus, nota 6): releyó la frase de los siete objetos, a quién se refería «without saying when» y «the note about the French press»; corregidas. Anotados sin tocar: repeticiones del primer párrafo y los enlaces a Quarouble y Florencia sin contexto | no |
| truk-1953 | omisión | MEDIA (tarjeta: «C-47 was in area, landing at 0235Z»): la ficha decía que ninguna hoja situaba al C-47; la tarjeta de 1963 lo da por el mismo avión, aunque ningún mensaje de 1953 dice dónde estaba | no |
| truk-1953 | cifra/hora | MEDIA (Yap, mensaje «P 051125Z», «AT 2045 LOCAL», 190° → 280°): el avistamiento fue la noche del 5 de agosto, no el 6, y la luz se movió hacia el norte; Venus a 250° no iba «por el mismo rumbo» | no |
| truk-1953 | léxico/voz | MEDIA: «el único de los tres en que la explicación se puede contrastar» era falso (Yap y 1960 también tienen documentos que la contrastan) | no |
| truk-1953 | atribución | BAJA: «Guam queda al noroeste» es deducción de coordenadas; se dice de dónde sale | no |
| truk-1953 | cifra/hora | BAJA: la envergadura de 29 m no tenía fuente; se deja solo la proporción | no |
| truk-1953 | atribución | BAJA (mensaje «VIA FLEET WEATHER CENTRAL GUAM»): un solo parte por esa vía no prueba la costumbre ni «la base más cercana» | no |
| truk-1953 | atribución | BAJA: la hoja 5 no dice quién la escribió; solo cita los archivos de la FTD | no |
| truk-1953 | cifra/hora | BAJA: 3–4 millas son 5–6,5 km, no 5–6 | no |
| truk-1953 | lectura | lector ciego ES (Opus, nota 7): no supo si el jefe de la oficina era civil o el «oficial de la Fuerza Aérea» de la hoja de análisis, ni a qué se oponía «dice lo contrario»; corregidas. Anotados sin tocar: la cadena de documentos del final y el argumento del rumbo desde Guam | no |
| seria-1953 | ausencia | MEDIA: «todo lo que se sabe del suceso sale de una sola hoja» generalizaba al caso lo que solo vale para Blue Book (la prensa de 1953 no se buscó en una superficie enumerable); se acota al expediente | no |
| seria-1953 | ausencia | MEDIA: «no figuran en el archivo de Blue Book» iba más allá de la búsqueda, que solo miró títulos; se acota a «no tienen allí un expediente propio con ese nombre» | no |
| seria-1953 | atribución | MEDIA (ATIC 108383, sin medio ni agencia): «el periódico» daba por hecho un origen de prensa escrita; pasa a «el medio» | no |
| seria-1953 | léxico/voz | MEDIA: la primera frase del resumen tenía unas 60 palabras y cinco incisos; se parte | no |
| seria-1953 | léxico/voz | BAJA (ATIC: «have been reported»): «se habían visto» no traducía bien | no |
| seria-1953 | atribución | BAJA (ATIC: «appeared to be rotating»): el título afirmaba el giro | no |
| seria-1953 | atribución | BAJA (tarjeta, casilla 11: «Observed several times on previous occasions», sin sujeto): «el mismo objeto» era una lectura presentada como cita | no |
| seria-1953 | cifra/hora | BAJA: el trazo sobre la segunda línea se describía con más seguridad de la que permite la imagen | no |
| seria-1953 | léxico/voz | BAJA: citas en inglés sin glosar en `evidence` | no |
| seria-1953 | cifra/hora | BAJA: Brunéi está en la costa noroeste de Borneo, no la norte | no |
| seria-1953 | lectura | lector ciego ES (Opus, nota 6): leyó «las dos lecturas» como lecturas sucesivas; pasa a «interpretaciones». Anotado sin tocar: la materia es mínima y el texto da vueltas a lo que no se sabe | no |
| barbados-1958 | omisión | MEDIA (nota de inteligencia naval, 1 ago 1958: «Encl: (1) ltr… 9 May 1958… (2) ltr… of 15 Apr 1958»; lápiz «Apr 8», «5-10»): el «8 APR 2145» puede ser de la otra carta, y no es la única anotación con esa fecha | no |
| barbados-1958 | atribución | MEDIA (Crimson: «Ten minutes later word came from the Barbados Islands»): los diez minutos son de la llegada de la noticia, no de la observación | no |
| barbados-1958 | ausencia | MEDIA: «el testigo no escribió a ninguna autoridad» no lo respalda el expediente, que solo muestra la carta al cuñado | no |
| barbados-1958 | atribución | MEDIA: «lo que otros vieron esa noche» afirmaba que el informe de Barbados del Crimson era de otros testigos y de esa misma noche | no |
| barbados-1958 | cifra/hora | BAJA: el cálculo no decía el huso de Barbados (UTC−4 en 1958) y confundía la hora de la noticia con la del avistamiento | no |
| barbados-1958 | omisión | BAJA (GCAT, 1958-A28, Bomarc A, 2 abr): faltaba en la nota de la fuente | no |
| barbados-1958 | ausencia | BAJA: «el GCAT recoge también los misiles de prueba» suponía que es completo | no |
| barbados-1958 | cifra/hora | BAJA: «si la carta es del 15, el domingo fue el 13» elegía en silencio; pasa a «lo más probable» | no |
| barbados-1958 | atribución | BAJA: la hoja 7 es la parte mecanografiada de la carta que remitió el cuñado, y las notas a lápiz no tienen firma | no |
| barbados-1958 | léxico/voz | BAJA (hoja 3: «Maj Byrne»): «comandante» pasa a «mayor» | no |
| barbados-1958 | omisión | BAJA (hoja 2, Bolieu: «possible aircraft»): el `classBasis` no recogía la tercera explicación del expediente | no |
| barbados-1958 | lectura | lector ciego EN (Opus, nota 6): no situó la «hoja de envío del 8 de agosto» frente a la recepción del 12, ni «the one that stayed on the card»; corregidas. Anotados sin tocar: densidad de fechas y husos en la segunda mitad | no |
| belice-1962 | clasificación | ALTA (tarjeta: «the possibility of a Satellite sighting is evident. However, Echo would have passed the area half an hour earlier…»): la tarjeta propone un satélite y sus reparos van contra el Echo y el crepúsculo, no contra cualquier satélite; propuesta débil, no refutada. Va a la revisión de clase en dos pasos | no |
| belice-1962 | omisión | ALTA (tarjeta: «difficult to determine whether obj was approaching or going away fm obsvr»): la ficha decía que la tarjeta no comentaba el cambio de sentido, y lo atribuye a la distancia; «un satélite cruza en un solo sentido» era un argumento propio | no |
| belice-1962 | cifra/hora | MEDIA: a −13° el Sol aún está en el crepúsculo náutico-astronómico; «ya era de noche» era inexacto, y «ninguno explica el relato completo» insinuaba una explicación parcial (Luna o Venus) que ninguna fuente propone | no |
| belice-1962 | cifra/hora | MEDIA: el día del sello del SAC es tenue (20 o 28); la ficha y el registro daban el 20 por seguro | no |
| belice-1962 | atribución | BAJA: la despedida sobre la tachadura parece «(Signed,»; la hoja podría ser una copia y no el original | no |
| belice-1962 | ausencia | BAJA: «el único expediente de Honduras Británica» se acota a los títulos de la colección | no |
| belice-1962 | atribución | BAJA: «la isla más grande… junto a la frontera con México» no tenía fuente | no |
| belice-1962 | léxico/voz | BAJA: frase sin verbo en `evidence` | no |
| belice-1962 | clasificación | segundo paso de la revisión de clase: el satélite que la tarjeta da por «evident» es propuesta débil, no refutada (sus reparos van contra el Echo y el crepúsculo, y el Sol a −13° deja al sol cualquier satélite por encima de unos 180 km); pasa de `sin_propuesta` a misid/espacial/satélite, probability 23 → 21 | no |
| belice-1962 | lectura | lector ciego EN (Opus, nota 6): se perdió en la frase del sello (todo antes del verbo), vio «seis o siete» frente a «unas seis» semanas y no entendió la órbita «al lanzarse»; corregidos. Anotado sin tocar: «se detuvo… al perder altura» es lo que dice la carta | no |
| ocho-rios-1959 | omisión | MEDIA (cuestionario, preg. 11e: «Change brightness? Yes… as it approached then receded»; posdata del 4 ago: «I felt it had been much brighter, more similar to one of the planets»): la ficha daba el brillo constante de segunda magnitud y omitía lo que el mismo capitán corrigió | no |
| ocho-rios-1959 | atribución | MEDIA: «los nombres están tachados» era falso para cuatro hojas del original; el visor mostraba en dos de ellas los nombres del capitán y del primer oficial. Por decisión del dueño (23 nov 2026) se taparon en la copia del visor, rasterizando esas páginas | no |
| ocho-rios-1959 | cifra/hora | MEDIA: el cálculo de trayectoria no decía que el rumbo de 120° sale de la posición del Esso Stockholm (el GCAT no da azimut) y presentaba como coincidencia lo que es parcial (al primer acimut del capitán el modelo da unos 17°) | no |
| ocho-rios-1959 | léxico/voz | BAJA (carta del 10 jul: «a course slightly East of South»): «parecía venir hacia el sur» era mala traducción | no |
| ocho-rios-1959 | atribución | BAJA (tarjeta: «subsequent missile sightings», «downrange shots»): la paráfrasis añadía «sudeste» y omitía «posteriores» | no |
| ocho-rios-1959 | omisión | BAJA (mensajes de la Guardia Costera): faltaban la demora 300 del Esso Stockholm, la hora de posición 01:30Z del Caltex Auckland y el «OVER VESSEL» del Allobrogia | no |
| ocho-rios-1959 | atribución | BAJA: las págs. 9 y 10 son la hoja de resumen del mismo cuestionario, no una carta aparte | no |
| ocho-rios-1959 | lectura | lector ciego ES (Opus, nota 6): no situó «las 01:00 y las 01:10» de la tarjeta, el avión cisterna que aparecía sin contexto y la posición frente al rumbo de la luz; corregidos. Anotados sin tocar: horas en dos sistemas, grados y repeticiones | no |
| haifa-larga-marcha-2021 | clasificación | ALTA: tier A sin ningún operador de vídeo identificado; los documentos oficiales (18 SPCS, USSPACECOM, CMSE, CTBTO) registran la reentrada sobre Arabia, no el avistamiento de Haifa. Propone B (reglas 6, 9 y 11). Va a la revisión en dos pasos | no |
| haifa-larga-marcha-2021 | atribución | MEDIA (Space-Track, 04:04 UTC: «fell into the Indian ocean north of the Maldives at lat 22.2, long 50.0»): las coordenadas van gramaticalmente con la caída; la lectura «posición de la reentrada» es de McDowell (JSR 792) y Langbroek, y se le atribuye | no |
| haifa-larga-marcha-2021 | cifra/hora | MEDIA (CMSE: «10时24分…残骸已再入大气层»): las 02:24 son la reentrada de los restos, no su caída; el resumen las daba como caída | no |
| haifa-larga-marcha-2021 | atribución | MEDIA (JSR 792: «just after passing directly over Riyadh», sin hora): la hora del paso por Riad era del modelo, no de McDowell; el modelo circular no es el TLE y su margen de un minuto se presentaba sin salvedad | no |
| haifa-larga-marcha-2021 | ausencia | MEDIA: «todos los vídeos se publicaron en la media hora siguiente» no vale para el de Amán del IAC, sin hora conocida | no |
| haifa-larga-marcha-2021 | omisión | MEDIA (Jerusalem Post: «shared a video to Twitter»): @nadavision publicó un vídeo, no solo texto | no |
| haifa-larga-marcha-2021 | léxico/voz | BAJA: «approx» citado no era literal («opprox») | no |
| haifa-larga-marcha-2021 | atribución | BAJA (Zerbo: «compatible w/ re-entry of part of the #LongMarch5BRocket»): la lectura es de Zerbo, no de la estación de Yibuti | no |
| haifa-larga-marcha-2021 | atribución | BAJA: «cayeron al mar cerca de las Maldivas» es glosa de la prensa; la CMSE solo da coordenadas | no |
| haifa-larga-marcha-2021 | léxico/voz | BAJA: «Arabia Saudí» → «Arabia Saudita» (norma latinoamericana de /redaccion §5) | no |
| haifa-larga-marcha-2021 | clasificación | BAJA: en Haifa la etapa seguía en órbita e intacta; `objectDetail` «reentrada» frente a «satelite» va a la revisión | no |
| haifa-larga-marcha-2021 | clasificación | segundo paso: tier A → B (sin operador identificado, regla 6; los documentos oficiales registran la reentrada, no el avistamiento, regla 9); caso límite por la regla 12, decidido B por el dueño (23 nov 2026); `objectDetail` reentrada → satélite (en Haifa la etapa seguía en órbita e intacta) | no |
| haifa-larga-marcha-2021 | lectura | lector ciego ES (Opus, nota 6): leyó tres veces la frase del minuto de diferencia del modelo, no supo a qué «margen» se refería ni qué significaba «el GCAT junta las dos»; corregidas. Anotados sin tocar: la parte central densa y el «visible fire» de @nadavision frente a la etapa iluminada por el Sol | no |
| hong-kong-2010 | cifra/hora | MEDIA (comunicado en chino: «收到八宗於九月八日（星期三）晚間目睹不明飛行物體的報告»): el resumen confundía la noche del avistamiento con la de los avisos, que llegaron en los dos días siguientes | no |
| hong-kong-2010 | ausencia | MEDIA (Bora, 13 sep 2010: «recorded 13,102 lighting strikes»): «el artículo no da cifras» era falso; da la de rayos, no la de avisos | no |
| hong-kong-2010 | omisión | MEDIA (Bora: «UFO reports were most likely to be 'misidentified street lamps'»): el `classBasis` decía que ninguna fuente proponía causa para los otros cuatro avisos; hay una explicación general atribuida al Observatorio | no |
| hong-kong-2010 | cifra/hora | BAJA (comunicado del 9 sep: «the highest in an hour»): «desde las nueve» sugería que el récord cubría toda la tormenta; es el de una hora | no |
| hong-kong-2010 | atribución | BAJA (condiciones de hko.gov.hk y gov.hk §3): la redacción de la licencia de las fotos simplificaba las condiciones; alojarlas lo decide el dueño | no |
| angren-starlink-2025 | ausencia | MEDIA (Kun.uz solo recoge declaraciones de Agzamov; uzbekcosmos.uz da 502): «la agencia no publicó una trayectoria» no se apoya en una superficie enumerable; pasa a «Agzamov no dio» | no |
| angren-starlink-2025 | cifra/hora | MEDIA (Sol a −18° a las 02:46, a −12° a las 03:36): «el cielo empezó a clarear a las 02:46» es el alba astronómica, casi imperceptible | no |
| angren-starlink-2025 | atribución | BAJA (Kun.uz: «osmon hali butunlay qoronği bölmagan vaqt»): faltaba la condición de cielo aún no del todo oscuro en la explicación de Agzamov | no |
| angren-starlink-2025 | cifra/hora | BAJA (cálculo de geometría): a 270–300 km la máxima altura cae en sombra; los satélites solo estaban iluminados en la parte norte del paso, más bajos | no |
| angren-starlink-2025 | cifra/hora | BAJA: la ventana de paso según la altura supuesta llega a las 03:00, no a las 02:55 | no |
| angren-starlink-2025 | omisión | BAJA (uruguay-luces-starlink-2026): la ficha uruguaya atribuye los reportes a Starlink y a otras redes de órbita baja, no solo a Starlink | no |
| angren-starlink-2025 | léxico/voz | BAJA: cargo de Agzamov más literal («introducción de nuevas tecnologías»); comillas anidadas “” dentro de «»; «tarde» del 3 de julio era la noche (18:35 local) | no |
| angren-starlink-2025 | atribución | BAJA (GCAT 2025-144A): la altura de 270 km sale del catálogo, no del cálculo | no |
| angren-starlink-2025 | lectura | lector ciego EN (Opus, nota 6): no supo quién hizo el cálculo ni qué diferencia hay entre la órbita y los elementos orbitales, se perdió en la geometría de la sombra (390 km, la vuelta anterior) y en la frase encadenada del alba; el resumen y el primer párrafo repetían la misma frase. Reescritos los tres párrafos del análisis en los dos idiomas y quitada la repetición. Anotado sin tocar: los 25 reportes de Uruguay junto a los 25 puntos | no |
| hong-kong-2010 | lectura | lector ciego ES (Opus, nota 6): no situó «los dos días anteriores» de la versión china, «se lee en parte», la frase «atribuye… la observación de que… y de que» ni el cruce de la foto de las 21:00 con las llamadas de la medianoche; corregidas, y quitado el cierre que repetía los cuatro avisos sin estudiar. Anotado sin tocar: la repetición del reparto de avisos entre resumen, relato y análisis | no |
| soroca-globo-2023 | clasificación | MEDIA (MApN n.º 45: «în jurul orei 12.30 … în Sud-Estul României»; Moldpres: 12:30, Soroca): la detección rumana es a la misma hora y a más de 300 km, así que no corrobora el objeto moldavo (regla 1); el aviso moldavo transmite un dato ucraniano de segunda mano (regla 9). Segundo paso: tier A → B, aplicado por el orquestador | no |
| soroca-globo-2023 | ausencia | MEDIA: «la única atribución de origen es la de Grosu» olvidaba la versión de Telegram (drones desde Bielorrusia) que la misma ficha recoge | no |
| soroca-globo-2023 | cifra/hora | MEDIA (Agerpres, sin hora): «mientras el espacio aéreo seguía cerrado» no está en ninguna fuente | no |
| soroca-globo-2023 | atribución | MEDIA (Moldpres): la hora del aviso es paráfrasis, no cita textual; la nota llevaba bitácora del redactor sobre caa.md | no |
| soroca-globo-2023 | atribución | BAJA (Europa Liberă Moldova: «dispozitivul a fost identificat de Armata Națională», según Grosu): «ninguna autoridad lo identificó» → «ningún ministerio de Defensa dijo qué era» | no |
| soroca-globo-2023 | cifra/hora | BAJA (MApN n.º 45: «circa 11.000»): «casi» sale de la versión inglesa; «esa noche» de Fox era media tarde en EE. UU. | no |
| soroca-globo-2023 | omisión | BAJA: Europa Liberă Rumanía omite el «de evoluție» del MApN; Agerpres da «poco más de dos horas» de cierre; Fox, vuelos cancelados y desviados; The War Zone, un video sin verificar de un objeto metálico | no |
| soroca-globo-2023 | léxico/voz | BAJA: la clase cubre un globo civil, no «el globo» (uno ruso sería `adversaria`); «Chisinau» → «Chisináu» | no |
| soroca-globo-2023 | lectura | lector ciego ES (Opus, nota 6): no siguió el argumento de las horas (ni si Moldavia y Rumanía comparten huso), chocó con «ningún ministerio dijo qué era» frente al aerostato, «admitió» le sonó a confesión y el párrafo de la versión inglesa del comunicado le pareció de archivista; el análisis repetía el relato. Reescrito el párrafo de las horas, cambiado el cierre del resumen, quitados el párrafo de las versiones y el resumen inicial del análisis. Anotado sin tocar: el contexto de Sandu y los derribos sale al principio y al final | no |
| bolido-centro-sur-chile-2026 | clasificación | ALTA: tier S con un solo sensor institucional (GLM del GOES-19) sin declaración de quien lo opera y testigos anónimos de redes (reglas 11 y 12; precedente norwegian-spiral-2009). Segundo paso: tier S → A, aplicado por el orquestador | no |
| bolido-centro-sur-chile-2026 | atribución | MEDIA (BioBioChile: «aseveró»; Emol: «según publicó Diario Concepción»; T13: «se refirió»): «dijo a BioBioChile» y «contó a T13 al día siguiente» atribuían a los medios una entrevista que no dicen haber hecho; la explicación de la onda de choque es de Portal Innova | no |
| bolido-centro-sur-chile-2026 | omisión | MEDIA (BioBioChile: «no debiese ser relacionado a este fenómeno»): Contreras dejó abierto un origen artificial pero descartó el lanzamiento de ese día | no |
| bolido-centro-sur-chile-2026 | ausencia | MEDIA (GCAT auxcat: A12071 Blok-I y A12072 Fregat, lanzados el 14 nov a las 01:25 UTC): «solo anota la caída de GHGSat-C1» olvidaba dos etapas, posteriores al bólido; «caída natural» no está en el catálogo | no |
| bolido-centro-sur-chile-2026 | atribución | BAJA: McDowell «de Harvard» (retirado del CfA); «la prensa internacional» sin fuente en `sources` (Al Jazeera con AP y Reuters, en la nota) | no |
| bolido-centro-sur-chile-2026 | léxico/voz | BAJA (T13 y Excélsior: «se transforma en una bola de fuego»): «estalló» exageraba; «videos de México» eran reportes; la altura de Herrera era condicional («se habría producido») | no |
| bolido-centro-sur-chile-2026 | lectura | lector ciego EN (Opus, nota 6): no supo si GHGSat-C1 quedaba descartado, le chocó «called for calm: "We want to call for calm"» y la cadena de «according to»; «put … down to» le sonó británico. Corregidos el satélite, la cita y el verbo. Anotado sin tocar: el primer párrafo se repite en el segundo y el bloque del Starship pesa para el lector de móvil | no |
| bolido-tennessee-2026 | ausencia | MEDIA (GCAT satcat y auxcat, Dest: S45695 «79E 38S», A11995 «Koonibba»): «ninguna dice dónde cayó el objeto» era falso para dos entradas; solo las cercanas en hora (Starlink 36253, Henan-1) no dan lugar | no |
| bolido-tennessee-2026 | omisión | BAJA (cuadro y video de Huntsville 01A): el meteoro sale en las cuatro cámaras, no en tres; en Huntsville es un punto cerca del borde | no |
| bolido-tennessee-2026 | omisión | BAJA: la lista del GCAT omitía etapas y cofias del Chang Zheng 2C y del Gushenxing-2; Daily Galaxy da 120 millas frente a los ~150 km calculados | no |
| bolido-tennessee-2026 | cifra/hora | BAJA: «cámaras separadas por cientos de kilómetros» sin fuente (Huntsville y Tullahoma están a ~75 km) | no |
| bolido-tennessee-2026 | léxico/voz | BAJA: «No meteorite is known to have been found» calcaba la pasiva impersonal | no |
| bolido-tennessee-2026 | lectura | lector ciego ES (Opus, nota 6): tuvo que hacer la cuenta de husos para situar el Henan-1, chirrió «piezas de un cohete lanzado después», el bólido de Chile apareció sin contexto y el tamaño, el peso y la altura se repetían hasta en el cierre. Corregidos el párrafo del catálogo, la mención de Chile y el cierre. Anotado sin tocar: el primer párrafo resume casi toda la ficha y Tellus y PARI no tienen lugar (ninguna fuente lo da) | no |
| fbi-pelos-bigfoot-1976 | atribución | MEDIA (memorando del 22 feb 1977, p. 20: «delivered to the Laboratory by Mr. Howard S. Curtis»): el resumen decía que Byrne envió los pelos al FBI; los llevó la Academy of Applied Science | no |
| fbi-pelos-bigfoot-1976 | omisión | MEDIA (Washington Post 2019, subtítulo: las cartas «never made it to him»; carta del 24 feb, p. 18: solo «1 - Mr. Peter Byrne» como copia): la ficha daba a entender que Byrne recibió el resultado | no |
| fbi-pelos-bigfoot-1976 | atribución | MEDIA: «la prensa de la época confundía dos análisis» sin fuente; el segundo análisis siguió en cartas internas hasta 2018 | no |
| fbi-pelos-bigfoot-1976 | ausencia | MEDIA (p. 7: «in our files»; p. 15: «no records or recollection»): «no aparece en ninguna parte» iba más allá del legajo | no |
| fbi-pelos-bigfoot-1976 | atribución | BAJA (carta de Byrne, p. 6, sin mención del atlas): el vínculo entre el atlas y la consulta lo hace el FBI; «editor del atlas» solo lo dice el memorando del 13 dic | no |
| fbi-pelos-bigfoot-1976 | cifra/hora | BAJA (portada FOIA, 14 may 2018: «previously processed documents»): la entrega de 2018 quizá no fue la primera; en 2019 el FBI publicó en su Vault, no «entregó» | no |
| fbi-pelos-bigfoot-1976 | léxico/voz | BAJA: «supuestas muestras» (literal del atlas), «pelos de origen conocido» y no «de su colección», «también encontró pelos» sin lugar, «la carta anotaba una copia» | no |
| fbi-pelos-bigfoot-1976 | lectura | lector ciego ES (Opus, nota 7): releyó el cambio de cargo de Cochran («firmando ya como»), el «hasta» del memorando de diciembre, «anotaba una copia» y no supo situar «poco antes del 22 de febrero»; corregidos, y «colgó» → «publicó». Anotado sin tocar: el relato repite el resumen, y lo humano (de dónde salieron los pelos, Byrne en 2019) llega al final, detrás del papeleo | no |
| umatilla-huellas-1982 | omisión | ALTA (Orchard, pp. 12–14 y 71–72, Union-Bulletin de jun 1982: «nearly 25 impressions», Long: «I don't think this thing is man made»; AP 24 oct 1982: «casts were taken by forest service personnel June 10»): la ficha callaba las huellas y el molde del 10 de junio y la opinión de Wayne Long a favor de su autenticidad; «hubo un segundo hallazgo» no tenía primero. Añadido al relato; el porqué de clase pasa a cubrir solo las huellas del 17 y el reparto se revisa en dos pasos (fraude 0,86 → 0,80) | no |
| umatilla-huellas-1982 | atribución | MEDIA (memorando de Johnson, p. 5: «made by something other than a 300 pound plus two footed being»): la descripción SEO decía que «no eran de un animal» | no |
| umatilla-huellas-1982 | atribución | MEDIA (Hardin, p. 7: «exclusion of general public traffic… hiking, camping, fishing»): «en la cuenca no entra nadie» exageraba a Hardin y apuntaba a los patrulleros; ningún memorando nombra a un autor | no |
| umatilla-huellas-1982 | omisión | MEDIA (Johnson, p. 6: «They appear very natural»; pie de la foto 6, p. 4, y razón 8: dedos de ancho distinto): «leyó lo contrario que Krantz» y el «idénticas» de Hardin callaban lo que el mismo legajo dice | no |
| umatilla-huellas-1982 | omisión | MEDIA: el extracto alojado dejaba fuera las páginas 2 y 4, con las medidas que cita el relato; se aloja el PDF completo (567 KB) | no |
| umatilla-huellas-1982 | cifra/hora | BAJA (Orchard, pp. 187–188): la frase del «Bigfoot alienígena» de Beckjord es de 1992, no de 1982; la altura de la criatura difiere entre el Union-Bulletin (nueve pies) y el libro (ocho) | no |
| umatilla-huellas-1982 | léxico/voz | BAJA (Hardin, p. 7: «same weight and body angle pressure… uphill and downhill»): la razón 4 estaba mal traducida; el molde del sitio A cubría solo la mitad delantera (pie de la foto 2) | no |
| umatilla-huellas-1982 | clasificación | segundo paso (Orchard, pp. 71–72 y 79): la prueba del camión fue al día siguiente, el 11 de junio, y no dio cifra; nadie dice que Long sacara el molde; las crónicas son del Union-Bulletin vía Orchard; «solo Krantz las une» callaba que, según Orchard, otros vieron diferencias entre las huellas del 10 y las del 17. Reparto confirmado (fraude 0,80, «sin explicar» 20) | no |
| umatilla-huellas-1982 | lectura | lector ciego EN (Opus, nota 6): no situó «the same day» del resumen, leyó «this time inside the watershed» como si el primer encuentro fuera fuera, no supo a quién iba el «him» del zapatero ni si el experto en rastreo era Hardin, y le costó la elipsis «and Hardin that…»; corregidos, y «put … down to» → «attributed». Anotado sin tocar: los argumentos se repiten en resumen, memorandos y análisis, y la noticia de 2026 queda al final | no |
| momias-lima-peritaje-2024 | atribución | MEDIA (Global News, «with files from AP and Reuters»; nota original de AP en KSAT): la ficha atribuía a EFE y AP que los peritos no relacionaron las figuras con México y la frase de los «seis años»; lo dicen Global News, la Voz de América y EFE, no la nota de AP, que además menciona huesos de perro | no |
| momias-lima-peritaje-2024 | atribución | MEDIA (El Peruano y Exitosa, 13–14 sep 2023): «queda por ver si la denuncia identificó a quien armó las figuras» unía a las figuras de Lima una denuncia de septiembre sobre los cuerpos mostrados en México, y sugería un autor sin documento | no |
| momias-lima-peritaje-2024 | atribución | BAJA: «un fraude» es de EFE, no de la nota oficial; «algún interés económico» se refería a quienes promovían la idea de ayuda alienígena; nadie dice que Estrada «hablara sobre todo»; «a su salida» es de Exitosa; la serie «de 2017» era inferencia del redactor | no |
| momias-lima-peritaje-2024 | cifra/hora | BAJA: «pocas semanas» eran diez días con la fecha de Andina; la ficha callaba que AP y la Voz de América también dan octubre para la incautación; fecha exacta de El Peruano | no |
| momias-lima-peritaje-2024 | léxico/voz | BAJA (gob.pe: «en distintos cementerios del país»): «cementerios de todo el país» exageraba | no |
| momias-lima-peritaje-2024 | lectura | lector ciego ES (Opus, nota 6): no supo qué fecha correspondía a qué hecho, se perdió en la frase de EFE con tres fuentes y un paréntesis y tomó la mano de 2019 por parte de la caja de DHL; corregidos. Anotado sin tocar: lo de que no son los cuerpos de México se repite tres veces y la parte de versiones de fuentes se lee como auditoría | no |
| yeti-adn-2017 | cifra/hora | MEDIA (Lan 2017, tablas S1 y S2): «usó secuencias largas y genomas completos» exageraba; leyó fragmentos de 100–194 pares de bases de varios genes y genoma completo solo en cuatro muestras; los 16.412 pares eran el alineamiento, no el genoma | no |
| yeti-adn-2017 | atribución | MEDIA (Sykes 2014: «shot… ca 40 years ago»; tabla S1: «mummified animal in a monastery»): la ficha decía que las dos descripciones de la muestra de Zanskar no coincidían; pueden ser ciertas las dos y Lan solo dice «may come from the same specimen» | no |
| yeti-adn-2017 | cifra/hora | MEDIA: «las otras cinco» enumeraba tres; 2014 es la fecha de recogida, no de entrega; la descripción SEO en español atribuía a las nueve muestras de 2017 lo que Sykes dijo de dos pelos | no |
| yeti-adn-2017 | omisión | BAJA (Sykes 2014; Gutiérrez y Pine 2015): faltaban la tercera opción de Sykes (variante de color del oso polar), la muestra del orang pendek y el resultado de BLAST de Gutiérrez y Pine que aún daba el oso polar como mejor coincidencia | no |
| yeti-adn-2017 | léxico/voz | BAJA: los 342.000 años son la separación de sus parientes de Norteamérica y Eurasia; «el Tíbet» → «la meseta»; Sykes dijo «podían contribuir a la base biológica» de la leyenda, no «estar en el origen» | no |
| yeti-adn-2017 | lectura | lector ciego EN (Opus, nota 6,5): «the study was led» sin estudio presentado, la enumeración de Zanskar con comas dentro de comas y Marshall sin presentar, «mheti» sin uso posterior y un «it» sin referente; corregidos. Anotado sin tocar: el inventario de muestras se lee en diagonal y el resultado de 2017 se repite | no |
| atacama-ata-2018 | atribución | ALTA (artículo, contribuciones de los autores: «E.S. … undertook the surgical procedure to remove the rib bone»): la ficha decía que el método no dice quién tomó las muestras; lo atribuye al coautor Emery Smith | no |
| atacama-ata-2018 | omisión | MEDIA (nota suplementaria: «concluded by the medical specialist to be a human child with an apparently severe form of dwarfism»): «el informe recogía una contradicción» callaba la conclusión del propio informe | no |
| atacama-ata-2018 | atribución | MEDIA (Stanford Daily, 20 may 2013): las «22 semanas» eran paráfrasis del periodista, no cita de Lachman; lo de «no hallaron pruebas» y «posiblemente coincidentes» es del comunicado de Otago, no del resumen de Halcrow; la revista habló de las normas generales de investigación con humanos, no de las suyas | no |
| atacama-ata-2018 | omisión | MEDIA (La Tercera 30 mar 2018; Etilmercurio; Nolan y Butte): faltaban el «error técnico» que la editora reconoció en la revisión ética, el dictamen de Etxeberría de 2007 (feto humano) y la advertencia de Nolan y Butte de que el esqueleto podía ser mucho más reciente | no |
| atacama-ata-2018 | atribución | BAJA: la denuncia de 2018 era por apropiación y venta de un monumento nacional; el «tráfico ilícito» lo calificó el consejo el 9 ene 2019; lo «sensacionalista» es de Nolan y Butte e incluye a la prensa internacional; Nolan y Butte no son genetistas | no |
| atacama-ata-2018 | omisión | BAJA: el parto prematuro se infiere del tamaño y de la gravedad de las mutaciones; la PDI entrevistó a quien habría desenterrado el cuerpo (versión del sitio arqueológico frente al «estante»); el «escandaloso» abarcaba tres conductas | no |
| atacama-ata-2018 | léxico/voz | BAJA: título literal del comunicado de Otago («analyzes»); la figura alojada no lleva las letras de los paneles y la licencia CC BY exige indicarlo | no |
| atacama-ata-2018 | lectura | lector ciego ES (Opus, nota 7): releyó «frente a poblaciones de referencia», «citadas en Stanford», «la resolución alcanzada entonces» y un cierre sin conclusión sobre la cadena de custodia de la muestra; corregidos. Anotado sin tocar: no sabe si el especialista del informe de 2013 es Lachman, la ficha no describe el cuerpo (decisión de respeto) y abundan los «según» | no |
| mancha-chile-2003 | cifra/hora | ALTA (nota del CCC del 7 jul 2003: «el pasado 23 de Julio»): «un día posterior a la propia nota» eran dieciséis días | no |
| mancha-chile-2003 | omisión | MEDIA (resumen del artículo, p. 125; resumen de la SICB; comunicado de la USF): las tres fuentes de la universidad sitúan el varamiento en julio, no solo el «26 July» del cuerpo del artículo | no |
| mancha-chile-2003 | cifra/hora | MEDIA (figura 5, p. 131; GenBank AY582747 frente a X72203): el texto dice un nucleótido distinto y la figura marca dos | no |
| mancha-chile-2003 | atribución | MEDIA (nota del CCC del 21 jul, sección «Más antecedentes», «Fuente: The Scientist – Dr. Sidney Pierce – CCC»): la explicación de la ballena que flota no estaba en la entrevista | no |
| mancha-chile-2003 | omisión | MEDIA (artículo, p. 126; CCC 21 jul): «solo el microscopio y el ADN lo revelan» callaba que los científicos chilenos ya la identificaron como ballena en la playa | no |
| mancha-chile-2003 | omisión | BAJA: el CCC llegó a dar por «confirmado» el cefalópodo gigante (1 jul); la SICB solo traía los primeros resultados; las otras cuatro masas no llegaron a especie; la licencia de BioStor es CC BY-NC 3.0, no NC-SA | no |
| mancha-chile-2003 | léxico/voz | BAJA: «no la lanzó un diario sensacionalista, sino…» (fórmula vetada y sin fuente); «no todos la compartían» con referente equívoco | no |
| mancha-chile-2003 | clasificación | BAJA (artículo: «we have not found any evidence that any of the blobs are… sea monsters of unknown species»): el 1 % de especie no catalogada se apoyaba en la hipótesis del pulpo, refutada por dos análisis de ADN («propuesta refutada»); pasa a indeterminado. «Sin explicar» sigue en 2 % | no |
| mancha-chile-2003 | lectura | lector ciego ES (Opus, nota 7): se perdió en la cuenta de fechas del CCC, no supo si la playa La Doncella era otra, no entendió el 31 % de glicina ni qué aminoácidos y dudó si Curtis y Pierce eran la misma persona; corregidos. Anotado sin tocar: el párrafo de las fechas se lee como fe de erratas y «microscopio, química y ADN» se repite | no |
| celacanto-1938 | atribución | MEDIA (Nature 143:455): «Smith reconstruyó lo que faltaba» interrogando a la conservadora y al taxidermista; Smith dice que el interrogatorio le dejó «al menos algunos» datos seguros sobre las partes perdidas | no |
| celacanto-1938 | atribución | MEDIA (Nature 143:455–456): el esqueleto de cartílago y el aceite se atribuían a lo que recordaban los testigos; el artículo no dice de dónde sale el dato y se conservaban la parte final de la columna y parte de la cintura pectoral | no |
| celacanto-1938 | omisión | MEDIA (Nature 143:464, nota sin firma): la ficha exageraba el desacuerdo sobre el parentesco en cuatro frases; la nota dice «miembro típico» de la familia y «en algunos aspectos» más cerca de *Undina* | no |
| celacanto-1938 | omisión | MEDIA (Nature 171:99): el «segundo ejemplar» de 1952 se presentaba como corroboración de la especie; Smith lo describe como otro género (*Malania*) y solo provisionalmente en la familia | no |
| celacanto-1938 | atribución | BAJA: «lo que la criptozoología llama un taxón Lázaro»; ninguna de las tres fuentes usa el término | no |
| celacanto-1938 | atribución | BAJA (Nature 143:455): «aquí quedó como una nota al margen»; Smith usa el relato dentro de su argumento de que podía aparecer otro ejemplar | no |
| celacanto-1938 | cita | BAJA (Nature 171:99): «extraviado lejos de su hábitat» (la fuente no dice «lejos») y lo que buscaba era un ejemplar completo; BAJA (Nature 143:464): se preguntaba si la vejiga osificada se había observado en el pez vivo, no si la tenía | no |
| celacanto-1938 | omisión | BAJA (Nature 143:464): faltaba que en los fósiles la parte central de la columna probablemente era cartilaginosa pero las espinas estaban osificadas | no |
| celacanto-1938 | paridad ES/EN | BAJA: «Coelacanth» frente a «Cœlacanth» del título impreso; «In the evening» por «On the evening»; frase autocontradictoria («informe completo» que quedaría «muy incompleto») | no |
| celacanto-1938 | lugar | Sin parche: las coordenadas −33,05 / 27,75 parecen caer tierra adentro; Smith solo dice «some miles west of East London». Abierto: comprobar en un mapa que el punto `approx` quede en el mar | no |
| celacanto-1938 | clasificación | Para el dueño, sin parche: `probability: 99` («sin explicar») contradice la prosa de un animal descrito y catalogado (E43c cuenta `no_catalogada` como sin explicar); tier A frente a S de un ejemplar físico sin regla escrita. Mismo hallazgo en okapi, takahē y sengi | no |
| celacanto-1938 | proceso | PoC de los skills de críptidos (25 nov 2026): el redactor `ficha-trabajo` entregó con §3b, `caso:check` y sondas en cero y aun así hubo 13 hallazgos (4 MEDIA); `caso:check` marcó 0 de 13. El verificador de la ficha de críptido encontró en G tres huecos del skill: tier de un ejemplar físico, `probability` de un taxón confirmado y `seoDescription`/`location` fuera del brief | no |
| celacanto-1938 | proceso | Cierre de la PoC de críptidos (25 nov 2026, decisión del dueño): `speciesDescribed: true` en las cinco fichas (`probability` de 99–100 a 1; E43c y el componente «Qué fue» lo respetan); grupo «Especies descubiertas» para okapi y saola; tier de un ejemplar físico: S con análisis publicado y operadores que firman. Un clasificador independiente, sin ver las propuestas, coincidió: celacanto, okapi y saola A→S, sengi S, takahē A. Quedan por confirmar las precisiones de la regla (el nombre del grupo nuevo es provisional) | no |
| sengi-somali-2019 | cifra/hora | MEDIA (Heritage et al., PeerJ 8: e9652, resultados): «descendiente» de *Petrodromus* y *Petrosaltator*; el artículo dice que es grupo hermano de esa rama y que se separaron hace 20,6 millones de años según su modelo de tiempos | no |
| sengi-somali-2019 | cifra/hora | MEDIA (métodos): «los ocho ejemplares… su ADN está en una base pública»; solo se secuenciaron tres, uno por cada sitio nuevo | no |
| sengi-somali-2019 | atribución | MEDIA (discusión): «propusieron a la UICN» cuando el artículo habla en futuro («Our recommendation to the IUCN… will be») | no |
| sengi-somali-2019 | omisión | BAJA (métodos): «había visto sengis» omitía «o posibles avistamientos»; el artículo no dice que otras dos personas fueran «conocedores de la zona» | no |
| sengi-somali-2019 | cifra/hora | BAJA: «ejemplares del norte de Somalia» (casi todos, no todos); «el artículo corrige la fecha» tras la nota de prensa parecía corregirla a ella, y corrige la literatura; «se debía» donde el artículo dice «parece deberse»; «wali sandheer, nariz larga» (solo *sandheer* significa eso) | no |
| sengi-somali-2019 | omisión | BAJA, sin parche en prosa (regla `añade`; fue a `evidence`): los autores dicen que los registros junto a la frontera indican que la especie vive hoy en Yibuti, Somalia y Etiopía | no |
| sengi-somali-2019 | ausencia | `caso:check` marcó dos ausencias que son la frase del propio artículo («We found no evidence… in Djibouti»), ya atribuida al artículo y limitada al equipo: falso positivo previsible cuando la fuente habla en primera persona del plural | sí |
| sengi-somali-2019 | lectura | `caso:check` avisa de una frase de 73 palabras en `whyMatters_en`; queda para la lectura ciega de la tanda | sí |
| sengi-somali-2019 | clasificación | Para el dueño, sin parche: tier S (ADN de procedencia conocida, regla 3) frente a A en celacanto, okapi, saola y takahē; y `probability: 99` frente a un caso resuelto. Que un ejemplar de museo no cuente como instrumento y el ADN sí es lo que separa S de A | no |
| takahe-1948 | omisión | ALTA (Turbott, Notornis 4(5), p. 111): la ficha contraponía la estimación de unas 100 aves de Falla con el DOC y callaba la de Turbott, una fuente que ella misma cita: población de verano en menos de 20, con cinco parejas en la temporada de 1949-50. La cifra entró en `evidence` (regla `añade`); la frase de «Por qué importa» sigue contraponiendo solo a Falla y al DOC | no |
| takahe-1948 | omisión | MEDIA (Reid, Notornis 21(4), pp. 281-282): «extinta de manera oficial» sin matiz; Reid escribe «officially» entre comillas, no halla ninguna referencia anterior que la declare extinta y recoge la política de silencio (W. E. Parry, 26 nov 1937: no divulgar información distinta sobre especies creídas extintas) | no |
| takahe-1948 | omisión | MEDIA (DOC, «The takahē story»): el viaje de abril de 1948 se contaba como una salida a cazar ciervos; Orbell combinó cazar ciervos con buscar el takahē | no |
| takahe-1948 | atribución | BAJA (cuatro): «según él» donde la fuente dice Hall-Jones; antecedente ambiguo de «no halló ninguna referencia» (Reid escribe «other»); «presión» donde NZ Bird Notes dice «predator pressure» (los ciervos no lo son); los 436.000 acres son de la reseña de Falla en el boletín, no una nota propia del boletín | no |
| takahe-1948 | cifra/hora | BAJA: «1948-1950» y Turbott lista también a Duff 1951; «dos expediciones en 1949» sin decir que fueron enero y agosto; «otra partida de cazadores» presuponía lo que la frase deja abierto | no |
| takahe-1948 | ausencia | `caso:check` marcó la ausencia atribuida a Reid y es correcta, pero su alcance es más estrecho de lo que parece: Reid niega que haya un texto que declare extinta la especie, no que se la creyera extinta | sí |
| takahe-1948 | clasificación | Para el dueño, sin parche: tier A, y `probability: 99` frente a un ave descrita en el siglo XIX y reobservada por científicos en un año. La regla 1 («otra hora no corrobora») no dice si el suceso de un taxón Lázaro es la fecha del hallazgo o la existencia de la población, y de eso depende A o S | no |
| okapi-1901 | atribución | MEDIA (PZS 1901 II, pp. 279-280): «Lankester presentó el cráneo mayor» el 18 de junio; las actas dicen que se mostraron la piel y los dos cráneos y que se leyeron observaciones de Lankester. El 17 de junio como llegada lo da el propio Lankester, así que el choque con «julio» es suyo consigo mismo | no |
| okapi-1901 | atribución | MEDIA (Trans. Zool. Soc. 16, p. 282): las tiras «de otro individuo» eran una inferencia; Lankester escribe que la comparación no deja duda de que eran de un okapi y por eso se mantiene el nombre *johnstoni*; «del mismo animal» podía leerse como el mismo ejemplar | no |
| okapi-1901 | atribución | MEDIA (Trans. 16, pp. 279, 282-284): «la categoría que le pusieron los europeos»; la memoria atribuye la comparación con el asno y la cebra también a los nativos, y en Stanley los wambutti «knew a donkey» | no |
| okapi-1901 | omisión | MEDIA (Trans. 16, p. 280): Eriksson ya describía en su nota las pezuñas como las de un antílope antes de que Johnston «viera» que eran hendidas; la nota decía además que enviaba una piel, un cráneo y otro cráneo | no |
| okapi-1901 | omisión | MEDIA (PZS 1900, p. 775; Trans. 16, p. 280): dos o tres tiras; la carta de agosto de 1900 habla de dos y la tercera aparece solo en la de noviembre de 1901; la ficha decía declarar el conflicto y no lo declaraba | no |
| okapi-1901 | omisión | MEDIA (Trans. 16, p. 306): «dos terceras partes de su tamaño» sin su matiz: el cráneo del macho adulto de Bruselas mide solo 2 mm más que el mayor de Johnston y la diferencia podría ser de sexo; la lámina dice «not adult, but very nearly full-grown»; el apéndice ocupa pp. 304-307 | no |
| okapi-1901 | cifra/hora | BAJA (ocho): «Sclater publicó» el 5 feb (la nota se leyó en la sesión); llegada de las tiras «ese mes» es dato de Lankester, las actas dicen «just received»; cebras y asnos «evitan los bosques» (la fuente dice los équidos del tipo de la cebra); «oscuro por arriba» no lo dicen los informantes; sexo «sugerido en 1902» ya figura en el resumen de 1901 («might be a female two-thirds grown»); nota que atribuía el pelo a una cebra a Ridewood, que solo dijo no ver diferencias (fue Ewart); Eriksson fue comandante del fuerte según The Times; inciso ilegible en la primera frase de «Por qué importa» | no |
| okapi-1901 | forma | Un parche del verificador introdujo la muletilla «sin duda» (E56) en `whatHappened` y en `evidence[5]`; la corrigió el orquestador con la formulación de la fuente («la comparación no dejaba duda de que eran de un okapi»). Los parches pueden meter lo que /redaccion §7 prohíbe | no |
| okapi-1901 | proceso | Dos notas de fuente describían qué leyó el redactor («Se leyeron las secciones I, II, V, VI y VII…», «texto leído en el escaneo»): voz del redactor que /redaccion §7 prohíbe y que /nuevo-caso no dice dónde registrar | no |
| okapi-1901 | clasificación | Para el dueño, sin parche: (1) el tier A por la regla 11 no encaja, porque Eriksson recogió el ejemplar pero no opera ningún instrumento; el argumento bien aplicado es la regla 3 («sin testigos», A) o la 7 (S) con Ridewood, Ewart y Lankester como operadores del análisis; (2) el grupo `lazaro` es incorrecto: el okapi nunca se dio por extinto, era un animal desconocido (igual que la saola); (3) `probability: 100` («sin explicar») para un animal identificado y nombrado en 1901 | no |
| saola-1992 | omisión | ALTA (Kemf 2013, p. 7; Smithsonian 2008): la hembra cautiva de 1996 «murió por una dieta inadecuada» tras «tres semanas» es la versión de Kemf; Smithsonian, fuente también citada, dice que murió 18 días después de la captura, que estaba preñada y que no pudieron determinar la causa. La ficha daba solo una versión como hecho; ahora se atribuye a Kemf y la otra entra en `evidence` | no |
| saola-1992 | atribución | MEDIA (iNaturalist, obs. 255606): el 1 jun 2004 es la fecha de la observación, no de la toma; la nota dice que las demás fotos son de entrevistas con cazadores ka tu, salvo la primera (un ejemplar decomisado) y la última, y deja abierta la autoría material con «(Minh Hoang)» | no |
| saola-1992 | cifra/hora | MEDIA (comunicado de la UICN, 2012): «el último registro confirmado en libertad antes de 2012»; el límite que da la fuente es la captura de 2010 | no |
| saola-1992 | omisión | MEDIA (Cell 2025, STAR Methods y tabla S4): «volvió a esas mismas muestras»; eran «primarily» las del descubrimiento, más muestras añadidas; 11 de las 31 llevan registro de 2009 o 2016 | no |
| saola-1992 | atribución | BAJA (ocho): el tráfico ilegal como certeza (los autores lo ven solo posible; lo más probable es que alguien trasladara el cuerno); MacKinnon «zoólogo de WWF» (Kemf lo llama biólogo y no dice WWF); la ausencia del resumen sin atribuir («ningún científico lo ha visto vivo» es de Cell 2025); «bióloga Elizabeth Kemf» (la fuente solo dice PhD); el origen del nombre es de los aldeanos que cita Kemf, no de Kemf; las dos crías entregadas en junio de 1993 (Smithsonian); la frase que cerraba las divergencias llamaba comunicado a un reportaje; la apertura de «Por qué importa» con fórmula «al revés» y «no fue X, sino Y» | no |
| saola-1992 | ausencia | El verificador comprobó las ausencias del encargo (`told Kemf`, «ninguno sobrevivió», «ningún científico lo ha visto vivo»): solo la del resumen carecía de atribución. El «17 jul 1992» no está en ninguna fuente citada, y los 18 días sí (Smithsonian) | sí |
| saola-1992 | proceso | Con la tabla S4 de Cell (suplemento) se pudo leer la procedencia por muestra: PMC bloquea la descarga directa con un reto de JavaScript, y el suplemento sale por el endpoint `supplementaryFiles` de Europe PMC (un zip). Útil para cualquier ficha con artículo de PMC | no |
| saola-1992 | clasificación | Para el dueño, sin parche: el verificador propone **S** por la regla 7 (Nature 1993 y Cell 2025 son dos análisis institucionales que se corroboran, con operadores que firman) y, por el método de dos pasos, otro agente debería verificarlo; el redactor dejó A por no haber leído la procedencia (ahora leída en la S4). `probability: 99` sobre un bóvido descrito en 1993; y el grupo `lazaro` no encaja con una especie que nunca se había descrito | no |
| cuero-chupacabras-2007 | cifra/hora | MEDIA (Scientific American, 13 ago 2008): «en agosto de 2008» como fecha de la grabación del ayudante del sheriff es la fecha del blog, que no da cuándo se grabó; los rasgos del animal los describe Biello con «appears to have» y la ficha los daba como hechos | no |
| cuero-chupacabras-2007 | atribución | MEDIA (comunicado de Texas State, 1 nov 2007): la frase sobre las «fotos borrosas» se atribuía a Forstner; va fuera de sus comillas y es del comunicado | no |
| cuero-chupacabras-2007 | omisión | MEDIA (Texas Parks & Wildlife, sep 2010): faltaba la frase de John Young sobre el «99 % coyote»: «that other 1 percent is dog». Entra en `evidence`; refuerza la clase ordinaria | no |
| cuero-chupacabras-2007 | atribución | MEDIA (Commons, historial y registro de subida): la descripción de la imagen afirmaba «ni de la misma fecha» sin fecha comprobada y citaba la página de Commons como fuente de la autoría, que una IP borró en 2009; la autoría sobrevive en la primera revisión y en el registro de en.wikipedia | no |
| cuero-chupacabras-2007 | atribución | BAJA (seis): la AP no habla de «un camino» (solo CBS); Canion «sospechaba», no estaba «convencida» (también en la descripción SEO); anunció la universidad, no el laboratorio; la descripción de la cabeza es del narrador de la AP, no de Canion; las pruebas «ya estaban en marcha»; «para entonces» remitía al 1 de noviembre con un dato del 31 de agosto | no |
| cuero-chupacabras-2007 | paridad ES/EN | BAJA: «Phyllis» en `classBasis` frente a «Phylis» en el resto (CBS también escribe Phylis); «multiplied a fragment by PCR» por «amplified»; `name_en` decía «tests the DNA» y el ES no | no |
| cuero-chupacabras-2007 | clasificación | Tier A confirmado por redactor y verificador: el comunicado nombra a los operadores y el método, pero no lo firman ellos ni publica la secuencia, el porcentaje ni el registro de GenBank (mismo criterio que las momias de Lima). Reparto coherente: el límite del ADN mitocondrial deja abierta la ascendencia paterna, que sigue siendo ordinaria (coyote × perro). Primera ficha del chupacabras, entrada con la regla del 25 nov 2026 | no |
| cuero-chupacabras-2007 | proceso | Una imagen de Commons puede tener la descripción vigente reescrita por cualquiera: para autoría y descripción hay que leer la primera revisión del historial y, si vino de otra wiki, el registro de subida | no |
| plains-huellas-2003 | cifra/hora | MEDIA (escaneo del Clark Fork Valley Press, créditos de foto): el artículo trae cinco fotos (tres de Ed Moreth, dos de Colleen Mesing), no cuatro; dos son de huellas | no |
| plains-huellas-2003 | atribución | MEDIA (portada, última columna): Mesing dice que no pudo probar «where they came out in the woods because they faded off in the slush»; la ficha lo daba como «de dónde venían» y por el suelo pedregoso, que es otra frase | no |
| plains-huellas-2003 | lectura | BAJA: «vivía al lado» y «a 50 yardas» se daban como incoherencia y concuerdan; «a unas millas por River Road» rellenaba una cifra que tapa una mancha del escaneo | no |
| plains-huellas-2003 | cifra/hora | BAJA (pág. 2): «about 3:30 the same day» sin a. m. ni p. m.; tras el hallazgo de las 3 p. m. podía leerse como posterior, se aclara que el artículo no lo dice | no |
| plains-huellas-2003 | forma | BAJA: la fecha visible de la portada es «…ry 15, 20» (no «…y 15, 20»), leída a 400 ppp | no |
| plains-huellas-2003 | atribución | BAJA (pág. 2): «Fish and Game» se glosaba como el departamento de pesca y fauna de Montana; el artículo no identifica el organismo | no |
| plains-huellas-2003 | clasificación | Tier B confirmado (regla de entrada: prensa de la época con fecha, lugar y testigos con nombre). La clase ordinaria (oso, primera impresión de Rohweder según Petersen) es una propuesta débil, no refutada: los testigos la discuten y el registro no la desmiente; el fraude lo plantea el propio artículo. Primera ficha que sale de un artículo de prensa de la entrega del Servicio Forestal | no |
| plains-huellas-2003 | lectura | Lector ciego ES (Opus, 6/10): corregido «pie de foto» (se leía como el pie de la huella), «dos horas y 100 yardas» (eran dos horas de búsqueda y 100 yardas de huellas) y la foto de los Petersen citada sin presentar. Anotado y no tocado: el resumen inicial que se repite, el cierre de archivo, y huellas perdidas «por el suelo pedregoso» y «por la nieve medio derretida», que son dos frases de Mesing en la propia fuente | no |
| mothman-1966 | clasificación | Paso a críptidos (26 nov 2026, decisión del dueño). MEDIA (Keel, FSR 14(4), pp. 7, 11-12): la tesis de Keel de 1968 es de ovnis («Is "Mothman" a Ufonaut?», «terrestrials or terrestrial-type beings»), no interdimensional; extraterrestre e interdimensional estaban invertidos (0,03/0,05 → 0,05/0,03). `patterns: ["8d"]` era un patrón UAP arrastrado; pasa a `[]`. Tier B confirmado (prensa de la época con testigos y funcionarios con nombre) | no |
| mothman-1966 | omisión | MEDIA (Reed, Skeptical Inquirer 2022): el sheriff del condado de Mason, George Johnson, lo atribuyó en 1966 a una garza («freak shitepoke», Williamson Daily News); la ficha daba la garza solo a Reed (2022). Entra en `classBasis` y `evidence` | no |
| mothman-1966 | omisión | MEDIA (Audubon 2018; Reed 2022): faltaban las menciones a fraudes probables y adornos en algunos avistamientos posteriores; respaldan el 0,02 de `fraude` | no |
| mothman-1966 | atribución | MEDIA (FSR 14(4), p. 11): Keel no «admitió» un ave: escribió «some kind of huge and unclassified bird», quizá llevada a la zona «to spread confusion» | no |
| mothman-1966 | clasificación | MEDIA: «Todas las explicaciones propuestas son aves» era falso (Keel liga el Mothman a los ovnis; Audubon recoge la lectura extraterrestre y la interdimensional); pasa a «las explicaciones ordinarias propuestas» | no |
| mothman-1966 | cifra/hora | BAJA (FSR 14(4), p. 13, tabla): los 26 avistamientos de Keel van de septiembre de 1966 (Scott, Mississippi) a noviembre de 1967, no desde noviembre; hay casos en Ohio y Kentucky | no |
| mothman-1966 | ausencia | BAJA: «Tampoco hay fotografía ni resto físico» en voz absoluta; pasa a «no se conoce» | sí |
| mothman-1966 | proceso | La categoría nueva «winged humanoids» es término establecido (Fortean Times 156, 2002; Coleman 2002; Strickler 2017); Gerhard (2013) usa «flying humanoids» y sale del `origin`. El verificador objetó «(hombres polilla)» en la etiqueta española por no traducir el término; el dueño eligió «Humanoides alados» (26 nov 2026) | no |
| mothman-1966 | lectura | Lector ciego EN (Opus, 6/10): corregidos calcos («Against eyeshine», «Reed found inaccurate the claim», «Nor is any photograph… known», «The ordinary explanations… are birds»; los dos últimos venían de parches del verificador) y el primer avistamiento de la tabla de Keel (septiembre, Mississippi), que chocaba con «entre noviembre de 1966» sin explicar. Anotado y no tocado: la entradilla que se repite y la atribución encadenada en el debate de la grulla | no |
| arteaga-hombre-pajaro-2021 | atribución | MEDIA (Vanguardia, 22 jul 2021): «un funcionario con nombre que estuvo allí»; Martínez Mata habla por su corporación («nosotros fuimos los primeros»), no dice que fuera en persona | no |
| arteaga-hombre-pajaro-2021 | atribución | MEDIA (Vanguardia, nota de contexto): el título citado estaba recortado; termina «en Coahuila, Nuevo León y Tamaulipas» | no |
| arteaga-hombre-pajaro-2021 | proceso | MEDIA (privacidad, control pedido por el dueño): la edad del testigo, junto a la comunidad pequeña, los avisos repetidos y lo dicho de sus consumos, estrechaba quién es; se quitó de resumen, relato, evidencia y nota. Lo de su salud y sus consumos ya iba atribuido, literal, al director de Protección Civil | no |
| arteaga-hombre-pajaro-2021 | atribución | BAJA: «las autoridades concluyeron» ponía sujeto a una pasiva de Vanguardia («se ha llegado a la conclusión»), atribuida al director | no |
| arteaga-hombre-pajaro-2021 | cifra/hora | BAJA: «lo contaron dos medios» y luego nombraba tres | no |
| arteaga-hombre-pajaro-2021 | clasificación | Tier B confirmado (prensa de la época con fecha, lugar y un funcionario con nombre); la clase ordinaria (alucinación) la nombra el director en Vanguardia, como apreciación y no dictamen. Primer suceso latinoamericano de «Humanoides alados» | no |
| arteaga-hombre-pajaro-2021 | lectura | Lector ciego ES (Opus, 6/10): corregidos «vecino de Saltillo por el este (Coahuila)» (ambiguo), «sus generales» sin glosar, la frase sobre la presencia de la Fiscalía y «un funcionario con nombre», que sonaba a lista de control. Anotado y no tocado: el arranque que repite el resumen y la segunda mitad, de tono de verificación | no |
| san-agustin-globster-1896 | cifra/hora | MEDIA (Science 5:476, cartas de Verrill del 12 mar y Lucas del 8 mar 1897): la retractación de Verrill ya estaba impresa el 5 de marzo, un mes después de nombrar Octopus giganteus; la ficha decía «dos meses después» | no |
| san-agustin-globster-1896 | omisión | MEDIA (AJS abr 1897, p. 355; American Naturalist p. 304): cuando la masa se excavó y movió no apareció ningún brazo («proved to be erroneous»); la ficha decía que nadie pudo comprobarlos | no |
| san-agustin-globster-1896 | atribución | MEDIA (Pierce et al. 2004, p. 126): la comparación de la masa chilena con Florida en 2003 la hicieron «novices» ante fotos de internet, no quienes la vieron en la playa | no |
| san-agustin-globster-1896 | atribución | MEDIA (Science 5:476): la «vejez» del cachalote no está en esa carta, y faltaba «but is at present the most plausible» | no |
| san-agustin-globster-1896 | cifra/hora | MEDIA (Pierce 1995, pp. 219-220): la masa de las Bermudas es del verano de 1988; el 1995 de Pierce 2004 es un error (el artículo de 1995 se recibió en octubre de 1994). Se corrige también en mancha-chile-2003, que heredaba la fecha de 2004 | no |
| san-agustin-globster-1896 | atribución | BAJA (tres): «probablemente un pulpo» en la nota de febrero; masa de las Bermudas de «un vertebrado de sangre fría» (no «un pez»); en `classBasis` faltaba que una comparación química dejó la muestra cerca de la piel de una rana | no |
| san-agustin-globster-1896 | clasificación | Tier S confirmado por la regla del ejemplar físico: Pierce 1995 analiza tejido del cadáver de 1896 (Webb lo puso en formol; la Smithsonian lo conservó; Gennaro lo estudió) con cuatro autores que firman; sin número de catálogo, que la regla no exige. Pista sin comprobar: USNM 149380 (jaxshells) | no |
| gloucester-serpiente-marina-1817 | atribución | MEDIA (informe de 1817, págs. 47-48; Journal de Physique 86, págs. 304 y 466): la comisión no clasificó las declaraciones según encajaran, sostuvo que lo que los testigos daban como hecho encajaba con la culebra; quien negó la unión fue el resumen de abril de la revista, y Lesueur no opinó sobre el animal del puerto, solo deshizo el género | no |
| gloucester-serpiente-marina-1817 | atribución | MEDIA (informe, págs. 38 y 50; Journal, pág. 466): la culebra la exhibió como cría su dueño (la comisión la dio «probablemente» por la misma especie), y Lesueur disecó parte de ella sin fecha; lo de 1818 es la publicación | no |
| gloucester-serpiente-marina-1817 | cifra/hora | MEDIA (informe, pág. 21, Bragg): los 14 o 15 pies eran de largo a la vista, no de altura fuera del agua | no |
| gloucester-serpiente-marina-1817 | omisión | BAJA (Oudemans 1892, pág. 388): la hipótesis del atún no nace con France 2019; ya en 1819 se identificó como «a large tunny» un animal tomado por la serpiente. También: el resumen de abril aceptaba la culebra como especie nueva y Lesueur rechazó el género «du moins d'après ce petit individu» | no |
| gloucester-serpiente-marina-1817 | atribución | BAJA (tres): Pontoppidan era obispo de Bergen, no «noruego»; «Todas parten de las mismas declaraciones» era falso para Nickell; «a dos remos» por «a dos largos de remo». Se quitaron además dos frases prescindibles (la testigo sin datos y las distancias de la culebra, ya en `evidence`) | no |
| gloucester-serpiente-marina-1817 | clasificación | Tier A confirmado para los avistamientos; la disección de la culebra no sube a S porque no registra el animal del puerto (precisión 1). `fraude` 0,02 e `interdimensional` 0,01 no tenían fuente y pasan a `indet` (probability 38 → 40) | no |
| alecton-calamar-gigante-1861 | omisión | ALTA (Comptes rendus 53, págs. 1265 y 1267): la ficha decía que en 1861 la existencia de estos animales «todavía se discutía»; en la misma sesión Moquin-Tandon escribe «il est bien reconnu aujourd'hui qu'il existe dans l'Océan des Céphalopodes énormes» y Milne Edwards habla de especies ya señaladas. Solo Bouyer escribe «existence contestée» | no |
| alecton-calamar-gigante-1861 | atribución | MEDIA (Verrill 1880, pág. 238): el animal de Jutlandia de 1853 es la base de Architeuthis monachus según Verrill; «A. dux» es lo que dijo Milne Edwards, y la ficha lo daba como hecho | no |
| alecton-calamar-gigante-1861 | omisión | MEDIA (Bouyer 1867, tabla de grabados): la lámina «Le poulpe géant» se hizo sobre un croquis de M. Rodolphe, oficial de la marina; la descripción decía que no se sabía en qué se basó | no |
| alecton-calamar-gigante-1861 | ausencia | MEDIA (Comptes rendus 53, págs. 1264 y 1266): «ninguno de los dos textos dice si una hora marca el avistamiento»; Berthelot dice que la tripulación lo vio hacia las doce y media, Bouyer que lo encontró a las dos | sí |
| alecton-calamar-gigante-1861 | atribución | BAJA (tres): «los dos pasajes más importantes» de la carta, no «los principales»; el libro de 1867 da 18 pies de la cabeza a la cola y dice «no lo vio soltar tinta»; voz del redactor en la nota de la fuente | no |
| alecton-calamar-gigante-1861 | clasificación | Tier A confirmado (informe de primera mano a los dos días; tripulación = un testimonio; el trozo de cola no tiene análisis publicado). `no_catalogada` con `speciesDescribed` defendible por coherencia con takahe-1948, con la tensión de que Architeuthis estaba descrito desde 1857: la glosa de «Especies descubiertas» queda para el dueño (26 nov 2026: decidió ampliarla a los animales conocidos solo por restos) | no |
| sykes-pelos-anomalos-2014 | clasificación | ALTA: tier S → A. El análisis está firmado por cinco autores, pero la tabla 1 solo da el país o estado de cada muestra, sin quién la envió ni dónde o cuándo se recogió (las del Himalaya, una anécdota con un cazador sin nombre); mismo caso que los pelos del FBI («sin procedencia de campo»), no como yeti-adn-2017 | no |
| sykes-pelos-anomalos-2014 | atribución | MEDIA (corrección, Proc. R. Soc. B 282:20150892): la afiliación de Sykes no era el Instituto de Genética Humana sino Wolfson College; la nota decía que la corrección no se consultó | no |
| sykes-pelos-anomalos-2014 | omisión | MEDIA (respuesta de Melton, Sartori y Sykes 2015): los propios autores admitieron que la coincidencia era con un oso polar actual de las islas Diomede, no fósil; el resumen dejaba vigente la lectura corregida | no |
| sykes-pelos-anomalos-2014 | atribución | MEDIA: «vienen del relato de quien las entregó» (el artículo no dice quién las entregó), y «28 de mamíferos actuales que vivían donde se recogió el pelo» (el artículo dice «within their normal geographical range», y tras la corrección también los del oso polar son de un animal actual) | no |
| sykes-pelos-anomalos-2014 | atribución | BAJA (ocho): colores «color arena o pardo rojizo» y «pardo dorado»; «los autores», no «Sykes»; ocho osos en Edwards y Barnett, no cinco más los europeos; «fue el que más se difundió» sin fuente; faltaba Nepal en el lugar; Icon Films financió también Lan 2017; lo de los lugares de origen declarados era solo de los pelos del Himalaya | no |
| sykes-pelos-anomalos-2014 | proceso | El verificador confirmó que yeti-adn-2017 escribía «unos 10» años para el pelo de Bután donde la respuesta de Melton dice «>10 years old» (glosa de Gutiérrez y Pine); corregido en las dos lenguas | no |
| sykes-pelos-anomalos-2014 | lectura | Lector ciego ES (Opus, 6/10): corregidos «dijeron que era fósil» (no se sabía qué era fósil), «réplicas» (leído como experimentos repetidos), la frase de la hilera de citosinas («la compartían»), el error de GenBank, «unos 40 años antes» sin referencia, Ketchum sin su tesis (según el propio artículo, un híbrido de ser humano y otro mamífero) y el Archivo Heuvelmans sin glosa; un párrafo partido por E59. Anotado y no tocado: la historia del oso polar contada tres veces y el tramo final, que repite | no |
| gloucester-serpiente-marina-1817 | lectura | Lector ciego ES (Opus, 8/10): corregidos «publicó once sobre agosto», el salto de Foster al día 17 (cotejado: lo vio el 14 y el 17) y la fecha de Nash (el 14), «él la atravesó» (fue Norwood, según su declaración), el resumen sin firma del «Journal de Physique», la frase de Nickell sin verbo, «dos largos de remo» (Johnston declaró que podía tocarlo con el remo) y el capitán Beach sin presentar. Anotado y no tocado: Lesueur contado tres veces y los dos párrafos finales de recapitulación | no |
| alecton-calamar-gigante-1861 | lectura | Lector ciego EN (Opus, 7/10): corregidos «15 to 18 feet up to the head» (el francés dice «jusqu'à la tête»: sin contar la cabeza), la frase de monachus y dux (se quita el nombre de Milne Edwards, que el lector no necesitaba) y «by then a commander», que chocaba con el comandante de a bordo. Anotado y no tocado: las repeticiones del arranque (fecha, leguas, «two days later») y el párrafo de taxonomía | no |
| san-agustin-globster-1896 | lectura | Lector ciego EN (Opus, 5,5/10): corregidos el arranque, que repetía casi literal el resumen; «the 2004 article», que aparecía sin presentar; «223 per thousand» (de cada mil aminoácidos, también el 167 de Bermudas) y la distancia del temporal (dos millas al sur del varamiento). Anotado y no tocado: el párrafo de los brazos de Wilson, denso en cifras que se contradicen en la fuente, y el tramo de Bermudas | no |
| khumjung-cuero-yeti-1960 | atribución | MEDIA (Oryx 6(2), pág. 94): Osman Hill llama «debunked» al gorro; lo que juzga precipitado es zanjar toda la cuestión del yeti con él, no cerrar el caso del gorro | no |
| khumjung-cuero-yeti-1960 | atribución | MEDIA (Stars and Stripes, 11 dic 1960): el artículo dice «a remote Sherpa village» y no nombra Khumjung; sí lo nombran Hardie y Osman Hill | no |
| khumjung-cuero-yeti-1960 | ausencia | MEDIA (Oryx 6(2), pág. 94): «el informe de Burns no se publicó» no está en la fuente («a very detailed report sent to me»); se omitían además el leve parecido con el yak y los gránulos de pigmento de rasgo de simio | sí |
| khumjung-cuero-yeti-1960 | omisión | MEDIA (Hardie, Himalayan Journal 22; Ward, Alpine Journal 1961, pág. 343): Hardie da la fisiología como objetivo principal y Ward pone primero la investigación del yeti; la ficha daba solo la primera como hecho | no |
| khumjung-cuero-yeti-1960 | léxico/voz | BAJA (cinco): «la mayoría de los fenómenos atribuidos al yeti», «cuello o paletilla», «primate alto», la piel que «trajo» Hillary (no compró), Nevison fisiólogo; glosa sobrante en EN; el gorro de Namche presentado | no |
| khumjung-cuero-yeti-1960 | clasificación | Tier A → S por la regla del ejemplar físico: Heuvelmans firma y publica (J. Bombay NHS 58) la comparación morfológica de pelos del propio gorro, de procedencia conocida (Hillary), con una piel de serau de referencia; mismo umbral que okapi-1901. En contra: la carta no da medidas | no |
| khumjung-cuero-yeti-1960 | lectura | Lector ciego ES (Opus, 6/10): corregidos Hardie citado antes de presentarlo, «primate alto» (queda como cita de la nota), «serau del sur», el orden de los comités (Chicago, Londres y París, como Osman Hill), «No se conoce publicado» y el doble «mismo». Anotado y no tocado: el arranque lento, las repeticiones y el cierre de los monasterios | no |
| arun-huellas-yeti-1972 | atribución | MEDIA (Cronin 1979, pág. 169, conclusión 2): la comparación fue con huellas de todos los mamíferos grandes en la nieve, no con «huellas de oso del mismo valle» | no |
| arun-huellas-yeti-1972 | omisión | MEDIA (Cronin 1979, págs. 166-167): nieve «firm» y «crystalline», contra la «soft snow» con que Taylor explica la falta de uñas; debilita su argumento sin refutarlo, y el classBasis lo dice | no |
| arun-huellas-yeti-1972 | atribución | MEDIA (Cronin 1979, págs. 167-168; Oryx 1973, lámina): el libro no menciona una foto de McNeely; Oryx se la acredita | no |
| arun-huellas-yeti-1972 | atribución | BAJA (siete): los moldes no fueron solo de McNeely; enero de 1973 no fue «noticia pública»; hallux «oponible»; «macho joven o hembra»; dos frases de Taylor, no una; omisiones de las ramas de rododendro (pág. 170) y del mecanismo de las huellas de Smythe en Oryx (pág. 68) | no |
| arun-huellas-yeti-1972 | clasificación | Tier A confirmado (regla 4: la foto registra un efecto; regla 8: Cronin y Emery, un testimonio). Clase ordinaria 0,6 sostenida por Taylor, discutida y no refutada | no |
| arun-huellas-yeti-1972 | lectura | Lector ciego EN (Opus, 7/10): corregidos «standfirst», el cálculo de las 165 libras sin el peso de referencia (Cronin pesaba unas 185 con ropa y botas, pág. 170), la superposición de Taylor (dentro de cada marca, no huellas encimadas) y «the published excerpt» sin presentar (Scroll.in, 2019); un párrafo partido. Anotado y no tocado: repeticiones y el párrafo del cuerpo de Oryx | no |
| cannich-puma-felicity-1980 | atribución | MEDIA (museo de Inverness; Glasgow Herald 30 oct 1980, pág. 1): el desajuste con las descripciones lo dice el museo («Jessie Chisholm and the other eyewitnesses»); los dos felinos de Bettyhill y Farr son un dato aparte del Herald, y ninguna fuente dice que no encajaran con Felicity | no |
| cannich-puma-felicity-1980 | clasificación | MEDIA: «era, por tanto, una mascota perdida o abandonada» cerraba la vía del engaño, la única que propuso una persona con nombre en la época (Orbell, «a very nasty trick»); pasa a «más probablemente criado en cautiverio que salvaje». El reparto ordinaria 0,60 / fraude 0,37 no tenía frase de fuente que ordenara las dos vías; el dueño decidió (26 nov 2026) ordinaria 0,48 / fraude 0,49 / indet 0,03, clase «fraude» | no |
| cannich-puma-felicity-1980 | atribución | BAJA (siete): «pumas a la venta» lo dice el diario, no Orbell; el Herald recogió la especulación, no la barajó; ocho meses desde que puso la trampa, no desde que la construyó; la puerta se cerraba al entrar el animal; el informe de Cathcart cubría todo el asunto; la ausencia acotada a los números del 30 y el 31; «según el museo» | no |
| cannich-puma-felicity-1980 | lectura | Lector ciego ES (Opus, 7/10): corregidos los «tres años» frente a 1976 (el museo los hace empezar ese año), el terreno «de ella», la ley de 1976 (exige licencia, no «encareció»), la fecha de la muerte sin día y los dos felinos de Bettyhill y Farr situados en el Herald del 30. Anotado y no tocado: los tres párrafos finales de recapitulación | no |
| ness-nessiteras-1975 | atribución | ALTA (Skeptical Inquirer 9(2), pág. 154 y notas 36-37): lo del sonar colgando sale de los registros y de cuatro testigos con nombre; lo de la barca de remos, del libro de Witchell, no de testigos | no |
| ness-nessiteras-1975 | atribución | ALTA (Technology Review 78(5), pág. 33; Nature 259:76): la cámara de respaldo de 1975 colgaba de una barca según el propio artículo de 1976; solo en 1972 se dibujaba fija al fondo. La ficha mezclaba los dos años y daba Dinsdale por entrevistado | no |
| ness-nessiteras-1975 | atribución | MEDIA (cuatro): lo de la revisión de pares lo dice «Science News», no Davies; el informe de Gillespie lo cuenta Technology Review, no Nature; su «no veo fraude» es sobre las fotos de 1975; la publicación íntegra la concedió Greenwood | no |
| ness-nessiteras-1975 | omisión | MEDIA (dos): Razdan y Kielar dicen que se bajaron al agua la cámara y el sonar; el artículo de 1976, con Klein de coautor, daba los ecos de 1970 como objetos de 10 a 50 veces el tamaño de un pez | no |
| ness-nessiteras-1975 | atribución | BAJA (ocho): fotos de «cabeza» y «cuello»; «wildly miscalculated»; «probablemente» fuera del encuadre; los firmantes de Reading eran de Geología y Zoología; ISCAN; «separados» 12 pies; Dinsdale por relato publicado; seoDescription | no |
| ness-nessiteras-1975 | clasificación | Tier A confirmado (reglas 3, 6 y 7: instrumentos de una entidad privada, sin testigos del animal; regla 1 discutida en 1972 y sin base en 1975). Reparto 0,60/0,25/0,04/0,11 con frase de fuente en cada parte; el fraude se refiere al retoque de las versiones publicadas. Visual exento por licencia | no |
| ness-nessiteras-1975 | lectura | Lector ciego EN (Opus, 6/10): corregidos «On 1975 they cited», «floated», la noticia filtrada y la presentación sin presentar (el simposio de Edimburgo y la sala de los Comunes), la atribución en tres capas de Klein y «one of its skeptics». Anotado y no tocado: la densidad de nombres y los tres párrafos finales de recapitulación | no |
| terranova-globster-2001 | atribución | MEDIA (Carr et al. 2002, pág. 3): el músculo era una apariencia («appears to be a mass of decomposing muscle»), no una conclusión firme como la especie | no |
| terranova-globster-2001 | omisión | MEDIA (Carr et al. 2002, pág. 2): «No soft tissue or bones were present» estaba solo en evidence y choca con el músculo; pasa a la prosa | no |
| terranova-globster-2001 | ausencia | MEDIA: «el tejido no se examinó al microscopio» pasa a «el artículo no describe ningún examen al microscopio» | sí |
| terranova-globster-2001 | proceso | MEDIA (metadatos de archive.org): el escaneo de la BHL del que sale la copia de BioStor es CC BY-NC-SA 3.0, con permiso del titular, no CC BY-NC; corregido también en san-agustin-globster-1896, que traía el mismo error | no |
| terranova-globster-2001 | atribución | BAJA (ocho): secuenció Qiagen, no la Universidad Memorial; «dilute DNA»; «not infrequent»; los controles como hecho, no finalidad; dos datos de Pierce 2004 atribuidos a Carr; la nota del laboratorio revisada después de 2001; un inciso sin fuente en sources; calco en EN | no |
| terranova-globster-2001 | clasificación | Tier S confirmado (análisis de ADN publicado del ejemplar, cinco autores, muestras tomadas por el DFO con un coautor del DFO). Ordinaria 0,98 | no |
| terranova-globster-2001 | lectura | Lector ciego EN (Opus, 7/10): corregidos «masas alargadas» (la de Terranova era casi cuadrada) y Los Muermos y Nantucket sin presentar. Anotado y no tocado: la frase de la PCR, densa, y el «no tejido blando» de la fuente, que ya se cita literal | no |
| daedalus-serpiente-marina-1848 | omisión | MEDIA (Galbreath 2015): el dibujo del diario de Drummond anota «seven feet» y «thirty feet», distintos de su texto, y un oficial anónimo del Daedalus (The Times, 16 feb 1858) dio unas 10 millas por hora, no más de 200 yardas y unos 10 minutos; a evidence | no |
| daedalus-serpiente-marina-1848 | atribución | MEDIA: «el avistamiento que más se discutió en su época» no tiene fuente (Galbreath: «one of the most famous»); pasa a «reavivó el debate» (ILN, 28 oct 1848, pág. 264) | no |
| daedalus-serpiente-marina-1848 | atribución | BAJA (cinco): firmas de los grabados (Smyth grabador, Weedon dibujante); el dibujo de la cabeza se hizo en octubre, dos meses después; la distancia entre las dos posiciones (~39 km); «se vio» y no «Drummond lo vio» cinco minutos; «casi todo lo publicado» sin base | no |
| daedalus-serpiente-marina-1848 | clasificación | Tier B confirmado (regla 8 y plazo/regla 10; el diario de Drummond es privado y del mismo grupo). Reparto con frase de fuente en cada parte; la foca de Owen, discutida y no refutada. País NA por la costa más cercana (~530 km) | no |
| daedalus-serpiente-marina-1848 | lectura | Lector ciego EN (Opus, 7/10): corregidos la posición del capitán que la prosa no daba (ahora la distancia, unos 39 km, como en evidence) y la comparación con la verga. Anotado y no tocado: que, según el diario de Drummond, el capitán dijo ver la cola u otra aleta, frente a su «no tenía aletas» del informe; la ficha recoge las dos frases | no |
| catalina-pez-remo-2013 | atribución | MEDIA: los datos de los engrosamientos óseos (>3 m) y de los ovarios de 2,14 m salían de Paig-Tran 2016 y Forsgren 2017, que no estaban en sources (añadidos); la afiliación de Midway y Wagner no tenía fuente (quitada) | no |
| catalina-pez-remo-2013 | atribución | MEDIA (California Sea Grant, 21 oct 2013): que Love pasó el día con periodistas sale de esa nota y va atribuido; «casi todos de Santa Bárbara» no se puede comprobar (pasa a «encabezados por Armand Kuris») | no |
| catalina-pez-remo-2013 | atribución | BAJA (once): la tomografía fue en UCLA; la lista de pruebas es de la nota, no de Kohin; «la mayor parte de los relatos» y no «la prensa» llamaron R. glesne a estos peces; la nota de Sea Grant sí menciona el pez de Catalina; «sugieren»; «hasta ahora»; el registro 14 es de Santa Rosa; libras en EN; fecha de ABC; Dvorak y Catalano avisaron al Conservancy | no |
| catalina-pez-remo-2013 | clasificación | Tier S → A por decisión del dueño (26 nov 2026): el análisis publicado y firmado (Kuris et al. 2015) es de los parásitos, no de la morfología ni del ADN del pez, y la disección de Feeney y Lea no lleva firma; lectura estricta de la regla del ejemplar físico | no |
| catalina-pez-remo-2013 | lectura | Lector ciego ES (Opus, 7/10): corregidos «artículos científicos con autores», «se consideraba «everything»», «dio otro estudio» y los «cinco» de 2015 sin sujeto (varamientos en California). Anotado y no tocado: la ristra de estudios y las citas en inglés | no |
| puerto-rico-chupacabras-1995 | atribución | MEDIA (Gámez, El Escéptico n.º 5, pág. 58): el resumen daba la conclusión policial de los perros como del despacho de EFE, que solo se conoce por Gámez; ahora lo dice | no |
| puerto-rico-chupacabras-1995 | atribución | MEDIA (Friedman, The San Juan Star, 6 may 1996, transcripción de Princeton): la advertencia de Soto es «Hoy ataca animales, mañana puede atacar a la gente», no «es muy inteligente»; y no hay dos registros independientes, porque Gámez cita a Friedman | no |
| puerto-rico-chupacabras-1995 | atribución | MEDIA (chupa13): el texto de Martín es un fragmento en inglés, de comienzos de 1996, publicado por terceros en un grupo de noticias; las citas de García y Santana son traducciones de esa versión | no |
| puerto-rico-chupacabras-1995 | omisión | MEDIA (chupa13): Martín cita a un veterinario que ve «inteligencia» en las heridas y un análisis de sangre de Campo Rico «incompatible con cualquier especie conocida», sin laboratorio ni informe; a evidence. El reparto no cambia: esa tesis ya pesaba en no_catalogada y extraterrestre, y no tiene documento | no |
| puerto-rico-chupacabras-1995 | atribución | BAJA (cinco): Skeptical Inquirer de mayo-junio de 2025; páginas 58-63 de Gámez; «traumatismos»; la transcripción de Princeton con sus anotaciones; seoDescription atribuida | no |
| puerto-rico-chupacabras-1995 | clasificación | Tier B confirmado (regla de entrada: prensa de la época con nombres; ningún ejemplar analizado) | no |
| puerto-rico-chupacabras-1995 | lectura | Lector ciego ES (Opus, 6/10): corregidos la frase de Rapoport con cuatro incisos (partida en dos) y «que lo discutía» (Martín rebatía la conclusión). Anotado y no tocado: la cadena de «según X, que cita a Y», propia de un caso sin documento oficial, y las fechas de Tolentino, El Vocero y el nombre, que la fuente no ordena mejor | no |
| ciudad-juarez-pterodactilo-2026 | atribución | MEDIA (SDPNoticias, Chapín TV): los 66 millones de años los dan los especialistas, no Rodríguez; y la garza «con nombre» no tenía autor con nombre (la frase se contradecía con el classBasis) | no |
| ciudad-juarez-pterodactilo-2026 | omisión | MEDIA: la frase de la garza en SDPNoticias es casi idéntica a una publicación de @PajaritoTimes en X (15 nov), que la nota inserta; e IBTimes recoge que el paleontólogo Jevnikar vio el video como falso y que se dijo que la versión «mejorada» de Maussan usó IA. A la nota de la fuente y a evidence | no |
| ciudad-juarez-pterodactilo-2026 | ausencia | MEDIA: «la única respuesta oficial vino del municipio» pasa a «no se conoce otra respuesta oficial» (Snopes escribió al INAH y esperaba respuesta); «millones de pantallas» sin cifra en ninguna fuente | sí |
| ciudad-juarez-pterodactilo-2026 | atribución | BAJA (cinco): Snopes no dice que su clip sea diurno (la identificación con el de RT es una inferencia por el letrero «JALPAN», dicha como «parece»); «generated by or edited using»; las fechas del 14 y 15 son de grabación según las versiones; la cita de RT es traducción; la fecha del 29 de octubre, sin fuente en los medios que la dan | no |
| ciudad-juarez-pterodactilo-2026 | clasificación | Tier B confirmado (regla de entrada de prensa). Reparto revisado por decisión del dueño (26 nov 2026): fraude 0,55 / ordinaria 0,35 / indet 0,08 (antes ordinaria 0,52 / fraude 0,43): el fraude lo sostienen fuentes con nombre y la garza solo especialistas sin nombre; EFE no confirma qué es la silueta. Visual exento por licencia | no |
| ciudad-juarez-pterodactilo-2026 | lectura | Lector ciego ES (Opus, 6/10): corregidos «fue otra cosa» (lo que dijo Protección Civil) y la hora UTC innecesaria. Anotado y no tocado: la cantidad de videos, fechas y duraciones, propia de un caso de redes, y el párrafo de Monterrey | no |
| metepec-ser-2007 | atribución | ALTA (El Universal Estado de México, 2011): la versión del tití del trabajador Ángel Núñez está en la propia nota de 2011, no en una crónica posterior | no |
| metepec-ser-2007 | atribución | ALTA (Viceversa Noticias): el classBasis decía que el taxidermista «usaba ese nombre», el del trabajador; la fuente solo dice que «Ángel Palacios Núñez» era su nombre falso, y ninguna fuente une a las dos personas. Corregido también en el relato | no |
| metepec-ser-2007 | omisión | MEDIA (El Universal 2011): Maussan sí ofrecía «la prueba de ADN» en su sitio; lo que falta es el nombre de los científicos | no |
| metepec-ser-2007 | atribución | MEDIA: la ficha decía que el servicio forense de Lima «firmó» el análisis; según momias-lima-peritaje-2024, dio los resultados en público y no se conoce el informe publicado. Y el porqué de que la identificación del dueño sea tardía estaba mal razonado | no |
| metepec-ser-2007 | atribución | BAJA (cinco): Maussan «mostró fotos» en Laughlin; «contactó», no «llamó»; Naish «creía» que se emitió en Science Channel; «no es más que un mono tití» es del periodista, no cita de Núñez; ausencias en forma impersonal | no |
| metepec-ser-2007 | clasificación | Tier B por decisión del dueño (26 nov 2026): no hay prensa de 2007; lo primero legible es de 2011, y la ficha lo dice. Fraude 0,95 (Sutcliffe: «confessed hoax», «turned out to be a marmoset»). Visual exento por licencia | no |
| metepec-ser-2007 | lectura | Lector ciego ES (Opus, 7/10): corregidos la frase del dueño con el sujeto escondido (partida), el «rancho de caballos» que parecía el avícola, «ese mismo día» sin referencia (2 de diciembre, día de la emisión) y «dos figuras parecidas» sin término de comparación. Anotado y no tocado: el 90 % con primates frente al 99 % con humanos, que es la cifra de Maussan citada literal | no |
| sinaloa-onza-1986 | omisión | MEDIA (ISC Newsletter 5(1), pág. 3; 6(4)): la comparación de los huesos con tres pumas hembra la llamaba el boletín «very preliminary» y «still speculative», y la ficha la daba como hecho; es el dato que se opone a la clase | no |
| sinaloa-onza-1986 | atribución | BAJA (cinco): quien prestó el cráneo fue Ricardo Urquijo hijo; Jesús Vega no era «un vecino» según ninguna fuente; «puma» es epiceno; un enlace que no respondía era señal de la sonda, no un dato; páginas 1 a 6 del boletín | no |
| sinaloa-onza-1986 | clasificación | Tier S confirmado (análisis publicado y arbitrado del ejemplar del episodio, cinco autores, tejidos de la disección del 20 feb 1986; a diferencia de Sykes y del FBI, con procedencia de campo). Ordinaria 0,94. Visual exento por licencia | no |
| sinaloa-onza-1986 | lectura | Lector ciego EN (Opus, 7/10): corregidos el hijo Rafael frente a Ricardo hijo, el cráneo de Carpenter sin presentar y la frase del ADN mitocondrial (partida). Anotado y no tocado: la densidad de nombres y lugares secundarios | no |
| tecolutla-monstruo-casitas-1969 | atribución | MEDIA (Naish, Tetrapod Zoology 2008): las versiones populares (Palmar de Susana, campesinos, 22 m y 24 t) Naish las toma de un informe de Rafael A. Lara Palmeros (1994); la ficha solo lo nombraba para la carta de Heuvelmans | no |
| tecolutla-monstruo-casitas-1969 | proceso | MEDIA: el motivo de la exención de visual decía que las fotos del museo de Tecolutla eran de otro ejemplar; dos de los tres motivos eran de otra pieza de la sala. Corregido a «procedencia no documentada» en el código y en docs/registros.md | no |
| tecolutla-monstruo-casitas-1969 | atribución | BAJA (cuatro): Naish explica los «cuernos» por la mandíbula, que Villa dice que no existía; «sobre todo» la musculatura del lomo; «el artículo de Villa» sin elegir año; título de la nota de NOAA | no |
| tecolutla-monstruo-casitas-1969 | clasificación | Tier S confirmado (análisis morfológico publicado del ejemplar, firmado por Villa). Ordinaria 0,98. Visual exento por licencia | no |
| tecolutla-monstruo-casitas-1969 | lectura | Lector ciego EN (Opus, 6/10): corregidos la frase del machete con el objeto al final, «más de 54 años» sin punto de partida, el nombre de la cooperativa y «neither point». Anotado y no tocado: el arranque que repite el resumen y los párrafos de erudición | no |
| buga-esfera-2025 | cifra/hora | ALTA (El País de Cali, 12 oct 2025): la esfera pasó de dos a «diez kilos», no «diez días» (la frase EN quedó rota); y Arias no habló con el diario: lo cuenta Vélez, al que entrevista El País | sí |
| buga-esfera-2025 | atribución | MEDIA (cuatro): Vélez es accionista de Germany Company, no dueño; Infobae atribuye el informe a la UNAM y es Metabunk quien muestra que lo difundió Maussan en Facebook; faltaba Garry Nolan («en un 99 % un artefacto terrestre», Infobae 14 jun 2025); el resto de atribuciones a terceros | no |
| buga-esfera-2025 | atribución | BAJA (seis): la custodia de la policía bancaria la narra UnoTV, no Maussan; Garrido «vinculado a la investigación»; Cherkinsky no es «químico» en ninguna fuente; los foraminíferos de la carta, error de plantilla según Metabunk; ausencias impersonales; la fecha del video de Maussan (29 abr 2025). Además, «académicos» generalizaba y Yumbo no es vecina (70 km) | sí |
| buga-esfera-2025 | clasificación | Tier B confirmado (reglas 6 y 8; sin documento oficial). Fraude nombrado por Dunning (procedencia de los videos) y Guarín (opinión sin examen); indet 0,08 como incertidumbre, sin frase que argumente contra la causa ordinaria. Visual exento por licencia | no |
| buga-esfera-2025 | lectura | Lector ciego ES y EN (Opus, 7/10 los dos): corregidos la resina sin situar en el resumen, «ten» sin unidad, la frase de Metabunk con cuatro objeciones (partida) y José Manrique sin presentar. Anotado y no tocado: el orden de las fechas de mayo y las capas de «según», propias de un caso sin documento oficial | no |
| hoeven-van-den-broeke-2018 | omisión | MEDIA (Oomen 2018; Talbott, VideoProof.pdf, págs. 4-5): Gazecki no «llevaba años de su lado»: lo filmó por primera vez en diciembre de 2010, a través de Talbott, y no tuvo contacto con él entre 2011 y 2018 | no |
| hoeven-van-den-broeke-2018 | cifra/hora | MEDIA: Oomen publicó tres videos, no dos («Maria» y «UFO» eran pies de fotos fijas); los metadatos de esas fotos dan la madrugada del 18 de agosto (1:28 y 1:36), no la medianoche del 17 | no |
| hoeven-van-den-broeke-2018 | atribución | MEDIA (seis): «I feigned ignorance»; «no volvió a verlo» sin fuente (Gazecki «se retiró»; Oomen habla de una confrontación); Talbott no es la única fuente del ser índigo (remite a la web de Van den Broeke); el vínculo de método con el ser índigo lo ponía la ficha, no una fuente; lo que muestran los videos, atribuido; el classBasis daba por opuesta una versión que admite los recortes | sí |
| hoeven-van-den-broeke-2018 | atribución | BAJA (seis): la nota de las 13:03; «poging tot karaktermoord» y que se negó a pagar; «al parecer» para The Bigger Picture Event; «un movimiento parecido»; la identificación por Omroep Brabant; el barrido de visual (YouTube y fotos fijas). Además, «presentado como recibido por vía paranormal» no está en la fuente de Skepsis: quitado | no |
| hoeven-van-den-broeke-2018 | clasificación | Reparto revisado con el método de dos pasos: las dos versiones admiten los recortes, así que ordinaria 0,02 e indet 0,03 no tenían frase de fuente; pasa a fraude 0,98 / indet 0,02 (probability 2). Tier B por decisión del dueño (28 nov 2026): los videos Live tienen dueño identificado, pero solo los custodian partes de la disputa (analogía con la regla 11). Las citas de la nota 266326 de la Halderbergse Bode se verificaron solo con WebFetch | sí |
| hoeven-van-den-broeke-2018 | lectura | Lector ciego ES y EN (Opus, 6/10 los dos): corregidos el «lo» del título, quién publicó la respuesta (el semanario), «16 años» sin referencia, el «se hizo el desentendido» que parecía contradecirse, la frase de la edición sin verbo, «muchas» sin sustantivo y la glosa de «genverbrander». Anotado y no tocado: el orden cronológico con dos párrafos de 2012 antes de la escena de 2018 y la cantidad de nombres propios | no |
| hoeven-van-den-broeke-2018 | clasificación | Pasa de críptido a relato de contacto (`category: contactee`) por decisión del dueño (28 nov 2026): un vidente que dice tener contacto con seres y fotografiarlos, no un ejemplar ni un avistamiento de criatura. El reparto se traslada al modelo UAP sin cambiar su sentido: mundano_natural 0,98 (mundanoType fraude) / indet 0,02; probability 2. La ruta /cryptids/ redirige a /cases/ (CRYPTID_ALIASES; E25 la acepta, control negativo corrido) | no |
| lovelock-gigantes-1911 | atribución | MEDIA (Harrington, p. 3): los ayudantes de 1924 eran dos hermanos pit river y un paiute del norte; la ficha decía «varios ayudantes paiutes» | no |
| lovelock-gigantes-1911 | omisión | MEDIA: el informe recoge al menos cinco versiones de la tradición (Harrington pp. 1–2; Loud p. 165), no tres; solo tres hablan del pelo rojo | no |
| lovelock-gigantes-1911 | atribución | MEDIA (FR 75(112): 33329): el aviso NAGPRA habla de «al menos un individuo» y no autoriza la entrega: anuncia la autorización del Departamento del Interior | no |
| lovelock-gigantes-1911 | atribución | BAJA (tres): Hart no escribió, contó a Reid (p. 168); «abertura estrecha» es de Loud (p. 31), Harrington dice «cerca del extremo suroeste»; Winnemucca (p. 45) sí menciona cuentos de gigantes como «make-believe» | no |
| lovelock-gigantes-1911 | clasificación | Tier B confirmado (un solo testigo, relato publicado en 1929, sin ejemplar medido). Fraude 0,02 pasa a ordinaria: ninguna fuente propone fraude | no |
| lovelock-gigantes-1911 | lectura | Lector ciego: ES 7/10, EN 6/10. Repetía que el gigante descansa en Hart y frases que en inglés sonaban a traducción («The giant comes from Hart», «tall, not impossible»); se quitó la repetición y se reescribieron | no |
| cardiff-gigante-1869 | atribución | MEDIA (Bellows Falls Times, 18 feb 1870): el resumen de Mohrman no dice dónde se talló la figura; «en Chicago» venía del Journal del 10 dic y de Morton. Corregido en resumen, relato, classBasis, evidence y seoDescription | no |
| cardiff-gigante-1869 | atribución | MEDIA: «según White, el folleto dejó fuera el dictamen de Marsh» es anacrónico; la edición conservada del folleto es anterior al dictamen (23 nov). La salvedad pasa a la nota de White | no |
| cardiff-gigante-1869 | atribución | BAJA (nueve): Glass ya figura como escultor en el Journal del 10 dic; las agujas borraban marcas del cincel, no imitaban poros; el contraste con Hall no está en la declaración de Haynes; la carta de Marsh llega vía el Rochester Daily Union y se imprimió sin firma y con un pasaje omitido; marcas «junto a» las zonas gastadas; «vieron el carro»; «Wood's Museum» sin nombre de pila | no |
| cardiff-gigante-1869 | clasificación | Tier S confirmado por el dueño (29 nov 2026), apoyado en las cartas firmadas de Hall y Boynton: la de Marsh se imprimió sin firma y solo con conclusiones | no |
| cardiff-gigante-1869 | lectura | Lector ciego: ES 7/10, EN 7/10. «400 partes de agua», la carta «H.» sin dueño y qué pensaba Hall; aclarados. Sigue sin aclararse si H. B. Martin y H. B. Morton son la misma persona: ninguna fuente lo dice | no |
| solid-muldoon-1877 | atribución | ALTA (Chicago Daily Tribune, 28 ene 1878): según Fitch, Taylor examinó la figura e informó a favor y el taladro lo hizo Hull; que Barnum pagara a Taylor por taladrarla es de Cox, de oídas | no |
| solid-muldoon-1877 | omisión | MEDIA (Chicago Daily Tribune, 8 oct 1877): la mayoría de los médicos de Pueblo la declararon auténtica; la ficha solo recogía las opiniones de que era escultura | no |
| solid-muldoon-1877 | omisión | MEDIA (Gazette, 13 oct 1877): la declaración de Kirkbride, jurada por Nyberg, dice que el público vio la figura desde que llegó a Pueblo, contra lo que Dellenbaugh atribuyó a Nyberg | no |
| solid-muldoon-1877 | atribución | MEDIA (tres): «Theodore D. Case» y que pagara la figura no tienen fuente; Fitch no era socio, Hull le pagó por ayudar; la fecha del 11 de marzo y el New York Tribune vienen del Leisure Hour, no del Yolo ni del Chicago | no |
| solid-muldoon-1877 | atribución | BAJA (seis): «it is said» puesto en boca de Nyberg; «a late train»; «returned in the evening»; envío a Denver en futuro; Davis sin vehículo; sacos, no tablas, en la estereoscopia | no |
| solid-muldoon-1877 | clasificación | Tier B → S por decisión del dueño (29 nov 2026): la carta firmada de Todd es un examen publicado del ejemplar, el mismo tipo de prueba que Hall y Boynton en Cardiff. Ordinaria 0,01 pasa a fraude | no |
| solid-muldoon-1877 | lectura | Lector ciego: ES 6/10, EN 6/10. «Sangre y huevos» sin presentar, el alias Davis atribuido a Fitch sin contarlo, sujeto ambiguo de «se quedó», «diputado una legislatura»; corregidos con la cita de Fitch | no |
| colbun-2010 | clasificación | ALTA: tier B → A (regla 6: nota de Mega emitida el 19 ago 2010, camarógrafo Álvaro Palma identificado en rótulo y créditos; regla 8 impide S). Decisión del dueño, 29 nov 2026 | no |
| colbun-2010 | ausencia | MEDIA (Meganoticias 2020): «hubo muchas teorías» sin nombrarlas; la ficha decía que ninguna fuente proponía causa. Quedan sin ver dos videos de YouTube del debate posterior (CIFAE y Fuenzalida) | no |
| colbun-2010 | atribución | MEDIA (dos): Álvaro Palma no figura en La Voz del Norte, solo en la nota de Mega; el blog no da los 25 testigos | no |
| colbun-2010 | omisión | MEDIA (Mega, 0:58 y 1:40): las razones de Ugarte contra un cazador a pie y contra un auto, cuando whyMatters contaba el camino a media altura | no |
| colbun-2010 | clasificación | MEDIA: el párrafo de Júpiter dejaba abierto un astro como causa; por decisión del dueño el cálculo pasa solo a evidence, con la nota de que la luz se movió y se apagó a media altura del cerro | no |
| colbun-2010 | atribución | BAJA (cinco): «Sí, impresionante» es de Palma, filmado por otra cámara; apagón de «vários minutos»; pasiva calcada en EN; la copia empieza a mitad de la nota; «aficionados» sin fuente | no |
| colbun-2010 | lectura | Lector ciego: ES 6/10, EN 6/10. Fechas de emisión enredadas, la nota de 2020 y el radar sin presentar, Palma nombrado tres veces, «subió y bajó» sin contar que bajara y un párrafo que resumía lo ya leído; corregidos | no |
| ubate-chupacabras-2015 | atribución | MEDIA (CONtexto Ganadero, 4 ago 2016, párr. 8): la ausencia de huellas la afirma la revista sobre «los profesionales», no González Cely, cuya cita trata solo de la sangre | no |
| ubate-chupacabras-2015 | omisión | MEDIA (CONtexto Ganadero, 4 ago 2016): la misma cita de González Cely añade que a veces hay rastros en el pasto y que en la mayoría de sitios «no se ven pozos de sangre»; matiza «sin una gota de sangre» | no |
| ubate-chupacabras-2015 | atribución | MEDIA (CONtexto Ganadero, 1 y 4 ago 2016): el resumen decía que rechazó a los perros por los cuerpos sin sangre; lo rechazó por testigos de un animal volador, y el 4 de agosto «no se atreve a asegurar» qué animal fue | no |
| ubate-chupacabras-2015 | ausencia | MEDIA (Blu Radio, 10 may 2016): «no se conoce un informe técnico de la CAR» chocaba con el informe sobre los casos de marzo que menciona la emisora; pasa a «publicado» | sí |
| ubate-chupacabras-2015 | ausencia | MEDIA (CONtexto Ganadero, 1 y 4 ago 2016): «no llegó a analizarse ningún animal» chocaba con las necropsias de González Cely | sí |
| ubate-chupacabras-2015 | atribución | MEDIA (CONtexto Ganadero, 14 jun 2016): el biólogo «sugirió» que la foto era una cometa; la ficha lo daba por hecho | no |
| ubate-chupacabras-2015 | atribución | BAJA (dos): «en» va fuera de las comillas en «un 100 %» (ProCAT, 14 jun 2016); el 15 de julio es la fecha de la nota, no la de los hechos («el pasado fin de semana») | no |
| ubate-chupacabras-2015 | léxico/voz | BAJA: «un cálculo hecho para este caso» sin decir con qué datos; pasa a las coordenadas de los dos cascos urbanos (35,6 km por OSM frente a los 70 km sin atribuir de la revista) | no |
| la-chimba-chupacabras-2008 | ausencia | MEDIA (SAG, Informe de atención de denuncias 2008, pp. 2-3): «la visita del veterinario no figura» porque el registro incluye ataques de perros era deducción del redactor; el informe solo da 0 eventos en Antofagasta y no dice por qué; la nota tampoco afirma una visita | no |
| la-chimba-chupacabras-2008 | ausencia | MEDIA: «cuyo resultado no se publicó» / «was never published» se apoyaba en una búsqueda; pasa a «no se conoce» | sí |
| la-chimba-chupacabras-2008 | atribución | BAJA (Orbe en Emol, 11 jul 2008): «vio los cuerpos», «examinó» y «en el terreno» iban más allá de «después de realizar peritajes preliminares» | no |
| la-chimba-chupacabras-2008 | cifra/hora | BAJA: summary y seoDescription fechaban el hallazgo («en los días previos al 11 de julio»); la nota solo da su fecha de publicación | no |
| la-chimba-chupacabras-2008 | atribución | BAJA (Orbe en Emol): «para que avisara a Carabineros» decidía quién avisó; la nota dice «llamó a su marido para, dar aviso a Carabineros» | no |
| colchane-chupacabras-2020 | atribución | ALTA (BioBioChile y Cooperativa, 25–26 ene 2021; Meganoticias, 27 ene): la idea de que las crías murieron desangradas la atribuía a ganaderos y Meganoticias, pero la planteó la propia veterinaria Nieto («al parecer de ahí succionó el animal»; «donde succiona la sangre»), y la ficha cortaba su cita justo antes | no |
| colchane-chupacabras-2020 | omisión | MEDIA (BioBioChile, 25 ene 2021): Nieto habló «preliminarmente» y pidió «una investigación más exhaustiva»; la ficha daba como firme su descarte del puma y del zorro | no |
| colchane-chupacabras-2020 | atribución | MEDIA (Cooperativa, 26 ene 2021): el resumen extendía a todo el caso lo que el SAG dijo de dos denuncias y «de acuerdo a los antecedentes recabados hasta ahora» | no |
| colchane-chupacabras-2020 | omisión | MEDIA (Radio Agricultura, 5 oct 2022; Vilas Radio, 14 sep 2026): «los perros sin dueño atacan al ganado con frecuencia» generalizaba dos piezas de 2022 en adelante, que además los ligan a la crisis migratoria | no |
| colchane-chupacabras-2020 | atribución | MEDIA: «medios de Bolivia, Argentina, Puerto Rico y Colombia» sin fuente salvo Caracol; la búsqueda no da ningún medio boliviano. Pasa a «medios de otros países» | no |
| colchane-chupacabras-2020 | atribución | BAJA (cuatro): Nieto descartó a los «perros salvajes», no al perro; «no se parecía a los depredadores» sugería que alguien lo vio («no corresponde a los predadores de la zona»); en Meganoticias hablan dos afectados sin nombre, no «otro vecino»; la nota de Caracol menciona la jauría y atribuye a Luis Choque Choque la frase del chupacabras | no |
| leon-nicaragua-chupacabras-2000 | atribución | MEDIA (ufos-aliens.co.uk): la página atribuye parte de las traducciones a Scott Corrales (Instituto de Ufología Hispana), no a Cosnette; «2006» es la fecha de la página (Cosnette dice que publicó en agosto de 2000); «británico» no consta | no |
| leon-nicaragua-chupacabras-2000 | omisión | MEDIA (La Prensa, 3 sep 2000, en traducción de Cosnette): el laboratorio de la UNAN ya había concluido «perro» por comparación anatómica y morfológica de los huesos, y el alcalde Leonel Navarro no quedó satisfecho; el «ya» de la BBC del 6 de septiembre sugería que el dictamen llegó ese día | no |
| leon-nicaragua-chupacabras-2000 | cifra/hora | MEDIA (BBC, 6 sep 2000; La Prensa, 1 sep): las «al menos 120 ovejas» de la BBC son la misma cita, palabra por palabra, que La Prensa atribuye a vecinos y al granjero; no es un recuento propio y «en total» no está en la fuente | no |
| leon-nicaragua-chupacabras-2000 | cifra/hora | MEDIA (La Prensa, 30 ago 2000): Talavera disparó «tres días antes», como dice la crónica del viernes; «no del martes» mezclaba el hallazgo con el disparo que fecha EFE | no |
| leon-nicaragua-chupacabras-2000 | atribución | BAJA (cinco): el resumen elegía «José Luis» (BBC) cuando cinco de seis crónicas dicen «Jorge Luis»; las notas de las fuentes describían la sonda del redactor; EFE dice «productores del occidente del país», no «de la zona»; en la BBC Talavera habla en plural («We shot… We hit one»); faltaba la cresta de gallo y el cuerno que EFE atribuye a las radios de León | no |
| leon-nicaragua-chupacabras-2000 | lectura | Lector ciego ES 6/10: «una de La Prensa» sin sustantivo y la frase de las mismas palabras de La Prensa y la BBC, que no se entendía; corregidas. Anotado sin tocar: tres fechas para el disparo, seis cifras de ovejas y la lengua negra frente al esqueleto limpio, que son contradicciones de las propias fuentes y la ficha declara; el párrafo de las cifras cansa | no |
| colchane-chupacabras-2020 | lectura | Lector ciego ES 7/10: «crías de llamo» se leyó como errata; pasa a «llama». Anotado sin tocar: la veterinaria habla de colmillos y de una persona (es su propia declaración), los apellidos Choque se confunden y el balance de fuentes se repite al final | no |
| la-chimba-chupacabras-2008 | lectura | Lector ciego EN 6/10: «with their food» ambiguo y «none were recorded» sin decir de qué; corregidos. Anotado sin tocar: el relato repite lo que ya dice el primer párrafo, y la hora de publicación de la nota no aporta | no |
| ubate-chupacabras-2015 | lectura | Lector ciego EN 5/10: «another» sin sustantivo, «"only"» entre comillas, el «one» colgante de la envergadura, la frase de los 70 y 35 km sin decir quién calculó y «el último mes» sin referencia; corregidos en ES y EN. Anotado sin tocar: los dos Ernesto González (las notas no aclaran si son la misma persona), demasiados topónimos en el párrafo del 14 de junio y calcos como «rural district» por vereda | no |
| nalchik-1989 | cifra/hora | MEDIA (GCAT launch.tsv): «el más próximo, Kosmos-2002» era falso; el Kosmos-2001 (1989-011) salió de Plesetsk el 14 de febrero a las 04:21 UTC, antes que el Kosmos-2002 (17:00 UTC). El 13 no hubo lanzamiento orbital, solo tres cohetes meteorológicos | no |
| nalchik-1989 | atribución | MEDIA (IBTimes, 8 feb 2026): los 450 y 300 pies son casi los 150 m y 100 m del informe pasados a pies; lo que la prensa añade es «wide», «hovering», los testigos militares, del aeropuerto y astrónomos, el «swarm» y la medusa | no |
| nalchik-1989 | atribución | BAJA (cuatro): en EN, «That word» remitía a «jellyfish» y la p. 51 dice «medusa»; Chechenov lo vio «some minutes later», no a las 20:00; el objeto «turned to Lenin pospect», no pasó sobre ella; frase redundante del helicóptero | no |
| nalchik-1989 | léxico/voz | BAJA: un «es decir» en whatHappened (/redaccion §7) | sí |
| nalchik-1989 | lectura | Lector ciego EN 6/10: los 450 y 300 pies se presentaban como desmentido cuando son casi las cifras del informe (la diferencia es largo/ancho y volar/suspenderse); días 15, 16 y 24 sin mes; no se entendía por qué importaban los lanzamientos; la frase de «pofficial» confundía; «tres escolares» cuando Popov estaba con amigos; corregidos en ES y EN. Anotado sin tocar: la contradicción «into red» es de la propia traducción, la ruta sin mapa cansa y hay repeticiones | no |
| sabah-medusa-larga-marcha-2026 | omisión | MEDIA (GMA, 10 nov, párrafo de Rizal Reef): la ficha decía que ninguna fuente daba la altura; la Armada estimó la estela a 4.500–5.500 pies sobre el mar, cifra que choca con la explicación y que ahora recoge el relato | no |
| sabah-medusa-larga-marcha-2026 | atribución | MEDIA (SAYS «around 4.30am»; X «sekitar pukul 04.30»): la ficha hacía que la Armada filipina situara la luz de Sabah después del despegue y daba las 4:30 a los videos; la Armada habla de Puerto Princesa a las 4:33 | no |
| sabah-medusa-larga-marcha-2026 | atribución | BAJA (cuatro): generalización sin atribuir sobre zonas de caída en aguas filipinas (PhilSA, 13 may: «Unlike recent rocket launches from China's coastal spaceports»); «con el teléfono» sin fuente («terekam kamera warga»); «su división de regulación» (Bernama: «the Space Regulatory Division»); «zona en disputa» sin fuente, quitada por el orquestador | no |
| sabah-medusa-larga-marcha-2026 | cifra/hora | BAJA (SAYS frente a Bernama y Daily Tribune): dos zonas de caída en SAYS, una en las demás; anotado en la nota de la fuente | no |
| sabah-medusa-larga-marcha-2026 | léxico/voz | BAJA (tres): paridad ES/EN del classBasis; «da 403 desde fuera» en una nota (voz del redactor); «con toda probabilidad» califica la probabilidad en la prosa | no |
| sabah-medusa-larga-marcha-2026 | lectura | Lector ciego ES 6/10: «a 19» sin unidad; el «pero» de la Armada no situaba la hora de Sabah; «algo menos más al sudeste»; no se entendía para qué servía el Sol de Manila; corregidos en ES y EN. Anotado sin tocar: la altura de Rizal choca con la del gas (contradicción de la fuente, declarada), repeticiones de la entradilla y el final de contexto | no |
| zond-iv-reentrada-1968 | omisión | ALTA (Blue Book, p. 353 del PDF, memo del 4 mar): SPADATS dijo que el único objeto caído esa noche bajó a las 01:20Z en el Pacífico y no pasó sobre EE. UU.; la ficha lo omitía; ahora en el relato, evidence y classBasis | no |
| zond-iv-reentrada-1968 | omisión | MEDIA (pp. 97, 104, 268): un vecino de Fairborn fotografió la reentrada («the only one who photographed the decay», Quintanilla, 23 ago) y la red Prairie no captó nada; ninguna copia está en el expediente, así que el tier A se mantiene | no |
| zond-iv-reentrada-1968 | omisión | MEDIA (p. 364): «propuso decir que eran restos sin mencionar su origen» omitía «if asked directly we could certainly tell them that it was debree from ZOND-4»; inflaba el secreto | no |
| zond-iv-reentrada-1968 | ausencia | MEDIA (p. 364): «de un servicio que no identifican» era falso: la nota a mano dice SPADATS, igual que el memo del mismo día | no |
| zond-iv-reentrada-1968 | omisión | MEDIA (dos): el perro se escondió por el frío (p. 172) y era macho; la testigo de Nashville detalla lo que había bebido (pp. 36, 44) | no |
| zond-iv-reentrada-1968 | atribución | BAJA (cinco): «outlying regions of near-earth space» mal traducido; las palabras de la copa de los árboles eran de la mujer de Indiana, no de sus parientes; «parte semanal» era «Staff Report Item»; la torre de Lynchburg dio unos 10 segundos (p. 61), no dos minutos; «fuselajes» citados a medias | no |
| zond-iv-reentrada-1968 | léxico/voz | BAJA (dos): «cubos» y «prismáticos», norma de España | no |
| zond-iv-reentrada-1968 | lectura | Lector ciego EN 7/10: la hora del suceso en UTC sin situar; las 01:20 UTC de SPADATS sin relación con el paso; «it» y el «airship effect» sin referente; dos frases largas; corregidos en ES y EN. Anotado sin tocar: los 16 minutos y Massachusetts son de la fuente; repeticiones y cambio de unidades | no |
| zuiyo-maru-1977 | omisión | ALTA (Kuban, «Summarizing their findings» y «Monsters Don't Die Easily»): la ficha ponía a Obata, Tomoda, Hasegawa y Uyeno entre los que no quedaron conformes; Hasegawa y Uyeno concluyen «more than likely… a large size shark» y Obata y Tomoda «acknowledged that most evidence pointed to a shark» | no |
| zuiyo-maru-1977 | atribución | MEDIA (Kuban): «el estudio que más pesó» era una jerarquía que Kuban no hace; «Tamura recalculó» era «calculó» (p. 38: 筆者が計算してみた) | no |
| zuiyo-maru-1977 | ausencia | MEDIA (Kuban, notas del dibujo): «Kuban no comenta la diferencia» de coordenadas; las copia con «[sic]» | no |
| zuiyo-maru-1977 | clasificación | MEDIA (Tamura 1979, pp. 38-39, ref. 5 y fig. 2; Kuban): el redactor dejó A por no leer el volumen de 1978; el verificador propuso S por la regla del ejemplar físico (análisis firmado del ejemplar del episodio) y un segundo agente lo confirmó; tier A→S y classBasis ajustado | no |
| zuiyo-maru-1977 | atribución | MEDIA: el seoTitle afirmaba «era un tiburón peregrino»; las fuentes dicen «strongly suggest» y Tamura, opinión predominante | no |
| zuiyo-maru-1977 | cifra/hora | BAJA (cinco): «gritó» por «announced»; Heuvelmans «casi siempre» por «in most cases»; la cola «a menudo» por «may also»; láminas y bibliotecas de CiNii; la cita del Asahi pegada al 20 de julio sin fecha en Kuban | no |
| zuiyo-maru-1977 | lectura | Lector ciego ES 7/10: frase larga de Hasegawa y Uyeno, que además parecían objetar y luego responder; «25 de julio» sin año entre tres fechas iguales; «dos meses más tarde» sin punto de partida; corregidos en ES y EN. Anotado sin tocar: repetición del arranque, peso de «según Kuban» y la lista de iniciales | no |
| pecari-del-chaco-1975 | omisión | MEDIA (Wetzel 1977, p. 17): «coincidía» con el pecarí labiado era «overlap»; la ficha omitía que la muestra de comparación era de Venezuela y de Paraguay | no |
| pecari-del-chaco-1975 | atribución | MEDIA (Wetzel 1977, pp. 7 y 17): «casi todos» de animales cazados era «most»; el resumen hacía descansar la identificación de 1975 en la monografía de 1977 | no |
| pecari-del-chaco-1975 | atribución | BAJA (cuatro): Rusconi sin presentar en el resumen; el relicto era «speculative picture» (p. 35) y el Gran Chaco omitía Paraguay (p. 4); la subida de población la atribuyó Wetzel en 1977a, no en 1986; Rusconi «sacó» los restos que solo describió | no |
| pecari-del-chaco-1975 | cifra/hora | BAJA (tres): página del «extinct subfossil» (p. 3, no 2); los números de catálogo solo están en los ejemplares figurados; «adulto» en la foto sin fuente | no |
| pecari-del-chaco-1975 | léxico/voz | BAJA (dos): «de media» (norma de España); comillas en una traducción que no es cita literal | no |
| pecari-del-chaco-1975 | lectura | Lector ciego ES 6/10: «paladar partido en dos trozos de sedimentos»; el largo de cabeza y cuerpo chocaba con la cabeza más grande; el género Catagonus sin nombrar; «Filadelfia» sin situar; los «veinte años» sin fecha; corregidos en ES y EN. Anotado sin tocar: la grafía Paguá/Taguá es de la fuente, repeticiones del arranque, nombres latinos | no |
| lord-howe-insecto-palo-2001 | omisión | MEDIA (Mikheyev 2017, p. 3157): el classBasis omitía el análisis morfométrico de 2014 que también halló diferencias de forma | no |
| lord-howe-insecto-palo-2001 | atribución | MEDIA (dos): el árbol del té «solo crece allí» era «endemic» de Lord Howe (Priddel 2003, resumen; Honan 2007); la autora del blog del Museo Australiano es Madelaine Love, no Elaine | no |
| lord-howe-insecto-palo-2001 | clasificación | MEDIA (Mikheyev 2017, tabla 1 y p. 3158): el S se apoyaba en un análisis de descendientes en cautividad de las parejas de 2003, no del ejemplar del episodio (2001); el orquestador lo deja en A, como el takahē | no |
| lord-howe-insecto-palo-2001 | atribución | BAJA (tres): «edición de 1983» de la lista roja era el libro rojo de invertebrados de la UICN (Honan, pp. 258 y 261); cargo de Honan sin fuente; las cifras 0,60 % y 0,37 % sin asignar a cada ejemplar | no |
| lord-howe-insecto-palo-2001 | cifra/hora | BAJA (dos): «anteriores a la desaparición» frente a «fecha de captura desconocida» sin conciliar; la figura se recomprimió («sin otros cambios») | no |
| lord-howe-insecto-palo-2001 | léxico/voz | BAJA: «pasó la especie a en peligro crítico» | no |
| lord-howe-insecto-palo-2001 | lectura | Lector ciego EN 6/10: los enlaces al takahē y al celacanto quedaban sin nombre («like the ↗ or the ↗»); la frase de Honan con la UICN y la ley de 1995; «did not settle the question» se leía como que el estudio no resolvió la especie; corregidos en ES y EN. Anotado sin tocar: las cuatro distancias y las dos fechas de extinción son de las fuentes; repeticiones del hallazgo de 2001 | no |
| red-bluff-1960 | atribución | MEDIA (memo del ATIC, p. 7, §7): lo que LeRoy «explicó» el 17 nov era lo que había dicho a la Patrulla de Caminos | no |
| red-bluff-1960 | atribución | MEDIA (Hynek 1977, p. 93): «la carta que escribieron» era de un agente en primera persona («Officer Scott and I…») | no |
| red-bluff-1960 | cifra/hora | MEDIA (informe de McClellan, p. 3, §9): faltaban las 20:00 del «sábado, 21» (el sábado fue el 20) y las 2:00 «de la misma fecha» se leían antes del episodio | no |
| red-bluff-1960 | omisión | MEDIA (informe, p. 4, §12; índice, p. 11): la cinta de KBLF no es uno de los 14 anexos y el anexo A traía croquis y recorte de prensa | no |
| red-bluff-1960 | clasificación | MEDIA (McDonald 1967): el classBasis no respondía a la versión «Mars and Capella»; Capella estaba baja hacia el nor-noreste y subía; sin_propuesta se mantiene | no |
| red-bluff-1960 | cifra/hora | BAJA (cinco): salida de la Luna 07:16 UTC y 72° (Horizons); del 12 al 20 son nueve días; las 23:45 «PST» del télex citan prensa; Evans firmó «for the commander»; «Officer Scott» queda sin tachar en la p. 6 | no |
| red-bluff-1960 | omisión | BAJA (dos): las 23:00 y la objeción de McDonald a Menzel; los agentes perdieron el objeto antes de Vina Plains | no |
| red-bluff-1960 | lectura | Lector ciego EN 6/10: la frase del PST y «an hour ahead»; «the fifteen minutes change nothing» sin situar; sujeto de «was shown»; «the same date» sin aclarar; «twice» frente a «six or seven times»; un informe que «enviaba» la cinta; dos párrafos de más de 900; corregidos en ES y EN. Anotado sin tocar: las divergencias de horas, alturas y fechas son del expediente; inventario de anexos | no |
| bluff-creek-patterson-gimlin-1967 | atribución | MEDIA (Argosy feb 1968, p. 24): los caballos que tiran a los dos jinetes y los 100 pies los narra Sanderson con su voz; la cita de Patterson empieza después («The way Roger described it to me»), así que «Patterson contó la escena de dos maneras» no se sostenía | no |
| bluff-creek-patterson-gimlin-1967 | clasificación | MEDIA (Skeptical Inquirer 1999, p. 20: «Neither of these arguments demonstrate that the subject of the film is not a Bigfoot»): el classBasis apoyaba el fraude en un artículo que no lo concluye; se apoya en Napier y en Daegling 2004, cap. 5 («A prosthesis explains what is seen in the film») | no |
| bluff-creek-patterson-gimlin-1967 | ausencia | MEDIA (Daegling 2004, cap. 5: «None of the claimants has yet to establish this»): «nadie ha situado a un hombre disfrazado en Bluff Creek» era absoluta; Long sitúa a Heironimus. Queda atribuida a Daegling y fechada | sí (afirmación de ausencia) |
| bluff-creek-patterson-gimlin-1967 | omisión | MEDIA (Daegling 2004, cap. 5, notas 117–124 y 57): faltaban el revelado sin cadena de custodia, el original perdido, la orden de arresto por la cámara y el plazo que Perez ve corto, y que Gimlin dijo en 1992 que no tenía con qué medir las huellas. El orquestador corrigió el parche: el «día y medio» es un plazo hipotético, no un hecho | no |
| bluff-creek-patterson-gimlin-1967 | omisión | MEDIA (Argosy feb 1968, p. 128, col. 1–2): expertos del Museo Americano de Historia Natural la declararon un «colossal hoax» ante las agencias, según le contaron a Sanderson («not kosher!») | no |
| bluff-creek-patterson-gimlin-1967 | omisión | BAJA (Argosy, p. 128): la tercera objeción de Napier, el centro de gravedad | no |
| bluff-creek-patterson-gimlin-1967 | atribución | BAJA (recorte de AP): el Sacramento Bee y la fecha son metadatos de quien subió el recorte; «last Friday» es de los dos testigos | no |
| bluff-creek-patterson-gimlin-1967 | cifra/hora | BAJA (Argosy, p. 28 y 128): la afiliación de Napier es «Director of Primate Biology Program, Smithsonian Institution» | no |
| bluff-creek-patterson-gimlin-1967 | léxico/voz | BAJA: paridad ES/EN en «investigadores canadienses»; «hunters» frente a «investigadores» | no |
| bluff-creek-patterson-gimlin-1967 | omisión | BAJA (Museo Estatal de Arizona, párr. 3): faltaba «clearly shows something unlike any animal known to inhabit the region» | no |
| bluff-creek-patterson-gimlin-1967 | atribución | BAJA (Argosy, p. 26, cita del Vancouver Province): separar lo que añadió Abbott de su cita | no |
| bluff-creek-patterson-gimlin-1967 | lectura | Lector ciego ES, 7/10 (4 dic 2026). Corregido: «( ↗)» vacío (texto roto); «del pueblo» y «según él» sin situar; el 28 % del talón sin decir que era la prueba de Daegling y Schmitt; doble negación en la cita de Napier. Anotado sin tocar: el verano de las huellas de 1967, las cuatro estaturas, la lista de visitas al sitio, el «según X» frecuente y que el cierre (pelos del FBI, Umatilla) queda suelto | no |
| gevaudan-bestia-1764 | omisión | ALTA (Pelissier 2024, págs. 55-60, §3.2.1, 3.2.2 y 4.1): «tenía las medidas de un lobo» desinflaba la fuente; la P4, la M1 y el húmero del animal de 1767 superan a los lobos actuales, y la P4 y el húmero, incluso a *Canis lupus maximus*. El orquestador corrigió el parche, que decía «se acercan» | no |
| gevaudan-bestia-1764 | omisión | MEDIA (Gazette de France 1765, pág. 156, París, 17 may): La Chaumette, que había matado muchos lobos, dice que el animal solo se parecía «très-imparfaitement» a un lobo | no |
| gevaudan-bestia-1764 | omisión | MEDIA (acta de Marin, transcripción en Robert 2022, anexo 7, pág. 129; Robert, pág. 39): los cazadores ven del lobo solo «la queue et le derrière»; faltaban la lectura de Robert (membrana nictitante) y la de Pelissier (Daubenton) | no |
| gevaudan-bestia-1764 | ausencia | MEDIA (Robert 2022, pág. 20; acta de Marin, anexo 7): «solo la recoge la tradición oral» era falso, porque el acta del 20 jun registra al niño muerto el 18. El orquestador corrigió el parche («al día siguiente» → «del día 20») y reescribió la frase | sí (afirmación de ausencia) |
| gevaudan-bestia-1764 | cifra/hora | BAJA (Pelissier 2024, §5): la identificación es *Canis lupus* ssp. | no |
| gevaudan-bestia-1764 | cifra/hora | BAJA (Gazette 1765, pág. 316): las 130 libras son francesas, unos 64 kg; en inglés «pounds» confundía | no |
| gevaudan-bestia-1764 | atribución | BAJA (Gazette 1765, pág. 48): la noticia del 11 de febrero está en la pág. 48, no en la 84 | no |
| gevaudan-bestia-1764 | léxico/voz | BAJA (Robert 2022, págs. 48-49): «lynx-wolf» traducía mal «loup-cervier» | no |
| gevaudan-bestia-1764 | clasificación | Tier S sostenido por el verificador (regla del ejemplar físico: acta de 1767 con medidas y disección firmada por dos cirujanos y un médico, y el análisis morfológico publicado de Pelissier 2024); el orquestador había estimado A en el encargo | no |
| gevaudan-bestia-1764 | lectura | Lector ciego EN, 6,5/10 (4 dic 2026). Corregido: las 32 pulgadas que no daban 87 cm (eran medidas francesas); el recuento de 109 muertos y 9 heridos mortales; el conde de Morangiès y «los Chastel» sin presentar; los cirujanos Antoine Boulanger y Court-Damien Boulanger confundidos con François Antoine; «shot» por «buckshot». Anotado sin tocar: la entradilla que repite el primer párrafo, el 7 de febrero contado después del 11, las edades de los siete niños, «loup-cervier» y el lobo de 1765 «nada extraordinario» frente a sus medidas, que es divergencia de las fuentes | no |
| goose-bay-f89-1956 | atribución | MEDIA (Blue Book 1956-02-7340519, p. 5: «ONE FIGHTER HAD VISUAL AND RADAR CONTACT WITH AN OBJECT»): la ficha decía que el contacto visual y el de radar fueron «a la vez»; el mensaje no lo dice. Contrastado sobre la imagen | no |
| goose-bay-f89-1956 | cifra/hora | MEDIA (p. 5: «APPROX 13/0255Z»; tzdata America/Goose_Bay, UTC−3:30 hasta 1966): la ficha restaba cuatro horas («cerca de las 23:00») y quitaba el «aproximada»; eran las 23:25 de Terranova. Se dejó la noche del 12 sin hora local | no |
| goose-bay-f89-1956 | atribución | MEDIA (pp. 8–9): «INS-F DATA» está a mano en el original con membrete (p. 8), no en la copia mecanografiada (p. 9) que decía la prosa. Contrastado sobre la imagen | no |
| goose-bay-f89-1956 | ausencia | MEDIA: «todo lo que se conserva del caso» y «lo que se conserva es el resumen» afirmaban más de lo buscado (solo se enumeró el expediente de Blue Book); pasa a «lo que guarda el expediente» | no |
| goose-bay-f89-1956 | atribución | BAJA (p. 6, «FM COMDR 64TH AIR DIV»): «el mensaje de su división» suponía que los cazas eran de esa división | no |
| goose-bay-f89-1956 | cifra/hora | BAJA: «dos años antes» de BOAC Centaurus (29 jun 1954) eran 20 meses | no |
| goose-bay-f89-1956 | cifra/hora | BAJA (p. 7): el télex del Mando Aéreo del Nordeste lleva dos horas (151545Z y 15/2115Z); la ficha daba una | no |
| goose-bay-f89-1956 | clasificación | Tier S sostenido por el verificador, pero por la primera rama de la regla 7 (radar de tierra y radares de los dos F-89 sobre el mismo blanco en el segundo episodio) más la regla 2, no por la 7 con la 11 incumplida como proponía el redactor; `sin_propuesta` confirmado | no |
| goose-bay-f89-1956 | lectura | Lector EN (6/10): no situó la hora (se añade «hacia las 23:25 del día 12 en Labrador», UTC−3:30 en 1956) y releyó la frase de las 02:55 (partida), la velocidad incompleta (se quita) y «Ninguno explica el caso» (reescrita). Anotado sin tocar: falta de escena y repeticiones del cierre | no |
| salem-alpert-1952 | omisión | MEDIA (Blue Book 1952-07-8580333, p. 26: «who was in the same building and also saw a bright light in the sky»; sinopsis: «No activity or condition developed that accounts for sightings»): la nota de la OSI daba solo el resumen de cuatro objetos; el detalle habla de tres vistos por Alpert y recoge la versión del segundo testigo, que se llevó solo a `evidence`. Contrastado sobre la imagen | no |
| salem-alpert-1952 | atribución | MEDIA (p. 25): «un segundo testigo solo vio un destello» lo afirmaba la ficha; es lo que el enfermero declaró («I actually could not say that it was anything») | no |
| salem-alpert-1952 | atribución | MEDIA (p. 12: «As the witness approached the window the objects dimmed»; p. 24): el acercamiento a la ventana es la lectura del memorando de 1963, no lo que declaró Alpert, que solo dice que se atenuaron mientras preparaba la cámara; el `classBasis` lo dice ahora | no |
| salem-alpert-1952 | atribución | MEDIA (p. 3: «the fraud is indicated because no highlights may be seen in the auto roofs»): la falta de reflejos en los techos era, para el laboratorio de 1952, la marca del truco de la doble exposición, no un detalle suelto | no |
| salem-alpert-1952 | atribución | BAJA (pp. 15–16): «no opinion» es del despacho de United Press; el Herald Tribune dice que los portavoces solo garantizaban la foto («vouched only»); la ficha daba las dos frases a los dos medios | no |
| salem-alpert-1952 | atribución | BAJA (pp. 16, 23–25): el nombre del enfermero está tachado en los papeles de la Guardia Costera, no «en los documentos» (el recorte de prensa del mismo expediente lo da); la ficha no lo nombra | no |
| salem-alpert-1952 | cifra/hora | BAJA (pp. 12 y 22): el memorando de Blue Book no lleva fecha ni firma; «de octubre de 1963» es la fecha del examen que describe | no |
| salem-alpert-1952 | omisión | BAJA (p. 24: «the developing agent immediately at hand»): «reveló de inmediato» perdía que usó el revelador que tenía a mano | no |
| salem-alpert-1952 | atribución | BAJA (p. 17: «Scripps-Howard Staff Writer»): Scripps-Howard era una cadena de diarios, no una agencia | no |
| salem-alpert-1952 | atribución | BAJA (p. 24: «merely some sort of reflection»): Alpert pensó en un reflejo, pero no en la ventana; la ficha le atribuía la idea del examen de 1963 | no |
| salem-alpert-1952 | léxico/voz | BAJA: muletilla «es decir» (`/redaccion` §7) | no |
| salem-alpert-1952 | léxico/voz | BAJA (p. 17: «Maj. Gen. John A. Samford»): «general» en ES frente a «Maj. Gen.» en EN; paridad | no |
| salem-alpert-1952 | clasificación | Tier S sostenido por el verificador (reglas 3, 11 y 5, con reservas: un solo operador de la cámara, declaración del 17 de julio); clase reflejo según el examen de 1963 confirmada; el `classBasis` se reescribió a 646/630 caracteres tras los parches (E52) | no |
| salem-alpert-1952 | lectura | Lector ES (7/10): releyó «para limpiarle el lente», «pero corrió», «que deja su apellido a la vista» y el enfoque al infinito (se añade el paso del memorando, p. 22: «Had the camera been focused for a shorter distance the outlines of the interior light sources would have been sharper»); no situó «last Thursday» (el 16 de julio de 1952 fue miércoles). La «XXXX» de la tarjeta frente al examen de 1963 es contradicción del registro: se declara que su comentario cita solo el análisis de 1952 (p. 1). Párrafo de Lucas partido (E59). Anotado sin tocar: Strauch y Fournet | no |
| damon-texas-1965 | cifra/hora | ALTA (PyEphem, recalculado por el orquestador: puesta de Antares 22:53 CST sin refracción, 22:56 con ella, a 240°; p. 42: «ANTARES TO A position on the horizon at 240 deg»): un cálculo hecho para la ficha decía que a las 23:00 Antares ya se había puesto y lo usaba contra la estrella; la hora de los testigos es aproximada y el cálculo no la descarta. Se quitó PyEphem del `classBasis` | no |
| damon-texas-1965 | omisión | ALTA (p. 19, hoja de información, ítem n: «when object disappeared purple light shot 90° into the air»): la ficha decía que la hoja anotaba «No maneuvers» y la desaparición a 5 grados, y callaba la subida vertical que la misma hoja recoge y en la que Blue Book apoya su veredicto (p. 23). Contrastado sobre la imagen | no |
| damon-texas-1965 | omisión | MEDIA (p. 21: «highly improbable that it could have been» un avión de la aerovía Victor 20; p. 25: «There are no ground lights in this area»; p. 34): el `classBasis` decía que Antares era «la única» causa que consideraba el expediente | no |
| damon-texas-1965 | omisión | MEDIA (p. 25: «We were working the football game at Sweeney»; «some spots of ground fog but not in the area»): «de vuelta del partido» perdía que trabajaron en él y los descartes de McCoy | no |
| damon-texas-1965 | atribución | MEDIA (p. 24): la vuelta con binoculares es de la declaración, no del boletín de APRO; se atribuye | no |
| damon-texas-1965 | atribución | MEDIA (p. 42: «MOON … 235 az 10 elev»; «elevates the MOON to 15 deg elevation on heading of 230 deg»): la posición de la Luna se apoyaba en JPL Horizons, un cálculo para la ficha; ahora en la hoja astronómica de Blue Book | no |
| damon-texas-1965 | atribución | BAJA (p. 20): que el objeto del techo era una válvula de latón lo dijo la policía de West Columbia | no |
| damon-texas-1965 | omisión | BAJA (p. 18, recorte del Chronicle: «Then suddenly it stopped. But the deputies didn't»): «un objeto que se quedó quieto» frente a la declaración, que lo hace quedarse diez segundos y alejarse; pasa a «que no los siguió» | no |
| damon-texas-1965 | atribución | BAJA (p. 25: «Statement taken by: Major Laurence R. Leach, Jr.»): la declaración está en la voz de McCoy pero la tomó Leach; «escrita por McCoy» decía más | no |
| damon-texas-1965 | cifra/hora | BAJA (p. 21: «between 8000-10,500 feet»): «a unos 3 km» redondeaba una franja | no |
| damon-texas-1965 | cita | BAJA (AARO FY2024, p. 13): paráfrasis que decía más que el informe | no |
| damon-texas-1965 | cita | BAJA (p. 40: «UNIDENTIFIED (2 Witensse»): la cita corregía en silencio la errata del original; se parafrasea | no |
| damon-texas-1965 | léxico/voz | BAJA: referente ambiguo en «lo descartó en el mismo texto» | no |
| damon-texas-1965 | omisión | BAJA (p. 22: «with my meager knowledge of such things»): Leach admitió saber poco del tema; se añadió a la prosa por el orquestador tras contrastarlo | no |
| damon-texas-1965 | clasificación | Tier A sostenido por el verificador, pero por la cláusula del plazo (informe de primera mano del 6 de septiembre, tres días después, con testigos identificados) y no por la regla 4; `sin_propuesta` confirmado; el `posterior` no cambia: los hallazgos 1 y 2 se compensan (la hora no descarta Antares; la subida vertical, en la hoja más antigua, sí la descarta según Blue Book) | no |
| damon-texas-1965 | lectura | Lector EN (7/10): no entendió que Houston «gana» 20 minutos (se explica por la longitud), releyó la frase de Antares (se dice que la hora es aproximada), «instead» sin antecedente claro y la insinuación de la Luna (pasa a «ningún documento del expediente la propone como causa»); «Early that same Friday» pasa a «de madrugada». Anotado sin tocar: Goode al volante y con binoculares, como en la declaración (p. 24), y la recapitulación final | no |
| yukon-derribo-2023 | atribución | MEDIA (CTV News, 11 feb 2023: «Although Anand did not refer to the object as a "balloon," Eyre did make reference to one»): la orden de Eyre, que Anand evitara «globo» y su respuesta sobre la luz del día solo están en CTV; el discurso de canada.ca no las tiene. Se atribuyen a CTV | no |
| yukon-derribo-2023 | omisión | MEDIA (Biden, 16 feb 2023: «or that they were surveillance vehicles from other — any other country»; «We don’t yet know exactly what these three objects were»): la ficha recortaba la frase al programa chino. Completada en `evidence` y, a mano, en la prosa; `adversaria` se mantiene en 0,10 porque la frase es provisional («right now») y el memorando para Trudeau dejaba sin verificar el vínculo con algún Estado | no |
| yukon-derribo-2023 | ausencia | MEDIA (CTV News, 24 sep 2024: «In a partially redacted email thread, additional footage is mentioned»): «la única foto» pasa a «la única foto conocida» | no |
| yukon-derribo-2023 | omisión | MEDIA (lake-huron-2023, «un F-16 le disparó dos misiles»): «un misil» contradecía la ficha del lago Hurón | no |
| yukon-derribo-2023 | atribución | MEDIA (Kirby, 17 feb 2023: «because of where it is, over Lake Huron»; «I know of no outreach to that group»; NPR, 18 feb: el NORAD entendía que el FBI había hablado con el club): Kirby situó el globo K9YO sobre el lago Hurón y habló de lo que él sabía. La ficha lake-huron-2023 repite «no habían hablado con ellos»: queda anotado, no se tocó | no |
| yukon-derribo-2023 | ausencia | BAJA (Kirby: «As far as I know… no one has come forward to claim ownership»): «ningún dueño reclamó el objeto» pasa a forma impersonal | no |
| yukon-derribo-2023 | ausencia | BAJA (CTV 2024: los documentos de Defensa también lo llaman «UAP 23»): «solo se conoció por el memorando» decía más que la fuente | no |
| yukon-derribo-2023 | cifra/hora | BAJA (Ryder: «late Friday evening»; CTV, 5 sep 2023: «Detected on the afternoon of Feb. 11»): las dos horas de detección no cuadran; se anota en la nota del memorando | no |
| yukon-derribo-2023 | atribución | BAJA (lectura de la Casa Blanca, 11 feb: «at the recommendation of their militaries»; la de la oficina de Trudeau no lo dice): se atribuye a la Casa Blanca en `evidence` y en la prosa | no |
| yukon-derribo-2023 | cita | BAJA (RCMP, vía Global News): la nieve y la menor probabilidad son dos factores, no causa y efecto | no |
| yukon-derribo-2023 | atribución | BAJA: «en Ottawa» no sale de ninguna fuente citada | no |
| yukon-derribo-2023 | cita | BAJA: el titular de Global News no era literal | no |
| yukon-derribo-2023 | léxico/voz | BAJA: calco en EN («That is how … told it») | no |
| yukon-derribo-2023 | omisión | BAJA (nibbb.org, 14 y 17 feb 2023: «one as long as 30 days, in which we did not receive a transmission»): las proyecciones del club seguían el vuelo y el globo ya había pasado hasta 30 días sin transmitir; va a la nota de la fuente | no |
| yukon-derribo-2023 | clasificación | Tier S sostenido por poco (regla 7 con la 1 y la 2: seguimiento continuo del NORAD de un solo objeto, más los radares y el seguimiento de los F-22 en textos oficiales del mismo día); si se exigiera cada instrumento en un texto oficial quedaría A por la regla 11. Clase globo (Biden) confirmada; el verificador sugiere reforzar el `classBasis` con la descripción del cilindro con carga colgante del correo del general de brigada (CTV 2024); no se tocó | no |
| lydd-alitalia-1991 | cifra/hora | ALTA (DEFE 24/1953/1, p. 70, nota manuscrita del 1/5/91, «14yr old boy»; Mail & Guardian 2008): el niño de Southern TV tenía 14 años, no 11; la fecha entre paréntesis se lee 20 o 21 abr y la ficha da las dos | no |
| lydd-alitalia-1991 | atribución | ALTA (Magonia 50): el «two separate events» de Brookesmith es condicional («If Capt. Zaghetti saw…») y critica el relato de Timothy Good sin conocer estos documentos; menciona de pasada pájaro, globo de juguete o broma | no |
| lydd-alitalia-1991 | atribución | MEDIA (p. 123, §3): el MoD no «descartó» la actividad espacial («has no report of any space related activity»), y el globo meteorológico no encaja con la descripción entera, no con la forma | no |
| lydd-alitalia-1991 | omisión | MEDIA (p. 76, The Independent): la hipótesis del misil blanco de artillería o defensa aérea, que el MoD negó para el 21 de abril | no |
| lydd-alitalia-1991 | omisión | MEDIA (pp. 77-78): el capitán marcó «NEAR COLLISION»; la aerolínea aceptó después que no era «strictly speaking an Airmiss» | no |
| lydd-alitalia-1991 | omisión | BAJA (legajo): el extracto no es «todo lo que el legajo guarda»; faltan pp. 65, 67, 81-83 y 86-91 | no |
| lydd-alitalia-1991 | atribución | BAJA (p. 85): el télex nombra el radar «Vinton» | no |
| lydd-alitalia-1991 | cifra/hora | BAJA (p. 69): la repetición del radar se organizó a las 21:30Z a través de la célula de socorro y desvíos | no |
| lydd-alitalia-1991 | omisión | BAJA (pp. 71-75): las fotos de la pantalla muestran otros transpondedores (5725, 5640 y 2232, este último a 232-245); se añade a evidence | no |
| lydd-alitalia-1991 | clasificación | Verificador: tier A defendible (regla 1 no se cumple: eco 10 NM detrás y lento; regla 8); sin_propuesta discutible por menciones de globo (The Independent, Brookesmith) sin examen; se mantiene sin_propuesta: el MoD descarta el globo meteorológico y nadie propone otro con pruebas | no |
| lydd-alitalia-1991 | lectura | Lector ciego ES, 6/10 (4 dic 2026). Corregido: las 19:58 sin decir que era hora de Greenwich (el relato venía en hora de Londres); «Entre paréntesis» leído como un paréntesis ausente; «rumbo 320» sin dirección. Anotado sin tocar: las alturas 22.200/22.000/23.000 pies (son de tres documentos y la ficha las atribuye), «forma redonda» frente a «similar a un misil» (así lo escribió el capitán), el párrafo de Sec(AS)2a y Neatishead, y las repeticiones de las 10 millas | no |
| uruguay-bola-luminosa-1958 | atribución | MEDIA (IR-71-58, p. 5, ficha 7/8, puntos 15, 16, 18 y 20): al matrimonio solo se le atribuye la luz propia del disco; la prolongación azul, la avería y los efectos físicos son conclusiones de la comisión | no |
| uruguay-bola-luminosa-1958 | atribución | MEDIA (p. 5, punto 15): el resumen decía que la familia «contó» la avería del auto; la afirma la comisión | no |
| uruguay-bola-luminosa-1958 | omisión | MEDIA (p. 4, ficha 6/8, puntos 12-13): nadie más vio el disco por su campo de acción reducido además de la topografía; la luz de la esfera anuló la del disco | no |
| uruguay-bola-luminosa-1958 | omisión | MEDIA (p. 5, nota al punto 15): la ficha usaba la avería del auto contra el meteoro; el informe la atribuye al disco y la toma como prueba de que hubo dos objetos | no |
| uruguay-bola-luminosa-1958 | omisión | MEDIA (p. 1, tarjeta): «su único argumento» era la comparación; la tarjeta da tres (luz propia, área amplia, comparación) | no |
| uruguay-bola-luminosa-1958 | omisión | MEDIA (pp. 2 y 5): los anexos no «faltan»: «Inclosures Received» y remisión a la Tech Library; se archivaron aparte | no |
| uruguay-bola-luminosa-1958 | atribución | BAJA (p. 2): «professes no interest» es lo que declaraba la Fuerza Aérea, no un hecho | no |
| uruguay-bola-luminosa-1958 | omisión | BAJA (GCAT auxcat): el classBasis callaba las tres piezas de la cofia del Sputnik 3 con fecha «1958?» | no |
| uruguay-bola-luminosa-1958 | léxico/voz | BAJA (p. 4, conclusión 5): «propulsión electromagnética» sin presentar; la comisión cita el electromagnetismo solo para el cambio de color | no |
| uruguay-bola-luminosa-1958 | omisión | BAJA (pp. 1 y 5): no todos los nombres están tachados (la tarjeta da un apellido; otro legible junto a la declaración 11); se escribe «casi todos», sin nombrar a nadie | no |
| uruguay-bola-luminosa-1958 | clasificación | Tier A discutido por el verificador sin propuesta de cambio (regla 9 y plazo: informe civil transmitido casi cuatro meses después, testigos en declaraciones tachadas fuera del expediente); se mantiene A por la definición (varios testigos independientes identificados en 14 declaraciones) | no |
| uruguay-bola-luminosa-1958 | lectura | Lector ciego EN, 6/10 (4 dic 2026). Corregido: qué vio Iberia (la esfera); «instead» sin referente; «their names» ambiguo; el «although» de la avería del auto; «the opposite problem» sin explicar. Anotado sin tocar: «un objeto» y «dos objetos» de la tarjeta (contradicción de la fuente, que la ficha declara), la hora sugerida de Pan de Azúcar y la frase larga de la tarjeta | no |
| leary-carter-1969 | omisión | ALTA (Sheaffer 2017, grabación de 1973): Carter ya decía en 1973 «about twenty of us» y «right after sundown»; la ficha presentaba el formulario como único relato de primera mano y los veinte testigos como un cambio posterior | no |
| leary-carter-1969 | omisión | MEDIA (NAID 6277769, p. 26, Enquirer 8 jun 1976): el periódico cita sobre todo a Carter y a W. Asbury Stembridge y su esposa, que dice haber visto el mismo objeto; la ficha solo nombraba a Jeff Carter | no |
| leary-carter-1969 | omisión | MEDIA (Sheaffer 2017): la objeción del propio Sheaffer al bario, el contorno «sharply outlined», faltaba en el classBasis | no |
| leary-carter-1969 | atribución | MEDIA (Sheaffer 2020, cita de Justus): la hora de 19:35 de Justus sale del informe al COSPAR de 1970, que da AG 7.626 como bario; AFCRL-70-0691 lo da como TMA: dos documentos oficiales divergen | no |
| leary-carter-1969 | omisión | MEDIA (AFCRL-70-0691, p. 2): «All barium and diborane releases are at twilight; all others at night»; el TMA también era visible de noche | no |
| leary-carter-1969 | omisión | MEDIA (Sheaffer 2020; Index-Journal, 7 ene 1969): luces vistas «about 7 p.m.» en Greenwood (de 6:30 a 7:15) y el APRO Bulletin, en que Sheaffer apoya el bario | no |
| leary-carter-1969 | atribución | BAJA (AFCRL, portada): el informe va fechado, no «firmado» | no |
| leary-carter-1969 | cifra/hora | BAJA: el formulario de 1973 no es «de la época» de un suceso de 1969 | no |
| leary-carter-1969 | omisión | BAJA (hoja 78-1, p. 1): las cartas iban a la Casa Blanca «as well as NASA» | no |
| leary-carter-1969 | léxico/voz | BAJA: dos relativos ambiguos en el resumen ES y EN | no |
| leary-carter-1969 | clasificación | Verificador: tier B y espacial/cohete_misil coherentes con las fuentes; tras los parches la clase se mantiene (el «right after sundown» y las luces de Greenwood hacia las 19:00 sostienen el bario; el contorno nítido y la hora del formulario se le oponen) | no |
| leary-carter-1969 | lectura | Lector ciego ES, 7/10 (4 dic 2026). Corregido: la frase de Justus, que parecía un error solo suyo (dos informes de 1970 divergen; se presenta el COSPAR); «dos cohetes» frente a «un cohete» del resumen; las yardas sin metros; «tampoco» sin referente; el «aunque» de la formación técnica. Anotado sin tocar: ¿uno o dos formularios? (la fuente no lo aclara y la ficha lo dice); quién hizo el cálculo de la sombra (es de esta ficha, y así se dice) | no |
| goose-gca-1951 | atribución | MEDIA (IR-18-51, p. 7): lo de la torre «controlled by Canadians» es comentario del oficial que preparó el informe (Cantrell), no de la Dirección de Comunicaciones | no |
| goose-gca-1951 | atribución | MEDIA (IR-231-51, p. 9): el resumen atribuye a los dos operadores que una señal «obeyed an instruction from the tower»; no lo afirma el informe por su cuenta | no |
| goose-gca-1951 | omisión | MEDIA (IR-18-51, p. 7): la fuente da la información por «completely reliable» antes de plantear el calentamiento | no |
| goose-gca-1951 | omisión | MEDIA (IR-231-51, p. 10): los dos informes dicen que acababan de encender el radar; la contradicción es solo si seguía calentándose | no |
| goose-gca-1951 | cifra/hora | MEDIA (tarjeta p. 1; pp. 6, 9-10): la tarjeta da 13 sep (hora local) y 14/0100Z; los informes, «the night of 14 September»; la ficha no explicaba la diferencia | no |
| goose-gca-1951 | atribución | BAJA (pp. 7 y 11): la rebaja a 140 mph está en el cuerpo de los dos informes, no en el comentario del oficial | no |
| goose-gca-1951 | cifra/hora | BAJA (Grudge, pp. 3-4): la falta de información aparece en el segundo informe de situación, no se «repite» | no |
| goose-gca-1951 | cifra/hora | BAJA (Gross): los informes de Grudge son del 30 nov y el 31 dic 1951; el 10 sep es la fecha que dan al suceso | no |
| goose-gca-1951 | cifra/hora | BAJA (Condon, tabla 1, fila II-B): de 9 casos, 6 explicados, 1 «No UFO» y 2 desconocidos, no «explicó 7» | no |
| goose-gca-1951 | omisión | BAJA (copia NARA, NAID 28939635): lee IR-18-51 con claridad y muestra las aprobaciones de Paulsen y Travis | no |
| goose-gca-1951 | léxico/voz | BAJA: paridad ES/EN en la ausencia de parte firmado | no |
| goose-gca-1951 | clasificación | MEDIA, dos pasos: el verificador propuso y un segundo agente confirmó pasar de sin_propuesta a instrumento/sensor_radar: el calentamiento del radar está discutido, no refutado (nadie responde a la objeción del centro de la pantalla; precedente corea-f94-1952); posterior sin cambio | no |
| goose-gca-1951 | clasificación | Tier A sostenido por el segundo agente: el testimonio solo daría B (reglas 8 y 10), pero el plano del GCA con horas es registro instrumental sin testigos en plazo (reglas 3 y 11; el plazo no mide el registro); el redactor había propuesto A citando la 11 sobre la 7 y el encargo, S provisional | no |
| goose-gca-1951 | lectura | Lector ciego EN, 7/10 (4 dic 2026). Corregido: la hora local «que anota Grudge» cuando Grudge da el día 10; «that group» de Condon; «the fact that discussion turns on». Anotado sin tocar: los rumbos sin el plano (el plano va en el visor), el rumbo 060/080 de C, y las repeticiones sobre el calentamiento | no |
| mayaguez-1952 | atribución | MEDIA (IR-24-52, p. 2, §f): el informe transmite que el tiempo «were described as clear» y las nubes como altoestratos, sin decir quién; la ficha le atribuía la contradicción | no |
| mayaguez-1952 | ausencia | MEDIA (p. 4, §j; tarjeta p. 1): «ningún radar ni avión siguió los objetos»: el informe solo dice que no fue posible interceptarlos y no menciona radar | sí |
| mayaguez-1952 | cifra/hora | BAJA (p. 2, §f): «Sighting appeared to be situated near the second layer of clouds»: se perdió el «parecía» | no |
| mayaguez-1952 | cifra/hora | BAJA (p. 2, §a): «seemed to dart away»: se perdió el «parecía» en el relato | no |
| mayaguez-1952 | omisión | BAJA (AARO FY2024, p. 3): la tasa base callaba los 118 casos resueltos en el periodo además de los 174; fórmula repetida en 117 fichas del corpus | no |
| mayaguez-1952 | léxico/voz | BAJA: doble negación «no revelaron «no natural circumstance»» en ES | no |
| mayaguez-1952 | clasificación | Verificador: tier A (informe de primera mano a los 5 días con testigos identificados por cargo; regla 8) y sin_propuesta coherentes con las fuentes | no |
| mayaguez-1952 | lectura | Lector ciego ES, 7/10 (4 dic 2026). Corregido: Ramey y «M-2» sin presentar; cita en inglés sin traducir. Anotado sin tocar: la fecha del formulario, «Attorney-expilot» (así lo escribe la tarjeta), la cuenta de minutos tras la puesta de sol | no |
| colombia-globo-2023 | cifra/hora | MEDIA (comunicado FAC 003/2023, punto 1): «sobre los 55.000 pies» se tradujo como «más de»; Reuters da «at an altitude of 55,000 feet» | no |
| colombia-globo-2023 | omisión | MEDIA (El Colombiano, 4 feb 2023): el periódico cita videos de CNN con personas que vieron el globo; «sin decir quién lo vio» exageraba | no |
| colombia-globo-2023 | omisión | MEDIA (VOA/Reuters, 6 feb 2023): China pidió disculpas a Costa Rica por un globo que cruzó el país el 2 feb, la víspera; pasa a evidence y sources y a la revisión de clase en dos pasos | no |
| colombia-globo-2023 | cifra/hora | BAJA: «Esa noche» en el resumen se leía como la del 4; la declaración del Pentágono es del viernes 3 | no |
| colombia-globo-2023 | atribución | BAJA (VOA): «por escrito» no está en la fuente («a statement to media outlets») | no |
| colombia-globo-2023 | omisión | BAJA (cancillería china, 6 feb): «will not pose any threat to any country» | no |
| colombia-globo-2023 | léxico/voz | BAJA: calco de pasiva en EN | no |
| colombia-globo-2023 | clasificación | Dos pasos: con el dato de Costa Rica (un globo chino reconocido pasó a unos 1.000 km la víspera, compatible con 25 nudos), un segundo agente subió adversaria de 0,65 a 0,72 y rehízo classBasis y el párrafo 2 de whyMatters; tier A sin cambio | no |
| colombia-globo-2023 | lectura | Lector ciego EN, 6,5/10 (4 dic 2026). Corregido: «had placed» (el Pentágono «situó», no «puso» el globo); «the day before» sin referente; «Costa Rica got more»; de quién es el cálculo. Anotado sin tocar: la etiqueta del lugar (es la cabecera de la ficha), los ↗ (enlaces), y las repeticiones de que nadie nombró a Colombia | no |
| nueva-delhi-1951 | ausencia | MEDIA: «que nadie contrastó con un registro de vuelos»; lo verificable es que el expediente no lo contrasta | sí |
| nueva-delhi-1951 | omisión | MEDIA (declaración, p. 6): los testigos no vieron el objeto «a la vez»: salieron del hangar avisados unos por otros | no |
| nueva-delhi-1951 | atribución | BAJA (IR-24-51, p. 4): igualar al firmante de la declaración con el individuo que «describe» es una inferencia entre dos tachaduras | no |
| nueva-delhi-1951 | cifra/hora | BAJA (p. 4; télex p. 2): «no outer visible control surfaces», no «alas ni timones» | no |
| nueva-delhi-1951 | cifra/hora | BAJA (p. 3): el 16 de marzo es la fecha de la información, no la de las entrevistas | no |
| nueva-delhi-1951 | léxico/voz | BAJA (pp. 4 y 7): «estimate» y «Research and Development Laboratory» | no |
| nueva-delhi-1951 | omisión | MEDIA, no aplicado: la portada lista «Mr. Floate's statement» sin tachar; no se usa el nombre porque está tachado en el resto del informe y la otra sesión advirtió del cruce con el ingeniero jefe (regla de nombres tachados) | no |
| nueva-delhi-1951 | clasificación | Verificador: tier A defendible en el límite del plazo (informe a los 11 días, información del día siguiente, regla 5; regla 8); misid aeronave como causa discutida, no refutada | no |
| nueva-delhi-1951 | lectura | Lector ciego EN, 7/10 (4 dic 2026). Corregido: Fournet y Parker sin presentar y el año del télex; «la tarjeta baja la altura» sin cifra. Anotado sin tocar: si el autor de la declaración es el ingeniero jefe (la ficha no lo empareja a propósito), «fecha de la información», la velocidad de un Vampire | no |
| north-bay-1952 | atribución | MEDIA (p. 16): la crónica del Globe and Mail va fechada «North Bay, April 15» sin «(CP)»; la ficha la atribuía a Canadian Press | no |
| north-bay-1952 | omisión | MEDIA (p. 10, Ottawa Journal): McRae aparece como «a visitor from Weston, Ont.», no como suboficial de la base | no |
| north-bay-1952 | cifra/hora | MEDIA (p. 5, ítem 12): «alto en el cielo»; el informe dice 35° sobre el horizonte | no |
| north-bay-1952 | cifra/hora | BAJA (p. 11): los meteoros más brillantes «no more than three seconds» | no |
| north-bay-1952 | omisión | BAJA (p. 9): la embajada no creía que la actitud oficial hubiera cambiado | no |
| north-bay-1952 | atribución | BAJA (pp. 3 y 14): «los mismos oficiales» de inteligencia es una inferencia | no |
| north-bay-1952 | atribución | BAJA (p. 20): no es un mensaje del agregado, sino la hoja de recepción del informe de la embajada | no |
| north-bay-1952 | léxico/voz | BAJA (p. 16): «reddish-orange» traducido «rojiza»; «seemed to stop» perdió el «pareció» | no |
| north-bay-1952 | omisión | BAJA (AARO FY2024, p. 3): la tasa base callaba los 118 casos del periodo | no |
| north-bay-1952 | clasificación | El redactor propuso B y no A (regla 8: dos testigos juntos; informe de la RCAF sin fecha, unas tres semanas después; regla 10 y plazo); el verificador lo confirma, y sin_propuesta | no |
| north-bay-1952 | lectura | Lector ciego EN, 6/10 (4 dic 2026). Corregido: la frase del rumbo de 225 grados. Anotado sin tocar: las 4 pulgadas de diámetro (así lo dice el informe), la trayectoria «30 grados por encima», el F-86 «a baja altura», el subrayado, y las repeticiones de las tres horas | no |
| lago-erie-1954 | léxico/voz | MEDIA: la primera frase del resumen no tenía verbo principal (ES y EN) | no |
| lago-erie-1954 | cifra/hora | MEDIA (FBI 62-1204, p. 4 del informe): Hauser habló de «some small form of tidal wave», no de una ola cualquiera; pesa en la clase | no |
| lago-erie-1954 | atribución | MEDIA (pp. 3 y 4 del informe): el coronel no descarta los blancos ni da los motivos; la hélice, que se hunden y que estaban recogidos a las 19:00 son de King | no |
| lago-erie-1954 | ausencia | MEDIA: «Nadie la contrastó» en el classBasis; lo verificable es que el informe del FBI no la contrasta | sí |
| lago-erie-1954 | atribución | BAJA (p. 3 del informe): los hombres de las lanchas «have never reported seeing», no que nunca lo vieran | no |
| lago-erie-1954 | omisión | El redactor halló que no hay informe propio del depósito: el expediente es un informe del FBI que conoce el aviso por un informante | no |
| lago-erie-1954 | clasificación | ALTA, dos pasos: el verificador propuso y un segundo agente confirmó bajar de A a B (aviso del 26 jul solo de segunda mano, vía T-1; primer testimonio el 21 sep; precisiones 2, 4, 5 y 10 y plazo). La clase natural se mantiene, pero el viento de menos de 3 mph dejó de oponérsele: la fuente habla de «tidal wave» y la relación no la hace el registro | no |
| lago-erie-1954 | lectura | Lector ciego ES, 7,5/10 (4 dic 2026). Anotado sin tocar: la frase de las dos horas GMT es densa; «ola de marea» en un lago desconcierta (es la palabra de Hauser, citada); T-1 se entiende al releer | no |
| guanarito-1952 | ausencia | MEDIA (IR-172-52, p. 2): «es todo el relato que se conserva» afirmaba que la noticia no existe en otra parte; solo es lo que el informe recoge del diario sin nombre | sí |
| guanarito-1952 | ausencia | MEDIA (p. 2): «sin entrevistar a nadie»: el informe no dice si hubo entrevistas; además contradecía el párrafo que admite otra información no archivada | no |
| guanarito-1952 | atribución | MEDIA (p. 1, casilla 11): que la tarjeta convirtiera la declaración de agosto en un hecho del 19 de noviembre es una inferencia; la tarjeta no fecha su comentario | no |
| guanarito-1952 | omisión | MEDIA (p. 1): el classBasis decía que ningún documento habla de vuelos del 19 nov, pero el comentario de la tarjeta sí lo afirma | no |
| guanarito-1952 | omisión | MEDIA (p. 2): el resumen daba por buena la confirmación venezolana sin decir que la única declaración en el expediente es de agosto | no |
| guanarito-1952 | cifra/hora | BAJA (p. 2): «at the time of the sighting», en singular | no |
| guanarito-1952 | atribución | BAJA (p. 2): lo de los Vampire lo dijo Moreno en agosto y el agregado lo cita | no |
| guanarito-1952 | atribución | BAJA (p. 2): el informe no habla de una «oleada de agosto» sino de la última vez que la prensa habló de platillos | no |
| guanarito-1952 | léxico/voz | BAJA: «flap» es jerga en EN | no |
| guanarito-1952 | omisión | El redactor corrigió la fecha del encargo: 19 nov 1952, no 9 nov (el «9» salía del identificador de archive.org) | no |
| guanarito-1952 | lectura | Lector ciego ES, 6/10 (4 dic 2026). Corregido: «agosto» sin situar en el resumen; «así como si». Anotado sin tocar: la escala D-5 algo enredada, los enlaces ↗ (en el sitio son enlaces), «dos a cuatro» frente a cuatro (lo dice la tarjeta) | no |
| tern-hill-2008 | ausencia | MEDIA (DEFE 24/2625/1, p. 107): «el Ministerio la aceptó sin comprobarla»; el responsable de ovnis pidió el video y lo miró antes de aceptarla | no |
| tern-hill-2008 | omisión | MEDIA (DEFE 24/2625/1, p. 143): la carta del 17 jun dice que el Ministerio no había recibido otros avisos de ese día en el Reino Unido; respalda que no hubo parte | no |
| tern-hill-2008 | atribución | BAJA (DEFE 24/2624/1, pp. 220-222): no todos los correos del 27 son del batallón; el portavoz del Ejército dio la explicación por «pretty sound» | no |
| tern-hill-2008 | cifra/hora | BAJA (DEFE 24/2624/1): mapa de páginas de fax, copias y hojas en blanco mal descrito | no |
| tern-hill-2008 | atribución | BAJA (nota de prensa de TNA 2013): Clarke, «author of the book», no «periodista asesor» | no |
| tern-hill-2008 | atribución | BAJA (p. 109): «Another soldier saw them too» lo dice el soldado de 19 años, no el artículo | no |
| tern-hill-2008 | léxico/voz | BAJA: «public holidays», no «fiestas»; The Sun sin nombrar en ES; «could have had nothing to do» ambiguo en EN | no |
| tern-hill-2008 | omisión | BAJA (p. 111): la nota del 3 jul manda guardar la copia del Ministerio, que el 26 jun no iba a guardarse | no |
| tern-hill-2008 | omisión | El redactor halló el segundo legajo (DEFE 24/2624/1, pp. 211-230) y corrigió las dos erratas de la guía de 2013: el suceso fue el 7 jun 2008 y la portada de The Sun del 25 jun 2008 | no |
| tern-hill-2008 | clasificación | Verificador: tier A (prec. 6, regla 8) y misid/desechos_aereos coherentes con las fuentes | no |
| tern-hill-2008 | lectura | Lector ciego ES, 6/10 (4 dic 2026). Corregido: de quién era «segundo jefe»; qué era el retén y quién entraba de guardia; qué «se acercaba» (el zoom); la 5.ª División sin situar; «esa década». Anotado sin tocar: si el soldado de 19 años es el soldado raso (la ficha no lo empareja a propósito), las fechas erradas de la guía de 2013 (se corrigen en el texto) y las repeticiones de la portada | no |
| yukon-derribo-2023 | lectura | Lector ES (6/10): releyó «Esa misma tarde» tras «al día siguiente» (pasa a «la tarde de ese mismo viernes») y no situó las 00:48 UTC (se añade la hora de Alaska); dudó de «primera vez que una operación del NORAD derribaba» frente al derribo de Alaska del día 10, que ahora se atribuye a Estados Unidos según CTV (11 feb 2023: «the United States shot down another unknown high-altitude object»). Anotado sin tocar: cargos encadenados y recapitulación final | no |
| guantanamo-1960 | atribución | ALTA (carta de Ortiz, p. 5; nota de Harrington, p. 4): quien pidió el original al mando del Caribe fue la inteligencia del Ejército, no la Fuerza Aérea; «Por qué importa» contradecía al relato | no |
| guantanamo-1960 | cifra/hora | MEDIA (pp. 1, 7 y 8): la nota de la p. 8 habla de una foto y tres negativos de 4 × 5; el escaneo trae la foto y no los negativos | no |
| guantanamo-1960 | atribución | BAJA (hoja DD 95, p. 3): el soldado no notó «el objeto en forma de disco», no «nada» | no |
| guantanamo-1960 | clasificación | Verificador: tier B discutible (reglas 3 y 6 permitirían A: diapositiva de procedencia conocida y fotógrafo identificado; la 11 y que nadie viera el objeto sostienen B); se mantiene B. Instrumento/película y classBasis coherentes | no |
| guantanamo-1960 | lectura | Lector ciego ES, 6/10 (4 dic 2026). Corregido: la pasiva de la solicitud a nombre de Shoop; la frase larga de Ortiz; qué estaba «fechado ese día». Anotado sin tocar: Salem aparece sin contexto (es un enlace), y las repeticiones de que el soldado no notó el objeto y del reflejo | no |
| volos-f84g-1958 | omisión | MEDIA (hoja del ATIC, p. 4): la anotación a mano «P A/C» (primera letra dudosa) en la línea de aviones; va a evidence y description | no |
| volos-f84g-1958 | atribución | MEDIA (IR-702-58, p. 2): el informe no dice que el piloto calculara la altura «a ojo»; solo le atribuye la velocidad de 500 nudos | no |
| volos-f84g-1958 | cifra/hora | BAJA (p. 3): «Radar Analysis … None» no prueba que no se hiciera análisis | no |
| volos-f84g-1958 | léxico/voz | BAJA: «es decir» (muletilla) y «tiempo desconocido» leído como hora; el GCAT no es un catálogo de lanzamientos | no |
| volos-f84g-1958 | omisión | BAJA (tarjeta, p. 1): mancha tenue junto a «Was Aircraft»; «sin casilla marcada con claridad» | no |
| volos-f84g-1958 | omisión | El redactor corrigió el OCR: la evaluación es B-3, no B-5; la ficha 2 del informe es otro caso (20 nov, meteoro frente a Omán) | no |
| volos-f84g-1958 | clasificación | Verificador: tier B (reglas 9 y 10) y misid/aeronave coherentes; «P A/C», si es «Probable aircraft», va en el mismo sentido que la clase | no |
| volos-f84g-1958 | lectura | Lector ciego ES, 7/10 (4 dic 2026). Corregido: la frase sin verbo sobre la ficha 1; por qué un caso archivado como griego acaba frente a Omán; «subía de noreste a sur»; «las casillas que se distinguen». Anotado sin tocar: la repetición del primer párrafo y de que el radar no lo captó | no |
| condamine-1951 | omisión | ALTA (entrevista a la esposa, p. 5): no miraron a la vez (ella alzó la vista cuando él señalaba) y sí afirmó la formación («Yes») antes de decir que se puso de acuerdo con él | no |
| condamine-1951 | omisión | MEDIA (p. 5): la ficha usaba contra la clase «aviones» su frase sobre la forma y callaba que dijo no poder describirla | no |
| condamine-1951 | atribución | MEDIA (p. 4): el informe no dice quién hizo los dibujos; el testigo «is not quite sure» de la cola punteada | no |
| condamine-1951 | atribución | MEDIA (carta del agregado, p. 2): «no por un canal regular» y la generalización a otros casos australianos no salen de la fuente | no |
| condamine-1951 | cifra/hora | BAJA (p. 4): «at an angle of 45°», sin «unos» y sin decir si es elevación o actitud | no |
| condamine-1951 | omisión | BAJA (pp. 3-5): el apellido queda legible una vez; «tachados en casi todas sus apariciones» | no |
| condamine-1951 | léxico/voz | BAJA: «make repairs to a belt», no «cambiar una correa»; «cattle station» por «Woodlands Station», donde se bañaban ovejas | no |
| condamine-1951 | omisión | El redactor corrigió el encargo: el informe es el IR-202-53 (17 jul 1953), no el IR-202-55, y la tarjeta concluye «Aircraft», no sin propuesta | no |
| condamine-1951 | clasificación | Verificador: tier B (regla 8 y regla 10) y misid/aeronave coherentes; tras los parches el classBasis sigue tratándola como causa discutida, sin cambio de clase | no |
| condamine-1951 | lectura | Lector ciego EN, 7/10 (4 dic 2026). Corregido: la frase de los «which… it… its» sobre cómo llegó el archivo; «his signature» ambiguo. Anotado sin tocar: «willy-nilly» (así lo escribe el informe), la fecha deducida del formulario y las repeticiones sobre la esposa | no |
| goose-f94-1953 | omisión | MEDIA (IR-27-53, pp. 6-7): el piloto se inclinaba por un reactor (lectura probable) y la velocidad «precludes» un avión de hélice y hace dudar de un reactor | no |
| goose-f94-1953 | cifra/hora | MEDIA (cálculo de efemérides): la Luna salía a las 03:12 GMT con refracción, no a las 03:18, y desde 24.000 pies asomaba antes del primer avistamiento; «en mitad de la persecución» inducía a error | no |
| goose-f94-1953 | cifra/hora | BAJA (mensaje, p. 4): las 08:25 GMT son la hora de la llamada de la torre; la tarjeta y el IR-28-53 la dan como la del avistamiento de la aerolínea | no |
| goose-f94-1953 | léxico/voz | BAJA (hoja de ATIC, p. 8): la aposición convertía las tres notas en cuatro | no |
| goose-f94-1953 | clasificación | BAJA (p. 8): el classBasis callaba la segunda causa que anota el ATIC, «Moon in the eastern sky»; pasa a la revisión en dos pasos | no |
| goose-f94-1953 | omisión | El redactor separó los dos episodios (F-94 a las 03:05 GMT y aerolínea a las 08:25 GMT, a unos 190 km) y corrigió el OCR («0525Z» era 0825Z) | no |
| goose-f94-1953 | clasificación | Dos pasos: un segundo agente pasó la clase de natural (meteorológico, Meyerson) a misid/astronómico/luna para la capa del F-94: la hoja del ATIC anota «Moon in the eastern sky» y las efemérides la ponen visible desde 24.000 pies al empezar la persecución; el color rojo en que se apoyaba Meyerson lo niega el piloto. Posterior: mundano 0,55→0,60, indet 0,32→0,27 | no |
| goose-f94-1953 | lectura | Lector ciego ES, nota sin dar (4 dic 2026). Corregido: «lo» sin referente (el caza); para qué servía el cálculo de la Luna; «los dos expedientes» sin presentar; para qué servía la salida del Sol. Anotado sin tocar: las cifras de velocidad (son de tres documentos), las 10.000 pies frente a 10-15 millas, y los ↗ | no |
| rogue-river-1949 | clasificación | ALTA (NICAP BB p. 21, Rivera: «no engines or motors, no landing gear, no other protruding parts other than the fin»; NACA p. 8, Heaphy: «I looked very close for propellers or a jet stream but could see none»): el `classBasis` daba el «AIRCRAFT» de la tarjeta como propuesta débil; el registro lo refuta. Queda débil la cometa de radar de Brooks («testing devices aloft on the date in question», sinopsis del 9 ago, NICAP BB p. 6) y se añade el dirigible que Maccabee recoge y rechaza. Contrastado sobre la imagen | no |
| rogue-river-1949 | atribución | ALTA (SR14 pp. 77 y 91–92): la conclusión de la p. 77 se refiere a los UNKNOWNS en general; del caso X dice que satisface las condiciones 1 a 3, entre ellas la que excluye un objeto conocido. Contrastado en el texto del SR14 | no |
| rogue-river-1949 | cifra/hora | MEDIA (BB p. 1: «FTD SEP 63 0-329 (TDE)»): la tarjeta es un formulario de 1963 o posterior; la ficha daba a entender que el veredicto «AIRCRAFT» vino primero y que se basó en el relato de McBeth (inferencia: su resumen lo sigue). Contrastado sobre la imagen | no |
| rogue-river-1949 | cifra/hora | MEDIA (NACA p. 11: periodo «24 June 1949», fecha «JUL 20 1949»; Maxwell PBB5 p. 14: fecha «JUL 28 1949»): los informes de Brooks se fechaban por su periodo; son del 20 y del 28 de julio. Contrastado sobre la imagen | no |
| rogue-river-1949 | atribución | MEDIA (NACA p. 8): la nota roja «Familiar with current and future U.S. aircraft designs» está unida a un óvalo alrededor de «Gilbert Rivera (Drafting section)»; la ficha la daba a Heaphy. Contrastado sobre la imagen | no |
| rogue-river-1949 | omisión | MEDIA (NICAP BB p. 6): la sinopsis del 9 ago dice que las cometas estaban en el aire el 24 de mayo; faltaba en `evidence`. Contrastado sobre la imagen | no |
| rogue-river-1949 | atribución | MEDIA (NACA pp. 13–14: «Mrs. ROY McBETH, wife of a druggist at Ione»): «las señoras de Roy y de William McBeth» junto al hombre de Ione sin nombre lo dejaba deducible; la testigo de Gold Beach se nombraba por la copia de Maxwell del informe de Houser, donde no está tachado, y la de archive.org lo tacha. Decisión del dueño (4 dic 2026): no se nombra a ninguno de los tres; quedan «una vecina de Gold Beach» y «un matrimonio de Ione» | no |
| rogue-river-1949 | cifra/hora | BAJA (NICAP BB pp. 19, 21): Heaphy declaró «30 to 35» pies (25 o 30 en el primer relato); Rivera, «not more than a mile away» | no |
| rogue-river-1949 | atribución | BAJA (BB p. 5): el nombre del coronel McNitt está tachado solo en la sinopsis; la lista del grupo viene de la declaración del marido de Ione; la esposa escribe que él avisó al grupo (NICAP BB p. 11) | no |
| rogue-river-1949 | clasificación | Tier B confirmado (reglas 8 y 10, Plazo; sin radar). Clase `aeronave` mantenida por la cometa de radar, débil y no refutada, con el «AIRCRAFT» de la tarjeta refutado por el registro; el orquestador bajó `mundano_natural` de 0,55 a 0,45 e `indet` de 0,35 a 0,45 (probability 50) tras contrastar las declaraciones y el SR14, porque cae la propuesta principal y la que queda exige 540 km de deriva | no |
| rogue-river-1949 | lectura | Lector ciego ES, nota 7/10. Corregido: las distancias de Rivera (las dos cifras eran suyas, de agosto y de junio; parecía errata), la cometa de las 16:00 (el texto no decía que en una hora era aún más imposible) y «Su resumen sitúa a los testigos a la orilla» (referente dudoso; ahora dice que pescaban desde un bote). Sin tocar: la entradilla que se repite, la cadena de fechas de junio a octubre, las 161 aerolíneas y las citas en inglés con glosa; la contradicción bote/orilla es de la fuente y la ficha la declara | no |
| anahuac-1957 | atribución | MEDIA (Blue Book 1957-12-6970497, p. 3: «Wind calm. -6-N.M.»): el `classBasis` y «Por qué importa» usaban el viento en calma contra los remolinos de polvo, que se forman con poco viento; ninguna fuente lo argumenta. Queda solo el cielo despejado que el testigo anotó en el formulario (p. 3) y en los dibujos (p. 5, «In a blue clean sky») contra las nubes. Contrastado sobre la imagen | no |
| anahuac-1957 | omisión | MEDIA (p. 6: «Some other folks saw them at 10:30 again»): «algo que solo afirma la carta»; los otros testigos también los afirma la segunda hoja de dibujos. Contrastado sobre la imagen | no |
| anahuac-1957 | omisión | MEDIA (p. 6: «They are soppose to be 80 Meters in Dia. … you can imagine the Altitud»; «Like if they had in side Lights»): el testigo deduce la altitud del diámetro que da por sabido; llevado a `evidence` (el parche a «Por qué importa» lo desvió el script). Contrastado sobre la imagen | no |
| anahuac-1957 | omisión | BAJA (p. 3: «very Sound.», «Wind calm. -6-N.M.» con flecha; p. 1: «Objects (?)», «random motion without apparent order»): las líneas de sonido y viento del formulario y la duda de la tarjeta sobre que fueran objetos; el viento y la visibilidad pasan a ser lo que anotó el testigo | no |
| anahuac-1957 | ausencia | BAJA (p. 6: «yet we have received no reports - official or from the press»): la nota dice lo que no les llegó, no que no hubiera informes | no |
| anahuac-1957 | atribución | BAJA (pp. 3, 4 y 6): las notas a mano no llevan firma ni oficina; «las notas de trabajo de Blue Book» era inferencia | no |
| anahuac-1957 | léxico/voz | BAJA (p. 7: «believe in flying Disks»): «platillos voladores» por «discos voladores» | no |
| anahuac-1957 | clasificación | Tier B confirmado (un testigo identificado; la carta del día siguiente es suya; los otros testigos sin nombre; papeles oficiales semanas después que transmiten su relato, reglas 9 y 10). Clase globos (`aeronave`/`desechos_aereos`) confirmada como propuesta débil, no refutada: el cielo despejado es afirmación del testigo y quien escribió la nota de la p. 4 propuso igual una mala interpretación; el `classBasis` conserva las dos propuestas sin el argumento del viento | no |
| anahuac-1957 | lectura | Lector ciego EN, nota 6/10. Corregido en ES y EN: la frase de las horas de la carta (cuatro documentos y dos horas en una frase; se parte), «routing sheet» y el «adding» ambiguo del Gobierno mexicano, «the limit the note… pointed out» y los 80 m que aparecían sin contexto. Sin tocar: la entradilla repetida, «no word from radar» repetido y el descenso de interés en las notas manuscritas | no |
| west-midlands-2008 | cifra/hora | ALTA (UKAB, Report Number 20: cabecera «17 May 2240» y «2240UTC», PDF pp. 246–247; igual el 16 may, 21 may y 5 jun): la junta escribe sus horas en tiempo universal, así que las 21:50 del informe eran las 22:50 en Birmingham; la ficha decía que el informe no aclaraba el huso y daba el «9.50pm» del Birmingham Mail como dato aparte, cuando el diario copiaba el informe («a report has claimed», p. 41). Se añade el informe publicado de la junta como fuente. Contrastado en la capa de texto | no |
| west-midlands-2008 | atribución | MEDIA (p. 43: «Operator: Civ Pol»; p. 13): que fuera la policía de West Midlands solo lo dice el correo del Birmingham UFO Group; se quita del resumen y se atribuye | no |
| west-midlands-2008 | omisión | MEDIA (p. 43: «Contact was broken by flying E to Birmingham City»; p. 39: la junta trata los «near miss»): «el relato público se apartó del informe» contradecía el propio relato; el diario citaba el informe y la guía de 2013 describía bien la hipótesis del aeromodelo. Contrastado en la capa de texto | no |
| west-midlands-2008 | atribución | MEDIA (p. 44: «The Board, which included a very experienced helicopter pilot Member…: none was forthcoming»): se pidió la explicación a toda la junta, no a un miembro. Contrastado en la capa de texto | no |
| west-midlands-2008 | omisión | MEDIA (pp. 44–45: «most unlikely»; «Members were not convinced that, other than by exclusion…»): el aeromodelo no quedó descartado, y la junta no metió el vuelo clandestino en la causa. Contrastado en la capa de texto | no |
| west-midlands-2008 | léxico/voz | BAJA (pp. 43–44): «the only other ac seen», «did not report seeing it», «another ac»; millas náuticas; «luces fijas» se leía como inmóviles; nota de herramientas del redactor en una fuente (§7); «9:50 p.m.» | no |
| west-midlands-2008 | cifra/hora | BAJA: el escaneo tiene 133 páginas, no 132 (la primera es el banner de The Black Vault) | no |
| west-midlands-2008 | omisión | BAJA (p. 43, a 400 ppp: «NOT SENT WITH ANSWER»): la anotación sin su conclusión; el informe se publicó también en el vigésimo informe semestral de la junta | no |
| west-midlands-2008 | atribución | BAJA (p. 10: «we were later contacted by the UK Airprox Board»): «la junta solo le consultó» añadía un «solo» que la carta no dice | no |
| west-midlands-2008 | clasificación | Tier A confirmado (precisiones 4, 2 y 8: la grabación de radio de la llamada al radar es documentación oficial del momento, oída por la junta; la tripulación no se nombra por política del UKAB, no por ser de segunda mano, así que no aplica la regla 9). Clase `aeronave` confirmada: la nombra la junta («unidentified ac», «small and probably non-metallic»); el aeromodelo es propuesta débil, no refutada. Reparto sin cambios | no |
| west-midlands-2008 | lectura | Lector ciego EN, nota 7/10. Corregido en ES y EN: que el Birmingham Mail leyó como local la hora universal del informe, qué es el riesgo «D», «ac» y «NR», y «the other craft» (ahora el aparato de las luces). Sin tocar: la recapitulación del ministerio, las millas náuticas, Clee Hill y las fechas de nov–dic sin año. La tensión «maniobró para no chocar» / «casi colisión» la plantea el propio informe | no |
| villers-luxeuil-2019 | omisión | MEDIA (informe GEIPAN pp. 9–11 y 41: «La probabilité est forte…», «cette première observation n'apporte pas de donnée complémentaire», Mirage «ont décollé à 17h20»; primera llamada a las 17:06): la ficha daba por razón para no analizar la primera luz que era un caza; la razón del informe es otra, y el caza que propone aún no había despegado. Va a `evidence`. Contrastado en la capa de texto | no |
| villers-luxeuil-2019 | atribución | MEDIA (p. 14: «T2 a probablement été victime d'un faux souvenir»; p. 13, puesta de sol de Stellarium + 20 min): la ficha quitaba el «probablement» y daba las 17:09 como dato y no como cálculo del investigador. Contrastado en la capa de texto | no |
| villers-luxeuil-2019 | atribución | MEDIA (R163 p. 12; informe p. 5: «uniquement le lieu de la seconde observation pour T2»): la reunión del 10 de diciembre salía del informe, no del cuestionario de la mujer, y con ella solo se recorrió el lugar del triángulo. Contrastado en la capa de texto | no |
| villers-luxeuil-2019 | omisión | MEDIA (p. 2: «disparaître en direction du Nord-Nord-Ouest»; p. 17; R163 p. 5, B11): el resumen del GEIPAN no casa con lo que la mujer contó (lo perdió al pasar por debajo) ni con su tabla; la ficha lo repetía sin decirlo. Contrastado en la capa de texto | no |
| villers-luxeuil-2019 | omisión | MEDIA (R163 p. 7, C9–C12: noroeste rodeado al inicio y al final, ~45°; informe p. 17, «réponse après enquête», ~75° y 30°/40°): el informe rehízo los ángulos de la mujer sin comentarlo, y el 0,80 de acimut del Robin descansa en los rehechos. Contrastado sobre la imagen | no |
| villers-luxeuil-2019 | atribución | MEDIA (pp. 14 y 20: llegada entre 17:17 y 17:20; «la forme triangulaire sombre ne trouve aucune explication logique, à l'exception d'une possible illusion d'optique»): «fijó la hora casi al minuto» y «ese avión no explica» iban más allá del GEIPAN. Contrastado en la capa de texto | no |
| villers-luxeuil-2019 | cifra/hora | BAJA (pp. 5, 14 y 41): el trayecto se cronometró en 13 a 15 minutos, no en 13 | no |
| villers-luxeuil-2019 | atribución | BAJA (p. 13): que no se venden drones triangulares lo dice el informe, no la ficha; «comercial» frente a «hobby» en EN | no |
| villers-luxeuil-2019 | omisión | BAJA (p. 19, fila «Absence de bruit», 0,50): faltaba el silencio entre lo que se opone al Robin; `classBasis` recortado a 699/693 caracteres tras los parches (E52) | no |
| villers-luxeuil-2019 | atribución | BAJA: la comparación con la ola belga de 1989 no la hace ninguna fuente; se suaviza | no |
| villers-luxeuil-2019 | clasificación | Tier B confirmado (precisiones 8 y 10, Plazo; el radar del CNOA registra el Robin y el Mirage, no el triángulo, regla 1). Clase `aeronave`/`avion` (Robin DR400, fiabilidad 0,45) confirmada como propuesta débil y no refutada: D1 es el umbral de identificación del GEIPAN, no una refutación por el registro. Reparto sin cambios | no |
| villers-luxeuil-2019 | lectura | Lector ciego ES, nota 7/10. Corregido: la frase de las farolas pegada con coma (se parte), «reapareció sobre el pueblo» (ahora «sobre la zona») y «cuando» con valor de «mientras que». Sin tocar: la reconstrucción horaria (núcleo del método), el paréntesis «14 en su tabla» y la definición del GEIPAN repetida; la discrepancia entre los testigos (inmóvil / de derecha a izquierda) es de la fuente | no |
| porto-alegre-1954 | atribución | ALTA (IR-39-55 p. 2 no nombra a su fuente; Fontes, BFSR parte 2): la ficha contaba la persecución del mayor sin nombre del agregado y la de Mota en Osório como un mismo episodio en distinto orden, lo que identificaba a la fuente del agregado con Mota. Solo una nota editorial de Project 1947, que la ficha no cita, hace ese cruce. Se separan las dos persecuciones. Contrastado en la capa de texto | no |
| porto-alegre-1954 | omisión | MEDIA (BFSR parte 2: «azimuth… about 350 degrees at an elevation of about 30 degrees», «about 90 degrees from the horizon», «the color of Venus… does not conform», «dome on the upper part», «five pointed star»; FSR may 1956: «erratic course and reversion to former places»): `classBasis` callaba lo que, en las mismas páginas, pesa a favor y en contra de Venus. Recortado después a 696/688 caracteres (E52). Contrastado en la capa de texto | no |
| porto-alegre-1954 | atribución | MEDIA (BFSR parte 2: Mota encontró otro grupo «60 meters away» ante la otra puerta del hangar; separar grupos es la versión del agregado): el resumen decía que separaron a los testigos para comparar relatos. Contrastado en la capa de texto | no |
| porto-alegre-1954 | atribución | MEDIA (BFSR parte 2: Ferraz, «drawing an arc of 60 degrees… disappearing at an angle of 30 degrees»): el final de los objetos era el relato de Mota dado como hecho; Ferraz cuenta otro. Contrastado en la capa de texto | no |
| porto-alegre-1954 | omisión | MEDIA (FSR may 1956: «It was impossible to measure their altitude and speed with accuracy»; «erratic course and reversion…»): faltaban en el ítem del comunicado de la base. Contrastado en la capa de texto | no |
| porto-alegre-1954 | omisión | MEDIA (Fontes, FSR: «On November 16, 1954… Brigadier Gervasio Duncan… summaries from five of sixteen reports… Only two… the Air Base case»): «por dos vías» olvidaba los resúmenes de la FAB del 16 de noviembre. Contrastado en la capa de texto | no |
| porto-alegre-1954 | omisión | MEDIA (tarjeta p. 1, Photos «Yes»; IR-39-55 p. 3, «FAB has on file various photographs of these objects»; Mota: «No photos had been taken during the sighting»): las únicas fotos que menciona el informe son las generales de la FAB. Contrastado sobre la imagen por el verificador; la cita de Mota, en la capa de texto | no |
| porto-alegre-1954 | atribución | BAJA (BFSR parte 2): la propuesta de Venus está en palabras de Mota, no de Fontes | no |
| porto-alegre-1954 | omisión | BAJA (BFSR parte 2: publicación «authorised by Colonel Adil de Oliveira»): faltaba en la nota de la fuente | no |
| porto-alegre-1954 | atribución | BAJA (IR-39-55 p. 2: «He is reputed to have 7,000 flying hours»): las horas de vuelo eran fama, no dato | no |
| porto-alegre-1954 | omisión | BAJA (IR-39-55 p. 2: «a white glow which increased in size when it moved»): el halo también está en la versión del agregado | no |
| porto-alegre-1954 | léxico/voz | BAJA: citas en inglés sin glosa en la prosa ES («beyond his capabilities», «last fall») | no |
| porto-alegre-1954 | ausencia | BAJA (FSR: el comunicado «released to the press»): «se conoce por la traducción inglesa» afirmaba sin búsqueda que el original portugués no se conoce | no |
| porto-alegre-1954 | clasificación | Tier B confirmado (reglas 8, 9 y 10; Plazo: Ferraz y Mota hablan el 2 dic, y su texto se publica semanas después). Clase `astronomico`/`planeta_estrella` confirmada como propuesta débil y discutida, no refutada: la posición que la refuta (350°, 30°) choca con los «90 grados» del propio Mota y el «above our heads» de Ferraz, que casan con Venus a 82–86°. El verificador sugiere revisar el 0,55 de `mundano_natural` con el detalle de binoculares; reparto sin cambios en esta pasada | no |
| porto-alegre-1954 | lectura | Lector ciego EN, nota 6/10. Corregido en ES y EN: «one of them» del resumen (objetos u oficiales), el salto de 80 grados de Mota (desde dónde y hacia dónde; reescrito con el rumbo este-oeste de BFSR parte 2), «just below… but very far», el hueco entre las nubes desde 45.000 pies (bajaba), la raya a mano sin intención conocida y «now Canoas» (la base, no el municipio). Sin tocar: la entradilla repetida, la versión del agregado que vuelve a contar el suceso, la mezcla de pies y metros que traen las fuentes y «last fall» sin año, que el texto ya dice que no lo da. El lector sospechó que el mayor del agregado es Mota; el texto no lo dice, por la regla de no identificar por cruce | no |
| uruguay-cilindro-1958 | proceso | Fuera del verificador: el encargo y la fila del inventario traían del OCR la fecha (25 may 1955) y la duración (95 min); la tarjeta y las tres fichas dicen 4 May 58 y «5 mins» sobre la imagen. El redactor lo corrigió y el id se renombró de `uruguay-cilindro-1955` a `uruguay-cilindro-1958` antes de publicar | no |
| uruguay-cilindro-1958 | nombre | ALTA (p. 17 del expediente, informe del CIOVI en castellano; tachado en pp. 12 y 19): el extracto del visor dejaba legible el nombre del fotógrafo, y con él dos números de cédula (pp. 3 y 6). Se taparon en el PDF, junto con la dirección del empleado (p. 4), los nombres de sus acompañantes (p. 4) y el apellido de la familia (p. 6), que lo identificaría; las páginas tapadas pasan a imagen sin capa de texto. Comprobado sobre la imagen | no |
| uruguay-cilindro-1958 | atribución | MEDIA (p. 12: traducción mecanografiada con los nombres y tapada después con tinta; p. 17, el original conserva uno): los tachados son de la copia que se conserva, no de la que llegó a Blue Book. Contrastado por el verificador sobre la imagen | no |
| uruguay-cilindro-1958 | omisión | MEDIA (p. 3: «quedamos como petrificados… y luego corrimos a avisar a los testigos que aquí figuran, los cuales tuvieron igual observación»; p. 6, «muy lenta velocidad»): el relato del radiotécnico supone también una duración larga, que pesa sobre el argumento de la tarjeta contra el meteoro. Contrastado sobre la imagen | no |
| uruguay-cilindro-1958 | atribución | BAJA (pp. 22, 4 y 19): «de suroeste a noreste» solo lo dicen dos fichas; el fotógrafo dice «hacia el Nor-este» | no |
| uruguay-cilindro-1958 | cifra/hora | BAJA (pp. 4, 22 y 19): la diferencia de casi una hora se decía sin decir qué implica | no |
| uruguay-cilindro-1958 | atribución | BAJA: no todos los nombres de observadores están tachados en el expediente; la descripción dice ahora «quienes llenaron las fichas» | no |
| uruguay-cilindro-1958 | omisión | BAJA (pp. 2–3): faltaban el color «BLANCO» y la opinión del radiotécnico en su ítem de evidencia; recortado después a menos de 600 caracteres (E52) | no |
| uruguay-cilindro-1958 | clasificación | Tier A confirmado (tres grupos independientes a unos 200 km, cada uno un testimonio por la precisión 8; precedente `uruguay-bola-luminosa-1958`). El verificador corrige el razonamiento: no todas las fichas traen cédula ni firma visible. `sin_propuesta` confirmado; reparto sin cambios | no |
| uruguay-cilindro-1958 | lectura | Lector ciego ES, nota 6/10. Corregido en ES y EN: la frase de la tarjeta sobre Chiles y Whitted (no se sabía qué caso se evaluó como meteoro), la reentrada del GCAT sin explicar y con la ventana ambigua (cuándo cayó el Sputnik 2 y cuándo se lanzó el 3), los «60 grados» del fotógrafo (la ficha no dice si son rumbo o altura), «Con todo su cuerpo» (sujeto ambiguo), el «(Florida)» de la ficha frente a Durazno, «Lo firme» que luego se matiza, y el resumen que daba un solo hombre en Sarandí del Yí. Sin tocar: la entradilla repetida, el cierre que vuelve a decir de dónde sale cada detalle y Colonia R. Rius sin situar (la ficha no da departamento) | no |
| manchester-ba5061-1995 | omisión | MEDIA (UFO Times 40, p. 7, parte B: «There is no doubt that the pilots both saw an object» y «There are, of course, a few which defy explanation»; Daily Express 28 ene 1995: «They often turn out to be air balloons»): la ficha citaba media frase del informe y endurecía «often» a «suelen» | no |
| manchester-ba5061-1995 | atribución | MEDIA (DEFE 24/1961 p. 381, sello ovalado: solo «RE[CEIVED]» y «19 JAN 1995»): la descripción atribuía el sello a la unidad de datos de la CAA; la oficina es ilegible | no |
| manchester-ba5061-1995 | omisión | BAJA (p. 381, casilla 49 «Radar recordings held»: YES): solo se mencionaban las grabaciones de radio | no |
| manchester-ba5061-1995 | cifra/hora | BAJA (transcripción 1848, cabecera 061848, diagrama 1847:43, Hansard «6.48 pm»): las 18:55 del parte quedaban sin decir qué hora prevalece | no |
| manchester-ba5061-1995 | atribución | BAJA (UFO Times p. 6, parte A): los 2 segundos son del capitán; el resumen los daba a los dos pilotos | no |
| manchester-ba5061-1995 | atribución | BAJA (UFO Times p. 6: «claiming that he saw»): «había visto» → «decía haber visto» | no |
| manchester-ba5061-1995 | cifra/hora | BAJA (Hansard c661W): el 18 dic 1996 es la fecha de la respuesta de Bowis, no de la pregunta | no |
| manchester-ba5061-1995 | cifra/hora | BAJA: «marzo y abril de 1996» se leía como dos números; es un solo número de marzo-abril | no |
| manchester-ba5061-1995 | lectura | BAJA (/redaccion §3.9): «le pidió que estuviera atento» sin antecedente → «pidió a la tripulación» | no |
| manchester-ba5061-1995 | cifra/hora | BAJA (AARO FY2024, inaccesible: 403): «resolvió sus 174 casos» → redacción válida con cualquier lectura de la p. 3 | no |
| manchester-ba5061-1995 | atribución | BAJA (p. 380, nota del 30 ene: no nombra el vuelo): el vínculo es inferencia por el orden de los anexos (ENCL 10, nota, ENCL 9/1); se dice en la descripción | no |
| manchester-ba5061-1995 | cifra/hora | BAJA: el informe del grupo no es «de la época» (salió en el compendio ene–abr 1995 tras llamadas posteriores): «dos registros de la época y una investigación posterior» | no |
| manchester-ba5061-1995 | clasificación | Tier A confirmado por otra vía: prec. 4 por la grabación de radio del mismo día (casilla 50 YES) y prec. 8 (tripulación = un testimonio); el parte del controlador (14 ene, de segunda mano) no cuenta como del día; regla 1 impide S. `sin_propuesta` e indet 0,32 se mantienen (el grupo argumenta contra causas concretas; cf. lydd-alitalia-1991) | no |
| manchester-ba5061-1995 | lectura | Lector ciego ES, nota 6/10. Corregido en ES y EN: la frase de las 18:55 remitía a «la pregunta en el Parlamento» antes de presentarla (defecto nacido de un parche del verificador) y «coincidieron en la forma» cuando el capitán no describe forma (el grupo lo dice por los dibujos). Anotado sin tocar: Dayne y Leek sin situar, repetición del arranque, el cuaderno cuatrimestral | no |
| devon-cruz-1967 | atribución | MEDIA (AIR 20/11612 f. 146, párr. 5: «In view of the attitude of mind of the two policemen during the interview and the winding nature… some doubt can reasonably be expressed about the absolute reliability and accuracy of their account»): la ficha omitía la actitud de los agentes y el «absolute», y el EN endurecía a «reasonable doubt». Contrastado sobre la imagen | no |
| devon-cruz-1967 | atribución | MEDIA (BBC Devon, 9 feb 2004: «No explanation has been given to us by anybody and we haven't asked», said Clifford; Willey: «something that nobody can explain exactly what it was»): la frase era solo de Waycott y la ficha la daba a los dos; «we haven't asked» va a `evidence`. Contrastado en la capa de texto | no |
| devon-cruz-1967 | atribución | BAJA (Hansard 8 nov 1967, c1013): lo de científicos y psicólogos respondía a otro diputado, no a Mills | no |
| devon-cruz-1967 | cifra/hora | BAJA (Hansard c1013): el «más de una hora» de Mills juntaba a los dos policías con los ingenieros de Hessary Tor | no |
| devon-cruz-1967 | atribución | BAJA (Daily Mirror, 25 oct 1967): el que iba y venía por la carretera era el objeto, no los agentes | no |
| devon-cruz-1967 | lectura | BAJA (/redaccion §3.8): «las dos versiones no pueden ser ciertas a la vez» sin decir qué implica; BBC 2004 (Willey, «between Holsworthy and Hatherleigh») apoya al memorando | no |
| devon-cruz-1967 | atribución | BAJA (f. 146: «was known to be visible… would have been sufficiently bright to have cast a shadow»): se restituye el condicional del memorando | no |
| devon-cruz-1967 | léxico/voz | BAJA (f. 146, párr. 6: «some grounds»): «había motivos» → «había algunos motivos»; «layby» británico en EN | no |
| devon-cruz-1967 | cifra/hora | BAJA: de oct 1967 a feb 2004 van algo más de 36 años, no 37 (el «Thirty-seven years on» es del artículo); titular de BBC sin «How» | no |
| devon-cruz-1967 | omisión | BAJA ([[portage-county-1966]]): el paralelo daba la explicación de la Fuerza Aérea sin decir que es discutida | no |
| devon-cruz-1967 | ausencia | BAJA (guía de TNA ago 2011; Discovery: AIR 20/11889 y 11890 `digitised: false`): se añade a `evidence` por qué el parte no se conoce publicado | no |
| devon-cruz-1967 | atribución | BAJA (f. 146: «looking more towards the north-east»): `classBasis` endurecía a «situaban la luz al noreste» | no |
| devon-cruz-1967 | clasificación | Tier B confirmado (precisiones 8, 9 y 10, Plazo: memorando a ocho semanas y de segunda mano; los policías de Okehampton y los ingenieros de Hessary Tor sin identificar). Clase `astronomico`/`planeta_estrella` (Venus) confirmada como propuesta discutida y no refutada: el memorando la mantiene tras las objeciones de DI55; efemérides del verificador: Venus a 4,0° y acimut 86° a las 04:10 BST. El parche 1 suaviza el escepticismo del memorando sin tocar la evidencia sobre Venus; reparto sin cambios. Licencia OGL del f. 146 confirmada | no |
| devon-cruz-1967 | lectura | Lector ciego EN, nota 7/10. Corregido en ES y EN: la entradilla con DI55 y «it could not be asserted», el «más de una hora» de Mills (por qué importa que juntara testigos), Hatherleigh sin situar y en km entre millas, «since 1967» para un suceso de 1967, «Before the Commons» (ante/antes), «a single testimony, the two officers' together» y los 153 avisos sin decir qué seis meses (c484W: «in the last six months»). Sin tocar: la cadena de siglas del archivo (S4 (Air), AIR 20/11612, folio 146), las 400 yardas y 90 mph repetidas y el consejo «off the record» que vuelve en el cierre. La duda del lector sobre Rees (si no las identificó, ¿cómo sabe que no eran ajenas?) es de la fuente | no |
| el-paso-juarez-1952 | omisión | ALTA (IR-147-52, pp. 4 y 6): el nombre del ingeniero se lee sin tachar en el resumen; «tachado» pasa a «tachado en casi todo el expediente» (sin nombrarlo) | no |
| el-paso-juarez-1952 | ausencia | MEDIA (carta, p. 23; plano, p. 13; IR-147-52, p. 7): los otros tres testigos firmaron los planos y el informe dice que corroboran; «una sola voz» callaba eso | sí |
| el-paso-juarez-1952 | cifra/hora | MEDIA (carta, p. 24; plano, p. 11): faltaba el grupo 5 (00:30) en el recuento de ocho; el grupo 7 movía las luces delanteras, no un ala | no |
| el-paso-juarez-1952 | léxico/voz | MEDIA (teletipo, p. 8): la precedencia «P» es prioridad, no urgente | no |
| el-paso-juarez-1952 | omisión | MEDIA (hoja del ATIC, p. 19): dos globos con luz (El Paso y Las Cruces), y las 3 h 30 min son un campo único de la hoja | no |
| el-paso-juarez-1952 | atribución | MEDIA (carta, pp. 23-24): la «absolute assumption» es la longitud aparente del trayecto (75-100 millas), no la velocidad, que el testigo afirma | no |
| el-paso-juarez-1952 | cifra/hora | BAJA (IR-147-52, p. 7; carta, pp. 22-23): 165° y 65° en la versión telefónica frente al este y noreste de la carta | no |
| el-paso-juarez-1952 | cifra/hora | BAJA (tarjeta, p. 1; teletipo, p. 9): tres civiles frente a fuente y tres testigos | no |
| el-paso-juarez-1952 | atribución | BAJA (pp. 4, 6 y 7): Coulehan figura en la portada; el cuerpo lo firma un teniente primero de nombre ilegible | no |
| el-paso-juarez-1952 | atribución | BAJA: «vistos desde El Paso» es del teletipo; el IR-147-52 dice la zona El Paso-Juárez | no |
| el-paso-juarez-1952 | omisión | El redactor corrigió el encargo: país MX (los planos y la carta sitúan la escena en Ciudad Juárez), cuatro testigos y conclusión «Unknown» con comentario óptico | no |
| el-paso-juarez-1952 | clasificación | Verificador: tier A (reglas 5 y 8) y natural/óptico coherentes | no |
| santiago-1950 | omisión | MEDIA (expediente 9614148, p. 1): la tarjeta «Astro (VENUS)» lleva a mano la fecha (11), la hora (16:00Z) y el rumbo (SW) de Punta Arenas; mezcla ese caso con Santiago | no |
| santiago-1950 | cifra/hora | BAJA (recorte del LA Times en 9614148): Punta Arenas el 10 de marzo, de 10:00 a 13:00 y de este a oeste, frente al 11 a mediodía del informe | no |
| santiago-1950 | cifra/hora | BAJA (IR-42-50, p. 2): el informe mete a Patterson en la franja de 13:30-14:10 de la multitud; su declaración dice 15:15 | no |
| santiago-1950 | léxico/voz | BAJA (p. 3): «approx 300°» no puede ser una altura | no |
| santiago-1950 | cifra/hora | BAJA (pp. 3 y 6): las 1.570 mph salen de 5°/s a 5 millas, no de los 4°/s anotados | no |
| santiago-1950 | omisión | El redactor corrigió el encargo: Venus fue la explicación del objeto inmóvil de la multitud, no del objeto de Patterson (tarjeta «UNIDENTIFIED»; efemérides: Venus a 15° al oeste a las 15:15); «Frederico Rutland» era Federico Rutllant | no |
| santiago-1950 | clasificación | Verificador: tier A (reglas 4 y 5, plazo) y sin_propuesta coherentes; el classBasis se matiza para la tarjeta que mezcla Punta Arenas, sin cambio de clase | no |
| tasmania-qantas-1965 | omisión | ALTA (AIR 244/10/1, p. 111): la nota de la entrevista que dice «no cloud above» propone en la misma página hielo a la altura de las estelas en el crepúsculo («Ice particles @ contrail ht»); la ficha daba por total el choque con la explicación del hielo | no |
| tasmania-qantas-1965 | atribución | ALTA (A0302, p. 104): el avión de patrulla buscaba los barcos de los ecos de radar del segundo piloto, no aviones | no |
| tasmania-qantas-1965 | omisión | MEDIA (p. 107, «Copy given to USAIRA»): la RNZAF dio el mensaje completo al agregado de EE. UU.; lo que llegó sin el párrafo del tiempo fue la copia que pasó por Canberra | no |
| tasmania-qantas-1965 | cifra/hora | MEDIA (pp. 101 y 114): el acta y el formulario de Aviación Civil dan 08:50Z y 41 S 168 E, frente a 08:45Z y 41 S 167 E del mensaje; divergencia sin comentar | no |
| tasmania-qantas-1965 | omisión | MEDIA (Basterfield, nota de Molczan): Molczan no descarta la reentrada de un objeto sin registro público y avisa de errores de ±1–2 días en el catálogo | no |
| tasmania-qantas-1965 | cifra/hora | MEDIA (GCAT, auxcat): las cápsulas de OPS 3358 se recuperaron en diciembre de 1964; el 14 cayeron el satélite, la Agena D 1607 y el BIT 7054 | no |
| tasmania-qantas-1965 | ausencia | BAJA: «ningún instrumento registró» sin superficie enumerable; el boletín de Blue Book cita una confirmación por radar sin precisar | sí |
| tasmania-qantas-1965 | cifra/hora | BAJA (launch.tsv): diez lanzamientos de enero de 1965 sin día; «ningún lanzamiento» pasa a «ningún lanzamiento fechado» | no |
| tasmania-qantas-1965 | omisión | BAJA (Blue Book, p. 2): el boletín da 250 millas de la costa, estelas a 25.000 pies y ningún informe del radar de Brookvale | no |
| tasmania-qantas-1965 | atribución | BAJA (pp. 106 y 112): el teléfono a la RNZAF lo pasó el control de Auckland | no |
| tasmania-qantas-1965 | atribución | BAJA (Blue Book, pp. 5-8): la p. 5 es la retransmisión del Estado Mayor de la Fuerza Aérea del día 14; el reenvío para Quintanilla es el del 15 | no |
| tasmania-qantas-1965 | léxico/voz | BAJA: «cuatrimotor de hélice» frente a «four-engine turboprop» | no |
| tasmania-qantas-1965 | atribución | BAJA: las pp. 97–118 incluyen avistamientos ajenos (Canopus, Makara Beach, Stokes Valley); Molczan es astrónomo aficionado y dice «may have been» | no |
| tasmania-qantas-1965 | omisión | BAJA: «queda por ver si la RAAF guardó más papeles» cuando la nota cita el expediente RAAF 580/1/1; Gill ordenó decir que el asunto «se había investigado» antes de la entrevista | no |
| gales-helicoptero-2008 | atribución | MEDIA (DEFE 24/2624/1, p. 203): el corresponsal habitual era de la oficina («our regular correspondents»), no de The Sun, y preguntaba si la sección había recibido un aviso | no |
| gales-helicoptero-2008 | atribución | MEDIA (DEFE 24/2625/1, p. 109): el recorte es una doble página interior; no consta que fuera portada; el párrafo del 25 iba antes que el de la BBC del 24 | no |
| gales-helicoptero-2008 | cifra/hora | MEDIA (p. 202): las estaciones de radar no «informaron de» actividad inusual; no consta que no la «registraran» | no |
| gales-helicoptero-2008 | atribución | MEDIA (RTÉ, 20 jun 2008): la policía negó la persecución y dio a entender que no hubo peligro; no desmintió el ataque | no |
| gales-helicoptero-2008 | atribución | MEDIA (carpeta, p. 201): no hay nota de paginación de los Archivos Nacionales; el desfase lo crea la portada añadida por el escaneo | no |
| gales-helicoptero-2008 | atribución | BAJA: «la versión que recorrió el mundo» no sale de ninguna fuente | no |
| gales-helicoptero-2008 | atribución | BAJA (pp. 206-207): la consulta del 25 fue a un teniente coronel del estado mayor de control aéreo, no a «el jefe» | no |
| gales-helicoptero-2008 | cifra/hora | BAJA (METAR de EGFF): el viento empujaba hacia el sureste y el sur, no solo hacia el sur | no |
| gales-helicoptero-2008 | cifra/hora | BAJA (News Sniffer): las versiones de la BBC del 20 jun pasaron por las 12:40 BST antes de fijar las 00:40 | no |
| gales-helicoptero-2008 | ausencia | BAJA: «nadie fijó la hora de cada suelta» en el classBasis, en forma personal | sí |
| gales-helicoptero-2008 | omisión | BAJA (RTÉ): The Sun decía que el objeto siguió al helicóptero varias millas sobre el canal de Bristol | no |
| gales-helicoptero-2008 | omisión | El redactor corrigió el encargo: «nada en el radar» era que las estaciones no informaron de nada; «objeto pequeño» es solo de la guía de 2013; páginas 201-209 del escaneo | no |
| gales-helicoptero-2008 | clasificación | Verificador: tier B (regla 8, sin instrumento, declaración policial a los 12 días) y misid/desechos_aereos coherentes | no |
| el-paso-juarez-1952 | lectura | Lectores ciegos ES 6/10 y EN 6/10 (4 dic 2026). Corregido: horas fuera de orden (00:30, 01:00, 00:45); «tres horas y media» de los globos (casilla literal «Time since scheduled balloon release», p. 19); frase de la carta partida; «planos» → «croquis»; formaciones «en V» que no salían en el relato; los 75–100 millas como estimación del testigo; repeticiones llamada/carta. Anotado sin tocar: el resumen adelanta el relato | no |
| santiago-1950 | lectura | Lectores ciegos ES 7/10 y EN 5/10 (4 dic 2026). Corregido: «bajar por una cámara»; la tarjeta de Blue Book con San Bernardo y Punta Arenas en frases simples; «approx 300°» sale de la prosa (queda en evidence) y el Sol dice para qué sirve; repeticiones de Venus y de la fórmula del cálculo; calcos en EN. Anotado sin tocar: la hora de la multitud (13:30–14:10) frente a la de Patterson (14:30), tal como dan las fuentes | no |
| gales-helicoptero-2008 | lectura | Lectores ciegos ES 7/10 y EN 7/10 (4 dic 2026). Corregido: nombre de CT&UK Ops; cuál de los dos tenientes coroneles responde (según las firmas, CT&UK Ops); Tern Hill presentado y los 175 km situados; el enlace en paréntesis vacío; cita de NATS repetida con su paráfrasis; repeticiones (00:40→23:40, persecución, sin parte); The Sun decía que la tripulación informó a sus superiores, ahora junto a «no se conoce un parte escrito» | no |
| tasmania-qantas-1965 | clasificación | Dos pasos: el verificador pidió revisar la clase por la nota de la p. 111; el segundo agente la mantiene (misid/astronomico/meteoro, mismo posterior): la propuesta del hielo choca con el cielo despejado y no explica una estela única que se parte en siete; el meteoro es débil, no refutado. classBasis: «coincidió» pasa a «lo vio posible» y suma la reserva de Molczan sobre una reentrada sin registro | no |
| tasmania-qantas-1965 | lectura | Lectores ciegos ES 6/10 y EN 6/10 (4 dic 2026). Corregido: el relato repetía el resumen; vuelo 363/373 fuera de la prosa; radar fuera de servicio; siete frente a diez ecos; cómo se midió la velocidad con el DC-3; qué ordenó Gill; la noche de la entrevista; qué implica «no cloud above»; «tres horas y media» de lanzamientos; luz del Sol; 650 km y 166 E situados; «Department of Air»; repeticiones. Anotado sin tocar: número de tripulantes (las fuentes no lo dan) | no |
| puerto-maldonado-1951 | cifra/hora | MEDIA (Blue Book 1951-07-7008029, p. 2): la fecha del recorte, «15 August 1951», está escrita a máquina, no a mano | no |
| puerto-maldonado-1951 | atribución | MEDIA (Collins): «circuló durante décadas como un caso de 1952» sin fuente; Collins solo documenta el 1952 en Moseley y NICAP, y otros autores daban 1951 | no |
| puerto-maldonado-1951 | atribución | MEDIA (p. 2; NICAP vía Collins): el pie no habla de un «disco» ni da fecha; NICAP dice que la foto muestra un objeto en forma de cigarro | no |
| puerto-maldonado-1951 | omisión | MEDIA (pp. 1 y 3): la tarjeta atribuye el examen de las fotos a la Fuerza Aérea del Perú; el IR-46-51, del que sale, no dice quién lo hizo | no |
| puerto-maldonado-1951 | cifra/hora | BAJA (p. 2): la foto llegó después de la edición del 20 de julio, que no puede guardarla | no |
| puerto-maldonado-1951 | cifra/hora | BAJA: el artículo de Collins es de 2014, reeditado en 2018 | no |
| puerto-maldonado-1951 | omisión | BAJA (NICAP vía Collins): la versión de Moseley da otra hora, 120 km y la discrepancia entre la forma de la foto y la descripción de Bardi | no |
| puerto-maldonado-1951 | léxico/voz | BAJA: doble negación en ES; falta «más o menos» en la altura; ausencia absoluta en classBasis («ninguna fuente propone»); título de la tesis de la PUCP | sí |
| puerto-maldonado-1951 | cifra/hora | BAJA (1952-08-6997230): «5 Aug 52» es la fecha del suceso, no de la tarjeta | no |
| puerto-maldonado-1951 | clasificación | Verificador: tier B (regla 9) y fraude sobre las fotos coherentes; los hallazgos 3 y 4 matizan la atribución del examen sin cambiar la clase (la tarjeta dice «HOAX» y el IR-46-51 «trick photography»); el orquestador la mantiene | no |
| monte-maiz-1963 | cifra/hora | MEDIA (Blue Book 1963-10-9735589, p. 13): Saucer News escribió de los aterrizajes argentinos en marzo de 1964, no en octubre de 1963 | no |
| monte-maiz-1963 | atribución | MEDIA (p. 16): la confusión de dos o tres horas la anota el médico, y el camionero la atribuyó a la intensidad de las luces; no la «reconoció» sin causa | no |
| monte-maiz-1963 | omisión | MEDIA (p. 10): el oficio de la FTD parte de que el caso sigue la pauta de otros supuestos contactos que nunca aportaron pruebas | no |
| monte-maiz-1963 | ausencia | MEDIA: «los informes médico y policial se conocen únicamente por la transcripción del C.E.M.»; la prensa (La Liberté de l'Est, Saucer News) recoge el examen médico | sí |
| monte-maiz-1963 | omisión | BAJA (La Razón vía Gross): el titular presenta a Mecchio como quien ratifica el relato; la ficha lo leía al revés | no |
| monte-maiz-1963 | omisión | BAJA (p. 16): el médico anota mareos en el momento de la lesión | no |
| monte-maiz-1963 | cifra/hora | BAJA (p. 14): Cavanagh está en Santa Fe, junto al límite con Córdoba | no |
| monte-maiz-1963 | atribución | BAJA (p. 4): la traducción inglesa omite la frase del choque, pero luego habla de «shock»; coma de fecha en EN | no |
| monte-maiz-1963 | clasificación | Verificador: tier B (regla 9) y psicosocial (FTD, p. 10) coherentes; los hallazgos 2, 3 y 6 matizan el classBasis sin refutar la propuesta; el orquestador mantiene la clase | no |
| artico-dew-1959 | cifra/hora | MEDIA (Blue Book 1959-06-8406826, p. 3): solo la longitud 118° 40′ O deja mar y niebla al norte, como dice el mensaje; 113° 40′ O cae tierra adentro en la isla Victoria; location pasa a −118,67 | no |
| artico-dew-1959 | cifra/hora | BAJA: 1.700 km son unas 1.050 millas, no 1.100 | no |
| artico-dew-1959 | cifra/hora | BAJA (pp. 1 y 3): elevación de 40–50° en la tarjeta frente a 45–50° en el mensaje, sin comentar | no |
| artico-dew-1959 | cifra/hora | BAJA (p. 3): el mensaje se fechó a las 07:56 GMT del 19, unas tres horas y media después, no «al día siguiente» | no |
| artico-dew-1959 | omisión | El redactor corrigió el encargo: el suceso no fue en Edmonton (domicilio de los testigos) sino en la costa ártica, sector DEW de Cape Parry; el id pasó de edmonton-1959 a artico-dew-1959 | no |
| artico-dew-1959 | clasificación | Verificador: tier A (reglas 8 y 4/5) y sin_propuesta coherentes; el cambio de lugar no afecta al posterior | no |
| ivdel-1959 | atribución | ALTA (hojas 167 y 209 dorso): Maslénnikov no estaba en el grupo de Karelin; la explicación del cohete no la dieron «dos personas que estaban allí» | no |
| ivdel-1959 | atribución | MEDIA (hojas 260 y 227 dorso): sin fuente para «Vladímir Avenburg, el teniente que dirigía la partida» ni para «Valentina» Piguzova | no |
| ivdel-1959 | omisión | MEDIA (hoja 167): el radiograma cita el cohete visto en Ivdel el 1 de febrero, además del 17 | no |
| ivdel-1959 | omisión | MEDIA (hojas 379 dorso, 291 y 212): Skórykh lo vio unos segundos, Karelin y Atmanaki poco más de un minuto; «un cuarto de hora» exageraba las duraciones de los militares (8 a 15 min) | no |
| ivdel-1959 | omisión | MEDIA (hojas 264 y 266 dorso): las declaraciones de Savkin y Nóvikov son casi idénticas (regla 8) | no |
| ivdel-1959 | cifra/hora | MEDIA: Skórykh no era «el quinto» testigo | no |
| ivdel-1959 | otra | MEDIA (licencia): el recorte de Kissel (hoja 344) es prensa firmada, no documento oficial; se sacó del extracto y queda enlazado | no |
| ivdel-1959 | cifra/hora | BAJA (hoja 212): «todavía era de noche» frente a «Начинался рассвет»; dos a dos lunas y media; apogeos del GCAT con «?» | no |
| ivdel-1959 | atribución | BAJA (hoja 344): la nube apareció junto a la bola, no la envolvió; la cita de Sogrin venía de la traducción inglesa; no todos los relatos se escribieron para la causa penal | no |
| ivdel-1959 | léxico/voz | BAJA: «otro anillo de fuego» sin referente; Vishnevski sin presentar | sí |
| ivdel-1959 | clasificación | Orquestador: tier B por el plazo (declaraciones de 7 a 15 semanas después; el redactor proponía A); el verificador nota que el episodio del 31 de marzo tiene radiograma del mismo día; misid/espacial/cohete_misil coherente con la hoja 167 y el GCAT (1959-S32 y S281) | no |
| bulawayo-1985 | omisión | MEDIA (BUFORA Bulletin 21, p. 9): Hind enumera más objeciones que dos (la larga inmovilidad, el paso rápido desde Sudáfrica, por qué no se volvió a ver) | no |
| bulawayo-1985 | omisión | MEDIA (Stratocat PRY-19850721): el globo del 21 partió hacia el este y cayó en el Índico, rumbo que no lleva a Bulawayo; la ficha lo presentaba solo a favor | no |
| bulawayo-1985 | ausencia | MEDIA: «el único informe de investigación publicado» sin superficie enumerable | sí |
| bulawayo-1985 | atribución | MEDIA (p. 7): «brillaba como el metal al sol» es una frase de Peter Ferraz, no de los granjeros de Underberg | no |
| bulawayo-1985 | atribución | BAJA (pp. 5 y 9): Bull no dice «contra el viento»; el radar en mantenimiento era el de la oficina meteorológica; la perspectiva de van der Riet viene de la p. 5, no de la carta de Barnard | no |
| bulawayo-1985 | clasificación | Verificador: tier A (pilotos como un testimonio por la regla 8, más Bull) con la reserva de que los relatos llegan por un informe de mayo de 1986; misid/globo (Hind) discutido, no refutado; el orquestador mantiene tier y clase | no |
| puerto-maldonado-1951 | lectura | Lectores ciegos ES 7/10 y EN 6/10 (5 dic 2026). Corregido: el resumen del despacho y la foto; qué opinaba el A-2; el IR-40-51 situado; la fecha del formulario de la tarjeta; la nota a mano; la altura de Bardi frente al despacho; doble negación en EN; repeticiones. Anotado sin tocar: dónde publicó Moseley la foto; las 80 millas del diario | no |
| monte-maiz-1963 | lectura | Lectores ciegos ES 8/10 y EN 7/10 (5 dic 2026). Corregido: «shock» glosado; referentes de las distancias; la luz que retrocedía; el médico lo halló lúcido por la mañana tras la confusión nocturna; la página que falta en la traducción; la cronología de La Razón; párrafos partidos. Anotado sin tocar: hora de llegada al pueblo; si el vehículo estaba en tierra; dónde quedan Wenceslao Escalante y Cavanagh | no |
| artico-dew-1959 | lectura | Lectores ciegos ES 7/10 y EN 7/10 (5 dic 2026). Corregido: hora local y sol sobre el horizonte en el resumen; las dos posiciones del objeto; tamaño aparente; Flying Officer glosado; la cadena de reenvíos condensada. Anotado sin tocar: qué hacían allí los dos civiles (el expediente no lo dice) | no |
| bulawayo-1985 | lectura | Lectores ciegos ES 6/10 y EN 6/10 (5 dic 2026). Corregido: los 4.500 pies; los 50 minutos frente a la huida rápida; la altura de Bull frente a Thorne; autor de la frase de los vientos; el efecto de perspectiva; los recortes sudafricanos; repeticiones de las objeciones. Anotado sin tocar: los 2.300 km/h de Thorne; el sentido de «south-easterly» (cita ambigua) | no |
| ivdel-1959 | lectura | Lectores ciegos ES 7/10 y EN 6/10 (5 dic 2026). Corregido: quién era Maslénnikov y por qué importa que no lo viera; el avistamiento del 1 de febrero acotado al radiograma; Vishnevski presentado; la cota 1079; párrafo partido. Anotado sin tocar: la frase de las tres fechas del recorte de Kissel, las citas en cirílico (van traducidas) y la lista de rumbos del cálculo | no |
| kolmjarv-1946 | omisión | ALTA (informe de Bartoll, 000724: «Efter 2 st ögonvittnens utsago»): «Por qué importa» decía un solo testigo de la caída; el informe habla de dos y `evidence` ya lo decía | no |
| kolmjarv-1946 | omisión | MEDIA (000724: «ansågs mycket troligt att ett nedslag ägt rum»): faltaba que Bartoll juzgó muy probable el impacto; va en `evidence` | no |
| kolmjarv-1946 | omisión | MEDIA (DOW-UAP-D099, p. 20): el boletín de EE. UU. da por reales de 2 o 3, quizá de 5 a 10, misiles de tipo V-1 a baja altura, con ruido de motor fuera borda; el classBasis lo reducía a «unos pocos incidentes» | no |
| kolmjarv-1946 | atribución | MEDIA (FOA, informe preliminar n.º 2, 003125): la conclusión del 21 sep cubre solo los hallazgos enviados del 9 ago al 20 sep, pide estudiar la muestra n.º 23 y la firma el análisis de R. Rynninger; «de todo el país» sin fuente | no |
| kolmjarv-1946 | omisión | MEDIA (Malmberg, 000719): en Kamlunge alguien vio una tromba cruzar la carretera el 12 jul y el balsero vio tres en el río en 1945; «otras causas» lo ocultaba | no |
| kolmjarv-1946 | atribución | MEDIA (FOA, 003181, fig. 3 y 4): la foto muestra la vista desde donde Lindbäck vio el impacto y a él señalando el punto de caída; faltaba la fig. 4 (molduras de la casa con las que estimó el tamaño) | no |
| kolmjarv-1946 | léxico/voz | BAJA: Malmberg sin presentar (aplicado a mano: ingeniero aeronáutico, como en ghost-rockets-1946); «tromb» traducido como «whirlwind» (es «waterspout»); dos giros en EN; classBasis con ausencia absoluta («Ninguna fuente propone») pasa a impersonal | sí |
| kolmjarv-1946 | cifra/hora | BAJA (000718): Malmberg no fijó el punto de impacto (área de unos 20 × 20 m); las piedras con lodo son observación suya, no del FOA ni de los ingenieros | no |
| kolmjarv-1946 | clasificación | Dos pasos (8 dic 2026): el orquestador propuso indet 0,28→0,24 y adversaria 0,06→0,10 por el perfil V-1 de D099; el segundo agente acepta bajar indet pero reparte: adversaria 0,08 y mundano_natural 0,62, porque la búsqueda descartó con «största säkerhet» metal de más de 0,25 m², la tasa de D099 es ~1 % de casi mil avisos y hay trombas documentadas en el valle el mismo día. Tier A y `sin_propuesta` confirmados; probability 32→28 | no |
| kolmjarv-1946 | lectura | Pendiente: el lector ciego no pudo correr en la nube (Claude Code sin credencial en el contenedor, 8 dic 2026) | no |
| pereslavl-1990 | atribución | La pregunta sobre el predecesor destituido tras Rust era del entrevistador Moroz, no un recuerdo de Tretiak; «formidable capacities for retaliation», no «capacidades desconocidas» (FB PN 91-003, p. 2) | no |
| pereslavl-1990 | omisión | La FBIS dice que Tretiak afirmó que el objeto «could be observed on a radar screen»; la ficha quitaba «de radar» y alisaba la contradicción (FB PN 91-003, p. 2) | no |
| pereslavl-1990 | omisión | Máltsev no solo se dijo no especialista: escribió que «terrestrial machines could hardly have any such capabilities» (FB PN 90-123, p. 4) | no |
| pereslavl-1990 | omisión | Tretiak negó que la PVO detectara los ovnis de cinco casos de observación masiva justo antes de citar este (FB PN 91-003, p. 1) | no |
| pereslavl-1990 | cifra/hora | «Las mismas horas» seguido de que las horas difieren | no |
| pereslavl-1990 | cifra/hora | Distancias del objeto de 40 a 100 km (30 a 50 era el avión; 20 km, el acercamiento) | no |
| pereslavl-1990 | cifra/hora | El viraje y el resplandor como de aurora fueron antes del acercamiento a 500-600 m, no después (FB PN 90-123, p. 3) | no |
| pereslavl-1990 | cifra/hora | La FB PN 90-123 no fue desclasificada: era UNCLASSIFIED, «Approved for Release 2/2010», con la fecha en blanco | no |
| pereslavl-1990 | atribución | Huneeus dice que la foto es «of» la carretera de Yaroslavl, no tomada en ella | no |
| pereslavl-1990 | atribución | En Huneeus, las 21:38 son la orden de alerta, no la de despegue | no |
| pereslavl-1990 | omisión | «Militares identificados en varios puestos» choca con que los extractos no dicen desde dónde miraba cada capitán | no |
| pereslavl-1990 | clasificación | El verificador ve un argumento para S (precisiones 3 y 11: mira fijada en la radiación a las 22:05, el mismo minuto que el puesto de radar); se mantiene A porque Tretiak niega el registro y los partes solo se conocen por extractos traducidos (precisión 2) | no |
| sheppey-platillos-1967 | atribución | MEDIA (p. 285 y 287): la sección histórica de la RAF no «atribuye» el engaño a los aprendices; acusa recibo y repite lo que decía la carta del productor | no |
| sheppey-platillos-1967 | cifra/hora | MEDIA (p. 126): «anotado ese mismo día» no consta; la transcripción da la fecha del vuelo, no la de redacción del diario | no |
| sheppey-platillos-1967 | licencia | MEDIA: el campo license omitía la carta privada del capitán de grupo retirado; el extracto se rehízo solo con páginas de la Corona | no |
| sheppey-platillos-1967 | omisión | MEDIA (pp. 126-127): la minuta dice que AIR 2/18117 contiene «DIS's more substantial responses» y le faltan documentos; la ficha decía que no se conservaron | no |
| sheppey-platillos-1967 | léxico/voz | «EW» traducido como «sistemas electrónicos»; faltaba «no formal assessment and investigation» | no |
| sheppey-platillos-1967 | omisión | Orden invertido en la minuta de los rayos X / «not classified»: es el origen de la condición del 3 de junio, no un permiso | no |
| sheppey-platillos-1967 | léxico/voz | «El uso normal del equipo», no «el equipo»; NICAP ofreció «su equipo», no «sus equipos» | no |
| sheppey-platillos-1967 | atribución | La BBC presenta a David Clarke como experto en derecho de los medios, no como «profesor»; paridad EN | no |
| sheppey-platillos-1967 | atribución | El platillo de Welford «se llevó» a Newbury; la fuente no dice que lo llevara la policía | no |
| sheppey-platillos-1967 | cifra/hora | «Folios» por páginas del PDF de UFOScans; el rango 255-312 incluía páginas ajenas y dejaba fuera 172, 173 y 313-314 | no |
| sheppey-platillos-1967 | omisión | «Quien estaba más cerca» sin fuente; el borrador del ministerio dice que en los platillos 3, 4 y 6 no intervinieron el ministerio, la RAF ni el Ejército | no |
| laguna-del-sauce-1958 | atribución | MEDIA (pp. 9, 11, 13): «en esa copia el nombre está tachado» generalizaba; Blue Book lo tachó en el cuestionario y la traducción, el informe del CIOVI lo deja legible | no |
| laguna-del-sauce-1958 | ausencia | MEDIA (GCAT auxcat A00006–A00008): «no cayó nada» entre abril y junio; la cofia del Sputnik 3 (15 may 1958) tiene reentrada «1958?» sin día; queda «ninguna reentrada con fecha» | no |
| laguna-del-sauce-1958 | cifra/hora | MEDIA (IANA southamerica): Uruguay pasó a −3 h el 1 ago 1941 y a −2:30 entre el 14 dic 1942 y el 14 mar 1943; la conclusión (16:20 locales) se sostiene | no |
| laguna-del-sauce-1958 | atribución | MEDIA (pp. 14–15): no consta que el piloto llenara el cuestionario; una respuesta en tercera persona y la firma en blanco | no |
| laguna-del-sauce-1958 | omisión | El CIOVI dice que «es poco» lo que puede agregar, «ya que la Ficha la describe con suma nitidéz» (p. 9) | no |
| laguna-del-sauce-1958 | léxico/voz | «muy brillante» entre comillas era el texto impreso del formulario; el piloto solo contestó «Sí» | no |
| laguna-del-sauce-1958 | léxico/voz | Inglés: «He told it» → «He described it»; «slide the window» → «slide the window open» | no |
| san-juan-fragmento-1962 | clasificación | ALTA (p. 4): «Space Objects Reported from Argentina» es el asunto del aerograma y «considered to be from the United States» un origen, no una causa; la clase espacial no la nombra ninguna fuente (E48) → sin_propuesta, revisado en dos pasos | no |
| san-juan-fragmento-1962 | cifra/hora | MEDIA (p. 1): «sin ningún análisis»; la tarjeta dice «No rpt of analysis», que nadie informó de uno | no |
| san-juan-fragmento-1962 | atribución | MEDIA (p. 1 y 4): «Rptd Physical Specimens» y «was reported taken»; la ficha decía que ningún papel dice que alguien los viera | no |
| san-juan-fragmento-1962 | cifra/hora | MEDIA (p. 4): falso que el despacho describa un solo objeto frente a varios de la tarjeta | no |
| san-juan-fragmento-1962 | omisión | MEDIA (p. 5): un recorte con crédito a NICAP dice que el gobierno anunció los aterrizajes por radio el 24 may; la ficha los daba a prensa y aficionados | no |
| san-juan-fragmento-1962 | omisión | MEDIA: el despacho de Reuters en el NYT cita a La Prensa y La Nación y dice que La Prensa recibía informes desde San Juan | no |
| san-juan-fragmento-1962 | omisión | MEDIA (p. 24): la foto de Córdoba no es material ajeno; la carta de 1967 la sitúa en «19?2», «MAY– JUL» | no |
| san-juan-fragmento-1962 | cifra/hora | Discoverer 21, 23 y 39 son satélites en el GCAT, no cápsulas; las cápsulas cayeron en el Pacífico | no |
| san-juan-fragmento-1962 | atribución | seoTitle atribuía «caído del cielo» a la embajada; es de la tarjeta | no |
| san-juan-fragmento-1962 | lectura | «La estación» de la nota de Tingle aparecía sin presentar | no |
| san-juan-fragmento-1962 | atribución | Un recorte de la p. 5 llamado «despacho de Reuters» sin que nombre a Reuters | no |
| londres-aeropuerto-1959 | atribución | ALTA (guía TNA ago 2011, p. 5): whyMatters daba por hecho que esta luz llevó el tema al JIC; la guía solo dice «following a sighting made at London airport», sin fecha | no |
| londres-aeropuerto-1959 | atribución | MEDIA: «El caso llegó más arriba» afirmaba lo mismo como hecho en whatHappened | no |
| londres-aeropuerto-1959 | atribución | MEDIA: seoTitle «la luz que llegó a la inteligencia británica» | no |
| londres-aeropuerto-1959 | atribución | MEDIA: el summary juntaba el avistamiento del comité con el suceso sin la salvedad de que la guía no lo fecha | no |
| londres-aeropuerto-1959 | atribución | MEDIA (HC Deb 11 Mar 1959): «la prensa que citaban los diputados»; ninguna pregunta menciona la prensa | no |
| londres-aeropuerto-1959 | atribución | «Más copias de esa acta»: la guía habla de las actas de 1957 y 1959 juntas | no |
| londres-aeropuerto-1959 | cifra/hora | «Seis semanas antes»: del 21 ene al 25 feb son cinco semanas | no |
| londres-aeropuerto-1959 | atribución | David Clarke presentado como historiador; la guía (p. 15) lo sitúa en el Department of Journalism | no |
| londres-aeropuerto-1959 | atribución | No consta a quién responde Ward: entre la réplica de De Freitas y su respuesta está la línea de Bennett | no |
| londres-aeropuerto-1959 | cifra/hora | «Dos frases de un ministro»: son tres más la réplica | no |
| londres-aeropuerto-1959 | léxico/voz | Inglés: «7.25 to 7.45» al estilo británico → «7:25 to 7:45 p.m.» | no |
| sendai-globo-2020 | atribución | MEDIA (whyMatters): daba al ministerio el vínculo con Sendai, que hacen Jiji y The Japan Times; el comunicado del 14 feb 2023 no nombra Sendai | no |
| sendai-globo-2020 | atribución | MEDIA (AFP): Suga «descartó que fuera de fabricación extranjera»; AFP dice que desestimó que fuera obra de gobiernos extranjeros, y «the government was aware», no «he» | no |
| sendai-globo-2020 | cifra/hora | MEDIA (Reuters, ITmedia): el resumen invertía la estructura; la cruz con hélices cuelga del globo | no |
| sendai-globo-2020 | cifra/hora | MEDIA (JMA): «今朝の夜が明ける頃» fecha la bola al amanecer, no las consultas; la divergencia de horas con The Japan Times nacía de esa lectura | no |
| sendai-globo-2020 | omisión | MEDIA (ITmedia, JBpress): faltaban el Observatorio y el observatorio meteorológico («観測気球») y la tesis de un aparato de EE. UU.; «encaja» pasa a «es compatible, aunque no la prueba» | no |
| sendai-globo-2020 | atribución | MEDIA (AFP): la cita de Higashino omitía «scientific observations» y quedaba inclinada al espionaje | no |
| sendai-globo-2020 | atribución | BAJA: coronavirus y Godzilla los menciona el mismo usuario, que no bromea | no |
| sendai-globo-2020 | atribución | BAJA: «no se había intentado recuperarlo» es de Reuters, no del funcionario | no |
| sendai-globo-2020 | ausencia | BAJA (JBpress): «porque había derivado» no está en la fuente; se perdió en parte por las nubes | no |
| sendai-globo-2020 | léxico/voz | BAJA (transcripción de Miyagi, 29 jun): Murai dijo «気味が悪かった», no «mala espina»; se añade la transcripción como fuente | no |
| sendai-globo-2020 | atribución | BAJA: whyMatters decía que The Japan Times nombró Sendai; la ficha dice Miyagi | no |
| sendai-globo-2020 | léxico/voz | BAJA (MoD): «lanzados» → «que China hizo volar» (飛行させた) | no |
| sendai-globo-2020 | cifra/hora | BAJA (AFP): la etiqueta dice «otros», no «muchos», y no reproduce caracteres japoneses | no |
| sendai-globo-2020 | léxico/voz | BAJA: citas en inglés sin glosa en el ES de evidence 2 y 8 | no |
| sendai-globo-2020 | cifra/hora | BAJA: «lo vio una ciudad entera»; las fuentes dicen «residents» | no |
| rincon-del-doll-1991 | omisión | ALTA (LIMF, tablas 1–3, pp. 102–103): se presentaba como objeción a la Salyut que el LIMF la encuadre también en ASTM A 693 S46500, pero la muestra cae dentro de la GOST y fuera de la ASTM en Ni, Mo y Ti | no |
| rincon-del-doll-1991 | atribución | MEDIA (CIAE pp. 91–92): el CIAE pone las dos muestras junto a la GOST; solo dice que encaja la de Brussa | no |
| rincon-del-doll-1991 | atribución | MEDIA (CIAE p. 88): la recogida de Salcedo en el cráter es condicional («habría sido recogida») y viene del libro de Agostinelli (2009); El Heraldo no nombra paraje ni a Salcedo | no |
| rincon-del-doll-1991 | atribución | MEDIA (Visión Ovni): «no se ve a simple vista» es un pie sin firma; Pérez Simondini escribió que no depende de la cámara, en tensión con la frase de los megapíxeles | no |
| rincon-del-doll-1991 | léxico/voz | BAJA (INTEMA): «no se ajusta exactamente a ningún grado», no «no coincide con ningún grado» | no |
| rincon-del-doll-1991 | atribución | BAJA (Inexplicata): Burgos no dice expresamente que el fragmento analizado fuera el del museo | no |
| rincon-del-doll-1991 | atribución | BAJA (CIAE): que Llorente leyó el informe del INTEMA lo cuenta el CIAE («nos comentó»), no el anexo 2 | no |
| rincon-del-doll-1991 | cifra/hora | BAJA: afiliación de McDowell en presente; se retiró en mayo de 2026 | no |
| rincon-del-doll-1991 | omisión | BAJA (El Heraldo): «no se rompe ni raya» y las «varillitas, como si fueran antenas», en evidence | no |
| espiral-h2a-2017 | cifra/hora | MEDIA (CEFAe p. 39, captura a 300 ppp): el punto brillante solo está en el centro de la espiral en la foto de Montevideo; en el video es una mancha junto a un punto aparte | no |
| espiral-h2a-2017 | cifra/hora | MEDIA (MHI, Elonce, CEFAe): ligaba las 19:30 a la separación del satélite; ninguna fuente lo hace, y la divergencia 19:30/19:40 queda declarada | no |
| espiral-h2a-2017 | atribución | MEDIA (satcat): el VRSS-2 no lo descarta la hora de lanzamiento (órbita baja, pasa a cualquier hora); lo identificó la trayectoria de Molczan (p. 42) | no |
| espiral-h2a-2017 | omisión | MEDIA (CEFAe p. 43): el cálculo del Sol en Santiago contradecía en silencio que la comisión incluyera gran parte de Chile; la tensión queda explícita | no |
| espiral-h2a-2017 | omisión | BAJA (Guioteca): Tancredi también apuntó al H-2A | no |
| espiral-h2a-2017 | atribución | BAJA (Elonce): el tuit de Haedo seguía con «Tampoco era Superman»; recortado se leía como afirmación de ovni | no |
| espiral-h2a-2017 | atribución | BAJA (CEFAe p. 42): los 1.500 km son de la trayectoria del satélite 2017-062A, no de la etapa | no |
| espiral-h2a-2017 | cifra/hora | BAJA (CEFAe p. 39): la foto es de «aprox.» la misma hora | no |
| espiral-h2a-2017 | cifra/hora | BAJA (GCAT): la órbita de 306 × 35.288 km de la etapa es la medida el 10 dic 2017, no la inicial | no |
| espiral-h2a-2017 | léxico/voz | BAJA: paridad ES/EN en «el diario uruguayo El Observador» | no |
| newport-news-langley-1952 | omisión | MEDIA (D250 p. 8, mensaje del 771.º): el civil vio los objetos moverse unas cinco millas al noreste y a 2.000 pies; la ficha solo daba la deriva al este del informe de Langley | no |
| newport-news-langley-1952 | omisión | MEDIA (D250 p. 7): el mensaje del 771.º lo resume todo como «at least four objects», quizá en V, que cambiaban de rojo a azul y a blanco; la ficha separaba la luz de los cuatro objetos sin decirlo | no |
| newport-news-langley-1952 | cifra/hora | MEDIA: el resumen daba «más de dos horas» (informe del 30 jul) y callaba la hora del mensaje de la base; ahora da las dos duraciones | no |
| newport-news-langley-1952 | léxico/voz | MEDIA: «reúne lo que suele faltar en los avisos de aquella oleada» generalizaba sin fuente y realzaba el caso; reescrita en neutro | no |
| newport-news-langley-1952 | atribución | BAJA (ficha nash-fortenberry-1952): el vuelo de Pan American fue sobre la bahía de Chesapeake, cerca de Norfolk, no «cerca de Langley» | no |
| newport-news-langley-1952 | omisión | BAJA: hoja del ATIC (D250 p. 17) responde «No» a si el objeto cambió de dirección; informe de los pilotos a las 0701Z (2:01) y «146» escrito a mano sobre el 148.º escuadrón (D250 p. 8); blanco de la tarde visto desde unas 15 millas (D222). Añadido a `evidence` y al relato | no |
| newport-news-langley-1952 | clasificación | Tier A discutido sin cambio: el episodio de la tarde (radar de aproximación de Langley con Moore y Rasner como operadores identificados, TAC IR-8-52) podría ser S por las reglas 7 y 11 si se cuenta como parte del caso; la noche queda en A por la regla 1. Decisión del orquestador | no |
| roosevelt-2014 | omisión | «Ningún otro parte describe dos cazas… ni una misión suspendida»: D272 tiene dos F/A-18F que interrumpen el ejercicio de combate para identificar el objeto | no |
| roosevelt-2014 | atribución | VFA-143: «dos pilotos» y «otro piloto»; D268 y D269 dicen «Hazard Pilot» sin nombre, puede ser el mismo; igual el «otro piloto» de FAA-D002 | no |
| roosevelt-2014 | atribución | Resumen, evidencia, classBasis y whyMatters: «drones»; D270, D272 y D275 hablan de «UADs» (aparatos aéreos no identificados), y los SkyWatch de 2016 no proponen causa | no |
| roosevelt-2014 | cifra/hora | «El VFA-11 envió tres partes en cinco días»: son tres sucesos en cinco días (comentario del jefe del escuadrón en D275), no la fecha de envío | no |
| roosevelt-2014 | cifra/hora | D275 «sin número de aviones»: el extracto enumera un F/A-18F y un aparato desconocido | no |
| roosevelt-2014 | cifra/hora | 2016: «esta vez el radar del control vio los objetos»; solo en FAA-D003 y D004, no en D002 | no |
| roosevelt-2014 | cifra/hora | D269: «pasó a 0,7 NM»; el parte dice «no closer than 0.7 NM» | no |
| roosevelt-2014 | clasificación | classBasis omitía lo que en el mismo registro pesa contra el dron: D270 y D272 dan objetos a 0.0 Mach a 11.000–15.000 pies (propuesta débil, no refutada) | no |
| roosevelt-2014 | atribución | D273: el aviso de «multiple UAS sightings» es una nota del parte en la recomendación a FACSFAC, no un comentario del control; coordenadas «XX XX XX», no tachadas | no |
| nash-fortenberry-1952 | atribución | D233: el cable AFOIN 53722 lo envió el cuartel general a sus mandos (ADC, AMC, TAC); la ficha decía «el primer aviso que llegó al cuartel general» | no |
| nash-fortenberry-1952 | cifra/hora | «La hora coincide con las 20:12» si el cable usaba hora de verano: 21:00 aprox. EDT son 20:00 EST, cerca y no igual | no |
| nash-fortenberry-1952 | omisión | D233: «se distribuyó al Ejército, la Marina, la CIA y el JCS»; la lista incluye además AFSA, OSD y OOP | no |
| washington-dc-1952 | omisión | D215: «las declaraciones ya hablaban de una estrella»; dos de las siete (Goodman, Davenport) describen luces anaranjadas a 1.000–2.000 mph y quedaban fuera, también en la descripción del documento | no |
| washington-dc-1952 | omisión | D216: los controladores de la torre de National vieron un disco anaranjado a unos 3.000 pies; faltaba en el relato y en la descripción | no |
| washington-dc-1952 | atribución | D247: «el FBI pasó el aviso a la Fuerza Aérea, que no actuó»; la OSI no actuaba salvo petición y lo remitió al Mando del Cuartel General | no |
| washington-dc-1952 | atribución | D265 p. 1 y p. 117: «la versión que cerró el caso» (FTD); el índice de la misma carpeta mantiene el 26 de julio como «Unknown» | no |
| washington-dc-1952 | atribución | D235: «dos días antes de que el ATIC se enterara por los periódicos»; el cable iba dirigido al ATIC; quienes lo leyeron en la prensa el 22 fueron Bower y Ruppelt en Washington | no |
| alexandria-luz-roja-1952 | clasificación | ALTA (D224 p. 3, párr. 6: «Information submitted to Olmsted Flight Service Center by Washington, D. C. Interstate Airways Communications Station (INSAC), CAA, via teletype… Additional details obtained by telephone… from Fairfax County Police Sub-station 2»): tier A → B. Los cuatro testigos miraban juntos (prec. 8) y el informe del MATS se armó con teletipos y una llamada a la policía, sin declaración de los testigos: no es documentación oficial de primera mano (prec. 2; mismo criterio que quantico-1952). Aplicado por el verificador, con una frase en whyMatters que lo explica; a confirmar por el segundo paso | no |
| alexandria-luz-roja-1952 | ausencia | MEDIA (D224 p. 3, párr. 5: «No air traffic, activity, physical evidence, or interception reported»; el informe no menciona radar): «No hubo radar» / «No radar picked it up» en summary y «no hubo radar ni avión» en whyMatters; ahora «No se conoce un registro de radar» / «There is no known radar record» | sí |
| alexandria-luz-roja-1952 | cifra/hora | MEDIA (D224 p. 1, asunto, «Date of information» y resumen; p. 3, párr. 1): el 23 de julio aparece cuatro veces, no tres («en sus tres menciones» / «all three times») | no |
| alexandria-luz-roja-1952 | cifra/hora | Comprobado sin cambio: «231737Z» y «240547Z» se leen claros en el escaneo (D224 p. 3, párr. 6, y p. 1, referencias). Marte, con PyEphem para 38,81 N, 77,12 O: a las 21:00 EDT del 23, acimut 203° (sursuroeste), altura 31°; a las 21:00 EST, acimut 218° (suroeste), altura 25°; magnitud −0,3, el punto más brillante del cielo con Arcturus (−0,1); la noche del 22, igual. «A media altura» exageraba: ahora «bajo en el cielo» / «low in the sky» | no |
| alexandria-luz-roja-1952 | omisión | BAJA (D237 p. 3: «Two Objects were sighted in the sky very high like stars. One was sighted low… Made noise like airplane»): la descripción del documento contaba tres objetos («dos… y una bola») cuando el texto puede leerse como uno de los dos, y omitía el ruido de avión; reescrita sin fijar el recuento y con el ruido | no |
| alexandria-luz-roja-1952 | cifra/hora | BAJA (D224 p. 3, encabezado «PAGE 2 OF 2»): la descripción decía que «la segunda» página da la posición y luego que la del medio es el reverso; es la última del PDF | no |
| alexandria-luz-roja-1952 | léxico/voz | BAJA (D224 p. 3, párr. 3a: «broken clouds»; párr. 5: «physical evidence»): «nubes dispersas» es «scattered»; ahora «nubes fragmentadas» (relato y evidence); «restos» → «pruebas físicas». Título: «un policía y tres testigos» → «un policía y otros tres» | no |
| round-bay-1952 | atribución | MEDIA (D217 p. 3: el relato es una hoja mecanografiada entre comillas, sin firma; p. 1: «The SOURCE'S narrative is attached»): «relato firmado» / «signed account» en la descripción del documento y en la nota de la fuente; ahora «relato mecanografiado… adjunto» | no |
| round-bay-1952 | ausencia | MEDIA (D217 p. 1, apartados 7–10; el informe no habla de radar, foto ni de identificar el vuelo): «No hubo radar ni foto», «el vuelo no se identificó» (whyMatters) y «no se identificó» (classBasis), ES y EN; ahora impersonales («no se conoce…» / «there is no known…») | sí |
| round-bay-1952 | cita | BAJA (D217 p. 3: «She replied, "I certainly see something. It looks like the disks on a harrow"»): «respondió que sí, que se parecían» y en el resumen «dijo verlos también»; ahora «respondió que desde luego veía algo» / «dijo que ella también veía algo» (y EN) | no |
| round-bay-1952 | clasificación | Tier A confirmado sin cambio (caso límite): Washburn y Carter miraban juntos y cuentan como un testimonio (prec. 8), así que que ella no declarara no cambia el tier; lo sostiene el informe del ARDC del 17 de julio con el relato de primera mano del propio testigo adjunto, cinco días después, dentro del plazo de una semana. Si el dueño lee el plazo como solo para la «propia unidad», sería B | no |
| round-bay-1952 | léxico/voz | BAJA: «Severna Park, junto a la bahía» era ambiguo (Round Bay o Chesapeake); ahora «junto a Round Bay» | no |
| quantico-1952 | clasificación | ALTA (D219 p. 2, párr. 4: «Sighting was reported to the Olmsted Flight Service Center by Washington Air Route Traffic Control Center»): tier A → B. La tripulación es un solo testimonio (prec. 8) y el informe del MATS se armó con el parte retransmitido torre–centro–Olmsted, sin declaración de los pilotos: no es documentación oficial de primera mano (prec. 2; cf. lago-erie-1954). Aplicado por el verificador, a confirmar por el segundo paso | no |
| quantico-1952 | atribución | MEDIA (Gutenberg 17346, «CHAPTER TWELVE», l. 7812): la cita de Ruppelt está en el capítulo 12, no en el 9 (evidence ES/EN y nombre de la fuente) | no |
| quantico-1952 | atribución | BAJA (D225 p. 5: «Capt. Austin - Flight Service, estimates sighting was made at approximately 2015 hours»): la hora del 26 de julio es estimación del centro de servicio de vuelo, no del parte de Lundy | no |
| quantico-1952 | atribución | BAJA (D219 p. 2, párr. 1: «Object reportedly too fast»): «según los pilotos» pasa a «según el aviso», porque el informe llega por retransmisión | no |
| quantico-1952 | omisión | BAJA (nicap.org/chronos/1952FIXED.htm, 10 jul: «8:18 p.m. … a C-60 aircraft»): la entrada de NICAP da la misma hora y el mismo avión que el informe; la ficha solo decía que describía otra escena | no |
| national-611-1952 | clasificación | ALTA (D223 p. 2, párr. 6: tripulación → torre de National (Rudick) → centro de rutas (Barnes) → Olmsted, 03:40 EST del 17 jul; coment. 2: «No reason is known for four day delay»): tier A → B por prec. 8 y 2, no por la 9 (los testigos están identificados: Bruen y Dixon). Aplicado por el verificador, a confirmar por el segundo paso | no |
| national-611-1952 | atribución | MEDIA (Gutenberg 17346, «CHAPTER TWELVE», l. 7817): Ruppelt en el capítulo 12, no en el 9 (classBasis, evidence y nombre de la fuente) | no |
| national-611-1952 | atribución | BAJA (D223 p. 2, párr. 2: «with an estimated speed of departure of 1,000 miles per hour»): el informe no dice quién estimó la velocidad; la ficha la atribuía a la tripulación | no |
| national-611-1952 | omisión | BAJA (D223 p. 1: «thoroughly experienced in observation of and from aircraft»): se perdía el «of» (observar aviones) | no |
| national-611-1952 | cifra/hora | BAJA (D223 p. 1 y 2: 170948Z = 04:48 EST frente a 0340EST): «una hora después» eran una hora y ocho minutos; del 13 al 19 de julio son seis días, no «una semana» | no |
| hampton-1952 | cifra/hora | MEDIA: el mensaje no se «envió a las 19:32 GMT»: «P 12193?Z» es su grupo de fecha y hora, con la última cifra ilegible (0 o 2), y la transmisión figura al pie como «12/2100Z» (D261 pp. 11–12) → «fechado hacia las 19:30 GMT (14:30 EST), la última cifra se lee mal» en relato, evidence y descripción del documento | no |
| hampton-1952 | omisión | MEDIA: el argumento «contra el viento» se apoya en el viento de superficie (SW 5 kt) sin decir que la hoja meteorológica del expediente solo anota 5 kt en superficie, sin dirección ni vientos en altura (D261 p. 17); añadido en whyMatters y classBasis. La lectura SW = de dónde sopla es correcta; la clase globo sigue como propuesta débil, no refutada | no |
| hampton-1952 | longitud | BAJA: el recorte de classBasis para E52 (>700) quitó la frase de las 400 mph y el viraje, que sigue en whyMatters | sí (E52) |
| manassas-1952 | cifra/hora | MEDIA: «Esas cuatro horas, desde que salió el planeta hasta el amanecer»: Júpiter sale a las 05:05 y el Sol a las 10:05 GMT, cinco horas; las cuatro del informe cuentan desde las 06:10 (Horizons recalculado por el verificador: salida 05:05 az 69°, 11,9° a las 06:10 → 12°, 21,5° a las 07:00, 56,2° az 124° a las 10:05; Luna bajo el horizonte; cálculo presentado como propio, conforme) | no |
| manassas-1952 | omisión | MEDIA: «se desplaza de este a oeste, como dicen las declaraciones»: en esas horas Júpiter sube del ENE al SE, hacia el sur, no hacia el oeste; reescrito para dejar la diferencia a la vista | no |
| manassas-1952 | omisión | MEDIA: Pope fecha su declaración el 26 y escribe «About 0130 last night», que leído así sería la noche del 25 al 26, no la del 24 al 25 (D227 p. 9); la ficha decía «de la noche anterior» sin la fecha | no |
| manassas-1952 | atribución | BAJA: «Reid y Sorrell vieron la luz baja y al noreste»: Reid la sitúa al este y no dice altura; solo Sorrell dice «just north east», muy baja (D227 pp. 4 y 6) | no |
| washington-bola-verde-1952 | clasificación | ALTA: tier A→B (Plazo y regla 10 con testigos identificados: el único documento que los recoge, AFOIN 57785, sale el 13 sep, 32 días después, y no dice cuándo se tomaron los relatos). `classBasis` meteoro confirmado: lo nombra la parte 8 del propio mensaje (D232 p. 8, «shooting stars»), en el visor; NASA solo da el contexto de las Perseidas (E48 en verde) | no |
| washington-bola-verde-1952 | cifra/hora | BAJA: puesta de sol a las 20:07 EDT y no 20:05 (efeméride del verificador, borde superior con refracción, 00:06:37 UT); altura del radiante de las Perseidas ~8° al NNE a las 20:05, conforme | no |
| washington-bola-verde-1952 | omisión | MEDIA: «Casi todos describieron una bola con cola»: solo cinco de once hablan de bola (I cebolla, K cohete, G fuselaje, E lágrima, A luz) → «una luz o una bola»; «el testigo que más tiempo lo siguió» con seis duraciones desconocidas → «de los cinco que dieron la duración» (D232 pp. 3–6) | no |
| washington-bola-verde-1952 | ausencia | BAJA: la nota de los expedientes de archive.org listaba 1, 5, 6 y 7 de agosto; el 1952-08-8756987 trae además un informe del 24 de agosto (p. 5): «otros días, entre ellos…» | no |
| faridpur-objeto-derribado-2026 | omisión | ALTA: el relato solo decía que pasó un helicóptero; doce vecinos y la herida dicen que los objetos cayeron de él (Prothom Alo 12 dic 7pl64np509: «something had been dropped from a helicopter»; Daily Star 18 dic; Daily Times of Bangladesh 18 dic). Añadido en relato, resumen y evidence; crónica sumada a sources | no |
| faridpur-objeto-derribado-2026 | omisión | MEDIA: ThePrint dice que la munición del derribo se habría disparado «from an air force helicopter»; añadido en evidence | no |
| faridpur-objeto-derribado-2026 | cifra/hora | MEDIA: «se derrumbó un muro en construcción» → muro de ladrillo sin terminar dañado (Prothom Alo 7pl64np509), fuente que no estaba en sources | no |
| faridpur-objeto-derribado-2026 | cifra/hora | MEDIA: «tres casas y dos campos» atribuido al Daily Times of Bangladesh, que solo dice «several houses and trees» | no |
| faridpur-objeto-derribado-2026 | omisión | MEDIA: tesis de Northeast News (proyectiles del derribo que erraron el blanco) omitida; añadida en evidence | no |
| faridpur-objeto-derribado-2026 | omisión | MEDIA: «lo único oficial es el mensaje de la ISPR» → «sobre el objeto»; añadida la declaración del ministro Yasser Khan Choudhury del 13 dic (Northeast News) | no |
| faridpur-objeto-derribado-2026 | cifra/hora | BAJA: «en el patio» sin fuente → «de visita en casa de su tía»; «mensaje de dos frases» → «breve» | no |
| faridpur-objeto-derribado-2026 | atribución | BAJA: la policía no confirmó que el derribo fuera sobre Faridpur, no «el vínculo»; «la primera explicación» (ThePrint la dio antes); el Observer presenta el globo como identificación, no probabilidad | no |
| faridpur-objeto-derribado-2026 | léxico/voz | BAJA: «pasajeros extranjeros» → expatriados; «vigilaba con nervios» sin fuente; «separarlas» → «decidir entre ellas» | no |
| faridpur-objeto-derribado-2026 | longitud | Orquestador: al añadir el helicóptero el resumen pasó de 650 (E52); reescrito y además «causaron las víctimas» → «vincularon … con las víctimas» (las fuentes dicen «believed linked») | no |
| wright-patterson-drones-2024 | omisión | MEDIA: el resumen dejaba sin identificar solo el 13; quedan también los 6 drones que vieron agentes de la AFOSI y los 4 de la cámara térmica el 16 (FBI p. 11: «at least 6 sUAS loitering over Area A»; «a flight of 4 sUAS») | no |
| wright-patterson-drones-2024 | atribución | MEDIA: whyMatters daba como hecho la lectura de Ferriter (todos o casi todos los avisos del 16 eran aviones); pasa a «según los foristas» (Metabunk p. 2) | no |
| wright-patterson-drones-2024 | clasificación | MEDIA: classBasis no decía que la identificación de Metabunk tampoco cubre el resto de la persecución del 11 ni los drones de la AFOSI y la térmica del 16 (AF p. 30; FBI p. 11) | no |
| wright-patterson-drones-2024 | omisión | MEDIA: «solo la fecha une el cubo negro a la base»; la FAA dice que el avión hacía un vuelo de ida y vuelta desde FFO, la base (FAA p. 8: «round robin flight from/to FFO»); posición codificada APE275009 frente a «5NM W» | no |
| wright-patterson-drones-2024 | omisión | MEDIA: «ningún organismo dijo qué vieron los guardias»; el parte del 13 atribuye otros avisos a aviones autorizados y a meteoros (AF p. 66) y la AFOSI dice que un guardia se equivocó (FBI p. 9) | no |
| wright-patterson-drones-2024 | omisión | MEDIA: la declaración del Flightradar24 se citaba solo por los aviones; la misma dice que el dron sobre 26A flotaba a miles de pies y añade dos más estacionarios (AF p. 22, manuscrita, contrastada sobre imagen) | no |
| wright-patterson-drones-2024 | cifra/hora | BAJA: «volaban más de veinte aviones» → «probablemente», en ±10 min de 04:45Z (Metabunk p. 2: «probably over 20») | no |
| wright-patterson-drones-2024 | atribución | BAJA: IMG_9511 lo emparejó con el 717 Mick West; Ferriter dio el vuelo DAL3167 (Metabunk p. 1 #12–13, p. 2) | no |
| wright-patterson-drones-2024 | cifra/hora | BAJA: los siete segundos son solo de la formación; los 80 pies valen para los dos avistamientos (FBI p. 9) | no |
| wright-patterson-drones-2024 | omisión | BAJA: altura del dron de las 22:08: 20 pies en el parte (AF p. 66) frente a 50–75 en la AFOSI (FBI p. 8); añadido en evidence | no |
| wright-patterson-drones-2024 | léxico/voz | BAJA: «supuestamente» traducía mal «assumed as UAS activity» (FAA p. 4) → «que se daban por drones» | no |
| wright-patterson-drones-2024 | léxico/voz | BAJA: cita de Purtiman «sin daño para la base» → «sin afectar a los residentes, las instalaciones ni los medios» (TWZ) | no |
| wright-patterson-drones-2024 | cifra/hora | BAJA: classBasis.source fechaba la declaración el 16; se juró el 17 (AF p. 22) | no |
| wright-patterson-drones-2024 | cifra/hora | BAJA: descripción del PDF del FBI: son cinco páginas previas, la quinta la portada de The Black Vault | no |
| wright-patterson-drones-2024 | longitud | Orquestador: tras los parches, classBasis pasó de 700 (E52) y un párrafo de 900 (E59); se recortó el classBasis y se partió el párrafo | sí |
| rata-agua-etiope-2026 | atribución | ALTA: classBasis atribuía a NABU y a National Geographic las pruebas genéticas en curso; NABU solo dice que se evalúan los resultados del inventario (cita NABU, «derzeit … ausgewertet»; NatGeo, «genetic tests are also underway») | no |
| rata-agua-etiope-2026 | atribución | MEDIA: el resumen daba sin fuente que la UICN la clasifica «posiblemente extinta»; solo NABU lo dice (NatGeo: «critically endangered») | no |
| rata-agua-etiope-2026 | atribución | MEDIA: «llama infructuosas a las búsquedas anteriores» era una cita de Giarla en NatGeo («fruitless,» says Giarla), no de la revista | no |
| rata-agua-etiope-2026 | atribución | MEDIA/BAJA: Giarla era del Siena College de Nueva York (comunicado del Museo Field), no de la «Universidad de Siena»; y «el equipo comparó los rasgos» lo dice NatGeo, no NABU | no |
| rata-agua-etiope-2026 | omisión | MEDIA: la ficha daba solo la cautela de Giarla y omitía que, en la misma frase de NatGeo, dice que una evaluación visual de un experto «may well hold up»; el contraste con el takahē («aves vivas fotografiadas») ignoraba la foto del animal vivo que publica NatGeo | no |
| rata-agua-etiope-2026 | cifra/hora | BAJA: el 20 de marzo de 1927 es la fecha de recogida del ejemplar (Osgood, p. 185), no de cuándo se puso la trampa; las orejas están en la p. 185 (cita pp. 185-187); el arroyo con ropa lavada es el del primer ejemplar, no necesariamente el de los tres | no |
| rata-agua-etiope-2026 | léxico/voz | BAJA: «villages» en inglés (Osgood no dice que Sakalla y Njabarra lo sean); «galt als verschollen» sin glosa en evidence | no |
| rata-agua-etiope-2026 | longitud | Orquestador: tras los parches y las adiciones, un párrafo de whatHappened superó los 900 (E59); se partió igual en ES y EN | sí |
| rata-agua-etiope-2026 | lectura | Lector ciego EN (Opus, nota 6/10): releyó la frase del sendero y el islote, no situó el Pequeño Abbai ni el takahē, y le descolocó «No one saw a mysterious creature»; se corrigieron las cuatro y la frase del ADN de referencia. Sin corregir (mantenimiento): repeticiones de la clasificación de la UICN y de la verificación pendiente, atribuciones frecuentes, aire de traducción | no |
| soho-objeto-brillante-2026 | cifra/hora | ALTA: comparaba 770 m (21:06) con 170 m (20:18) como si fueran la misma hora; a las 20:18 el cálculo de guillochon da unos 200 m | no |
| soho-objeto-brillante-2026 | atribución | ALTA/MEDIA: decía que EarthSky favorecía el origen en la nave; solo habla de un resto cercano y deja abierto el origen | no |
| soho-objeto-brillante-2026 | atribución | MEDIA: «algunos medios se preguntaron si había vuelto»: el medio citado advertía lo contrario | no |
| soho-objeto-brillante-2026 | omisión | MEDIA: un chorro de gas dibujaría la misma curva (Sidor); el margen de medio minuto es solo estadístico; la distancia angular baja antes de crecer | no |
| emmett-united-105-1947 | cifra/hora | ALTA: el segundo grupo de Stevens suma cinco objetos, no cuatro (FBI pp. 108-109) | no |
| emmett-united-105-1947 | omisión | MEDIA: cada grupo estaba a un lado del rumbo; el parte militar habla de «four or five»; el resumen de 1949 deduce unos diez minutos; los pilotos discrepan en tamaño y altura | no |
| vuelo-139-killian-1959 | cifra/hora | ALTA: el rechazo de Killian se fechaba un mes después; está en la prensa del 25 de febrero, al día siguiente | no |
| vuelo-139-killian-1959 | omisión | ALTA: luces blanco azuladas en el vuelo 937 (p. 40) y avión cisterna más lento que el DC-6 (p. 8 frente a p. 13); se añadió al classBasis | no |
| vuelo-139-killian-1959 | atribución | MEDIA/BAJA: los 30 minutos son del grupo de Akron para el vuelo 937; el cargo del pasajero no era de una fábrica concreta | no |
| loch-raven-1958 | atribución | ALTA: la ficha señalaba dónde estaban publicados los nombres que el expediente tacha; las 22:30 son solo del conductor | no |
| loch-raven-1958 | omisión | MEDIA: el restaurante quedaba a 4 o 5 millas; Staples confirmó por teléfono la llamada y la visita al hospital | no |
| loch-raven-1958 | clasificación | MEDIA: indet .33 no tenía base en la evidencia frente a casos parecidos; quedó en .30 y «sin explicar» en 36 | no |
| redlands-1968 | cifra/hora | ALTA: daba el noroeste como rumbo final; las versiones publicadas no coinciden (APRO, mayo-junio de 1968: nordeste) | no |
| redlands-1968 | omisión | MEDIA: un testigo dijo que el objeto pasó «pretty high», bastante alto, frente a los 90 m calculados | no |
| redlands-1968 | clasificación | ALTA: tier A propuesto; un solo testigo ocular con nombre y parte oficial a los nueve días: bajó a B | no |
| hokkaido-f84-1952 | atribución | ALTA: cruzaba el nombre tachado del piloto con dos recortes de prensa; se quitaron los nombres y el ala | no |
| hokkaido-f84-1952 | cifra/hora | ALTA: el caso posterior se atribuyó a Arturo; la hoja dice REGULUS dos veces | no |
| hokkaido-f84-1952 | omisión | ALTA/MEDIA: el piloto del B-26 declaró otro rumbo (p. 22); las luces marinas de Tsugaru, los reflejos y el descarte de Rivkind faltaban | no |
| sioux-city-1951 | atribución | ALTA: daba nombre al coronel que el expediente tacha; McDonald contó, no «localizó y contó» en el mismo acto | no |
| sioux-city-1951 | omisión | MEDIA: el objeto no llevaba luces al volar al lado (p. 13); un vecino avisó de un avión con luces brillantes (p. 25); la nota a mano solo supone el B-36 (p. 32) | no |
| santa-maria-azores-1954 | atribución | ALTA: daba el nombre del guardia que el informe declara desconocido, junto a una clase de engaño | no |
| santa-maria-azores-1954 | atribución | ALTA/MEDIA: la hipótesis del engaño es de Gross (1994) y en forma de pregunta; el empleado habló con un hombre de Gammell; el supuesto autor de la carta del diario negó haberla escrito | no |
| fort-belvoir-anillo-1957 | atribución | ALTA: el lector de la revista dijo haber visto nacer ese mismo anillo, no «lo mismo»; los salientes son de la cuarta foto y las rayas, de la segunda | no |
| fort-belvoir-anillo-1957 | omisión | ALTA/MEDIA: el soldado sí enseñó las fotos a sus amigos; el relato recogido por NICAP habla de cinco o seis hombres y uno o dos minutos | no |
| soho-objeto-brillante-2026 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| emmett-united-105-1947 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| vuelo-139-killian-1959 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| loch-raven-1958 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| redlands-1968 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| hokkaido-f84-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| sioux-city-1951 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| santa-maria-azores-1954 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| fort-belvoir-anillo-1957 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| soho-objeto-brillante-2026 | longitud | Orquestador: tras los parches, classBasis pasó de 700 (E52); se recortó en ES y EN | sí |
| emmett-united-105-1947 | longitud | Orquestador: tras los parches, classBasis pasó de 700 (E52); se recortó en ES y EN | sí |
| redlands-1968 | longitud | Orquestador: tras los parches, classBasis pasó de 700 (E52); se recortó en ES y EN | sí |
| fort-belvoir-anillo-1957 | longitud | Orquestador: tras los parches, classBasis pasó de 700 (E52); se recortó en ES y EN | sí |
| norte-chile-cohete-2026 | cifra/hora | ALTA: el paso frente a Iquique se calculaba con una órbita que no era la de los cuatro vuelos anteriores de la misma red; rehecho con GCAT, hacia las 22:35 con unos minutos de margen | no |
| norte-chile-cohete-2026 | atribución | ALTA/MEDIA: las 22:42 son de La Voz del Norte y los testimonios los recibió el Museo OVNI; la segunda etapa es hipótesis del diario | no |
| norte-chile-cohete-2026 | omisión | BAJA: Madero dice que falta una verificación independiente de la trayectoria | no |
| norte-chile-cohete-2026 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| bellefontaine-f86-1952 | atribución | MEDIA: explicaba la hora del recorte de AP con conjeturas propias; se quitaron | no |
| bellefontaine-f86-1952 | omisión | MEDIA: el eco de las 10:51 también queda al oeste de la sonda; los lanzamientos previos y la ganancia de altura favorecen el globo (p. 15) | no |
| bellefontaine-f86-1952 | clasificación | MEDIA: el verificador propuso S por la regla 3; queda en A porque la película es «too indistinct for further analysis» (p. 15) y no corrobora más que una mancha (reglas 1 y 13) | no |
| bellefontaine-f86-1952 | léxico/voz | MEDIA: cuatro enlaces [[slug&#124;texto]], que la página no interpreta; ahora los frena E25 | sí |
| carpio-minot-radar-1966 | omisión | ALTA: el informe de la base sitúa el objeto al sudeste de Mike 6 (p. 9), lejos de Capella; la ficha solo daba el nordeste | no |
| carpio-minot-radar-1966 | omisión | MEDIA: el informe Condon admite que a 45 grados no podía ser Capella | no |
| oak-ridge-1950 | omisión | MEDIA: no había brisa en Kerr Hollow (p. 19); primera explicación atmosférica o técnica del mismo 13 de octubre; señales del 14 de diciembre | no |
| oak-ridge-1950 | atribución | MEDIA: fundía dos relatos del 18 de diciembre; el ejemplo del F-82 es del especialista en radar que cita Ruppelt | no |
| desvergers-west-palm-beach-1952 | atribución | MEDIA: la intención de vender la historia la reconoció él mismo, no solo su agente | no |
| desvergers-west-palm-beach-1952 | omisión | MEDIA: lo que dijo a los exploradores antes de entrar, y que dos de ellos no lo creían un fraude en 1997 | no |
| tulsa-foto-1965 | atribución | MEDIA: la negación de 1985 se leía como respuesta a un texto de 2006; el informe 66-21 solo se conoce por citas | no |
| tulsa-foto-1965 | omisión | MEDIA: el autor no recordaba a nadie con un árbol de aluminio | no |
| port-moresby-film-1953 | atribución | ALTA: atribuía a Blue Book un error de un día que nace en el memorando australiano (p. 2) | no |
| port-moresby-film-1953 | omisión | MEDIA: «no conocían ninguna aeronave con esas prestaciones» (p. 2); la esposa negó haber visto la nube; los expertos no negaban una estela de vapor | no |
| salt-lake-city-1961 | omisión | ALTA: la nota de la p. 47 sopesa un globo de Holloman; la ficha solo contaba el final negativo | no |
| salt-lake-city-1961 | cifra/hora | BAJA: las alturas dadas desde tierra van de 1 a 14 grados, no a 11 | no |
| longview-1949 | omisión | MEDIA: el tercer objeto llevaba en buena parte el rumbo del viento; Taylor habló en 1957 de reactores en el aire | no |
| manila-medico-1954 | omisión | BAJA: palabras exactas de la hora contradictoria (p. 4) | no |
| camp-hood-1949 | omisión | MEDIA: la luz del 7 de mayo estaba a 3 grados y Betelgeuse a entre 16 y 7; 32 bengalas de trampa en la zona | no |
| ness-policia-1938 | omisión | ALTA: Harmer pensaba que el animal filmado sería una foca, no solo «no probado» | no |
| ness-policia-1938 | léxico/voz | MEDIA: «gobierno escocés» en 1938; el destinatario era la Oficina Escocesa | no |
| ness-adn-2018 | clasificación | ALTA: el classBasis apoyaba «ordinaria» en la anguila gigante, que no es una causa corriente; ahora en Gemmell (CBC) | no |
| ness-adn-2018 | cifra/hora | MEDIA: el muestreo empezó el 4 de junio; las otras anguilas de Foxon son de un estuario belga | no |
| tilacino-avisos-tasmania-2019 | atribución | ALTA: ABC y CNN dan en febrero la fecha del aviso, no la del encuentro | no |
| tilacino-avisos-tasmania-2019 | omisión | ALTA: la misma página oficial cita un estudio que daba por buenos casi la mitad de 320 avistamientos | no |
| tilacino-avisos-tasmania-2019 | clasificación | MEDIA: no_catalogada .04 para una especie descrita; pasó a indet | no |
| mapinguari-oren-1993 | omisión | ALTA: el classBasis callaba la tesis del engaño de Louise Emmons (Discover); fraude pasó de .03 a .06 | no |
| valhalla-serpiente-marina-1905 | atribución | ALTA/MEDIA: atribuía a France una objeción que no hace; suavizaba que Nicoll creía haber visto un mamífero | no |
| valhalla-serpiente-marina-1905 | cifra/hora | MEDIA: las 14 millas a la costa del libro de 1908 no cuadran con sus coordenadas | no |
| bellefontaine-f86-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| carpio-minot-radar-1966 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| oak-ridge-1950 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| desvergers-west-palm-beach-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| tulsa-foto-1965 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| port-moresby-film-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| salt-lake-city-1961 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| longview-1949 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| manila-medico-1954 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| camp-hood-1949 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| ness-policia-1938 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| ness-adn-2018 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| tilacino-avisos-tasmania-2019 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| mapinguari-oren-1993 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| valhalla-serpiente-marina-1905 | lectura | El lector ciego no corrió (sin credencial en la nube, 21 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| delta-dl500-oklahoma-2026 | cifra/hora | ALTA: «el GCAT no registra ningún lanzamiento de Starlink entre el 31 oct y el 17 dic» era falso: 2026-256 (13 nov, Starship Flight 15, Starlink Group 31-2, suborbital, perigeo −40 km). → ningún lanzamiento que dejara Starlink en órbita | no |
| delta-dl500-oklahoma-2026 | cifra/hora | MEDIA: alcance del cálculo sgp4: la muestra es de 7.000 de ~10.500 Starlink en órbita (no «los únicos»); 7–18 iluminados, no 7–17; hasta ~3,4° sobre el horizonte visible; 463–487 km | no |
| delta-dl500-oklahoma-2026 | omisión | MEDIA: «Mystery to us, too» llega tras un corte de 12 s del video (8:55:48 → 8:56:00); no consta que responda a la pregunta del piloto | no |
| delta-dl500-oklahoma-2026 | atribución | MEDIA: Metabunk (Trailblazer) dice con reservas que el sector «doesn't actually seem to be a real ATC sector» y que ningún canal archivado en LiveATC parece ser el de la grabación; la ficha lo daba como hecho | no |
| delta-dl500-oklahoma-2026 | léxico/voz | MEDIA: títulos de Tech Times y Above The Norm News no literales contra el h1 | no |
| delta-dl500-oklahoma-2026 | omisión | MEDIA: «not long after sunset» citado como apoyo de la causa; el Sol se puso hacia las 17:25 CST, 3,5 h antes, a −42° | no |
| delta-dl500-oklahoma-2026 | atribución | BAJA: Paposo/SEFAA concluyó tres Starlink y restos del Fengyun 1C; «otro canal» sin fuente; Flightdrama no atribuye el audio a FlightDeck (lo hace AirLive); «not artificially generated»; Tech Times vs AirLive sobre la identificación | no |
| delta-dl500-oklahoma-2026 | cifra/hora | BAJA: classBasis sin fecha para «ningún organismo»; el clip empieza con la conversación ya iniciada; transcripciones con tres modelos difieren en muletillas | no |
| delta-dl500-oklahoma-2026 | longitud | Orquestador: tras los parches un ítem de evidence pasó de 600 (E52); partido en dos | no |
| durban-1951 | atribución | BAJA: decía que el testigo habló con el diario «esa misma mañana»; el artículo no da la hora (p. 3) | no |
| durban-1951 | lectura | BAJA: la tarjeta anota «Not given» para el rumbo, que el testigo sí dio | no |
| saigon-1952 | cifra/hora | MEDIA: el artículo dice «varios segundos» y el informe unos dos minutos; las 90 mph solo valen con la segunda cifra | no |
| miyako-jima-1961 | omisión | ALTA: atribuía al mensaje la desaparición a 190 grados, que solo da la tarjeta; el mensaje remite al punto del norte | no |
| miyako-jima-1961 | clasificación | ALTA: la clase se apoyaba solo en el caso gemelo; ahora dice que el segundo mensaje los une y qué no cuadra con el Echo 1 | no |
| miyako-jima-1961 | cifra/hora | MEDIA: el paso del 6 de junio acaba a 21 grados por el sureste y el mensaje habla de 45 al sur; la ficha no lo decía | no |
| moses-lake-1953 | atribución | MEDIA: ponía «contra el viento» en boca de los testigos; la comparación es del informe (p. 7) | no |
| moses-lake-1953 | omisión | MEDIA: el mensaje da nubes dispersas y el informe, cielo cubierto; la ficha solo decía que abundaban | no |
| moses-lake-1953 | cifra/hora | MEDIA: «cielo ya claro» no está en ningún documento (Sol a -4 grados); el viento por capas es de Geiger, no de Larson | no |
| jenglot-2009 | omisión | ALTA: faltaba que la autora dio en la prensa de 2006 otro resultado de ADN (dos personas por figura) y que el médico G. Raj veía huesos reales | no |
| jenglot-2009 | atribución | ALTA: contaba como del artículo la fecha, el museo y el juicio sobre los cuerpos, que son de la prensa de 2006 | no |
| jenglot-2009 | clasificación | MEDIA: el redactor propuso A y el verificador S; queda en S por la regla del ejemplar físico (análisis publicado del propio ejemplar, firmado por quien cortó las muestras) | no |
| nahuelito-expedicion-1922 | cifra/hora | MEDIA: Frey salió solo el 16 de marzo; la expedición, el 23 | no |
| nahuelito-expedicion-1922 | omisión | MEDIA: faltaban la lectura de Onelli sobre el huemul y que la carta solo le «hacía recordar» un plesiosaurio | no |
| storsjon-proteccion-1986 | atribución | MEDIA: atribuía a Ole Worm la relación entre la serpiente y la piedra rúnica, que no hace, y a la tesis de 2024 una frase de un artículo de 2025 | no |
| storsjon-proteccion-1986 | omisión | MEDIA: la petición de protección de 1962 y la riña entre colegas que cuenta un antiguo empleado | no |
| menlung-huellas-shipton-1951 | licencia | ALTA: Commons borró la foto de Shipton el 5 dic 2026 por derechos vigentes en el Reino Unido hasta 2048; pasa a enlace, también en arun-huellas-yeti-1972 | no |
| menlung-huellas-shipton-1951 | omisión | MEDIA: Swan no veía marcas de uñas y Osman Hill descartaba el oso; el classBasis lo callaba | no |
| mokele-mbembe-agnagna-1983 | omisión | ALTA: en 1983 Agnagna decía no tener ninguna imagen y en 1984 que había tomado varias fotos | no |
| mokele-mbembe-agnagna-1983 | atribución | MEDIA: el error de la tapa del objetivo lo asumió la revista, no el autor | no |
| puma-este-extinto-2011 | omisión | MEDIA: la propia revisión advierte que no es exhaustiva, y Hawley concluye también que un puma salvaje puede llegar por sí solo | no |
| puma-este-extinto-2011 | cifra/hora | MEDIA: los 60 registros «tienen alguna posibilidad» de ser válidos, no son válidos | no |
| durban-1951 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| saigon-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| miyako-jima-1961 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| moses-lake-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| jenglot-2009 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| nahuelito-expedicion-1922 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| storsjon-proteccion-1986 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| menlung-huellas-shipton-1951 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| mokele-mbembe-agnagna-1983 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| puma-este-extinto-2011 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| presque-isle-1966 | omisión | ALTA: faltaba que Meier veía «muy posible» que el susto lo diera el amigo ausente (p. 101) | no |
| presque-isle-1966 | omisión | ALTA: faltaba lo que favorece a los testigos: Hall los vio sensatos y asustados, y otro grupo avisó de luces (p. 77; APRO, p. 3) | no |
| presque-isle-1966 | atribución | MEDIA: la coincidencia de las marcas con el lugar del descenso la dijeron los agentes, no Hall | no |
| temple-oklahoma-1966 | omisión | ALTA: faltaba que el camionero decía haber visto objetos parecidos varias veces, y otro testigo camionero | no |
| temple-oklahoma-1966 | atribución | ALTA: atribuía a Anderson un dibujo de otro avistamiento, seis días posterior | no |
| temple-oklahoma-1966 | atribución | MEDIA: decía que la mayoría de los casos de la AARO sigue sin resolver por falta de datos; la fuente dice otra cosa (p. 3) | no |
| south-hill-1967 | clasificación | ALTA: el reparto daba demasiado peso al fraude; Powers escribe que las pruebas «no son claras». Pasa de 0,76 a 0,70 | no |
| south-hill-1967 | omisión | ALTA: a Powers los agujeros hallados al día siguiente le sugerían «con fuerza» que se hicieron después (p. 33) | no |
| south-hill-1967 | privacidad | ALTA: se taparon datos personales en el extracto | no |
| george-afb-1952 | clasificación | MEDIA: el classBasis no decía de entrada que no cubre los cinco discos del 1 de mayo | no |
| george-afb-1952 | omisión | MEDIA: un piloto vio el objeto del día 9 desde tierra, a más de 50 km, y no notó maniobras (p. 64) | no |
| george-afb-1952 | privacidad | ALTA: se taparon datos personales en el extracto | no |
| donnybrook-1966 | privacidad | ALTA: se quitó una fuente por proteger la identidad del testigo, y lo que salía de ella | no |
| donnybrook-1966 | ausencia | MEDIA: «nadie más lo vio» pasa a «no se conoce otro testigo» | no |
| nouasseur-1954 | atribución | ALTA: decía de las tripulaciones lo que el informe dice de los aviones, que no eran de los habituales de la base | no |
| nouasseur-1954 | privacidad | ALTA: se taparon datos personales en el extracto | no |
| stronsay-bestia-1808 | cifra/hora | ALTA: el título decía que los dos dibujos de Home están a la misma escala, y no lo están | no |
| stronsay-bestia-1808 | atribución | MEDIA: el hallazgo de otras piezas lo dijo el director del festival, no la genetista | no |
| stronsay-bestia-1808 | atribución | MEDIA: Home da por «muy probable» el tiburón peregrino, no por seguro | no |
| ri-nueva-irlanda-1985 | atribución | ALTA: llamaba jefe de la expedición a Williams, que solo firma el informe | no |
| ri-nueva-irlanda-1985 | omisión | ALTA: el informe no dice que la hembra muerta fuera el animal fotografiado | no |
| pangboche-dedo-yeti-2011 | omisión | ALTA: faltaba el artículo soviético de 1961 que atribuye la mano a un primate desconocido (Genus 18, pp. 75-79) | no |
| pangboche-dedo-yeti-2011 | atribución | MEDIA: el viaje con los Stewart y el cambio del dedo constan solo por Byrne | no |
| dinagat-globster-2017 | cifra/hora | MEDIA: los 90.000 compartidos se alcanzaron en un día, no en varios | no |
| dinagat-globster-2017 | omisión | MEDIA: el dugongo se atribuyó también a la propia oficina de pesca | no |
| khumjung-cuero-yeti-1960 | ausencia | ALTA: decía que no se conocía el informe de Burns; está publicado en Genus 18 (1962), pp. 80-88 | no |
| presque-isle-1966 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| temple-oklahoma-1966 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| south-hill-1967 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| george-afb-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| donnybrook-1966 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| nouasseur-1954 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| stronsay-bestia-1808 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| ri-nueva-irlanda-1985 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| pangboche-dedo-yeti-2011 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| dinagat-globster-2017 | lectura | El lector ciego no corrió (sin credencial en la nube, 22 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| minneapolis-globos-1951 | atribución | MEDIA: daba como conclusión del autor el «vuelo bajo control», que el informe pone en boca de los testigos (p. 2) | no |
| minneapolis-globos-1951 | cifra/hora | MEDIA: el sureste es respecto del aeropuerto de la universidad, no del avión (p. 14) | no |
| minneapolis-globos-1951 | atribución | MEDIA: oponía las dos versiones del segundo objeto; las dos dicen «shortly after» y solo una precisa dos horas | no |
| minneapolis-globos-1951 | omisión | MEDIA: el testigo dice que los dos hombres de tierra miraron por el teodolito; Kaske, solo uno | no |
| minneapolis-globos-1951 | omisión | MEDIA: el caso de 1953 citado de Hynek tenía rasgos inusuales que la ficha callaba | no |
| provincetown-radar-mit-1950 | atribución | MEDIA: presentaba a los testigos como operadores diarios de radar; eran de un proyecto de investigación | no |
| provincetown-radar-mit-1950 | omisión | MEDIA: la carta de 1950 llama «excellent» al eco; la ficha solo daba «moderate» | no |
| provincetown-radar-mit-1950 | cifra/hora | MEDIA: la duración de dos minutos sale de las marcas del croquis, no de un dato declarado | no |
| provincetown-radar-mit-1950 | omisión | MEDIA: faltaba el asunto del informe del 5 de octubre, «Unconventional Aircraft» (p. 9) | no |
| matador-texas-1951 | formato | ALTA: barras invertidas literales en whatHappened_en | no |
| matador-texas-1951 | atribución | MEDIA: atribuía a la testigo la hipótesis del avión fumigador, que planteó la Fuerza Aérea (p. 14) | no |
| matador-texas-1951 | clasificación | MEDIA: el reparto daba demasiado peso a una causa débil y sin comprobar; de 29 a 35 | no |
| port-austin-1953 | omisión | MEDIA: faltaba que la carta del 27 de marzo da por hecho que Selfridge siguió el eco (p. 15), y que la velocidad medida entre posiciones no fue constante (p. 3) | no |
| port-austin-1953 | atribución | MEDIA: «lo único raro era la velocidad» es del informe adjunto, no del cuestionario (p. 31) | no |
| iwo-jima-kb29-1953 | atribución | MEDIA: la comparación con un caza es de Peters y también de Mays (p. 7) | no |
| iwo-jima-kb29-1953 | omisión | MEDIA: el número de registro T53-7292 une los dos avisos y apoya la fecha del 17 de junio (pp. 49, 50 y 67) | no |
| iwo-jima-kb29-1953 | omisión | MEDIA: la nota de septiembre dice que no había datos del tiempo y la línea a mano se contradice con ella (p. 48) | no |
| groenlandia-p4y-1952 | cifra/hora | ALTA: la distancia a Groenlandia no contaba las islas Carey, a 58 km y más cercanas que Ellesmere | no |
| groenlandia-p4y-1952 | atribución | MEDIA: solo O'Flaherty dice que Callahan no vio los objetos; Moore no lo menciona | no |
| sirena-enjuin-2023 | cifra/hora | MEDIA: el informe fecha la escama en la segunda mitad del siglo XIX, no a finales | no |
| sirena-enjuin-2023 | ausencia | MEDIA: decía que no había mono; el informe no identifica el animal del pelo, solo descarta el esqueleto | no |
| sirena-enjuin-2023 | atribución | MEDIA: el engaño a compradores ricos es de la prensa, no del informe | no |
| mono-de-loys-1920 | atribución | MEDIA: Shuker identifica un solo tallo como plátano, no todos | no |
| mono-de-loys-1920 | traducción | MEDIA: «fantasme raciste» es fantasía, no fantasma | no |
| mono-de-loys-1920 | omisión | MEDIA: Tejera dice que presentaron un macho; los artículos hablan de una hembra | no |
| tasmania-globster-1960 | atribución | MEDIA: el estudio de Terranova no afirma que «globster» saliera en la prensa de 1962 | no |
| tasmania-globster-1960 | léxico/voz | MEDIA: traducía «blubber» como grasa de ballena; el informe de 1962 no nombra a la ballena | no |
| tasmania-globster-1960 | omisión | MEDIA: faltaban las opiniones en contra de A. M. Clark y Mollison | no |
| tasmania-globster-1960 | cifra/hora | MEDIA: la licencia CC es del volumen digitalizado, no de la copia de BioStor | no |
| hombre-hielo-minnesota-1968 | ausencia | MEDIA: decía que nadie tomó muestras; Hansen habló de análisis de pelo y sangre que no mostró | no |
| hombre-hielo-minnesota-1968 | omisión | MEDIA: Coon y Agogino se inclinaron por un cuerpo real en Argosy | no |
| hombre-hielo-minnesota-1968 | atribución | BAJA: Heuvelmans lo publicó como «sp. seu subsp. nov.», no como especie | no |
| minneapolis-globos-1951 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| provincetown-radar-mit-1950 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| matador-texas-1951 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| port-austin-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| iwo-jima-kb29-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| groenlandia-p4y-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| sirena-enjuin-2023 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| mono-de-loys-1920 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| tasmania-globster-1960 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| hombre-hielo-minnesota-1968 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| terre-haute-1951 | clasificación | MEDIA: la clase «avión» descansaba en una causa que la propia tarjeta descarta; pasa a `sin_propuesta` | no |
| terre-haute-1951 | cifra/hora | MEDIA: aplicaba a baja altura el viento medio de 300 a 3.000 m; junto al suelo soplaba a 3 nudos y hacia el este | no |
| yaak-montana-1952 | omisión | ALTA: callaba que la tarjeta pone entre comillas una forma, casi borrada, que podría decir «cigar» | no |
| yaak-montana-1952 | omisión | ALTA: el informe dice que luces y señales se movían de forma parecida y que ninguna condición del tiempo lo explicaba | no |
| yaak-montana-1952 | ausencia | MEDIA: decía que nadie comprobó las estrellas; la hoja de trabajo anota «None» en astronomía | no |
| yaak-montana-1952 | cifra/hora | MEDIA: Orión coincide con las luces solo al principio de la hora, no al final | no |
| yaak-montana-1952 | atribución | MEDIA: la falta de ruido está en un mensaje de la división, no en el informe del escuadrón | no |
| portland-maine-p2v-1952 | atribución | MEDIA: repartía entre tripulantes horas que se contradicen dentro del testimonio de cada uno | no |
| portland-maine-p2v-1952 | omisión | MEDIA: el copiloto escribió «before dark», y el mensaje da también «over 70 nautical miles» | no |
| portland-maine-p2v-1952 | clasificación | MEDIA: daba por refutada la pareja de KC-97; la descartan sus bitácoras, no la distancia | no |
| lagarfljot-islandia-1954 | cifra/hora | MEDIA: «dos días después» se leía desde la búsqueda y no desde la fecha del informe | no |
| lagarfljot-islandia-1954 | omisión | MEDIA: el relato no menciona alas ni aleteo, y una foto se tomó desde la casa sobre la que pasó el objeto | no |
| indian-lake-1954 | omisión | MEDIA: el objeto de la mañana siguiente iba contra el viento, así que el viento no descarta un globo | no |
| indian-lake-1954 | omisión | MEDIA: el mayor ya conocía la velocidad del radar cuando anotó la del piloto | no |
| teheran-1953 | atribución | MEDIA: Blue Book lo evaluó «tentatively»; la ficha decía que lo aceptó | no |
| teheran-1953 | atribución | MEDIA: la forma redonda es solo de la esposa; el informe dice forma no discernible | no |
| teheran-1953 | cifra/hora | MEDIA: la velocidad no «sube»: el cable, anterior, ya daba de 500 a 600 millas por hora | no |
| naden-harbour-cadborosaurus-1937 | omisión | ALTA: el estudio de 1937 también dice que no era raro hallar peces en buen estado en la primera cámara del estómago | no |
| naden-harbour-cadborosaurus-1937 | atribución | MEDIA: «la prensa» era solo el pie de foto del Daily Colonist | no |
| naden-harbour-cadborosaurus-1937 | ausencia | MEDIA: «casi nadie citó» el dato de la digestión no se puede comprobar | no |
| diablo-de-jersey-1909 | atribución | ALTA: el bromista y las aves eran sospechas de los diarios, no causas que dieran por ciertas | no |
| diablo-de-jersey-1909 | omisión | ALTA: decía que la leyenda actual exagera la prensa; el Sun del 22 de enero ya hablaba de la escuela y de infantes de marina que le dispararon | no |
| diablo-de-jersey-1909 | ausencia | MEDIA: afirmaba que no hubo un examen de las huellas sin una búsqueda que lo respaldara | no |
| moores-beach-monstruo-1925 | cifra/hora | ALTA: el 1 de junio es relleno de GBIF; el catálogo dice «Jun 1925» | no |
| moores-beach-monstruo-1925 | omisión | MEDIA: Jordan supuso una marsopa, y el cráneo llegó al museo sin dientes | no |
| bodmin-bestia-1995 | atribución | MEDIA: el boletín del museo se conoce por el resumen de una página satírica | no |
| bodmin-bestia-1995 | omisión | MEDIA: Richardson no había descartado un engaño, y Baker atribuyó las muertes a perros o zorros | no |
| bodmin-bestia-1995 | cifra/hora | MEDIA: «casi todas» las fugas de un día eran todas menos dos | no |
| terre-haute-1951 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| yaak-montana-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| portland-maine-p2v-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| lagarfljot-islandia-1954 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| indian-lake-1954 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| teheran-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| naden-harbour-cadborosaurus-1937 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| diablo-de-jersey-1909 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| moores-beach-monstruo-1925 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| bodmin-bestia-1995 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| goose-bay-radar-1948 | atribución | ALTA: el mapa de Jirles no muestra el norte magnético; lo hace posible | no |
| goose-bay-radar-1948 | atribución | MEDIA: «muy fuerte» no describía las señales del día 29 | no |
| goose-bay-radar-1948 | omisión | MEDIA: el arco amplio de una señal del 29, contrario al globo | no |
| goose-bay-radar-1948 | cifra/hora | MEDIA: altura que habría alcanzado el globo de la base y viento a 25.000 pies | no |
| goose-bay-radar-1948 | clasificación | Tier A confirmado en el segundo paso: los mensajes del día siguiente hablan en tercera persona y las declaraciones llegan diez semanas después | no |
| goose-bay-radar-1948 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| keflavik-radar-1952 | omisión | MEDIA: el radar guiaba al C-47 cuando salieron las primeras señales | no |
| keflavik-radar-1952 | cifra/hora | MEDIA: cálculo de velocidad sin base y rumbos del aviso | no |
| keflavik-radar-1952 | clasificación | Tier A→S en el segundo paso (reglas 7 y 11): declaración certificada del operador del radar y aviso del mismo día | no |
| keflavik-radar-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| los-alamos-1952 | cifra/hora | MEDIA: hora del mensaje (fechado a las 13:40) y viento a 21 km | no |
| los-alamos-1952 | atribución | MEDIA: el informe no dice de quién es la duda sobre los globos | no |
| los-alamos-1952 | omisión | MEDIA: tamaño que dio el testigo | no |
| los-alamos-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| casablanca-1952 | atribución | MEDIA: «periodista» para Dimancesco, sin respaldo | no |
| casablanca-1952 | omisión | MEDIA: Klien descartó el meteoro | no |
| casablanca-1952 | cifra/hora | MEDIA: una hora mal leída | no |
| casablanca-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| osceola-radar-1952 | cifra/hora | ALTA: el «avance desigual» del punto grande es falso, y las posiciones de la antena (5 y 9 grados) | no |
| osceola-radar-1952 | atribución | ALTA: la nota de 1954 trata del 25 de julio, no del 29 | no |
| osceola-radar-1952 | atribución | MEDIA: lo del piloto lo cuentan los operadores; los meteoros los propuso un civil | no |
| osceola-radar-1952 | clasificación | Tier A→S en el segundo paso (reglas 3, 7 y 11) e indet de 0,17 a 0,25: la propagación anómala explica mal el punto grande | no |
| osceola-radar-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| columbus-f51-1954 | omisión | ALTA: la casilla «Reflections» tachada a mano y la nota a lápiz de la tarjeta | no |
| columbus-f51-1954 | omisión | MEDIA: el piloto marcó «East» en el cuestionario | no |
| columbus-f51-1954 | cifra/hora | MEDIA: horas discordantes entre testigos | no |
| columbus-f51-1954 | atribución | MEDIA: lo del controlador de Dayton y lo del radar | no |
| columbus-f51-1954 | visual | BAJA: faltaba una página del cuestionario en el extracto | no |
| columbus-f51-1954 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| zana-genoma-2021 | atribución | MEDIA: la trata de esclavos es hipótesis de los autores, no hecho | no |
| zana-genoma-2021 | omisión | MEDIA: conclusión posterior de Sykes y ADN mitocondrial de 2012 | no |
| zana-genoma-2021 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| komodo-dragon-1912 | cifra/hora | MEDIA: los 54 ejemplares no eran vivos | no |
| komodo-dragon-1912 | omisión | MEDIA: el mayor animal, que escapó | no |
| komodo-dragon-1912 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| milodon-ultima-esperanza-1899 | cifra/hora | MEDIA: años de radiocarbono dados como de calendario, y número de mediciones | no |
| milodon-ultima-esperanza-1899 | omisión | MEDIA: conclusión de Prichard y carta de Ameghino de 1901 | no |
| milodon-ultima-esperanza-1899 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| egede-serpiente-marina-1734 | atribución | MEDIA: Pontoppidan era danés, obispo de Bergen (mismo error en stronsay-bestia-1808, corregido) | no |
| egede-serpiente-marina-1734 | atribución | MEDIA: el estudio de 2005 atribuye el dibujo a Hans Egede | no |
| egede-serpiente-marina-1734 | ausencia | MEDIA: lugar y ausencia afirmados con más firmeza que la fuente | no |
| egede-serpiente-marina-1734 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| continental-divide-1953 | omisión | MEDIA: en 1953 Blue Book escribió que la duración eliminaba una causa astronómica | no |
| continental-divide-1953 | atribución | MEDIA: las 9 millas de los cuestionarios se daban como tomadas del radar | no |
| continental-divide-1953 | cifra/hora | BAJA: puntos cardinales y nubosidad de los formularios | no |
| continental-divide-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| artesia-globo-1951 | ausencia | MEDIA: «nadie informó» en más de un año; Ruppelt sugiere avisos anteriores | no |
| artesia-globo-1951 | omisión | MEDIA: el administrador dijo que los objetos nunca pasaron entre ellos y el globo | no |
| artesia-globo-1951 | cifra/hora | MEDIA: tamaño aparente del globo frente al límite del ojo | no |
| artesia-globo-1951 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| holloman-1948 | atribución | MEDIA: la respuesta del laboratorio se daba a la lista equivocada | no |
| holloman-1948 | omisión | MEDIA: la opinión de que era de los más probables globos, la frase final del informe Grudge y la declaración de mayo | no |
| holloman-1948 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| tyndall-1961 | atribución | MEDIA: lo que dijo Henson sobre los árboles, y un relato sin nombre atribuido a Elmore por deducción (ahora se dice) | no |
| tyndall-1961 | omisión | MEDIA: el ángulo de Mallett, las respuestas de agosto y la cautela del piloto del F-102 | no |
| tyndall-1961 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| naha-f94-1953 | omisión | ALTA: la persecución a 290 grados, 15 a la derecha de Venus | no |
| naha-f94-1953 | cifra/hora | MEDIA: altitud del caza a las 21:45 | no |
| naha-f94-1953 | atribución | MEDIA: el autor de la comparación con el La-11 | no |
| naha-f94-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| erding-1952 | atribución | MEDIA: los 7.000 pies los atribuye el informe a los testigos y no están en sus declaraciones | no |
| erding-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| hydrarchos-1845 | atribución | MEDIA: quién desarmó el montaje, y una «buena fe» que Lyell no escribe | no |
| hydrarchos-1845 | omisión | MEDIA: la réplica de Koch a Lister, el desorden de Dresde y el juicio de Kellogg | no |
| hydrarchos-1845 | ausencia | MEDIA: «siguió en los carteles» sin fuente | no |
| hydrarchos-1845 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| gorila-montana-1902 | cifra/hora | MEDIA: las huellas eran del Mgahinga y no del Sabinyo | no |
| gorila-montana-1902 | omisión | MEDIA: la reserva de Matschie sobre el pelo | no |
| gorila-montana-1902 | visual | BAJA: Elliot 1913 citado sin figurar en las fuentes | no |
| gorila-montana-1902 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| tagua-tagua-monstruo-1784 | atribución | MEDIA: Darwin solo vio la laguna de paso y remite a Gay | no |
| tagua-tagua-monstruo-1784 | atribución | MEDIA: el dueño de la estancia salía solo de Wikipedia; pasa a encomendero, con documento | no |
| tagua-tagua-monstruo-1784 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| hodag-1893 | atribución | ALTA: la confesión de Shepard no está en la fuente citada | no |
| hodag-1893 | atribución | MEDIA: el cobertizo de la casa confundido con la carpa de la feria | no |
| hodag-1893 | omisión | MEDIA: dos notas de 1894 sin Shepard | no |
| hodag-1893 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó entera la prosa en español, sin hallazgos de comprensión | no |
| hickam-1949 | omisión | MEDIA: los aeródromos militares consultados no tenían aviones en ese punto; suelta de aparatos de prueba «Unknown» | no |
| hickam-1949 | cifra/hora | BAJA: 15 minutos a la vista frente a los 28 que suman las horas | no |
| hickam-1949 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| monte-hood-1949 | atribución | MEDIA: el giro lo cuenta el capitán y no «los testigos» | no |
| monte-hood-1949 | omisión | MEDIA: la policía informó de bengalas en una zona amplia al este y al norte de Portland | no |
| monte-hood-1949 | cifra/hora | BAJA: el mismo escrito da rumbo 50 y «hacia el sudeste» | no |
| monte-hood-1949 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| hermanas-1952 | omisión | MEDIA: Menzel propone globos, pero admite que la explicación «remains unknown»; reparto bajado | no |
| hermanas-1952 | cifra/hora | MEDIA: el mapa marca los objetos a unas 25 y 30 millas, no a las dos del texto | no |
| hermanas-1952 | omisión | MEDIA: el orden del segundo episodio cambia entre las dos hojas del piloto | no |
| hermanas-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| ladd-f94-1952 | omisión | ALTA: los croquis sitúan A y B en extremos opuestos de las pistas y el del globo parece decir «Descent» | no |
| ladd-f94-1952 | cifra/hora | MEDIA: rumbo 060 magnético es casi este verdadero, no nordeste | no |
| ladd-f94-1952 | clasificación | MEDIA: el informe dice que no se conocía actividad que lo explicara; mundano de .88 a .80 | no |
| ladd-f94-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| honshu-f84-1953 | cifra/hora | MEDIA: el rumbo 330 se anotó dos veces, a 20 minutos una de otra; mundano de .80 a .74 | no |
| honshu-f84-1953 | atribución | MEDIA: la regla de Hynek sobre un solo observador es de la carta entera, no la razón de este caso | no |
| honshu-f84-1953 | omisión | MEDIA: el piloto dio la vuelta con la luz casi fuera de la vista; no desapareció sin más | no |
| honshu-f84-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| miho-1954 | atribución | ALTA: el catálogo de NICAP es de Brad Sparks, no de Don Berliner | no |
| miho-1954 | omisión | ALTA: el telegrama da dos descripciones del cielo que no coinciden | no |
| miho-1954 | omisión | ALTA: la nube «moved from a southerly heading», dudoso frente al viento del oeste | no |
| miho-1954 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| bunyip-craneo-1846 | omisión | ALTA: la Biblioteca Nacional de Australia da el cráneo por desaparecido | no |
| bunyip-craneo-1846 | atribución | ALTA: la carta del Herald no es de un viajero anónimo; la firma W. H. Hovell | no |
| bunyip-craneo-1846 | omisión | MEDIA: Macleay admitió diferencias con el caballo y daños de dientes en el cráneo | no |
| bunyip-craneo-1846 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| ornitorrinco-1799 | atribución | ALTA: el argumento de Home sobre el pico y las aves estaba mal leído | no |
| ornitorrinco-1799 | cifra/hora | MEDIA: 1797 es la fecha de la crónica de Collins, no la del dibujo de Hunter | no |
| ornitorrinco-1799 | omisión | MEDIA: Banks mandó una de las dos pieles a Blumenbach | no |
| ornitorrinco-1799 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| osborne-serpiente-marina-1877 | atribución | ALTA: Bartlett y Lee concluyeron que era un animal desconocido; ordinaria de .68 a .60 | no |
| osborne-serpiente-marina-1877 | cifra/hora | ALTA: la altura de las aletas encaja con Haynes y no con Moore (7 a 8 pies) | no |
| osborne-serpiente-marina-1877 | omisión | MEDIA: Buckland anotó que el tiburón peregrino es frecuente en el Mediterráneo | no |
| osborne-serpiente-marina-1877 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| jacko-yale-1884 | atribución | MEDIA: el Guardian dice que engañaron al Colonist; Nickell, que lo inventó su reportero; fraude de .90 a .82 | no |
| jacko-yale-1884 | ausencia | MEDIA: la falta de declaraciones se apoyaba en unos pocos números del diario | no |
| jacko-yale-1884 | omisión | MEDIA: el cuidador George Tilbury existió | no |
| jacko-yale-1884 | lectura | El lector ciego no corrió (sin credencial en la nube, 23 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| port-st-john-esfera-2026 | atribución | MEDIA: jarlrmai dio coordenadas, no un mapa, y escribió «looks like the RADAR dome» (Metabunk, 22 dic) | no |
| port-st-john-esfera-2026 | atribución | MEDIA: título y resumen daban como hechos el radar y que la esfera estaba junto a él; ningún video muestra la distancia entre ambos | no |
| port-st-john-esfera-2026 | cifra/hora | MEDIA: los dos hombres aparecen ya en el segundo 17 y ampliados en el 59; el paso al remolque es un corte, no un movimiento de cámara (video 2) | no |
| port-st-john-esfera-2026 | atribución | MEDIA: la fecha del 18 dic a las 9:47 es solo de Varbage Voyage; Verdad Oculta dice 18 a 20 | no |
| port-st-john-esfera-2026 | omisión | MEDIA: el cielo del primer video está casi cubierto y el del segundo despejado: la misma hora para los dos no está comprobada | no |
| port-st-john-esfera-2026 | omisión | MEDIA: Verdad Oculta atribuye al sheriff, «al parecer», la camioneta del remolque | no |
| port-st-john-esfera-2026 | omisión | MEDIA: la línea bajo la esfera se ve también en la toma en movimiento (segundo 52) y hay una persona junto al remolque (segundo 73) | no |
| port-st-john-esfera-2026 | clasificación | MEDIA: classBasis no decía que el video no muestra para qué se usaba el equipo; jarlrmai escribió «possibly solved» | no |
| port-st-john-esfera-2026 | atribución | MEDIA: la fecha y el lugar del video de Titusville son de una cuenta de X (@maniaUFO, 8 dic) | no |
| port-st-john-esfera-2026 | cifra/hora | BAJA: thirdphaseofmoon publicó el 22 dic a las 22:00, hora de Florida; KTIX está a unos 7,5 km | no |
| port-st-john-esfera-2026 | omisión | BAJA: Williams añade que la dificultad del viento se supera con un procedimiento ordenado | no |
| port-st-john-esfera-2026 | léxico/voz | BAJA, no aplicado: «cordel de volantín» → «de cometa»; el corpus usa «volantín» | no |
| port-st-john-esfera-2026 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa en los dos idiomas | no |
| sebago-golfo-mexico-1957 | cifra/hora | MEDIA: la velocidad del segundo contacto (660 mph) suponía tres minutos; con las horas del mensaje da 990 | no |
| sebago-golfo-mexico-1957 | omisión | ALTA: la primera explicación oficial (Venus, dos aviones y señales falsas) y la crítica de Shough al Informe Condon | no |
| sebago-golfo-mexico-1957 | omisión | MEDIA: el mismo parte recoge otro aviso de Baton Rouge casi a la misma hora | no |
| sebago-golfo-mexico-1957 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa en español, una frase sobre Menzel que se leía como réplica a Shough, corregida | no |
| selfridge-radar-1950 | omisión | ALTA: el objeto parecía seguir a los cazas 20.000 pies por encima, base de la hipótesis del reflejo | no |
| selfridge-radar-1950 | omisión | MEDIA: las horas de la tabla las reajustó el jefe; faltaban la dirección del viento y la estimación de 2.500 mph | no |
| selfridge-radar-1950 | atribución | MEDIA (privacidad): el original enlazado dejaba leer apellidos tachados; se quitó el enlace | no |
| selfridge-radar-1950 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| johnson-f82-1951 | omisión | MEDIA: el globo no cuadra con la primera posición de la luz; reparto de 14 a 22 | no |
| johnson-f82-1951 | atribución | MEDIA: el informe supone que el globo llevaba luz, no lo afirma | no |
| johnson-f82-1951 | atribución | MEDIA (privacidad): el original enlazado dejaba leer apellidos tachados; se quitó el enlace | no |
| johnson-f82-1951 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| madison-t33-1952 | clasificación | ALTA: la única fuente que propone aviones los descarta en el mismo párrafo; clase a sin_propuesta | no |
| madison-t33-1952 | atribución | MEDIA: «luces de formación» lo escribió un solo piloto | no |
| madison-t33-1952 | atribución | MEDIA (privacidad): la carta de respuesta dejaba saber quién llenó el cuestionario; tapada y sin enlace al original | no |
| madison-t33-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| misawa-f94-1953 | cifra/hora | ALTA: el viento a 10.000 metros era de 270 km/h, no de 230 | no |
| misawa-f94-1953 | clasificación | MEDIA: radar del avión con declaración de su operador y luz vista a la vez; tier de A a S (reglas 1, 3 y 11) | no |
| misawa-f94-1953 | ausencia | MEDIA: «no estudió si la señal era falsa», con una nota a lápiz dudosa en la misma página | no |
| misawa-f94-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| albany-georgia-1953 | omisión | ALTA: el mensaje de Turner y la tarjeta ponen la luz en los 250 grados, no al noroeste | no |
| albany-georgia-1953 | cifra/hora | ALTA: Venus se puso en Turner antes de que la torre empezara a mirar; reparto de 9 a 15 | no |
| albany-georgia-1953 | atribución | MEDIA: en Ruppelt la aceleración la cuentan desde tierra, no el piloto | no |
| albany-georgia-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| ness-foto-cirujano-1934 | atribución | MEDIA: el viento y las olas se dedujeron de la foto, no del relato de Wilson ni de los partes del tiempo | no |
| ness-foto-cirujano-1934 | atribución | MEDIA: Egginton repetía lo que le contó Wilson; no es un testigo directo | no |
| ness-foto-cirujano-1934 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| sirena-fiyi-1842 | atribución | ALTA: la pieza la examinó William Clift, no Everard Home | no |
| sirena-fiyi-1842 | omisión | MEDIA: la carta del nieto del capitán Eades que recordaba la sirena en el Museo de Boston | no |
| sirena-fiyi-1842 | atribución | MEDIA: la «conjetura plausible» de Barnum se refería al relato del libro sobre Japón | no |
| sirena-fiyi-1842 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| lhakpa-la-huellas-1921 | atribución | MEDIA: parte de lo que se daba por carta de Newman es narración de Tilman; el oso era una broma sobre la fauna | no |
| lhakpa-la-huellas-1921 | omisión | MEDIA: el telegrama impreso no trae ningún nombre tibetano | no |
| lhakpa-la-huellas-1921 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| trunko-margate-1924 | clasificación | MEDIA: fotos de autor identificado publicadas en 1925; tier de B a A (regla 6) | no |
| trunko-margate-1924 | atribución | MEDIA: Shuker solo atribuye a Venables el tamaño menor | no |
| trunko-margate-1924 | cifra/hora | MEDIA: Green fecha el avistamiento, no la declaración jurada | no |
| trunko-margate-1924 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa en español, sin hallazgos de comprensión | no |
| nenana-1952 | atribución | MEDIA: lo que iba deprisa era el acercamiento del caza, no el cruce de la señal | no |
| nenana-1952 | omisión | MEDIA: la señal volvió siete minutos después de cambiar el ritmo del radar | no |
| nenana-1952 | omisión | MEDIA: un controlador ya había visto rebotes en el monte Rainier, con otro aspecto | no |
| nenana-1952 | cifra/hora | BAJA: las 20:00 GMT del meteoro no cuadran con «cuatro horas antes» | no |
| nenana-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| guam-andersen-1952 | omisión | ALTA: el testigo que gritó «estrella fugaz» dejó de creerlo enseguida | no |
| guam-andersen-1952 | cifra/hora | MEDIA: los dos pilotos dieron alturas distintas | no |
| guam-andersen-1952 | omisión | MEDIA: el revisor anotó «Not valid» bajo el argumento contra el meteoro | no |
| guam-andersen-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| point-conception-1952 | lógica | MEDIA: «nada de lo que volaba» excluía más de lo que la cifra permite; ahora, «ningún avión de entonces» | no |
| point-conception-1952 | cifra/hora | MEDIA: las misiones del operador se leen 10 o 19; se dan las dos lecturas | no |
| point-conception-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| fukuoka-f94-1953 | cálculo | ALTA: Sirio quedaba cerca del rumbo que dan las coordenadas para el comienzo; se dice y se explica por qué no encaja | no |
| fukuoka-f94-1953 | cálculo | MEDIA: la velocidad sale de la línea recta y es algo mayor si se cuenta la curva | no |
| fukuoka-f94-1953 | ausencia | BAJA: «nadie más vio» pasa a «nadie más dijo haber visto» | no |
| fukuoka-f94-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| mankato-f51-1951 | omisión | MEDIA: el sondeo de la noche, más cercano a la hora, da menos viento que el de la mañana | no |
| mankato-f51-1951 | omisión | MEDIA: quien califica al observador es uno de los dos pilotos | no |
| mankato-f51-1951 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| marruecos-bolido-1952 | atribución | MEDIA: el mecánico dijo «entre él y el avión», no «por debajo» | no |
| marruecos-bolido-1952 | atribución | MEDIA: una de las dos cartas alemanas es de un particular de Constanza, no de un observatorio | no |
| marruecos-bolido-1952 | cifra/hora | MEDIA: en el Informe Condon son trece de unos treinta informes, y «suele», no «casi siempre» | no |
| marruecos-bolido-1952 | atribución | MEDIA: las chispas y la duración de la estela iban más allá de lo que dice la American Meteor Society | no |
| marruecos-bolido-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| monje-marino-1546 | atribución | ALTA: Rondelet suponía la piel sin escamas; no se la contaron | no |
| monje-marino-1546 | ausencia | ALTA: «nadie conservó el cuerpo» contradecía a Gesner, que dice que lo secaron | no |
| monje-marino-1546 | atribución | MEDIA: de Paxton y Holland solo se consultó una nota del portal, no el resumen | no |
| monje-marino-1546 | ausencia | MEDIA: «el primero en buscar un animal real» no tenía fuente | no |
| monje-marino-1546 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| minhocao-1877 | clasificación | ALTA: ninguna fuente explica las zanjas de Lages; la base de la clase lo dice ahora | no |
| minhocao-1877 | atribución | MEDIA: Müller escribe «sobre todo» tras lluvias largas y no menciona lluvia en Lages | no |
| minhocao-1877 | atribución | MEDIA: los Branco son testigos presenciales según Müller, aunque no diga que vieran al animal | no |
| minhocao-1877 | atribución | MEDIA: Nature propuso el gliptodonte como pregunta | no |
| minhocao-1877 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| nandi-bear-1912 | omisión | ALTA: Corbett menciona a otro testigo, Kennet | no |
| nandi-bear-1912 | omisión | ALTA: Heuvelmans propone qué pudo ver Corbett | no |
| nandi-bear-1912 | omisión | ALTA: Hickes descartó la hiena al acercarse | no |
| nandi-bear-1912 | atribución | MEDIA: Percival da una opinión y admite estar «a oscuras» | no |
| nandi-bear-1912 | visual | MEDIA: la huella es de Magadi, no del encuentro; pasa de prueba a documento | no |
| nandi-bear-1912 | atribución | MEDIA: Buxton habla del «Gadett» y no del oso Nandi | no |
| nandi-bear-1912 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| guepardo-rey-1926 | atribución | MEDIA: el cruce y el cuerpo robusto son la descripción de Cooper, y Pocock desmintió lo segundo | no |
| guepardo-rey-1926 | atribución | MEDIA: el nombre de leopardos de Mazoe lo da el funcionario Jackson | no |
| guepardo-rey-1926 | visual | MEDIA: se retira del PDF la página de 1939, que puede seguir protegida en EE. UU. | no |
| guepardo-rey-1926 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| twin-falls-1947 | atribución | MEDIA: según el padre, los álamos «no solo se doblaron»; la ficha negaba que se doblaran | no |
| twin-falls-1947 | atribución | MEDIA: el FBI dio por sincero al padre, no a los niños | no |
| twin-falls-1947 | omisión | MEDIA: la conclusión tachada de la tarjeta parece «Unidentified» | no |
| twin-falls-1947 | omisión | MEDIA: el informe Grudge contó el caso entre 34 sin explicación inmediata | no |
| twin-falls-1947 | visual | MEDIA: tres páginas del extracto estaban mal descritas | no |
| twin-falls-1947 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| andrews-combs-1948 | visual | ALTA: la imagen del relato cortaba el final de cada línea; rehecha | no |
| andrews-combs-1948 | visual | MEDIA: la nota de los meteorólogos no se leía en el extracto; rehecha | no |
| andrews-combs-1948 | atribución | MEDIA: el tercer piloto no dejó relato propio | no |
| andrews-combs-1948 | omisión | MEDIA: el informe Grudge, la suposición de Hynek sobre el avión y las fechas del primer informe | no |
| andrews-combs-1948 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| luke-f84-1953 | visual | ALTA: faltaba en el extracto el dictamen que sustenta la clase, y dos tapaduras caían en otra página; rehecho | no |
| luke-f84-1953 | cifra/hora | MEDIA: páginas citadas con una de diferencia | no |
| luke-f84-1953 | omisión | MEDIA: la estela se marcaba más al final, «as though the object were accelerating» | no |
| luke-f84-1953 | omisión | MEDIA: Ruppelt ponía reparos a la hipótesis del meteoro | no |
| luke-f84-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| carswell-b36-1953 | omisión | MEDIA: Blue Book pidió el dictamen diciendo que las señales se movían, contra lo que dijo el operador | no |
| carswell-b36-1953 | omisión | MEDIA: el formulario marca a la vez «tres veces mayor» e «igual a un avión» | no |
| carswell-b36-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| baden-pensilvania-1965 | léxico/voz | MEDIA: el título daba por hechos el disco y la quemadura | no |
| baden-pensilvania-1965 | atribución | MEDIA: el informe no dice que el disco pasara sobre la casa | no |
| baden-pensilvania-1965 | omisión | MEDIA: las cifras del testigo no cuadran entre sí, y una nota a mano aclara la hora | no |
| baden-pensilvania-1965 | privacidad | MEDIA: dos páginas del extracto dejaban un perfil reconocible; recortadas | no |
| baden-pensilvania-1965 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| rumoi-hokkaido-1953 | visual | ALTA: la línea de Venus seguía después de su puesta, y no se decía que la hora también se ajustó; rehecha | no |
| rumoi-hokkaido-1953 | cifra/hora | MEDIA: eran unas tres horas después de la puesta del sol, no casi tres | no |
| rumoi-hokkaido-1953 | omisión | MEDIA: en Nemuro la luz pareció subir y volver a bajar | no |
| rumoi-hokkaido-1953 | omisión | MEDIA: el informe ya separaba el objeto de una «estrella o planeta» situada donde estaba Júpiter | no |
| rumoi-hokkaido-1953 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| champ-mansi-1977 | omisión | ALTA: las versiones de la pareja sobre el negativo y la copia no coinciden | no |
| champ-mansi-1977 | ausencia | ALTA: «nunca pudo ubicar el lugar» daba por hecho lo que ella dijo; en 2002 no quería que se supiera | no |
| champ-mansi-1977 | omisión | MEDIA: Radford añade que la foto por sí sola casi no tiene valor | no |
| champ-mansi-1977 | cifra/hora | MEDIA: Radford defendía el tronco antes de 2009 | no |
| champ-mansi-1977 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| ness-dinsdale-1960 | ausencia | ALTA: el informe sí supone un cuerpo de animal; la ficha decía que no hablaba de un monstruo | no |
| ness-dinsdale-1960 | omisión | ALTA: JARIC tenía un segundo argumento, que el bote se distinguía y el objeto no | no |
| ness-dinsdale-1960 | omisión | MEDIA: Watson escribió sin la película completa, y Raynor dice que JARIC no notó cortes | no |
| ness-dinsdale-1960 | omisión | MEDIA: el catálogo registra otro informe de JARIC, el 65/269 | no |
| ness-dinsdale-1960 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| bluff-creek-huellas-1958 | omisión | MEDIA: Daegling escribe que Wallace admitió huellas falsas desde 1958 | no |
| bluff-creek-huellas-1958 | omisión | MEDIA: Daegling y Sanderson se contradicen sobre la ausencia de Wallace | no |
| bluff-creek-huellas-1958 | ausencia | MEDIA: «nadie midió en su momento» excedía la fuente | no |
| bluff-creek-huellas-1958 | visual | MEDIA: el enlace a Sanderson era una subida sin autorización; pasa a HathiTrust | no |
| bluff-creek-huellas-1958 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| tigre-queensland-1871 | clasificación | ALTA: ninguna fuente identifica al animal del muchacho; la base lo dice ahora y «ordinaria» baja de 0,73 a 0,60 | no |
| tigre-queensland-1871 | atribución | MEDIA: Lumholtz buscaba el yarri, no el animal de la carta | no |
| tigre-queensland-1871 | atribución | MEDIA: Krefft se citaba a través de Heuvelmans; ahora por su nota de 1873 | no |
| tigre-queensland-1871 | omisión | MEDIA: faltaban los argumentos de Burton a favor | no |
| tigre-queensland-1871 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| golfo-mexico-b29-1952 | omisión | ALTA: el telegrama afirmaba que los destellos coincidían en hora y dirección con el radar | no |
| golfo-mexico-b29-1952 | omisión | MEDIA: el sondeo de Burwood se tomó a unas 175 millas y Thayer usa la hora de las 05:25 | no |
| golfo-mexico-b29-1952 | cifra/hora | MEDIA: el telegrama y la declaración dan horas distintas; se escriben las dos | no |
| golfo-mexico-b29-1952 | clasificación | MEDIA: el parte lo firman seis tripulantes, cinco con radar; el tier sube de A a S (reglas 3, 7 y 11) | no |
| golfo-mexico-b29-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| ellenton-savannah-river-1952 | omisión | MEDIA: en el caso parecido de los cuatro óvalos, tres de los testigos estaban seguros de que no eran gansos | no |
| ellenton-savannah-river-1952 | atribución | BAJA: la cita sobre el globo era ambigua | no |
| ellenton-savannah-river-1952 | atribución | BAJA: la lista de copias de la carta de Hoover está en la p. 149 | no |
| ellenton-savannah-river-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| walnut-lake-1952 | omisión | ALTA: faltaban el tercer aviso del mismo testigo y el sesgo que señala Printy | no |
| walnut-lake-1952 | privacidad | MEDIA: los empleos de dos testigos quedaban legibles en el extracto; tapados | no |
| walnut-lake-1952 | atribución | MEDIA: «los siete» atribuía a todo el grupo lo que dijeron algunos | no |
| walnut-lake-1952 | cifra/hora | MEDIA: la primera hoja sitúa todo entre las 21:15 y las 21:45; la duración se había sumado aparte | no |
| walnut-lake-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| cayo-hueso-radar-1950 | omisión | MEDIA: la conclusión se apoya en la opinión del cuartel general y no menciona el reactor que proponía la unidad | no |
| cayo-hueso-radar-1950 | atribución | MEDIA: el motivo de no guiar un caza no era el que daba la carta | no |
| cayo-hueso-radar-1950 | atribución | BAJA: la lista de preguntas | no |
| cayo-hueso-radar-1950 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| shreveport-disco-1947 | atribución | MEDIA: no quedaba claro quién escribió lo de «La.» (Hoover, no Ladd) | no |
| shreveport-disco-1947 | atribución | MEDIA: Washington también pidió noticias del caso, no solo copias de las fotos | no |
| shreveport-disco-1947 | atribución | MEDIA: el caso lo cerró el Ejército; el FBI nunca lo asumió | no |
| shreveport-disco-1947 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| madrid-medicos-1955 | omisión | ALTA: los dos F-86 recién llegados iban al despiece y no podían explicar el caso | no |
| madrid-medicos-1955 | omisión | MEDIA: faltaban la velocidad que calculó el testigo y que lo describía como una esfera | no |
| madrid-medicos-1955 | atribución | MEDIA: la corrección del tamaño aparente la propuso el compañero | no |
| madrid-medicos-1955 | cifra/hora | BAJA: la puesta de sol tras las sierras contradecía el horizonte despejado que describe el testigo | no |
| madrid-medicos-1955 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| orang-pendek-1924 | omisión | MEDIA: faltaba la conclusión de Dammerman sobre el orangután, quizá desaparecido del sur de Sumatra | no |
| orang-pendek-1924 | atribución | BAJA: que el animal cruzaba el palmar lo decía el capataz | no |
| orang-pendek-1924 | clasificación | BAJA: el tier A sale de la regla 4 y no de la 3 | no |
| orang-pendek-1924 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| steller-mono-marino-1741 | omisión | ALTA: faltaba la respuesta de Littlepage a las objeciones sobre las orejas y la cola | no |
| steller-mono-marino-1741 | omisión | MEDIA: Stejneger halló en otros grabados de Gesner unas orejas y una cola como las del relato | no |
| steller-mono-marino-1741 | atribución | MEDIA: los detalles añadidos eran recuerdos de Gesner, no memoria a secas | no |
| steller-mono-marino-1741 | cifra/hora | BAJA: la aleta de arriba es el doble de larga | no |
| steller-mono-marino-1741 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| oso-macfarlane-1864 | atribución | MEDIA: que fuera la madre consta solo en una nota añadida al registro | no |
| oso-macfarlane-1864 | omisión | MEDIA: MacFarlane era el recolector, y el blog sitúa la muerte en otro lugar | no |
| oso-macfarlane-1864 | ausencia | MEDIA: «nadie vio nada raro» excedía la fuente | no |
| oso-macfarlane-1864 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| marozi-1931 | clasificación | MEDIA: el resumen del estudio no aclara si la muestra es de la piel o del cráneo | no |
| marozi-1931 | omisión | MEDIA: faltaban el tamaño y la melena de los leones de Foran, y que «marozi» es una palabra kikuyu para «león» | no |
| marozi-1931 | atribución | BAJA: el estudio es genético; no consta que sea del genoma entero | no |
| marozi-1931 | visual | BAJA: la foto del zoológico de Berlín se publicó en 1908 y solo da contexto | no |
| marozi-1931 | lectura | El lector ciego no corrió (sin credencial en la nube, 24 dic 2026); el orquestador releyó la prosa, sin hallazgos de comprensión | no |
| davis-monthan-b36-1952 | omisión | MEDIA: la partida de los objetos difiere entre el informe de 1952 (uno gira y se detiene) y el relato de 1966; Hynek creía conservada solo una parte del informe | no |
| davis-monthan-b36-1952 | cifra/hora | BAJA: el relato de 1966 sitúa el suceso en las horas previas al mediodía, no a una hora fija; fechas de las búsquedas de McDonald | no |
| davis-monthan-b36-1952 | léxico/voz | BAJA: «a very mediocre memory» es memoria muy mediocre, no «mediocre» | no |
| davis-monthan-b36-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 25 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| lake-city-tennessee-1955 | clasificación | ALTA: la base proponía estelas iluminadas por el Sol, que ninguna fuente sostiene; se retira y queda `sin_propuesta` | no |
| lake-city-tennessee-1955 | omisión | MEDIA: el informe da alturas de 45° y 60°, juzga improbables estrellas y planetas, y la duración del capitán difiere entre teletipo (5–6 min) e informe (10 min) | no |
| lake-city-tennessee-1955 | atribución | MEDIA: el civil de Alexandria vio dos objetos parecidos, no consta que fueran los mismos | no |
| lake-city-tennessee-1955 | cifra/hora | BAJA: Oak Ridge queda a unos 23 km de la estación | no |
| lake-city-tennessee-1955 | visual | MEDIA: la p. 14 del extracto alojado dejaba leer el empleo del testigo civil; tapado | no |
| lake-city-tennessee-1955 | lectura | El lector ciego no corrió (sin credencial en la nube, 25 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| wayne-city-illinois-1963 | atribución | ALTA: el informe dice «corresponding time» y que la Luna y Júpiter estaban donde el joven vio la luz; la ficha decía que el equipo los encontró al repetir la ruta | no |
| wayne-city-illinois-1963 | omisión | ALTA: la hoja de viaje y la Luna baja de los días 9 y 10 limitan lo que el equipo pudo comprobar | no |
| wayne-city-illinois-1963 | cifra/hora | MEDIA: el equipo llegó en la madrugada del sábado 10; la primera luz queda a unos 50° de la Luna | no |
| wayne-city-illinois-1963 | atribución | MEDIA: según el informe, ella nunca vio el objeto como él lo describía | no |
| wayne-city-illinois-1963 | lectura | El lector ciego no corrió (sin credencial en la nube, 25 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| vins-sur-caramy-1957 | atribución | MEDIA: solo las dos mujeres se escondieron; la carta a Ohio del 25 de abril la firman Guieu y el director de Ouranos | no |
| vins-sur-caramy-1957 | omisión | MEDIA: el contraespionaje desmintió a Guieu el 17 de abril que interviniera; no figuran en el legajo los informes de la gendarmería | no |
| vins-sur-caramy-1957 | cifra/hora | BAJA: páginas del extracto y fecha de la respuesta de 1964 | no |
| vins-sur-caramy-1957 | lectura | El lector ciego no corrió (sin credencial en la nube, 25 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| bornholm-radar-1956 | cifra/hora | MEDIA: la nota a mano pone 21:10 donde el tercer aviso aclara que eran las 20:50; a las 21:10 cambiaron de rumbo | no |
| bornholm-radar-1956 | omisión | MEDIA: la sección de misiles no los excluye, solo dice que no encajan con las pruebas estadounidenses | no |
| bornholm-radar-1956 | clasificación | MEDIA: `adversaria` alta para una hipótesis que ninguna fuente propone: 0,12→0,06, a `mundano_natural` 0,78; probability sin cambio | no |
| bornholm-radar-1956 | visual | BAJA: la p. 10 del extracto es la respuesta, no la consulta | no |
| bornholm-radar-1956 | lectura | El lector ciego no corrió (sin credencial en la nube, 25 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| marville-radar-1966 | omisión | ALTA: la señal apareció 55° a estribor (p. 23); en línea recta y con el rumbo anotado habría pasado a unos 37 km del caza, no por debajo | no |
| marville-radar-1966 | omisión | BAJA: hojas de otros casos (globo del CNES, Cascade) dentro del mismo expediente, fuera del extracto | no |
| marville-radar-1966 | lectura | El lector ciego no corrió (sin credencial en la nube, 25 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| challenger-megalodon-1875 | atribución | MEDIA: la intención de Tschernezky y la cifra de 24.267 años son de Greenfield; el museo de Londres no da motivos; los dientes recientes son de California y Baja California | no |
| challenger-megalodon-1875 | cifra/hora | BAJA: la estación 285 es ocho días posterior; hubo dientes también en el Atlántico | no |
| challenger-megalodon-1875 | lectura | El lector ciego no corrió (sin credencial en la nube, 25 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| picamaderos-arkansas-2004 | atribución | MEDIA: Collinson llama «best evidence» al blanco del lomo; «lo contó en internet» no tenía fuente: añadida la de Gallagher en Audubon | no |
| picamaderos-arkansas-2004 | omisión | MEDIA: el plan de 2010 señala la confusión con la especie común como alternativa más probable | no |
| picamaderos-arkansas-2004 | cifra/hora | BAJA: aleteos por segundo del video y de las filmaciones de Ohio | no |
| picamaderos-arkansas-2004 | lugar | BAJA: longitud corregida a -91,24 | no |
| picamaderos-arkansas-2004 | lectura | El lector ciego no corrió (sin credencial en la nube, 25 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| ape-canyon-1924 | clasificación | ALTA: la clase cubre las piedras y las huellas, no los animales vistos de día; en Kelso se creía sinceros a los mineros | no |
| ape-canyon-1924 | atribución | MEDIA: qué dijo Welch y qué dijo Huffman | no |
| ape-canyon-1924 | omisión | MEDIA: el espíritu guía del folleto de 1967, las fotos del 19 de julio y la publicación de Patterson en 1966 | no |
| ape-canyon-1924 | cifra/hora | BAJA: fecha de la noticia de los chicos del campamento (21 de julio) | no |
| ape-canyon-1924 | lectura | El lector ciego no corrió (sin credencial en la nube, 25 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| pauline-serpiente-marina-1875 | cifra/hora | ALTA: la declaración de 1877 dice «several feet» el día 13, no 40 pies | no |
| pauline-serpiente-marina-1875 | atribución | ALTA: una explicación natural en la Illustrirte Zeitung de 1877 es anterior a la de Lee | no |
| pauline-serpiente-marina-1875 | clasificación | MEDIA: Paxton no da ninguna causa por probada y dice que la forma encajaría mejor con una serpiente o anguila | no |
| pauline-serpiente-marina-1875 | omisión | MEDIA: la versión del segundo oficial Landells (cuatro o cinco ballenas) y las dudas de Lee sobre la altura | no |
| pauline-serpiente-marina-1875 | ausencia | BAJA: «pocos relatos tienen tantos firmantes» sin fuente; se quita | no |
| pauline-serpiente-marina-1875 | lectura | El lector ciego no corrió (sin credencial en la nube, 25 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| kirksville-radar-1952 | omisión | ALTA: el operador del tercer objeto dijo que la otra unidad, «Reject», no lo seguía | no |
| kirksville-radar-1952 | ausencia | MEDIA: «nadie vio nada» pasa a «no consta que nadie lo viera» | no |
| kirksville-radar-1952 | cifra/hora | MEDIA: la velocidad en nudos es del informe, no de los operadores; una o dos señales el 23 de junio | no |
| kirksville-radar-1952 | cifra/hora | BAJA: rumbos distintos del quinto objeto en el mensaje y en el informe | no |
| kirksville-radar-1952 | lectura | El lector ciego no corrió (sin credencial en la nube, 26 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| dillon-montana-1949 | cifra/hora | ALTA: el viento en Dillon era del sureste, no del suroeste (flecha del parte) | no |
| dillon-montana-1949 | omisión | MEDIA: el mapa del informe sitúa el aeropuerto a unas cuatro millas | no |
| dillon-montana-1949 | cifra/hora | BAJA: dos fechas para el aviso inicial, 6 y 7 de abril | no |
| dillon-montana-1949 | lectura | El lector ciego no corrió (sin credencial en la nube, 26 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| mckinney-texas-1956 | omisión | MEDIA: los vientos hacia McKinney son los de 30.000 a 50.000 pies; más arriba podían ir al revés | no |
| mckinney-texas-1956 | omisión | MEDIA: el observador creía que el objeto estaba al menos a 100 millas de altura | no |
| mckinney-texas-1956 | cifra/hora | MEDIA: la separación de 7 grados con Venus no cuadra con las posiciones que dio; puesta del Sol a las 18:49 | no |
| mckinney-texas-1956 | atribución | MEDIA: el dibujo es una copia hecha por el observador | no |
| mckinney-texas-1956 | lectura | El lector ciego no corrió (sin credencial en la nube, 26 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| hawai-reentrada-1966 | ausencia | MEDIA: la función del Longview y la unidad del teniente coronel no tenían fuente; se añaden dos | no |
| hawai-reentrada-1966 | lectura | El lector ciego no corrió (sin credencial en la nube, 26 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| gaylesville-alabama-1966 | omisión | ALTA: el viento de superficie en Rome a la hora del suceso soplaba al este-sureste, contra la hipótesis de globos que la ficha sugería | no |
| gaylesville-alabama-1966 | atribución | MEDIA: el cielo sin nubes es lo que contó el testigo; Rome anota tres octavos | no |
| gaylesville-alabama-1966 | lectura | El lector ciego no corrió (sin credencial en la nube, 26 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| bunker-hill-base-1959 | cifra/hora | ALTA: la hora y la distancia de la nota a mano admiten dos lecturas (12:00 o 17:00; 20 o 70 millas) | no |
| bunker-hill-base-1959 | léxico/voz | BAJA: «no tuvo dudas» y «se buscó a medias» iban más allá del expediente | no |
| bunker-hill-base-1959 | lectura | El lector ciego no corrió (sin credencial en la nube, 26 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| kellas-gato-negro-1984 | atribución | MEDIA: el «les daba la razón» de Shuker era sobre los avisos, no sobre los guardas | no |
| kellas-gato-negro-1984 | omisión | MEDIA: Frank Turk coincidió con el museo en el gato montés negro | no |
| kellas-gato-negro-1984 | atribución | MEDIA: se quita un manual consultado solo en fragmentos de búsqueda | no |
| kellas-gato-negro-1984 | lectura | El lector ciego no corrió (sin credencial en la nube, 26 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| kongamato-melland-1923 | atribución | MEDIA: la duda de los informantes abarca la piel y los dientes; Pitman se conoce por un blog | no |
| kongamato-melland-1923 | omisión | MEDIA: Melland no aplicó al kongamato la objeción de las huellas; el avistamiento de Brown de 1956 | no |
| kongamato-melland-1923 | cifra/hora | MEDIA: coordenadas del pantano de Jiundu | no |
| kongamato-melland-1923 | lectura | El lector ciego no corrió (sin credencial en la nube, 26 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| van-meter-visitante-1903 | atribución | ALTA: la carta de 1903 se conoce por lo que cita Smith, y decía «parece que» el diario la fabricó | no |
| van-meter-visitante-1903 | omisión | MEDIA: el diario llamó a la central para preguntar por el supuesto autor | no |
| van-meter-visitante-1903 | atribución | MEDIA: la razón de los autores del libro la da Smith, no el libro | no |
| van-meter-visitante-1903 | lectura | El lector ciego no corrió (sin credencial en la nube, 26 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| bear-lake-monstruo-1868 | omisión | ALTA: el diario descartó la ilusión óptica y creyó que los testigos vieron «algo notable» | no |
| bear-lake-monstruo-1868 | atribución | ALTA: la confesión se conoce de segunda mano, por el biógrafo de Rich | no |
| bear-lake-monstruo-1868 | clasificación | MEDIA: la carta no «hizo ver cosas»: había avistamientos contados antes | no |
| bear-lake-monstruo-1868 | cifra/hora | MEDIA: la velocidad de locomotora era del primer animal; 35 yardas, no 35 metros | no |
| bear-lake-monstruo-1868 | lectura | El lector ciego no corrió (sin credencial en la nube, 26 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| lehi-pat-roach-1973 | atribución | ALTA: lo de la madre en la mesa salió en una sesión conjunta, después de que ella hablara del hombre | no |
| lehi-pat-roach-1973 | omisión | ALTA: Roach ya decía en la primera sesión que la habían examinado, antes de la charla sobre Betty Hill | no |
| lehi-pat-roach-1973 | omisión | MEDIA: las fuentes difieren en si llamó Roach o los vecinos, y otros habían visto al merodeador | no |
| lehi-pat-roach-1973 | cifra/hora | MEDIA: el orden de los dibujos y su nivel de detalle estaban mal | no |
| lehi-pat-roach-1973 | omisión | MEDIA: Roach dijo que sus hijos le habían descrito a los seres antes | no |
| lehi-pat-roach-1973 | atribución | MEDIA: Eghigian solo aclara que no la acusa de mentir; el jefe de policía era de una localidad cercana | no |
| lehi-pat-roach-1973 | ausencia | BAJA: Randle no entrevistó a los dos niños; no consta que nadie lo hiciera | no |
| lehi-pat-roach-1973 | lectura | El lector ciego no corrió (sin credencial en la nube, 26 dic 2026); el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| blemios-ewaipanoma-1595 | atribución | MEDIA: De Laet da lo de las cabezas hundidas como algo que se cuenta («tradunt»), no como descripción propia | no |
| blemios-ewaipanoma-1595 | omisión | MEDIA: la descripción para buscadores daba por hecho que la idea venía de Plinio; Humboldt no cree necesaria esa transmisión | no |
| blemios-ewaipanoma-1595 | omisión | MEDIA: Hulsius duda del relato y a continuación lo defiende; y los mapas de Hondius son anteriores, no posteriores | no |
| blemios-ewaipanoma-1595 | atribución | MEDIA: el parecido de la lámina de 1599 es con los mapas de Hondius, no solo con el texto de Raleigh | no |
| blemios-ewaipanoma-1595 | omisión | MEDIA: «dijo solo que lo conocía Mucheron» omitía que Raleigh lo llama hombre muy honrado y que Mucheron también lo oyó | no |
| blemios-ewaipanoma-1595 | cifra/hora | MEDIA: «ese mismo año» se leía como 1595; el viaje de Keymis es de 1596 y ya iban por el Orinoco | no |
| blemios-ewaipanoma-1595 | ausencia | BAJA: «ningún inglés vio al prisionero» y «nadie presentó un cuerpo» no tenían fuente | no |
| blemios-ewaipanoma-1595 | cifra/hora | BAJA: «muchos cientos» y también de pueblos vecinos | no |
| blemios-ewaipanoma-1595 | léxico/voz | BAJA: referente ambiguo en «otras de sus noticias» | no |
| blemios-ewaipanoma-1595 | atribución | BAJA: Raleigh no dice que el hijo de Topiawari le hablara por intérprete | no |
| blemios-ewaipanoma-1595 | omisión | BAJA: a la versión en español le faltaba «entre los hombros» | no |
| blemios-ewaipanoma-1595 | lectura | El lector ciego no corrió; el orquestador releyó la prosa en los dos idiomas, sin hallazgos de comprensión | no |
| asuncion-1948 | omisión | ALTA: omisión. asuncion119.pdf, p. 5 (incidente 133): «The green tails are also not characteristic of typical meteors, but would fit into a description of rockets or flares.» | no |
| asuncion-1948 | omisión | ALTA: omisión / G. asuncion119.pdf, p. 3: «Some of the persons interviewed believed the object was a meteor while others thought it was a machine»; p. 5: «The green tails are also not characteristic of typical meteors»; p. 2, b: «on approx | no |
| rio-paraguay-1846 | cifra/hora | ALTA: cifra / B omisión. Revista IHGB 25, p. 186: «tão sómente a 59 leguas de distancia da Assumpção»; Leverger, Roteiro, mismo tomo, p. 213 (lev.pdf, p. 37): «As leguas são de tres milhas; as milhas, de sessenta no gráo» (59 × 5,556 = 328 km) | no |
| asuncion-1948 | cifra/hora | MEDIA: fecha. asuncion119.pdf, p. 2, b: «on approximately the same date at 0700 hours» | no |
| asuncion-1948 | atribución | MEDIA: atribución. asuncion119.pdf, p. 9: «The speed and color concur in this. The fact that the object was seen over so wide an area implies that the observer who stated that it was only 1000 feet away was in error in his estimate.» | no |
| asuncion-1948 | atribución | MEDIA: afirmación sin fuente. asuncion119.pdf, p. 16: «MA Paraguay R-189-47» y p. 2: «In the case of the flying saucer reported in the latter report» (el mismo agregado ya había informado de otro platillo en 1947); ninguna fuente de la ficha sostiene | no |
| rio-paraguay-1846 | omisión | MEDIA: omisión. Revista IHGB 25, p. 185: «A faxa grande inclinou-se para N. até ficar quasi horisontal, mas o zigzag sempre conservou a mesma direcção.» | no |
| rio-paraguay-1846 | ausencia | MEDIA: ausencia / B. Maidana, p. 42: «se podría argüir un bólido […] pero la duración del fenómeno, no hace más que poner en seria duda esta afirmación»; Pitaluga, pp. 34–36 | no |
| luque-lap-1991 | omisión | MEDIA: omisión. Informe DGAC (Maidana, p. 231): «confirmó que a su derecha tenía un objeto con luces de navegación que le venía escoltando desde San Pedro aproximadamente» | no |
| luque-lap-1991 | ausencia | MEDIA: ausencia. Búsqueda de «Venus» en MUFON 310, pp. 8–10, y Maidana, pp. 221–233: sin menciones. El artículo de Ramírez en la Revista UFO (oct 1993), citado por Maidana, p. 222, no se consultó: «ninguna investigación publicada» no est | no |
| luque-lap-1991 | omisión | MEDIA: omisión. MUFON 310, p. 9: «I immediately saw the luminous object flying next to Escobar's plane»; «the object remained motionless over the field at a distance of 600 meters, which was confirmed by the reading of the radar» | no |
| luque-lap-1991 | cifra/hora | MEDIA: hora. MUFON 310, p. 9: «Cesar Escobar made his approach to the airport at 1922 hours»; «After the 2PTGU landed […] I watched the object for about 4 or 5 minutes»; informe: «hasta las 2320 UTC» | no |
| luque-lap-1991 | omisión | MEDIA: omisión. MUFON 310, p. 8: «the pattern on the radar scope screens at the airport clearly depicted the object that the crew of the LAP airliner had reported visually»; informe, 2245 UTC: «no poseer ningún tráfico reportado en esa  | no |
| luque-lap-1991 | atribución | MEDIA: atribución. Maidana, p. 228: quien cuenta los colores es Gavigán («eso fue una conversación posterior […] No había amarillo, ni había blanco, según lo que él comento»); MUFON 310, p. 9: «a strong, bluish white light» | no |
| luque-lap-1991 | omisión | MEDIA: omisión. MUFON 310, p. 10: «The investigator obtained a copy of the official report […] from the Ministerio De Defensa Nacional […] signed by Carlos Fireira C.» | no |
| asuncion-1948 | ausencia | BAJA: ausencia. Maidana, p. 47: cita otra pieza de La Tribuna del «25 de febrero de 1948»; asuncion119.pdf, p. 11: «Statements were obtained from a local newspaper» | no |
| rio-paraguay-1846 | léxico/voz | BAJA: fidelidad. Revista IHGB 25, p. 185: «A direcção fazia com o horisonte angulos de, aproximadamente, 75° e 105°» (no dice si bajaba) | no |
| rio-paraguay-1846 | atribución | BAJA: Revista IHGB 25, pp. 185–186: «Estando de volta á cidade d’Assumpção conversei com o ministro do Brasil» (conversó; no dice que lo buscara) | no |
| rio-paraguay-1846 | léxico/voz | BAJA: inglés. Revista IHGB 25, p. 177: «capitão de fragata da armada nacional e imperial» (Commander, como ya dice whatHappened_en) | no |
| rio-paraguay-1846 | léxico/voz | BAJA: paridad. Paridad con el título español («…y su estela») | no |
| rio-paraguay-1846 | léxico/voz | BAJA: forma. Cálculo hecho con los dos rumbos: también cabe un error en la distancia, así que las dos opciones no son las únicas | no |
| luque-lap-1991 | léxico/voz | BAJA: traducción. MUFON 310, p. 10: «the recorded reports of flight 702 had been destroyed according to company internal rules […] retention of flight records» | no |
| luque-lap-1991 | léxico/voz | BAJA: forma, sin fuente. Comparación regional sin fuente; /redaccion §7 (rankings) | no |
| luque-lap-1991 | omisión | BAJA: Informe: «permaneció estática en la vertical de la cabecera de pista 20 hasta las 2320 UTC» | no |
| santo-domingo-los-rios-1978 | ausencia | ALTA: ausencia falsa: hay otro investigador, Robiou. apro.txt, APRO Bulletin 30-1, p. 6, referencia 11: «Investigation by Leonte Objio and other members of the CEDIOVNI group, and by Sebastian Robiou… Robiou, op. cit., pp. 459-461» | no |
| guayas-puna-1952 | atribución | MEDIA: atribución (cuerpo del capitán). ph-4.jpg (informe, p. 2 de 2): «Capt. [tachado] called my attention…»; firma «M/Sgt., USAF / Mission / Ecuador». ph-2.jpg (5): «WITNESSES CAPT [tachado] AND M SGT [tachado]». Ninguna hoja dice a qué cuerpo pertenece el c | no |
| guayas-puna-1952 | atribución | MEDIA: atribución (fiabilidad). ph-3.jpg (resumen firmado por Baisley): «M/Sgt [tachado] is considered to be reliable» (solo el sargento). La fiabilidad de los dos es del mensaje del Mando Aéreo del Caribe, ph-2.jpg (5): «UNUSUALLY RELIABLE» | no |
| guayas-puna-1952 | atribución | MEDIA: mezcla de mensaje y relato en el resumen. ph-4.jpg: «After about 5 seconds one of the objects dived down to the west… I lost sight of the other two. Within another 5 seconds the one I was watching was out of sight». Que se separaran los tres lo dice solo el mens | no |
| guayas-puna-1952 | omisión | MEDIA: omisión (viento, meteorología). ph-2.jpg (6): «SURFACE WINDS TO SE OF APPROX 10 MPH»; (7): «NO KNOWN METEOROLOGICAL ACTIVITY OR CONDITION WHICH MIGHT ACCOUNT FOR SIGHTING»; ph-1.jpg: «LAST OBJECT VISIBLE TO NW UNTIL OUT OF SIGHT»; ph-3.jpg: «No known m | no |
| guayas-puna-1952 | omisión | MEDIA: omisión (columna de evaluación en blanco). i52.pdf p. 28, fila del 3 de agosto: «Puna Island, Ecuador (CARD MISSING)» con la columna EVALUATION en blanco; en la misma hoja «Hampton, Virginia (CARD MISSING)… Aircraft» y «Kirtland AFB, New Mexico (CARD MISSING)… As | no |
| santo-domingo-los-rios-1978 | omisión | MEDIA: fuente no citada (libro de 1979). apro.txt, APRO Bulletin 30-1, p. 6, referencia 11: «Investigation by Leonte Objio and other members of the CEDIOVNI group, and by Sebastian Robiou… Robiou, op. cit., pp. 459-461». gross.txt, l. 187: «Manifiesto OVNI de P | no |
| santo-domingo-los-rios-1978 | ausencia | MEDIA: ausencia que abarca una fuente sin leer. apro.txt, APRO Bulletin 30-1, p. 6, referencia 11: «Investigation by Leonte Objio and other members of the CEDIOVNI group, and by Sebastian Robiou… Robiou, op. cit., pp. 459-461»: el libro de Robiou trata el caso y no se | no |
| santo-domingo-los-rios-1978 | cifra/hora | MEDIA: secuencia y recuento del resumen. Stendek 38, p. 20, col. 2: «de pronto las luces comenzaron a bajar de voltaje hasta apagarse. La niña salió al balcón y las tres pudieron observar una luz muy brillante» (apagón antes de la luz); y luego «todo queda en t | no |
| santo-domingo-los-rios-1978 | ausencia | MEDIA: el artículo sí da un alcance del corte. Stendek 38, p. 21, conclusión 4: «El OVNI afectó todo el sistema electrico de la zona»: sí da un alcance, aunque vago | no |
| santo-domingo-los-rios-1978 | cifra/hora | MEDIA: «unos segundos» no está en ninguna fuente. Stendek 38, p. 20, col. 2: no da duración para la visión a la luz de los faros; tampoco APRO p. 6 ni IUR 4-2 p. 2. «Unos segundos» no sale de ninguna fuente | no |
| santo-domingo-los-rios-1978 | omisión | MEDIA: divergencias entre fuentes omitidas. apro.txt, p. 6, caso 11: «The electricity failed when they saw two lights come out from behind the hill»; «Others also reported seeing unusual lights, and a neighbor heard the sounds». IUR 4-2, p. 2: «some confirmed seei | no |
| guayas-puna-1952 | atribución | BAJA: velocidad de los tres, no del central. ph-1.jpg (1): «SPEED: FROM STATIONARY TO ESTIMATED 1,000 MPH», dato de los tres objetos, antes de describir las maniobras | no |
| guayas-puna-1952 | léxico/voz | BAJA: paridad; el informe tiene dos hojas. ph-4.jpg: «PAGE 2 OF 2 PAGES» (el informe tiene dos hojas); ph-3.jpg: «Sketch (6 copies)». El inglés ya dice «cover sheet» | no |
| guayas-puna-1952 | cifra/hora | BAJA: recuadro a mano, no sello. ph-3.jpg: «3 June 52» escrito a mano dentro de un recuadro, no es un sello | no |
| guayas-puna-1952 | ausencia | BAJA: «no known air traffic» no descarta. ph-2.jpg (10): «NO KNOWN AIR TRAFFIC IN AREA OF LOCATION» (no consta tráfico; no descarta aviones) | no |
| guayas-puna-1952 | ausencia | BAJA: ausencias absolutas. Ausencia sin fuente que la sostenga: las cinco hojas (ph-1 a ph-5) y el índice (p. 28) no traen respuesta, y falta la tarjeta; solo cabe la forma impersonal | no |
| santo-domingo-los-rios-1978 | ausencia | BAJA: «primera versión que se conoce». gross.txt, l. 120: fuentes «UFO Newspaper Clipping Service, January 1979, p. 11; Leonte Objio, APRO Bulletin»: hay citado un recorte anterior a agosto de 1979 (sin ver; puede ser del caso inglés de la misma entrada) | no |
| santo-domingo-los-rios-1978 | cifra/hora | BAJA: páginas. Stendek 38, p. 19: nota 2 «Los nombres de los testigos son supuestos» y conclusión 6 (octubre a diciembre) | no |
| santo-domingo-los-rios-1978 | atribución | BAJA: inferencia del redactor. Stendek 38, pp. 20–21: las cinco miran desde la misma habitación; el texto no dice que hablaran entre ellas | no |
| luque-lap-1991 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| asuncion-1948 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| rio-paraguay-1846 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| guayas-puna-1952 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| santo-domingo-los-rios-1978 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| asuncion-1948 | clasificación | MEDIA: el verificador halló alto el reparto a la causa ordinaria (0,94 → 0,88 e indet 0,09); contrastado y aplicado | no |
| rio-paraguay-1846 | clasificación | MEDIA: el verificador halló alto el reparto a la causa ordinaria (0,93 → 0,86 e indet 0,13); contrastado y aplicado | no |
| hollywood-luz-roja-1960 | cifra | ALTA: el viento del viernes que coincide con el rumbo de la luz solo aparece desde 2.000 pies, y la luz se veía muy baja; se corrigieron la prosa y dos evidencias | no |
| hollywood-luz-roja-1960 | cifra | MEDIA: el informe usa dos argumentos (fue contra el viento y se quedó quieta en él); la ficha solo rebatía el primero sin decirlo | no |
| hollywood-luz-roja-1960 | omisión | MEDIA: el Examiner recoge que los globos llevan luz de baterías y duran cerca de una hora | no |
| hollywood-luz-roja-1960 | omisión | MEDIA: el cálculo de NICAP atribuye 70 pies al tubo de Sherman a partir de un tamaño estimado contra una regla | no |
| hollywood-luz-roja-1960 | omisión | MEDIA: un testigo vio una «gran brasa» de la que parecían caer pedazos | no |
| hollywood-luz-roja-1960 | omisión | MEDIA: las empresas privadas consultadas no soltaban globos desde meses antes | no |
| hollywood-luz-roja-1960 | atribución | BAJA: el registro como globo de la policía fue extraoficial | no |
| hollywood-luz-roja-1960 | cifra | BAJA: el rango de tamaño calculado no salía de las distancias del informe | no |
| hollywood-luz-roja-1960 | cifra | BAJA: solo el viento bajo del sábado encaja con el rumbo | no |
| hollywood-luz-roja-1960 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| oak-ridge-k25-1951 | atribución | MEDIA: el informe sugiere que el guardia vio algo y se equivocó en recorrido y velocidad, no que no viera nada | no |
| oak-ridge-k25-1951 | omisión | BAJA: el informe habla además de cuatro periodos de observación | no |
| oak-ridge-k25-1951 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| pope-fort-bragg-1950 | fecha | MEDIA: el día de la carta está corregido a mano y puede ser 16 o 18 | no |
| pope-fort-bragg-1950 | atribución | BAJA: la ficha da Chapel Hill como lugar supuesto | no |
| pope-fort-bragg-1950 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| kyushu-t33-1960 | cifra | MEDIA: la hora y la altura a las que el Echo 1 entra en sombra (unos 15 grados, entre 09:46:40 y 09:47:40 GMT) | no |
| kyushu-t33-1960 | omisión | MEDIA: en Miyako-jima la primera noche no cuadra con el Echo, según nuestra propia ficha | no |
| kyushu-t33-1960 | omisión | BAJA: la tarjeta menciona el globo solo porque se conocían lanzamientos al nordeste de Japón | no |
| kyushu-t33-1960 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| libreville-c124-1960 | atribución | MEDIA: la duración de la estela no estaba en la fuente citada; se apoyó en la Sociedad Americana de Meteoros | no |
| libreville-c124-1960 | omisión | MEDIA: el tamaño de una pelota de voleibol daría unos 40 km a la distancia del informe y no puede tomarse al pie de la letra | no |
| libreville-c124-1960 | omisión | BAJA: había cirros por encima del avión | no |
| libreville-c124-1960 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| thetis-mar-arabigo-1963 | atribución | MEDIA: por qué no se resolvió en 1963 es una sospecha de Printy, no un hecho | no |
| thetis-mar-arabigo-1963 | fuente | MEDIA: el Agena está en el catálogo auxiliar del GCAT, no en el principal | no |
| thetis-mar-arabigo-1963 | omisión | BAJA: Molczan no sabía si este Agena llevaba el sistema para expulsar combustible | no |
| thetis-mar-arabigo-1963 | atribución | BAJA: el efecto del error de posición se afirmaba con más fuerza que en la fuente | no |
| thetis-mar-arabigo-1963 | atribución | BAJA: la carta no dice que los marinos conocieran bien el Echo | no |
| thetis-mar-arabigo-1963 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| tilacino-naarding-1982 | omisión | MEDIA: Naarding volvió semanas a la zona sin ver rastro | no |
| tilacino-naarding-1982 | atribución | MEDIA: el artículo es de Mooney en la revista del Museo Australiano, no una publicación del Servicio | no |
| tilacino-naarding-1982 | omisión | MEDIA: no se registró ningún rastro con un paso comparable al del tilacino | no |
| tilacino-naarding-1982 | omisión | MEDIA: Archer sostuvo que una población viva se encontraría sin cesar en los bordes de la zona ovejera | no |
| tilacino-naarding-1982 | ausencia | BAJA: afirmación absoluta sobre qué pudo ver Naarding | no |
| tilacino-naarding-1982 | ausencia | BAJA: hubo pelo y huellas dudosas; se escribió que ninguna lo confirma | no |
| tilacino-naarding-1982 | traducción | BAJA: «vital conclusion» es importante, no vital | no |
| tilacino-naarding-1982 | léxico/voz | BAJA: el título lo llamaba de otro modo que la prosa; es biólogo | no |
| tilacino-naarding-1982 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| tiburon-boquiancho-1976 | omisión | ALTA: el tiburón de 1966 frente a Los Ángeles ya estaba identificado como dormilón en la misma página citada | no |
| tiburon-boquiancho-1976 | ausencia | MEDIA: hay un testimonio de oídas sobre capturas anteriores; se escribió «ningún relato confirmado» | no |
| tiburon-boquiancho-1976 | atribución | BAJA: que nadara hondo ayuda a entender por qué pasó inadvertido; ninguna fuente lo da por causa | no |
| tiburon-boquiancho-1976 | cifra | BAJA: las profundidades del tiburón cigarro valen para el oeste de Oahu | no |
| tiburon-boquiancho-1976 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| hombre-lagarto-scape-ore-1988 | visual | MEDIA: la huella dibujada no seguía el esquema que publicó The State; se rehízo | no |
| hombre-lagarto-scape-ore-1988 | fuente | MEDIA: el artículo del coronel es del Charlotte Observer del 3 de septiembre | no |
| hombre-lagarto-scape-ore-1988 | omisión | MEDIA: Davis pensó primero en alguien disfrazado, y años después habló de barro | no |
| hombre-lagarto-scape-ore-1988 | omisión | BAJA: Holloman lo vio el otoño anterior y Truesdale se inclinaba a creer al coronel | no |
| hombre-lagarto-scape-ore-1988 | cifra | BAJA: fueron las presentaciones públicas las que lo obligaron a dejar el empleo | no |
| hombre-lagarto-scape-ore-1988 | cifra | BAJA: «hasta» 65 km/h | no |
| hombre-lagarto-scape-ore-1988 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| fouke-monstruo-1971 | omisión | MEDIA: los investigadores no hallaron sangre, según la Gazette de 2001 | no |
| fouke-monstruo-1971 | omisión | MEDIA: Greer tenía por fiables a los testigos y creía que habían visto algo | no |
| fouke-monstruo-1971 | atribución | MEDIA: la figura de la carretera la describió el matrimonio; la acompañante vio solo una sombra | no |
| fouke-monstruo-1971 | visual | BAJA: la imagen es la nota recortada, no la portada entera | no |
| fouke-monstruo-1971 | atribución | BAJA: el alguacil registró la propiedad, no la casa | no |
| fouke-monstruo-1971 | cifra | BAJA: la altura era la del ser agachado, de alrededor de un metro | no |
| fouke-monstruo-1971 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| stuttgart-arkansas-1950 | atribución | ALTA: el rango del interrogado es militar y su nombre está tachado; la ficha lo emparejaba con uno de los pilotos. Se escribió «uno de los dos aviadores» | no |
| stuttgart-arkansas-1950 | omisión | MEDIA: la Arkansas Gazette de 1955 dice que interrogaron a los dos; el expediente solo trae un interrogatorio | no |
| stuttgart-arkansas-1950 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| carson-sink-1952 | omisión | MEDIA: Ruppelt añade que la suma de hipótesis resulta poco probable y deja abierta una nave desconocida | no |
| carson-sink-1952 | cifra | BAJA: 400 a 800 yardas son 370 a 730 metros | no |
| carson-sink-1952 | visual | BAJA: la primera página del extracto está casi borrada y el rótulo apenas se lee | no |
| carson-sink-1952 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| albuquerque-sandia-1951 | omisión | MEDIA: Ruppelt cuenta otros pases de luces en Lubbock esa noche; se precisó «la primera observación» | no |
| albuquerque-sandia-1951 | omisión | MEDIA: Ruppelt sitúa un avión comercial y un B-25 en el aire; los papeles no mencionan el primero y tienen el segundo en tierra. La nota propuesta decía que no figuraba ninguno: la corrigió el orquestador | no |
| albuquerque-sandia-1951 | atribución | MEDIA: el patio y el anochecer ya estaban en los resúmenes oficiales de 1951, no solo en el libro | no |
| albuquerque-sandia-1951 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| canberra-black-mountain-1964 | cálculo | ALTA: el Echo 2 pasó a unos 60 grados de Antares, la estrella propuesta; pasó cerca de Enif, y se escribió como posibilidad | no |
| canberra-black-mountain-1964 | atribución | MEDIA: el tambaleo lo atribuyó la tarjeta a la atmósfera | no |
| canberra-black-mountain-1964 | omisión | BAJA: la esposa y un amigo vieron parte del suceso; la anotación del Echo 2 es a mano | no |
| canberra-black-mountain-1964 | léxico/voz | BAJA: vocabulario de España en una cita traducida | no |
| canberra-black-mountain-1964 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| rome-griffiss-1960 | omisión | MEDIA: la tarjeta da el rumbo oeste y a la vez el final en 150 grados | no |
| rome-griffiss-1960 | omisión | BAJA: la tarjeta añade que el objeto iba en la dirección equivocada para un satélite | no |
| rome-griffiss-1960 | omisión | BAJA: el mensaje menciona globos meteorológicos en Buffalo y Flint | no |
| rome-griffiss-1960 | cifra | BAJA: el mensaje cuenta siete observadores militares en un apartado y enumera seis en otro | no |
| rome-griffiss-1960 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| huacalera-jujuy-1957 | omisión | MEDIA: el analista pedía revisar las tablas de satélites antes de descartar el Sputnik | no |
| huacalera-jujuy-1957 | cifra | MEDIA: superar la primera magnitud no es superar a las estrellas más brillantes | no |
| huacalera-jujuy-1957 | atribución | BAJA: el texto es un extracto de la carta que cita el informe, no el informe | no |
| huacalera-jujuy-1957 | cifra/hora | BAJA: la hora GMT de la tarjeta equivale a una hora más tarde | no |
| huacalera-jujuy-1957 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| vaca-marina-steller-1962 | cifra | MEDIA: Stejneger interrogó a los vecinos en 1882; 1884 es la publicación | no |
| vaca-marina-steller-1962 | omisión | MEDIA: Heptner trata a los tres autores como testigos; el artículo solo habla de «varios observadores» | no |
| vaca-marina-steller-1962 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| loro-nocturno-1990 | ausencia | MEDIA: el lugar ya no es secreto; la frase pasó al momento del anuncio | no |
| loro-nocturno-1990 | privacidad | MEDIA: un detalle geográfico acercaba a la población viva; se quitó | no |
| loro-nocturno-1990 | cifra | MEDIA: fueron unos veinte avisos, no veinte aficionados | no |
| loro-nocturno-1990 | atribución | BAJA: las listas de aves amenazadas no eran oficiales ni de la época de Campbell | no |
| loro-nocturno-1990 | cifra | BAJA: las hormigas se comieron buena parte de la carne, no toda | no |
| loro-nocturno-1990 | omisión | MEDIA: la mala conducta de Young no quedó probada y él rechazó las conclusiones | no |
| loro-nocturno-1990 | traducción | BAJA: es el estado de Australia Meridional, no el sur del país | no |
| loro-nocturno-1990 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| busco-tortuga-1949 | atribución | ALTA: la conclusión de la tortuga común es de la autora de Smithsonian, no de Kingsbury | no |
| busco-tortuga-1949 | omisión | MEDIA: hubo un ejemplar de tortuga caimán en Indiana en 1991, quizá una mascota suelta | no |
| busco-tortuga-1949 | atribución | MEDIA: la nota de The Canyon News no lleva crédito de agencia | no |
| busco-tortuga-1949 | cifra | MEDIA: la tortuga de Rigsby salió de un zoológico de Arkansas y no era marina | no |
| busco-tortuga-1949 | licencia | BAJA: la falta de aviso de derechos se precisó en la nota del documento | no |
| busco-tortuga-1949 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| lake-worth-monstruo-1969 | omisión | ALTA: faltaba que la policía halló a unos jóvenes con un disfraz, según Marrs, y que él dio versiones distintas | no |
| lake-worth-monstruo-1969 | omisión | MEDIA: de aquel interrogatorio no salió nada oficial | no |
| lake-worth-monstruo-1969 | atribución | MEDIA: el gato montés suelto lo contó otro naturalista, no Naumer | no |
| lake-worth-monstruo-1969 | cifra | MEDIA: los relatos del otoño fueron más de dos | no |
| lake-worth-monstruo-1969 | cifra | MEDIA: los ayudantes del sheriff corrieron por el grito, antes de la rueda | no |
| lake-worth-monstruo-1969 | atribución | MEDIA: solo consta que Harris llegó tras oír la radio, no todos los testigos | no |
| lake-worth-monstruo-1969 | traducción | BAJA: el resumen en inglés negaba toda prueba, y existe la foto | no |
| lake-worth-monstruo-1969 | léxico/voz | BAJA: era un criadero de perros | no |
| lake-worth-monstruo-1969 | cifra | BAJA: la distancia de la rueda es «más de 500 pies» | no |
| lake-worth-monstruo-1969 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| edwards-askania-1957 | omisión | MEDIA: los rumbos del globo anotados por la base no cuadran con los vientos del mismo informe; con los vientos, el globo pasó casi sobre los operadores | no |
| edwards-askania-1957 | atribución | MEDIA: la llamada a la estación meteorológica la hizo la oficina de Gregory y la ficha oficial dice «globo confirmado» | no |
| edwards-askania-1957 | omisión | MEDIA: faltaban el mapa sin firma y el segundo globo, grande, de ese día | no |
| edwards-askania-1957 | omisión | BAJA: McDonald recoge que lo perdieron de vista a unas cinco millas; en 1957 escribieron 60 | no |
| edwards-askania-1957 | licencia | MEDIA: quedaban edades y localidad legibles bajo los tachones del extracto; se ampliaron | no |
| edwards-askania-1957 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| mountain-home-1949 | licencia | ALTA: una fuente enlazada daba el nombre del piloto, que pidió reserva; se cita sin enlace y se taparon oficio y aeródromo en el extracto | no |
| mountain-home-1949 | cifra | MEDIA: color y grosor (2 a 5 pies) según los informes | no |
| mountain-home-1949 | ausencia | MEDIA: «único testigo» se precisó con lo que dice McChord | no |
| mountain-home-1949 | omisión | BAJA: la nota sobre las bujías no lleva fecha | no |
| mountain-home-1949 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| eureka-las-vegas-1962 | cifra/hora | MEDIA: el mensaje del radar no aclara si las 19:35 son el inicio o el final | no |
| eureka-las-vegas-1962 | omisión | MEDIA: el portavoz de Nellis dijo a la prensa que un meteoro no se sigue por radar y aquello sí | no |
| eureka-las-vegas-1962 | omisión | MEDIA: la ficha oficial dice que el objeto llegó por Cuba y aterrizó cerca de Eureka | no |
| eureka-las-vegas-1962 | omisión | BAJA: en Eureka el estruendo se oyó enseguida, no a los minutos | no |
| eureka-las-vegas-1962 | atribución | BAJA: la «espada llameante» es del fotógrafo del Sun | no |
| eureka-las-vegas-1962 | léxico/voz | BAJA: el título en español se leía como un apagón general | no |
| eureka-las-vegas-1962 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| solway-firth-spaceman-1964 | atribución | MEDIA: el dictamen de la policía y de Kodak solo se conoce por Templeton | no |
| solway-firth-spaceman-1964 | léxico/voz | MEDIA: la nota de 1996 trata de otra película; ya no abre la ficha y su texto lo dice | no |
| solway-firth-spaceman-1964 | atribución | MEDIA: lo del 70 % del visor lo afirma Clarke | no |
| solway-firth-spaceman-1964 | omisión | MEDIA: Templeton contó que semanas antes había hecho un billete falso por diversión | no |
| solway-firth-spaceman-1964 | omisión | BAJA: en 1964 dijo que los visitantes no eran agentes; en 2001, que los envió el gobierno | no |
| solway-firth-spaceman-1964 | cifra/hora | BAJA: el día de la semana del 24 de mayo sale del calendario, no de Clarke | no |
| solway-firth-spaceman-1964 | atribución | BAJA: la BBC solo dice que se cree que la mujer de la otra foto es la esposa | no |
| solway-firth-spaceman-1964 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| tombaugh-las-cruces-1949 | atribución | ALTA: la opinión de Tombaugh cambió entre 1957 y 1962, y el classBasis mezclaba las dos cartas | no |
| tombaugh-las-cruces-1949 | atribución | MEDIA: el sondeo de El Paso se conoce por McDonald | no |
| tombaugh-las-cruces-1949 | omisión | MEDIA: anotó que no había luces cerca | no |
| tombaugh-las-cruces-1949 | ausencia | MEDIA: existieron notas de aquella noche, según Menzel; no se conocen | no |
| tombaugh-las-cruces-1949 | omisión | MEDIA: la carta de Menzel recuerda que Tombaugh había llegado a su misma conclusión | no |
| tombaugh-las-cruces-1949 | omisión | MEDIA: la copia del cuestionario procede de un foro que no da signatura | no |
| tombaugh-las-cruces-1949 | omisión | MEDIA: los dibujos atribuidos a su esposa muestran un contorno continuo | no |
| tombaugh-las-cruces-1949 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| pinecastle-ocala-1978 | cifra/hora | MEDIA: el nombre de Morgan salió en el diario el 18 de mayo, no a los dos días | no |
| pinecastle-ocala-1978 | omisión | MEDIA: con las horas de Hendry, ni Venus ni Júpiter seguían a la vista a las 23:30 | no |
| pinecastle-ocala-1978 | atribución | MEDIA: Hendry habló de un espejismo de la torre, no de un reflejo de radar | no |
| pinecastle-ocala-1978 | cifra/hora | MEDIA: el equipo fijó el objeto cuando casi se detuvo | no |
| pinecastle-ocala-1978 | omisión | MEDIA: el diario da al radar 15 o 20 minutos de uso y el mensaje, quizá una hora | no |
| pinecastle-ocala-1978 | ausencia | BAJA: las tres líneas son un extracto del registro de guardia | no |
| pinecastle-ocala-1978 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| moa-craigieburn-1993 | atribución | MEDIA: lo de los excrementos y las sendas lo dijo Dickison a la prensa | no |
| moa-craigieburn-1993 | atribución | MEDIA: McKerrow lo llama bromista; es una opinión, no un recuerdo del suceso | no |
| moa-craigieburn-1993 | léxico/voz | BAJA: la lámina de Rothschild es una reconstrucción | no |
| moa-craigieburn-1993 | cifra/hora | BAJA: el boletín lleva fecha de 1992 y se imprimió después | no |
| moa-craigieburn-1993 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| enfield-monstruo-1973 | atribución | MEDIA: el estudio dice «un animal», no «un animal corriente» | no |
| enfield-monstruo-1973 | omisión | MEDIA: algunos vecinos decían que McDaniel tenía demasiada imaginación | no |
| enfield-monstruo-1973 | omisión | MEDIA: Rainbow iba con otras tres personas y lo vieron mal, según Fate | no |
| enfield-monstruo-1973 | licencia | MEDIA: el artículo de Wikipedia nombra a un menor; se cita sin enlace | no |
| enfield-monstruo-1973 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| big-muddy-murphysboro-1973 | léxico/voz | MEDIA: el patrullero firma «Meyrl», no «Meryl» | no |
| big-muddy-murphysboro-1973 | omisión | MEDIA: en 1976 la idea del oso fue del denunciante y un niño habló de pelaje negro | no |
| big-muddy-murphysboro-1973 | omisión | MEDIA: en 1973 Nellis no supo explicar el miedo del perro; la idea del oso es de 2005 | no |
| big-muddy-murphysboro-1973 | cifra/hora | BAJA: «un año después» es la publicación en Fate, no las entrevistas | no |
| big-muddy-murphysboro-1973 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| dover-demon-1977 | omisión | ALTA: faltaba que padres y alumnos pensaron primero en una broma; un dato personal de un menor se dejó fuera a propósito | no |
| dover-demon-1977 | atribución | ALTA: para Dunning, que lo inventaran es la única explicación sin puntos débiles | no |
| dover-demon-1977 | atribución | MEDIA: solo el conductor conocía la historia antes; a su novia se la contó después | no |
| dover-demon-1977 | omisión | MEDIA: Webb veía grandes diferencias con el caso de Kentucky | no |
| dover-demon-1977 | cifra/hora | BAJA: la altura calculada fue de 3,5 a 4 pies | no |
| dover-demon-1977 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| eglin-2023 | omisión | MEDIA: faltaba el calor que el piloto creyó percibir y la lectura de los dos socios de la AARO | no |
| eglin-2023 | atribución | MEDIA: el pedido que menciona el video no entregado era general, no del 26 de enero | no |
| eglin-2023 | omisión | MEDIA: el fabricante dijo no haber perdido ningún globo | no |
| eglin-2023 | atribución | MEDIA: West supuso en abril que las imágenes eran fotos de una pantalla | no |
| eglin-2023 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| oregon-f15-2017 | cifra/hora | MEDIA: el archivo de radio está rotulado en hora universal; según él, el suceso fue al atardecer del día 24 | no |
| oregon-f15-2017 | omisión | MEDIA: la cinta se queda muda dos veces cuando preguntan por ayuda militar | no |
| oregon-f15-2017 | omisión | MEDIA: la gran velocidad inicial también sale de los controladores | no |
| oregon-f15-2017 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| sts75-tether-1996 | cifra/hora | ALTA: el extracto alojado traía la p. 5 del informe y la rotura está en la p. 6; se rehízo | no |
| sts75-tether-1996 | cifra/hora | MEDIA: la escena de los discos es posterior al punto más próximo | no |
| sts75-tether-1996 | omisión | MEDIA: el argumento de Zimmerman sobre discos delante y detrás del cable | no |
| sts75-tether-1996 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| stralsund-1665 | atribución | ALTA: el museo da tres explicaciones posibles, no una causa; el espejismo es la que desarrolla | no |
| stralsund-1665 | omisión | MEDIA: el impreso ya cuenta temblores de «los días siguientes» pese a su fecha | no |
| stralsund-1665 | atribución | MEDIA: la letra B del grabado es la llegada de las aves y la C, la masa | no |
| stralsund-1665 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| san-jose-valderas-1967 | atribución | MEDIA: en 1993 Jordán Peña confesó Ummo, pero no habló de las fotos; su versión no confirma a Poher por separado | no |
| san-jose-valderas-1967 | omisión | MEDIA: lo que contaron a Pueblo quienes llamaron | no |
| san-jose-valderas-1967 | atribución | MEDIA: los reparos de la Guardia Civil se reparten entre los negativos 19 y 12 | no |
| san-jose-valderas-1967 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| alto-nanay-pelacaras-2023 | clasificación | ALTA: el tier baja de A a B; los testigos no tienen documento de la época publicado | no |
| alto-nanay-pelacaras-2023 | ausencia | ALTA: una nota y dos enlaces exponían a una menor; se cita sin enlace | no |
| alto-nanay-pelacaras-2023 | atribución | MEDIA: quien habló de capuchas negras a la prefecta fue el apu | no |
| alto-nanay-pelacaras-2023 | omisión | MEDIA: no está claro si los dos ataques a menores son el mismo | no |
| alto-nanay-pelacaras-2023 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| hombre-mono-delhi-2001 | omisión | MEDIA: los veterinarios negaron que las marcas fueran de un animal | no |
| hombre-mono-delhi-2001 | atribución | MEDIA: lo de las heridas autoinfligidas es de fuentes policiales citadas por la prensa | no |
| hombre-mono-delhi-2001 | cifra/hora | MEDIA: la última llamada varía según la fuente (20 o 25 de mayo) | no |
| hombre-mono-delhi-2001 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| jackalope-shope-1933 | omisión | MEDIA: una explicación de 1855 por liebres disecadas con cuernos de corzo | no |
| jackalope-shope-1933 | ausencia | MEDIA: «no hay pruebas» de la relación pasó a «no se conocen» | no |
| jackalope-shope-1933 | cifra/hora | MEDIA: Ralph Herrick dio también 1932 y otras fuentes llegan a 1940 | no |
| jackalope-shope-1933 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| georgia-bigfoot-2008 | omisión | MEDIA: Kulls conducía el programa donde se anunció el hallazgo | no |
| georgia-bigfoot-2008 | cifra/hora | MEDIA: el examen del hielo empezó al día siguiente de la presentación | no |
| georgia-bigfoot-2008 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| loveland-frogman-1972 | omisión | MEDIA: Lotshaw añadió que una rana de tres pies no existe | no |
| loveland-frogman-1972 | omisión | MEDIA: la iguana también tiene lengua bífida, aunque solo se nota de cerca | no |
| loveland-frogman-1972 | atribución | MEDIA: la nota de 2001 atribuía mal lo que Mathews suponía sobre el final del animal | no |
| loveland-frogman-1972 | lectura | El lector ciego no corrió (no disponible en la nube); el orquestador releyó la prosa en los dos idiomas tras los parches | no |
| gemini11-proton3-1966 | atribución | ALTA: el resumen daba como lo más probable «otro satélite»; Oberg (1996) da 65 % al Proton 3 y 30 % a otro satélite | no |
| gemini11-proton3-1966 | cifra/hora | ALTA: «6.000 km» sale de una fórmula de Maccabee que omite cos(lat); con sus propias posiciones son unos 5.200 (recalculado por el orquestador) | no |
| gemini11-proton3-1966 | omisión | ALTA: en 1976 Oberg ya defendía el Proton 3; en 1996 volvió a esa idea, no cambió de opinión | no |
| gemini11-proton3-1966 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| apollo16-objeto-1972 | cifra/hora | MEDIA: la caminata empezó unas 18 horas después de la escena, no «un día después» (Nakamura, tabla 2) | no |
| apollo16-objeto-1972 | omisión | MEDIA: Oberg también creyó que era la Tierra y se retractó; Young apoyó la idea de una antena | no |
| apollo16-objeto-1972 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| mochila-propulsora-los-angeles-2020 | atribución | ALTA: el segundo aviso no fue de JetBlue; la empresa lo desmintió y el audio es de SkyWest (FAA 2021-000825, pp. 17-18) | no |
| mochila-propulsora-los-angeles-2020 | omisión | MEDIA: hipótesis de Mayman (dron con maniquí inflable), versión del copiloto y aviso del 9 may 2021 | no |
| mochila-propulsora-los-angeles-2020 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| colorado-nebraska-drones-2019 | omisión | ALTA: el sheriff de Washington no pudo confirmar que lo suyo fuera un dron (bum1.pdf, p. 13) | no |
| colorado-nebraska-drones-2019 | atribución | MEDIA: el título afirmaba drones que nadie confirmó; pasó a «luces nocturnas» | no |
| colorado-nebraska-drones-2019 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| hidra-hamburgo-1735 | atribución | MEDIA: Seba no dice que quedara convencido; lo afirma Natorp (Thesaurus I, p. 159) | no |
| hidra-hamburgo-1735 | cifra/hora | BAJA: el diario no sitúa la bajada del precio antes de que Linneo hablara | no |
| hidra-hamburgo-1735 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| cordero-vegetal-sloane-1698 | clasificación | MEDIA: reparto de 0,80/0,19 a 0,70/0,29 (Breyne creía que se fabricaban para sostener la leyenda); la clase no cambia | no |
| cordero-vegetal-sloane-1698 | omisión | MEDIA: Lee (1887) los tenía por juguetes chinos | no |
| cordero-vegetal-sloane-1698 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| robozero-1663 | atribución | MEDIA: la «reconstrucción» de 1988 la afirma el presidente de la comisión, no los expedicionarios | no |
| robozero-1663 | ausencia | BAJA: «pasó casi dos siglos en el archivo» sin fuente | no |
| robozero-1663 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| luz-colon-1492 | cifra/hora | MEDIA: «viento fuerte» no está en el Diario | no |
| luz-colon-1492 | clasificación | MEDIA: la distancia descarta la antorcha en tierra; queda la canoa de Fox (1882), que pasa a la fuente de la clase | no |
| luz-colon-1492 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| bermudas-serpiente-marina-1860 | omisión | BAJA: Jones no pudo determinar la boca, muy dañada; «no tenía dientes» era de más | no |
| bermudas-serpiente-marina-1860 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| kting-voar-1994 | atribución | ALTA: los cuernos analizados por Hassanin y Thomas no eran los descritos en 1994 | no |
| kting-voar-1994 | omisión | ALTA: los Sutton dijeron que las piezas venían de animales cazados; Melville objeta que era «probablemente» | no |
| kting-voar-1994 | cifra/hora | MEDIA: orden de los estudios de ADN de 2001 | no |
| kting-voar-1994 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| cook-islands-1960 | omisión | MEDIA: faltaba otra reentrada en el GCAT, la etapa S00056 (23 sep, 13:45 UTC con duda), unas 20 horas antes | no |
| kyrenia-1954 | cifra/hora | MEDIA: «al menos nueve años» entre el suceso y la tarjeta; son 8 años y 11 meses como mínimo | no |
| kyrenia-1954 | atribución | BAJA: «semanas después»: solo consta la fecha del informe, no la del relato | no |
| villa-cisneros-1968 | omisión | ALTA: Arturo estaba a menos de dos grados cuando el comandante vio la luz brillante (p. 9); bajó la parte convencional del reparto de 0,74 a 0,68 | no |
| villa-cisneros-1968 | omisión | MEDIA: «sobre la vertical del avión» (p. 11), «siempre con la misma posición» (p. 9), y los colores y distancias de la p. 8 | no |
| villa-cisneros-1968 | atribución | MEDIA: el capitán médico había hecho estudios de astronomía, no era «aficionado»; Borraz sí propuso estrellas para tierra | no |
| vatican-cross-1954 | atribución | MEDIA: el artículo de FSR reproduce material del libro de 1957; «la mayoría» de los acompañantes eran «molte persone» | no |
| vatican-cross-1954 | omisión | MEDIA: Russo no pudo subir a la terraza; faltaban las formaciones del día 12 y los 1.400 km/h sin referencia | no |
| decani-fresco-1350 | omisión | MEDIA: origen de las franjas negras de la imagen y del crédito a BLAGO; la revista francesa Spoutnik | no |
| gaza-ofek-13-2023 | cifra/hora | ALTA: la hora figuraba como punto abierto; el identificador del mensaje en X lo fecha a las 23:33 UTC, 23 minutos tras el despegue | no |
| gaza-ofek-13-2023 | atribución | MEDIA: la ficha daba un motivo del «relativamente cierto» que Tahaqaq no da | no |
| somaliland-explosions-1995 | ausencia | MEDIA: «nadie había buscado restos»: la comisión dijo que no tuvo medios ni tiempo de revisar todo el terreno (p. 10) | no |
| somaliland-explosions-1995 | omisión | MEDIA: Egal sostuvo que las potencias lo sabían y callaban (p. 10); aviso de derechos de la última página | no |
| sukhumi-2008 | atribución | MEDIA: «la pregunta que corría por la ciudad» no está en Interfax; la agencia Sputnik solo da el misil de 2017 como posible | no |
| tskhinvali-1989 | nombre | MEDIA: Yuli Platov, no Yuri | no |
| tskhinvali-1989 | omisión | MEDIA: cohete meteorológico desde Kapustin Yar el 12 jul, 16:28 UTC (GCAT 1989-W184) | no |
| tiraspol-1990 | ausencia | MEDIA: «ninguna de las fuentes menciona a Venus» era falso: el libro la nombra en otros capítulos | no |
| tiraspol-1990 | omisión | MEDIA: a Saidakov lo mataron en 1998; la calle 25 de Octubre es la dirección del objeto, no el lugar del testigo | no |
| cook-islands-1960 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa en los dos idiomas | no |
| kyrenia-1954 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa en los dos idiomas | no |
| villa-cisneros-1968 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa en los dos idiomas | no |
| vatican-cross-1954 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa en los dos idiomas | no |
| decani-fresco-1350 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa en los dos idiomas | no |
| gaza-ofek-13-2023 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa en los dos idiomas | no |
| somaliland-explosions-1995 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa en los dos idiomas | no |
| sukhumi-2008 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa en los dos idiomas | no |
| tskhinvali-1989 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa en los dos idiomas | no |
| tiraspol-1990 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa en los dos idiomas | no |
| proteo-valvasor-1689 | cifra/hora | MEDIA: el animal apareció a media hora del manantial, no junto a él | no |
| proteo-valvasor-1689 | omisión | MEDIA: Valvasor contradice a Hofmann: hallado muerto, no atrapado | no |
| proteo-valvasor-1689 | atribución | BAJA: el relato ocupa un párrafo de un capítulo sobre el manantial | no |
| proteo-valvasor-1689 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| nondescript-waterton-1825 | ausencia | ALTA: el préstamo a Wakefield terminó y la colección está en Stonyhurst | no |
| nondescript-waterton-1825 | cifra/hora | BAJA: los derechos que pagó eran adicionales | no |
| nondescript-waterton-1825 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| bocaranga-1952 | atribución | ALTA: lo de las siete personas en un camión es de Aimé Michel según un resumen de 1985, no de esa revista | no |
| bocaranga-1952 | omisión | MEDIA: solo hablan dos de los seis viajeros; la noche era muy clara, lo que no ayuda al rayo en bola | no |
| bocaranga-1952 | ausencia | BAJA: la nota de L'Astronomie no está perdida, solo sin consultar | no |
| bocaranga-1952 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| port-gentil-1952 | omisión | ALTA: el capitán dijo haber confirmado que no había aviones esa noche, y la ficha no lo decía | no |
| port-gentil-1952 | atribución | MEDIA: las noticias atribuyen la doble vuelta al capitán; en el relato detallado es del primer oficial | no |
| port-gentil-1952 | omisión | MEDIA: CENAP-Report atribuyó los avisos de junio de 1952 a meteoros y reactores | no |
| port-gentil-1952 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| djougou-1953 | clasificación | ALTA: CENAP-Report (1985) ya había propuesto un meteoro; pasa de «sin causa propuesta» a meteoro | no |
| djougou-1953 | cifra/hora | MEDIA: un meteoro alemán del mismo informe era otro suceso, no el de Dinamarca | no |
| djougou-1953 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| nemezis-1996 | cifra/hora | MEDIA: a la Luna le quedaban 50 minutos, no poco más de media hora | no |
| nemezis-1996 | atribución | MEDIA: la hipótesis del guion de codornices sale de un comentario anónimo; baja a la nota de la fuente | no |
| nemezis-1996 | ausencia | BAJA: la luz sí tuvo una causa propuesta (rayo globular); lo que falta es la identificación | no |
| nemezis-1996 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| ogre-letonia-1965 | omisión | ALTA: una frase de los testigos sobre el objeto «inmóvil en el espacio», y que un globo no explica la pérdida de vista en 25 minutos | no |
| ogre-letonia-1965 | cifra/hora | MEDIA: el 90 % de Platov y Sokolov suma globos y cohetes; los globos solos son del 10 al 12 % | no |
| ogre-letonia-1965 | atribución | MEDIA: la hipótesis del plasma es de «muchos especialistas», no del autor | no |
| ogre-letonia-1965 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| tivat-dubrovnik-1975 | omisión | ALTA: la misma mañana se estrelló cerca de Praga un DC-9 que venía de Tivat, y el boletín no lo menciona | no |
| tivat-dubrovnik-1975 | atribución | MEDIA: el boletín no dice desde dónde miraban los veinte testigos | no |
| tivat-dubrovnik-1975 | omisión | MEDIA: el objeto del radar iba hacia Tivat, lo que permite que fuera la luz | no |
| tivat-dubrovnik-1975 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| celacanto-anjouan-1952 | atribución | ALTA: el cable de Hunt estaba citado con otras palabras | no |
| celacanto-anjouan-1952 | ausencia | MEDIA: las Comoras no resultaron el único hogar de los celacantos | no |
| celacanto-anjouan-1952 | cifra/hora | MEDIA: los 160 metros franceses son de línea soltada, no de profundidad | no |
| celacanto-anjouan-1952 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| gusano-mongol-andrews-1922 | omisión | MEDIA: Andrews no lo descartó del todo, y O'Shea también propuso una boa de las arenas | no |
| gusano-mongol-andrews-1922 | atribución | MEDIA: no consta que Yefrémov hubiera leído a Andrews antes de su cuento | no |
| gusano-mongol-andrews-1922 | ausencia | MEDIA: hubo un ejemplar en un frasco en 1983; «nunca hubo ejemplar» era falso | no |
| gusano-mongol-andrews-1922 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| antigua-corredora-1965 | cifra/hora | MEDIA: la serpiente había desaparecido de la isla grande, pero los vecinos la veían en islotes hasta los años setenta | no |
| antigua-corredora-1965 | omisión | MEDIA: la caída a unas 400 se achaca sobre todo al cambio climático, según CEPF; la ficha no lo decía | no |
| antigua-corredora-1965 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| dominica-diablotin-2015 | clasificación | MEDIA: el informe no une ninguno de los ocho avistamientos a una señal de radar concreta; tier S a A (regla 1), propuesto por el verificador y comprobado por el orquestador | no |
| dominica-diablotin-2015 | omisión | MEDIA: la empresa que analizó las grabaciones advirtió que el radar no identifica la especie por sí solo; la búsqueda de 2023 limita el tamaño de la población | no |
| dominica-diablotin-2015 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| granada-gairy-1975 | omisión | ALTA: Gairy contó en 1978 un segundo avistamiento desde un hotel, y la prensa da la hora del primero | no |
| granada-gairy-1975 | cifra/hora | MEDIA: la otra versión de la fecha (tres años antes de noviembre de 1978) lleva también a 1975 | no |
| granada-gairy-1975 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| conyers-san-cristobal-2023 | atribución | ALTA: la policía recogió «items of evidential value», no piezas del objeto; afectaba al título | no |
| conyers-san-cristobal-2023 | cifra/hora | MEDIA: nueve de las once caídas del catálogo no llevan hora ni lugar, así que no se descartan; faltaba el regreso de la etapa y la cofia del Falcon 9 | no |
| conyers-san-cristobal-2023 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| santa-lucia-la-cosa-1994 | omisión | ALTA: Stearns hablaba de una especie nueva y la clase lo callaba | no |
| santa-lucia-la-cosa-1994 | atribución | MEDIA: los científicos solo llegaron a «anélido»; la familia la da Stearns | no |
| santa-lucia-la-cosa-1994 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| mauren-ufo-2017 | ausencia | MEDIA: el diario no dice si alguien respondió o creyó la broma; la ficha lo daba por sabido | no |
| mauren-ufo-2017 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| monaco-1954 | atribución | ALTA: «Visiaero» es casi seguro Vistaero, un hotel que existía desde 1920; la ficha decía que el nombre era posterior | no |
| monaco-1954 | clasificación | MEDIA: lugar y rumbo no encajan con el meteoro; la causa ordinaria baja de 0,88 a 0,85, propuesto por el verificador y comprobado por el orquestador | no |
| monaco-1954 | atribución | El verificador citó una guía de 1930 que no se pudo abrir; se sustituyó por la historia del hotel en Archistorm | no |
| monaco-1954 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| san-marino-2017 | omisión | MEDIA: la revista abre el reportaje con una imagen de discos sobre la torre sin decir que es un montaje; los organizadores también descartaban farolillos | no |
| san-marino-2017 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| buena-vista-serpiente-marina-1935 | omisión | MEDIA: Paxton y Shine dudan de que la cultura moldee los testimonios, y los arcos son mucho más raros en ellos que en los dibujos | no |
| buena-vista-serpiente-marina-1935 | atribución | MEDIA: Lee explicó como marsopas varios relatos escandinavos antiguos, no las serpientes marinas con jorobas en general | no |
| buena-vista-serpiente-marina-1935 | omisión | MEDIA: el periodista del Helena dejó la identidad sin explicar, y «devil fish» también nombraba a los pulpos | no |
| buena-vista-serpiente-marina-1935 | ausencia | BAJA: «No hubo foto» pasa a «No se conoce» | sí |
| buena-vista-serpiente-marina-1935 | atribución | BAJA: la copia leída era la del Tuapeka Times, no la del Evening Post | no |
| buena-vista-serpiente-marina-1935 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| segond-monstruo-lanchas-1957 | atribución | MEDIA: la revista reproduce un boletín anterior; no era la «única versión» | no |
| segond-monstruo-lanchas-1957 | atribución | MEDIA: la raya se «sugirió» en la zona; la ficha decía que era la opinión local | no |
| segond-monstruo-lanchas-1957 | omisión | MEDIA: el bote de Fiyi se soltó solo y nadie vio al animal | no |
| segond-monstruo-lanchas-1957 | atribución | MEDIA: lo del barco que se mueve de forma misteriosa es de Holder, citado por Gill | no |
| segond-monstruo-lanchas-1957 | cifra/hora | BAJA: lo que no cedía era la cadena, por la tensión | no |
| segond-monstruo-lanchas-1957 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| niuafoou-apolo-12-1969 | omisión | MEDIA: la NASA no había previsto seguir con radar ni aviones la separación del módulo de servicio | no |
| niuafoou-apolo-12-1969 | atribución | BAJA: la revista no dice que Shearer residiera en Fiyi | no |
| niuafoou-apolo-12-1969 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| funafuti-amanecer-1997 | omisión | ALTA: el testigo dedujo de lo contado en Niutao que el suceso fue local; la ficha usaba el dato solo a favor del bólido | no |
| funafuti-amanecer-1997 | cifra/hora | MEDIA: un bólido dura pocos segundos; 15 no «encajan» | no |
| funafuti-amanecer-1997 | atribución | MEDIA: citas textuales de una página leída solo a través de un resumidor; pasan a paráfrasis | no |
| funafuti-amanecer-1997 | atribución | MEDIA: lo de que nada quedó por escrito es hasta donde el testigo sabe | no |
| funafuti-amanecer-1997 | léxico/voz | MEDIA: frase inglesa de más de 50 palabras | no |
| funafuti-amanecer-1997 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| palaos-humanos-diminutos-2008 | atribución | MEDIA: Gallagher no negó el parentesco con Flores; dijo que los huesos informan poco de él | no |
| palaos-humanos-diminutos-2008 | atribución | MEDIA: la advertencia de los autores se refiere al cerebro y las proporciones | no |
| palaos-humanos-diminutos-2008 | atribución | MEDIA: el primer artículo no daba por ausentes los mariscos; hablaba de restos de animales asociados | no |
| palaos-humanos-diminutos-2008 | atribución | BAJA: la frase de los hobbits es el subtítulo del comentario | no |
| palaos-humanos-diminutos-2008 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| punae-samoa-1984 | clasificación | ALTA: ninguna fuente nombra qué otra ave pudo ser; la clase pasa de ordinaria a sin determinar (segundo lector conforme tras releer Notornis y el informe de 2012) | no |
| punae-samoa-1984 | atribución | MEDIA: solo uno de los dos observadores firma el artículo | no |
| punae-samoa-1984 | atribución | MEDIA: el plumaje oscuro lo describen Hartlaub y Finsch, no Kubary | no |
| punae-samoa-1984 | atribución | MEDIA: el informe de 2012 no atribuye a esas amenazas la desaparición de la puna'e | no |
| punae-samoa-1984 | cifra/hora | MEDIA: las madrigueras medían tres o cuatro pies | no |
| punae-samoa-1984 | ausencia | BAJA: «No hubo fotos» pasa a «No mencionaron fotos» | sí |
| punae-samoa-1984 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| sakteng-pelo-2022 | omisión | MEDIA: faltaba que el pelo de 2001 se emparentó con un oso polar antiguo y que otros lo atribuyeron a un oso pardo | no |
| sakteng-pelo-2022 | atribución | MEDIA: que el santuario se creó en parte para el migoi lo dice la prensa, no el texto oficial | no |
| sakteng-pelo-2022 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| mondulkiri-drones-2023 | omisión | ALTA: Hun Sen dijo que la aeronave de las redes sociales era un avión comercial | no |
| mondulkiri-drones-2023 | omisión | ALTA: Hun Sen dijo que creía que los drones no venían de Vietnam | no |
| mondulkiri-drones-2023 | omisión | MEDIA: dijo ya el 29 de junio que la noche anterior no hubo incursiones | no |
| mondulkiri-drones-2023 | atribución | BAJA: la traducción del gobierno se declara «no oficial» | no |
| mondulkiri-drones-2023 | cifra/hora | BAJA: se retiró la mayoría de las tropas, no todas | no |
| mondulkiri-drones-2023 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| lukwata-uganda-1907 | cifra/hora | ALTA: el episodio es de 1907, no de «hacia 1908» (foto y diario de Bell, Universidad de Cambridge) | no |
| lukwata-uganda-1907 | atribución | ALTA: el diario da la tortuga a un hombre llamado Burton; el libro de 1948 dice que disparó Bell | no |
| lukwata-uganda-1907 | omisión | MEDIA: Wason escribió que «certainly» había una bestia extraña; la ficha solo decía que no vio nada | no |
| lukwata-uganda-1907 | atribución | BAJA: el peligro de la mordedura es afirmación de Heuvelmans, no dato general | no |
| lukwata-uganda-1907 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| leribe-lesoto-1995 | omisión | MEDIA: Van Greunen confesó, según Hind, que los papeles del Kalahari eran falsos | no |
| leribe-lesoto-1995 | atribución | MEDIA: Hind escribió «quite sure he is behind»; la ficha decía que lo creía el autor | no |
| leribe-lesoto-1995 | omisión | MEDIA: el teléfono de la inteligencia de Pretoria que daban los papeles era auténtico | no |
| leribe-lesoto-1995 | cifra/hora | BAJA: el disco «parecía» intacto; los dos informes eran solo los primeros papeles | no |
| leribe-lesoto-1995 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| saladare-asmara-1970 | omisión | MEDIA: Bastide admite rayo en bola con buen tiempo; Le Soleil rechazó el rayo en Baridiame | no |
| saladare-asmara-1970 | omisión | MEDIA: el médico habla de «a strange natural phenomenon» | no |
| saladare-asmara-1970 | atribución | MEDIA: una versión posterior depende del mismo médico, no de la carta; el ovni lo afirma Hynek, no los dos autores | no |
| saladare-asmara-1970 | atribución | BAJA: ninguna fuente atribuye a una frase de Hynek la difusión del caso | no |
| saladare-asmara-1970 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| gustave-ruzizi-2002 | atribución | MEDIA: eran las autoridades, no los vecinos, quienes culpaban en cada serie a un cocodrilo enorme | no |
| gustave-ruzizi-2002 | omisión | MEDIA: la foto de Faye a unos dos metros de la cola; McRae escribe que Gustave se mantuvo a distancia de la jaula | no |
| gustave-ruzizi-2002 | cifra/hora | BAJA: el intento de Afrik.com fue a mediados de noviembre de 2004, para National Geographic | no |
| gustave-ruzizi-2002 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| bestia-dowa-malaui-2003 | cifra/hora | MEDIA: los cinco muertos de 2002 los da también AFP, no solo la BBC | no |
| bestia-dowa-malaui-2003 | atribución | MEDIA: la objeción de los vecinos en la BBC es sobre el animal de 2002, no el de 2003 | no |
| bestia-dowa-malaui-2003 | omisión | MEDIA: la BBC dijo que el animal de 2002 se identificó con rabia; la agencia africana, que murió de hambre | no |
| bestia-dowa-malaui-2003 | omisión | BAJA: el disparo tras el que la bestia «se dividió en tres» fue de un policía y de cerca | no |
| bestia-dowa-malaui-2003 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| touni-minwi-mauricio-1994 | atribución | MEDIA: asustar a los niños es recuerdo de un vecino, no costumbre actual | no |
| touni-minwi-mauricio-1994 | omisión | MEDIA: Auld sitúa los avistamientos en barrios musulmanes y en un momento de tensión política | no |
| touni-minwi-mauricio-1994 | omisión | BAJA: los autores advierten que sus entrevistas no permiten saber cuánta gente lo creyó | no |
| touni-minwi-mauricio-1994 | cifra/hora | BAJA: el testigo tenía treinta y tantos años, no treinta | no |
| touni-minwi-mauricio-1994 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| coco-de-mer-praslin-1768 | cifra/hora | ALTA: «20 de noviembre» de 1768 no sale en ninguna fuente consultada | no |
| coco-de-mer-praslin-1768 | omisión | MEDIA: Rochon imprime 1759 como año del hallazgo; una nota de 1903 corrige la lectura de Pausengi | no |
| coco-de-mer-praslin-1768 | atribución | MEDIA: Rochon afirma el precio, no dice haberlo oído; el árbol con Garuda es un relato malayo, no de marineros | no |
| coco-de-mer-praslin-1768 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| juba-globo-loon-2020 | clasificación | MEDIA: tier A→B: sin testigos identificados y con dos objetos que no se pueden emparejar con certeza con dos globos | no |
| juba-globo-loon-2020 | cifra/hora | MEDIA: el LN-184 estuvo unas cinco horas en total y no casi seis; hubo horas sin globos cerca | no |
| juba-globo-loon-2020 | atribución | MEDIA: el regulador dijo conocer las actividades de Google, no «lo confirmó» | no |
| juba-globo-loon-2020 | cifra/hora | BAJA: el globo mide unos 21 metros de ancho; se ve casi nueve veces más pequeño que la Luna | no |
| juba-globo-loon-2020 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| sheila-hayter-yibuti-1951 | omisión | MEDIA: el ritmo de las franjas en casi todos los relatos reunidos (una cada dos segundos o más rápido) no encaja con el de Hayter | no |
| sheila-hayter-yibuti-1951 | omisión | MEDIA: Herring y Horsman no citan a Hayter y recogen unos pocos casos de barcos de vela | no |
| sheila-hayter-yibuti-1951 | léxico/voz | BAJA: «una pista mejor» era juicio del redactor | no |
| sheila-hayter-yibuti-1951 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| abiyan-1952 | atribución | MEDIA: el servicio meteorológico de Argelia habló antes del 7 de agosto; esa es la fecha del diario de Dakar (CIA 00-W-25291, p. 2) | no |
| abiyan-1952 | cifra/hora | MEDIA: la luz se encogió y desapareció; la ficha decía que se apagó de golpe (CIA 00-W-24639, p. 4) | no |
| abiyan-1952 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| beira-1988 | omisión | ALTA: la tripulación siguió viendo las luces ya de noche (Hind, p. 117), lo que pesa contra el globo | no |
| beira-1988 | cifra/hora | ALTA: el margen del cálculo del vuelo JACEE 8 va de las 13:30 a las 6:00 del día siguiente, no de las 17:30 a las 20:00 | no |
| beira-1988 | clasificación | MEDIA: causa ordinaria de 0,92 a 0,88; ninguna fuente une el vuelo con el caso | no |
| beira-1988 | omisión | MEDIA: la jefa de cabina dijo que la luz hería los ojos en tierra | no |
| beira-1988 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| tobago-cays-2011 | omisión | MEDIA: los turistas venían de Ucrania, según Searchlight | no |
| tobago-cays-2011 | atribución | MEDIA: lo de satélite sin dueño es de Vice, no del visitante que lo contó | no |
| tobago-cays-2011 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| soumankoi-2024 | atribución | ALTA: los dos niños de la pantalla estaban junto al aparato; la ficha los dejaba como un misterio (Guineenews) | no |
| soumankoi-2024 | atribución | ALTA: ninguna fuente abierta dice que los dos británicos nieguen los cargos; es la prensa la que los llama infundados | no |
| soumankoi-2024 | atribución | MEDIA: la NASA dijo que no volaba globos científicos en la zona, no que el globo no fuera suyo | no |
| soumankoi-2024 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| kudahuvadhoo-2014 | omisión | ALTA: Gibson dice que publicó el registro de vuelo y que un controlador lo confirmó (The Week, 11 dic 2016) | no |
| kudahuvadhoo-2014 | omisión | ALTA: los radares de la capital no alcanzaban la isla, según Le Monde | no |
| kudahuvadhoo-2014 | cifra/hora | MEDIA: el comunicado de la Fuerza de Defensa es del 18 de marzo, no del 19 | no |
| kudahuvadhoo-2014 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| picogordo-santo-tome-1991 | atribución | ALTA: los de 2002 pensaron que podía ser rara de verdad, y Melo volvió en 2017 a la idea de las copas; la ficha daba la cuestión por resuelta | no |
| picogordo-santo-tome-1991 | clasificación | MEDIA: tier A→B (relato publicado diez meses después, sin ejemplar ni foto) | no |
| picogordo-santo-tome-1991 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| hewaheta-1971 | ausencia | ALTA: «ninguna fuente propone una causa» era falso; Just Cause (dic 1986) conjetura un avión furtivo | no |
| hewaheta-1971 | clasificación | MEDIA: tier A→B (las entrevistas son de un solo periodista y se publicaron desde dos semanas después) | no |
| hewaheta-1971 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| kwajalein-1973 | cifra/hora | ALTA: hubo tres Minuteman en agosto, no dos (GCAT, 2, 9 y 24 de agosto) | no |
| kwajalein-1973 | atribución | MEDIA: la confusión por restos consta solo para el radar de Meck, y ninguna fuente la propone para este caso | no |
| kwajalein-1973 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| hipopotamo-pigmeo-1912 | omisión | ALTA: Johnston (1906, p. 716) ya citaba a europeos que lo habían visto vivo | no |
| hipopotamo-pigmeo-1912 | omisión | ALTA: en su segundo relato, Schomburgk dice que en Monrovia lo daban por «muy dudoso», no por inexistente | no |
| hipopotamo-pigmeo-1912 | ausencia | MEDIA: ninguna fuente dice que las fotos cerraran la discusión | no |
| hipopotamo-pigmeo-1912 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| kalahari-1989 | clasificación | MEDIA: `country` ZA→BW; las dos versiones del bulo sitúan la caída dentro de Botsuana (UFO Afrinews 3; UFO Times 7) | no |
| aland-bola-fuego-1946 | atribución | ALTA: Lindner era el propio testigo, no quien recogió el relato de otro | no |
| aland-bola-fuego-1946 | hechos | ALTA: Lindblad lo vio desde Ljugarn, en Gotland, a las 20:47 | no |
| aland-bola-fuego-1946 | omisión | MEDIA: Lindner anotó un cielo bastante nublado y una llama que bajó en vertical | no |
| aland-bola-fuego-1946 | atribución | MEDIA: el título hablaba de una luz que cruzó el archipiélago, y la noticia no lo dice | no |
| aland-bola-fuego-1946 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| autillo-mosquito-island-2007 | cifra/hora | ALTA: de los 205 puntos, solo en 95 se puso la grabación | no |
| autillo-mosquito-island-2007 | ausencia | ALTA: no consta si las muestras se enviaron; la ficha lo daba por no hecho | no |
| autillo-mosquito-island-2007 | omisión | MEDIA: las egagrópilas se recogieron y se miraron; un escarabajo del inventario salió de ellas | no |
| autillo-mosquito-island-2007 | atribución | MEDIA: que el rastro fuera del autillo es la hipótesis de los autores | no |
| autillo-mosquito-island-2007 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| gibraltar-drones-2025 | atribución | ALTA: las pesquisas no habían dado fruto «por el momento» y seguían abiertas | no |
| gibraltar-drones-2025 | atribución | MEDIA: el diario dice dónde se vieron los drones, no desde dónde volaban | no |
| gibraltar-drones-2025 | hechos | MEDIA: en octubre hubo retrasos, no desvíos | no |
| gibraltar-drones-2025 | clasificación | MEDIA: tier A→B (regla 9: testigos sin identificar) | no |
| gibraltar-drones-2025 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| islas-virgenes-ra-ii-1970 | cifra/hora | MEDIA: entre las dos horas del lanzamiento hay casi nueve minutos, no ocho | no |
| islas-virgenes-ra-ii-1970 | atribución | MEDIA: ninguna fuente dice que la luz fuera silenciosa | no |
| islas-virgenes-ra-ii-1970 | hechos | MEDIA: la luz anaranjada del 10 de junio la vio solo Heyerdahl; los dos tripulantes, la noche siguiente | no |
| islas-virgenes-ra-ii-1970 | omisión | MEDIA: el catálogo registra el lanzamiento como fallido | no |
| islas-virgenes-ra-ii-1970 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| jersey-luz-carpa-1993 | omisión | ALTA: la luz era cuadrada y caía desde arriba sobre el techo; no encaja bien con una linterna | no |
| jersey-luz-carpa-1993 | omisión | MEDIA: nadie más admitió haber oído o visto algo | no |
| jersey-luz-carpa-1993 | atribución | MEDIA: el director habló de otra persona que buscaba el mismo ruido | no |
| jersey-luz-carpa-1993 | ausencia | MEDIA: la carta no menciona el cielo | no |
| jersey-luz-carpa-1993 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| malvinas-falkland-avion-1961 | cifra/hora | ALTA: el aviso de Salvador se anotó el 13, pero el avistamiento es del 11 | no |
| malvinas-falkland-avion-1961 | omisión | ALTA: desde el cabo Dolphin no se leyeron completas unas siete cifras, y otro aviso habla de diez minutos dando vueltas | no |
| malvinas-falkland-avion-1961 | omisión | MEDIA: la carta del gobernador trata de pronósticos meteorológicos y de un lanzamiento para la base de Decepción | no |
| malvinas-falkland-avion-1961 | ausencia | MEDIA: los papeles de 1961 no mencionan el radar | no |
| malvinas-falkland-avion-1961 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| manati-santa-elena-1691 | atribución | ALTA: el animal de 1739 dormía en la playa y lo mataron dos hombres | no |
| manati-santa-elena-1691 | atribución | ALTA: Shuker da el misterio por no resuelto y no descarta un sirenio | no |
| manati-santa-elena-1691 | omisión | MEDIA: Mundy halló el animal malherido y lo mató cuando volvía al mar | no |
| manati-santa-elena-1691 | omisión | MEDIA: otra noticia antigua habla de un dugongo de ojos verdes | no |
| manati-santa-elena-1691 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| monstruo-saint-pierre-1935 | atribución | ALTA: en 1874 se pensó en otra especie; el tiburón blanco lo propusieron dos zoólogos en 1925 | no |
| monstruo-saint-pierre-1935 | atribución | MEDIA: la frase «monstruo marino» es del despacho, no de un diario de Londres | no |
| monstruo-saint-pierre-1935 | omisión | MEDIA: la red se había puesto la víspera | no |
| monstruo-saint-pierre-1935 | omisión | MEDIA: el boletín local no menciona ni los dientes clavados ni las patrullas | no |
| monstruo-saint-pierre-1935 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| sirena-suduroy-1670 | ausencia | ALTA: «lo vieron muchos hombres» es lo que escribe Debes; no dice quién se lo contó | no |
| sirena-suduroy-1670 | omisión | ALTA: el estudio de 2004 trata una sirena del siglo XIII con un pez en las manos | no |
| sirena-suduroy-1670 | atribución | MEDIA: el testimonio de 1664 es de la criatura llamada «perro de las ballenas» | no |
| sirena-suduroy-1670 | entrada | MEDIA: se apoya en un libro de 1673, sin acta ni prensa; se mantiene en B por el precedente de otros críptidos antiguos del corpus | no |
| sirena-suduroy-1670 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| snaefell-antena-2001 | cifra/hora | MEDIA: los borradores del ministerio dan dos horas distintas para la primera búsqueda | no |
| snaefell-antena-2001 | omisión | MEDIA: la policía admitió que no había entrevistado a ningún dueño de un aeromodelo | no |
| snaefell-antena-2001 | omisión | MEDIA: tiempo frío y despejado según una fuente, niebla según otra | no |
| snaefell-antena-2001 | clasificación | MEDIA: el porqué de la clase cuenta ahora que el aeromodelo también se descartó | no |
| snaefell-antena-2001 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| turcas-caicos-tres-aviones-2024 | hechos | MEDIA: solo uno de los dos partes figura cerrado | no |
| turcas-caicos-tres-aviones-2024 | atribución | MEDIA: los partes no dan hora ni lugar de las otras dos tripulaciones | no |
| turcas-caicos-tres-aviones-2024 | cifra/hora | MEDIA: las 20 millas se cuentan desde Gran Turca, no desde el avión, y no se dice cómo se midieron | no |
| turcas-caicos-tres-aviones-2024 | omisión | MEDIA: el ejemplo de la AARO se resolvió por un lanzamiento de satélites, no por destellos en el horizonte | no |
| turcas-caicos-tres-aviones-2024 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| seman-2007 | atribución | MEDIA: el caso de Menzel y Boyd es parecido, no «casi gemelo»: hubo ecos de radar y aparentes acercamientos | no |
| seman-2007 | omisión | MEDIA: los relatos no dan rumbo, pero «en el horizonte con el mar» apunta al lado del Adriático | no |
| seman-2007 | atribución | BAJA: la Fuerza Aérea atribuyó el caso de Japón a Venus como causa probable | no |
| seman-2007 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| andorra-enclar-1967 | omisión | ALTA: el artículo dice que la luz iba más despacio que un satélite, trazó un círculo y aceleró; contradice la lectura del satélite | no |
| andorra-enclar-1967 | cifra/hora | MEDIA: a esa hora la explicación vale para Echo 1, no para los dos Echo | no |
| andorra-enclar-1967 | atribución | MEDIA: la hora da una pista sobre los colores, no los explica; Ribera también dudaba del caso de septiembre | no |
| andorra-enclar-1967 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| logoisk-2006 | omisión | ALTA: Ufokom dejó abiertas tres salidas en marzo de 2007 | no |
| logoisk-2006 | omisión | MEDIA: desde 17 km la mancha de luz solo se vería a 30 grados con nubes muy altas, y los haces se perdían a uno o dos kilómetros | no |
| logoisk-2006 | cifra/hora | MEDIA: las mujeres de Yanushkovichi eran tres; Ufokom habló con dos | no |
| logoisk-2006 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| gornji-lajici-2007 | atribución | MEDIA: las causas de Shallit son tres sin elegir; el montaje lo propuso Kalaš | no |
| gornji-lajici-2007 | atribución | MEDIA: que los profesores lo visitaron y analizaron la piedra solo lo dice Lajić | no |
| gornji-lajici-2007 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| hraschina-1751 | omisión | MEDIA: Krčelić explica que el acta debía acreditar el hierro ante el emperador y que el párroco ya había repartido parte | no |
| hraschina-1751 | cifra/hora | BAJA: Szigetvár está a unos 120 km, no 110 | no |
| hraschina-1751 | clasificación | MEDIA: baja de A a B, porque las actas se tomaron cinco semanas después | no |
| hraschina-1751 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| dragones-carpatos-1672 | ausencia | MEDIA: Vollgnad sí menciona una cabeza y un hueso de los dragones de Transilvania | no |
| dragones-carpatos-1672 | omisión | MEDIA: Rosenmüller atribuyó también al oso las garras que Cuvier separó | no |
| dragones-carpatos-1672 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| merivalja-objeto-1964 | ausencia | MEDIA: «no se conoce» un relato de la época, en vez de «ningún relato se escribió» | no |
| merivalja-objeto-1964 | atribución | MEDIA: el análisis de 2017 es de Pajusaar; el peso de la nave, no sus medidas, salió de las varillas | no |
| merivalja-objeto-1964 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| luxemburgo-1986 | atribución | ALTA: lo del radar es la versión del aeropuerto, no un dato del Journal | no |
| luxemburgo-1986 | cifra/hora | MEDIA: desde Luxemburgo se midieron 40 grados; la trayectoria calculada daba 32 | no |
| luxemburgo-1986 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| karbinci-2012 | omisión | ALTA: la universidad negó haber hecho la figura y solo señaló el parecido | no |
| karbinci-2012 | atribución | MEDIA: fuente del anuncio del 10 de julio mal identificada | no |
| karbinci-2012 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| xemxija-1989 | omisión | MEDIA: Open Minds advirtió que la gaviota no encajaba con el testigo de 2012 | no |
| xemxija-1989 | cifra/hora | MEDIA: la altura en la foto va de 18 a 46 grados | no |
| xemxija-1989 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| dakar-1952 | omisión | MEDIA: otro aviso escéptico de Argelia en la misma prensa (globos con luz) | no |
| dakar-1952 | atribución | BAJA: cargo del testigo en la traducción de la CIA | no |
| yaunde-1954 | atribución | MEDIA: el artículo de 1966 es de Jacques y Janine Vallée, no de uno solo | no |
| yaunde-1954 | cifra/hora | MEDIA: no fue un solo despacho; al menos diecisiete diarios y «al menos cinco» lugares | no |
| yaunde-1954 | omisión | MEDIA: la Luna casi llena estaba en el este, hacia donde se fue el objeto | no |
| concorde-eclipse-1973 | omisión | ALTA: la nota situaba las nubes a unos 20 km, muy por debajo de las estelas conocidas | no |
| concorde-eclipse-1973 | atribución | MEDIA: los siete meses sin publicar los explica Guérin; Turcat no se pronunció | no |
| concorde-eclipse-1973 | cifra/hora | BAJA: la protesta de los investigadores se refiere al miércoles, no al jueves | no |
| niamey-1968 | cifra/hora | MEDIA: altura mínima iluminada, 1.500 km y no 1.600 | no |
| niamey-1968 | ausencia | MEDIA: el catálogo sí anota un misil R-12U ese día, sin hora | no |
| niamey-1968 | atribución | BAJA: la fuente no dice de qué país era la Fuerza Aérea | no |
| lome-1974 | omisión | MEDIA: la temporada de oleaje fuerte es agosto y septiembre, no marzo | no |
| lome-1974 | ausencia | BAJA: no hay declaración de la mujer; Mesnard no sabía nada de ella | no |
| tessalit-1951 | omisión | MEDIA: el límite de altura depende de que la sombra fuera nítida | no |
| tessalit-1951 | ausencia | BAJA: «no se conoce» en lugar de afirmar que no hay parte de vuelo | no |
| tagant-cocodrilos-1993 | omisión | ALTA: el ejemplar recogido en 1993 sí se analizó (Hekkala 2011); el tier pasa de A a S | no |
| tagant-cocodrilos-1993 | atribución | BAJA: los muertos a golpes son del estudio de 2011, no del de 2014 | no |
| gambo-1983 | atribución | MEDIA: la propuesta de Orrick era un zifio de Shepherd retorcido, no un jirón de piel | no |
| gambo-1983 | omisión | MEDIA: la explicación del nombre mandinka y el entierro según Freeman | no |
| gambo-1983 | cifra/hora | BAJA: la tienda de Baka Samba estaba en el mercado de Kotu, no en la playa | no |
| cacheu-cocodrilos-2015 | omisión | ALTA: un cruce antiguo entre especies podría explicar el ADN; los autores piden confirmarlo | no |
| cacheu-cocodrilos-2015 | cifra/hora | MEDIA: dos o tres muertos, según la fuente | no |
| cacheu-cocodrilos-2015 | clasificación | MEDIA: se propuso «ordinaria»; el segundo lector la rechazó y queda como población reaparecida | no |
| lagarto-gigante-cabo-verde-2002 | clasificación | ALTA: ninguna fuente nombra otro animal; pasa de ordinaria a sin decidir y de tier A a S | no |
| lagarto-gigante-cabo-verde-2002 | omisión | ALTA: el equipo de Vasconcelos admite que podían quedar ejemplares | no |
| lagarto-gigante-cabo-verde-2002 | cifra/hora | MEDIA: el boletín es de diciembre de 2004 y los huesos, de hacia 2002 | no |
| dakar-1952 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| yaunde-1954 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| concorde-eclipse-1973 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| niamey-1968 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| lome-1974 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| tessalit-1951 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| tagant-cocodrilos-1993 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| gambo-1983 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| cacheu-cocodrilos-2015 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| lagarto-gigante-cabo-verde-2002 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| aruba-1954 | cifra | ALTA: «hacia las diez o las once» se había leído como una duración de una hora | no |
| aruba-1954 | atribución | ALTA: el objeto «parecía quieto»; las notas dicen que flotaba o volaba y un vecino, que se movía | no |
| aruba-1954 | atribución | MEDIA: el puerto disponía de binoculares, pero la nota no dice que los usara | no |
| aruba-1954 | cifra/hora | MEDIA: el 22 Venus estaba arriba y a la derecha de la Luna, no a un lado | no |
| aruba-1954 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| curazao-1956 | atribución | ALTA: la carta de Van Etten no dice nada del silencio ni sitúa el objeto en lo más alto de la atmósfera | no |
| curazao-1956 | omisión | MEDIA: Van Etten admitía que, visto tan lejos, podía parecer que volaba bajo | no |
| curazao-1956 | atribución | MEDIA: el título del diario era una pregunta, no una afirmación | no |
| curazao-1956 | cifra/hora | MEDIA: el diario no da la hora de lo que el sargento vio el 30 de septiembre | no |
| curazao-1956 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| san-eustaquio-1954 | atribución | ALTA: la carta no dice que las luces estuvieran quietas ni sobre el mar | no |
| san-eustaquio-1954 | omisión | ALTA: seis minutos son muchos para una bengala, y a 20 grados el buque tendría que haber estado muy cerca | no |
| san-eustaquio-1954 | hechos | MEDIA: las tres islas del Caribe neerlandés no comparten administración | no |
| san-eustaquio-1954 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| philipsburg-1990 | omisión | MEDIA: faltaba el tamaño aparente que dio el testigo, que va contra Marte | no |
| philipsburg-1990 | atribución | MEDIA: el autor solo duda de la nacionalidad del guardacostas, no de quién hablaba | no |
| philipsburg-1990 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| san-martin-2023 | atribución | MEDIA: «el público fue aprendiendo»; el Daily Herald dice lo contrario | no |
| san-martin-2023 | cifra/hora | MEDIA: las 19:13 eran hora de la isla y se leían como hora de Florida | no |
| san-martin-2023 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| guadalupe-1959 | clasificación | ALTA: la causa salía de un cálculo propio que ninguna fuente propone; pasa a `sin_propuesta` | no |
| guadalupe-1959 | omisión | ALTA: otra fuente da al misil mil millas náuticas más de alcance, y con esa cifra no pudo ser | no |
| guadalupe-1959 | cifra/hora | ALTA: el regreso calculado es a las 20:23, siete minutos antes de la hora de la carta | no |
| guadalupe-1959 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| martinica-1965 | omisión | ALTA: la esfera de las 2:15 iba hacia el nornoreste y el tiro más cercano salió después | no |
| martinica-1965 | omisión | ALTA: Figuet vio detenerse la bola a 7 grados, demasiado bajo para la estela | no |
| martinica-1965 | atribución | ALTA: los datos de los tiros los reunió antes Éric Maillot | no |
| martinica-1965 | ausencia | MEDIA: «nadie en Martinica sabía del cañón» no lo dice ninguna fuente | no |
| martinica-1965 | clasificación | MEDIA: tier A→B, testigos que vieron lo mismo juntos y papeles oficiales conocidos solo por cita | no |
| martinica-1965 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| kourou-1977 | atribución | ALTA: el testigo del hotel sí vio bajar la cometa, y el resumen no dice que bajara en espiral | no |
| kourou-1977 | ausencia | MEDIA: «no quedó ningún dato en contra»; solo se conoce un resumen | no |
| kourou-1977 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| gran-caiman-1961 | atribución | MEDIA: el caso quedó sin datos porque no llegaron los pedidos, no por el oficio de los testigos | no |
| gran-caiman-1961 | ausencia | MEDIA: el archivo no dice si alguien llamó a los testigos | no |
| gran-caiman-1961 | hechos | MEDIA: las casillas dicen «UNK», no están en blanco | no |
| gran-caiman-1961 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| galliwasp-montserrat-1998 | omisión | ALTA: Howes vio el primer animal en otro punto de la isla, al nivel del mar | no |
| galliwasp-montserrat-1998 | hechos | MEDIA: Underwood lo comparó con las especies de las Antillas Mayores, no con las islas vecinas | no |
| galliwasp-montserrat-1998 | ausencia | MEDIA: «nunca se había buscado a fondo» no consta; la búsqueda posterior apoya que es raro | no |
| galliwasp-montserrat-1998 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| petite-ile-reunion-1975 | atribución | ALTA: Lagarde planteó un «produit du psi du témoin», y la ficha le atribuía otra lectura (LDLN 147) | no |
| petite-ile-reunion-1975 | omisión | MEDIA: los «bip-bip» habían empezado en un sueño, la noche del 11 al 12 | no |
| petite-ile-reunion-1975 | atribución | MEDIA: la medida de radiactividad fue de protección civil, no de los gendarmes | no |
| petite-ile-reunion-1975 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| macao-rb66-1959 | omisión | MEDIA: el fotograma del radar lleva una hora 62 minutos posterior al avistamiento; con esa hora el avión ya estaría a unos 800 km | no |
| macao-rb66-1959 | omisión | MEDIA: las nubes y las distancias de los encuentros de julio | no |
| macao-rb66-1959 | ausencia | BAJA: no consta que se comprobara ninguna de las causas de la tarjeta | no |
| macao-rb66-1959 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| musarana-isla-navidad-1984 | cifra/hora | ALTA: las fuentes dan dos fechas para la hembra (1985 o 19 dic 1984); la ficha elegía 1985 y ahora cuenta las dos y usa la del registro del museo | no |
| musarana-isla-navidad-1984 | atribución | MEDIA: el plan de 2004 da la enfermedad como «most likely»; el estudio de 2008 la ve improbable en una musaraña | no |
| musarana-isla-navidad-1984 | omisión | MEDIA: los cuatro registros desde 1900 incluyen los dos de 1958, sin confirmar | no |
| musarana-isla-navidad-1984 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| cocos-keeling-1970 | atribución | MEDIA: la ruta del barco sale de su historia oficial y del libro de a bordo, no de la nota | no |
| cocos-keeling-1970 | atribución | BAJA: la sospecha del portaaviones es una nota de Hickey anterior a la respuesta de la inteligencia naval | no |
| cocos-keeling-1970 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| sarramea-1957 | cifra/hora | MEDIA: la misma nota fecha el ciclón Gedeon el 5 y el 6 de enero | no |
| sarramea-1957 | omisión | MEDIA: los objetos de 1955 se fueron a gran velocidad, y LDLN 96 trae otro caso con quemadura en La Foa | no |
| sarramea-1957 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| samoa-americana-ss-ventura-1961 | cifra/hora | ALTA: el barco contó 19 minutos y el satélite tardó 12 en el mismo tramo; la ficha no lo decía | no |
| samoa-americana-ss-ventura-1961 | atribución | MEDIA: «sin detenerse» no está en el mensaje | no |
| samoa-americana-ss-ventura-1961 | clasificación | MEDIA: tier A→B (regla 9: sin testigos identificados) | no |
| samoa-americana-ss-ventura-1961 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| saipan-kobler-field-1955 | cifra/hora | MEDIA: en las dos primeras lecturas Venus queda a casi 3 grados del punto anotado | no |
| saipan-kobler-field-1955 | omisión | MEDIA: dónde estaba Rigel con la hora de la tarjeta (44 grados, no 27) | no |
| saipan-kobler-field-1955 | fuente | BAJA: una dirección de la bibliografía ya no respondía; sustituida | no |
| saipan-kobler-field-1955 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| norfolk-1962 | omisión | MEDIA: la misma lista que da «Aircraft» fue objetada por un oficial en 1966 | no |
| norfolk-1962 | atribución | MEDIA: el oficial solo creía que se cuestionaban algunas causas; «the SAAB» no se explica en la nota | no |
| norfolk-1962 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| brasilia-alvorada-1977 | ausencia | MEDIA: «ninguno volvió a ver nada» unía a dos aviones; el de Manaos nunca había visto nada | no |
| brasilia-alvorada-1977 | omisión | MEDIA: la milla de distancia es en pantalla, con altura desconocida, y el nivel que dio el centro explica en parte que el piloto no viera nada | no |
| brasilia-alvorada-1977 | atribución | MEDIA: las cartas del cielo del resumen son de Río; la hora de Venus y Marte solo cuadra como hora local | no |
| brasilia-alvorada-1977 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| gama-1978 | cifra/hora | ALTA: unía el avión visto en un radar con la luz de los oficiales, que son horas distintas | no |
| gama-1978 | omisión | ALTA: faltaban las luces «como de navegación» del jefe de la guardia y el soldado que escribió que no era un avión | no |
| gama-1978 | cifra/hora | ALTA: el sargento y el cabo cuentan al revés el orden de la piedra y el disparo | no |
| gama-1978 | atribución | MEDIA: un técnico no dice que mirara la pantalla | no |
| gama-1978 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| golfo-nuevo-1960 | atribución | MEDIA: «no submarines were found» es una nota de los editores de los documentos diplomáticos, no un papel de 1960 | no |
| golfo-nuevo-1960 | omisión | MEDIA: cita de Clement recortada; faltaba que la información indicaba un submarino | no |
| golfo-nuevo-1960 | omisión | MEDIA: faltaban el contacto de radar que cuenta Time y el análisis del aceite | no |
| golfo-nuevo-1960 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| bahia-blanca-1962 | cifra/hora | MEDIA: las luces anaranjadas del informe naval son dos, no una | no |
| bahia-blanca-1962 | omisión | MEDIA: la luz de la torre cayó al horizonte en 15 segundos, lo que pesa contra Venus | no |
| bahia-blanca-1962 | atribución | MEDIA: que unos vecinos avisaran a Thomé es la versión de Ribera; AFP dice que la notó él | no |
| bahia-blanca-1962 | fuente | MEDIA: el informe de la AARO no abría en su dirección; sustituido por la copia de energy.gov | no |
| bahia-blanca-1962 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| omsk-1989 | cifra/hora | ALTA: Kolchin cita dos artículos, de octubre y de diciembre; no está probado que lo de Surgut fuera la misma noche | no |
| omsk-1989 | fuente | MEDIA: la relación con el Kosmos-2048 es un cálculo propio; se declara en la prosa y en la clase | no |
| omsk-1989 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| norte-de-china-1982 | cifra/hora | ALTA: los misiles UR-100 apenas habrían asomado desde Hebei y no se habrían visto desde Jiangsu | no |
| norte-de-china-1982 | omisión | MEDIA: faltaban las objeciones de Wang Sichao y el análisis presentado en 2010 | no |
| norte-de-china-1982 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| ord-river-1963 | atribución | ALTA: la lista de 1966 no da la causa como firme; la columna se titula «Possible Cause» | no |
| ord-river-1963 | omisión | MEDIA: el humo queda al sureste de Turner, así que las direcciones solo encajan a grandes rasgos | no |
| ord-river-1963 | cifra/hora | MEDIA: la respuesta de Woomera llegó a Canberra el 26; «en tres días» no se sostiene | no |
| ord-river-1963 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| moe-1963 | ausencia | ALTA: el informe sí habla de las vacas; lo que calla es su pánico y al hijo | no |
| moe-1963 | omisión | ALTA: Brew dijo que había dibujado un croquis para los militares | no |
| moe-1963 | omisión | ALTA: el giro que contó Brew es el menos común en los tornados del hemisferio sur; el orquestador rebajó el parche, porque el informe no dice desde dónde se miraba | no |
| moe-1963 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| vasp-169-1982 | omisión | ALTA: Britto escribió que vio Venus aparte y más tenue | no |
| vasp-169-1982 | omisión | ALTA: el comandante de Transbrasil volvió después a la explicación de Venus | no |
| vasp-169-1982 | cifra/hora | MEDIA: el aviso de radar llegó media hora después de la primera consulta, no «más de media hora» después de la luz | no |
| vasp-169-1982 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| mongolia-delta-2010 | atribución | ALTA: la Fuerza Aérea recogió las piezas, pero sus notas no confirman el lanzamiento | no |
| mongolia-delta-2010 | cifra/hora | MEDIA: la hora de la caída sale de la órbita y no podía contarse además como confirmación | no |
| mongolia-delta-2010 | cifra/hora | MEDIA: el GCAT da la reentrada un día después que las demás fuentes | no |
| mongolia-delta-2010 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| madrid-f104-1968 | atribución | MEDIA: a las 11:00 detectaron dos escuadrones, pero a las 19:50 solo uno | no |
| madrid-f104-1968 | cifra/hora | MEDIA: ABC habla de dos horas y APRO de una; el brillo calculado encaja con la segunda | no |
| madrid-f104-1968 | omisión | MEDIA: la nota manuscrita del expediente sobre el globo que vio un Boeing de Lufthansa en Pamplona | no |
| madrid-f104-1968 | atribución | BAJA: no consta que el piloto del F-104 del día 6 fuera otro | no |
| madrid-f104-1968 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| ciampino-1954 | cifra/hora | MEDIA: la ficha de trámite no lleva fecha de evaluación; la que se citaba es la del impreso | no |
| ciampino-1954 | atribución | BAJA: que no parecía una radiosonda lo dice el jefe del destacamento, no la torre | no |
| ciampino-1954 | omisión | BAJA: desde la torre no se oyó nada, al contrario que Chinigo | no |
| ciampino-1954 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| orly-1956 | omisión | ALTA: Aimé Michel da otra versión sobre el radar de Le Bourget | no |
| orly-1956 | atribución | MEDIA: los treinta segundos salen del informe de Desavoye citado por FSR | no |
| orly-1956 | atribución | MEDIA: el bloqueo del radar lo contaron los técnicos, no el piloto | no |
| orly-1956 | cifra/hora | MEDIA: 2.400 km/h es la cifra de casi toda la prensa; 3.600 sale de otro cálculo | no |
| orly-1956 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| perth-1980 | atribución | ALTA: el Macchi despegó tras los primeros avisos del aeropuerto, no tras los cuatro discos | no |
| perth-1980 | atribución | ALTA: el diario anota lo que comunican el radar y la torre | no |
| perth-1980 | cifra/hora | MEDIA: el sondeo de las 8 es de tres horas y media antes de los discos | no |
| perth-1980 | omisión | MEDIA: el viento cambiaba mucho con la altura, y la de las cuatro señales no consta | no |
| perth-1980 | cifra/hora | MEDIA: la familia recordaba gran velocidad y el radar dio 37 km/h | no |
| perth-1980 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| caselle-1973 | cifra/hora | ALTA: Marano habló de veinte minutos; los siete u ocho son de la reconstrucción de Russo | no |
| caselle-1973 | omisión | ALTA: Tracquilio sostuvo que el objeto se fue hacia Voghera y los Alpes | no |
| caselle-1973 | atribución | ALTA: Fiorino acepta Venus solo en parte | no |
| caselle-1973 | omisión | MEDIA: el radar de precisión estaba averiado y no pudo medir alturas | no |
| caselle-1973 | atribución | MEDIA: Russo declara que no da una interpretación | no |
| caselle-1973 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| san-petersburgo-1995 | omisión | ALTA: los controladores dijeron que no parecía un avión tradicional | no |
| san-petersburgo-1995 | atribución | ALTA: que no debía haber aeronaves lo dijeron los militares | no |
| san-petersburgo-1995 | cifra/hora | ALTA: la luz de Kronstadt tuvo dos apariciones, a las 19:10 y a las 19:30 | no |
| san-petersburgo-1995 | atribución | MEDIA: el código 30378 salió al consultar el sistema, no era lo que mostraba la pantalla | no |
| san-petersburgo-1995 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| bogota-hk1273-1977 | omisión | MEDIA: la versión de Creighton describe un rumbo recto de oeste a este | no |
| bogota-hk1273-1977 | cifra/hora | MEDIA: los siete minutos de vuelo salen de IUR | no |
| bogota-hk1273-1977 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| calama-f5-1978 | cifra/hora | ALTA: a la altura medida, el globo de Brasil habría pasado antes de las 15:15, no al anochecer | no |
| calama-f5-1978 | omisión | ALTA: el resumen callaba que sus operadores dieron el vuelo por terminado el día 15 | no |
| calama-f5-1978 | cifra/hora | MEDIA: la nota de 1979 solo dice diciembre; «finales» es del recopilador | no |
| calama-f5-1978 | omisión | MEDIA: Muray da el nombre del general que confirmó los dos casos | no |
| calama-f5-1978 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| santiago-1985 | omisión | ALTA: el mapa del informe pone el objeto 2 junto a la costa a una hora que parece 18:50, contra el viento | no |
| santiago-1985 | cifra/hora | MEDIA: el final del segundo vuelo francés lleva dudas en el catálogo | no |
| santiago-1985 | atribución | MEDIA: un autor del informe dijo que se publicó a título personal | no |
| santiago-1985 | omisión | MEDIA: Noel no vio los objetos ese día | no |
| santiago-1985 | atribución | BAJA: los dos millones de testigos son de Huneeus, no del informe | no |
| santiago-1985 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| yacanto-1960 | atribución | ALTA: a Robinson se le ponía en boca un argumento del pie de foto de UFO Press; él y Janosch hablan de engaño | no |
| yacanto-1960 | atribución | ALTA: UFO Press 11 solo da el segundo informe de GSW, no los dos | no |
| yacanto-1960 | omisión | ALTA: Roncoroni escribió que no había dado a GSW los datos del testigo; Ballester Olmos dice lo contrario | no |
| yacanto-1960 | atribución | BAJA: The Black Vault publica un artículo basado en el de 1977, no otra versión | no |
| yacanto-1960 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| jacinto-arauz-1962 | atribución | ALTA: Uriondo trabajó con fuentes de prensa; no consta que hablara con los testigos | no |
| jacinto-arauz-1962 | atribución | ALTA: la idea del gran meteoro es de una nota de la época, no del observatorio de Córdoba | no |
| jacinto-arauz-1962 | omisión | MEDIA: faltaban el análisis de Puerto Belgrano, que el capitán decía haber visto objetos y que Tomassini contó dos | no |
| jacinto-arauz-1962 | fuente | MEDIA: el boletín de la SBEDV se citaba sin estar en las fuentes; la tosca tampoco tenía fuente | no |
| jacinto-arauz-1962 | ausencia | BAJA: «nadie propuso» pasa a forma impersonal | sí |
| jacinto-arauz-1962 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| punta-arenas-1968 | clasificación | ALTA: tier A a B; los pilotos son un solo testimonio y el grupo de la carretera no consta que viera lo mismo | no |
| punta-arenas-1968 | atribución | ALTA: quien dejó de mirar por el aterrizaje fue Tiviroli | no |
| punta-arenas-1968 | cifra/hora | ALTA: Quezada vio un objeto y, 40 km después, otros dos; la altura de Sirio y la fecha del informe del agregado estaban mal por poco | no |
| punta-arenas-1968 | omisión | MEDIA: Guardabassi descartó un astro y se declaró aficionado al tema; la APRO da otra altura | no |
| punta-arenas-1968 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| mendoza-1968 | omisión | ALTA: la prensa de agosto de 1968 dio la radiactividad por comprobada; el comunicado habla también de mitomanía | no |
| mendoza-1968 | ausencia | ALTA: «nadie la acusó de mentir» no tenía fuente | no |
| mendoza-1968 | cifra/hora | ALTA: las antenas ya están en el relato de 1968; el comunicado es anterior a la retractación de los empleados | no |
| mendoza-1968 | atribución | MEDIA: la hipótesis del encierro es de la prensa; Banchs la recoge | no |
| mendoza-1968 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| kadori-1954 | cifra/hora | ALTA: las 500 yardas eran la distancia al testigo, no la altura; el tamaño aparente salía mal | no |
| kadori-1954 | omisión | MEDIA: los vecinos y el hombre santo de Mangalda también dijeron verlo | no |
| kadori-1954 | atribución | MEDIA: Chatterjee contó la historia en persona en Calcuta, en viaje de negocios | no |
| kadori-1954 | fuente | MEDIA: los errores de copias posteriores no tenían fuente; se cambió el enlace por la versión completa de la noticia | no |
| kadori-1954 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| shillong-1967 | cifra/hora | ALTA: la aldea es Laitkroh, no Laitkor; cambian nombre y coordenadas | no |
| shillong-1967 | atribución | MEDIA: el ministro habló de un fenómeno meteorológico, sin decir remolino | no |
| shillong-1967 | omisión | MEDIA: el objeto habría rondado media hora, dato que no favorece al remolino | no |
| shillong-1967 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| mackay-dc3-1953 | ausencia | ALTA: la ficha decía que el caso no estaba en los expedientes de la Fuerza Aérea; está en el informe de Turner de 1954 (A703 554/1/30 parte 1) | no |
| mackay-dc3-1953 | clasificación | ALTA: el classBasis decía que ninguna fuente propone causa; Turner consideró un reflejo y lo descartó | no |
| mackay-dc3-1953 | atribución | MEDIA: los cinco minutos salen del archivo oficial, no de resúmenes posteriores | no |
| mackay-dc3-1953 | cifra/hora | MEDIA: alturas de Venus, Júpiter y Marte mal descritas | no |
| mackay-dc3-1953 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| zanthus-1968 | ausencia | ALTA: se afirmaba que la Fuerza Aérea no entrevistó a los pilotos; Gardin dijo en 2011 que sí | no |
| zanthus-1968 | omisión | MEDIA: Shough reconoce que el caso está lejos de explicarse con facilidad como espejismo | no |
| zanthus-1968 | omisión | MEDIA: el informe de Smith concluye que eran aeronaves; la prensa le atribuye lo contrario | no |
| zanthus-1968 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| canberra-aeropuerto-1965 | ausencia | ALTA: se decía que los documentos no hablan del avión militar; la Fuerza Aérea lo negó por carta en 1970 | no |
| canberra-aeropuerto-1965 | omisión | ALTA: Lindeman precisó que no era un simple punto, dato contrario a Venus | no |
| canberra-aeropuerto-1965 | cifra/hora | ALTA: la estación no debía captar la señal hasta las 11:35 | no |
| canberra-aeropuerto-1965 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| burkes-flat-1966 | omisión | ALTA: Sullivan escribió que avisó a la policía y al diario antes del accidente | no |
| burkes-flat-1966 | omisión | ALTA: Sullivan dijo que no había rastros de animales junto a la huella | no |
| burkes-flat-1966 | atribución | MEDIA: es un hermano quien cree que la testigo confundió la torre con un ovni | no |
| burkes-flat-1966 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| ca933-mongolia-interior-1985 | cifra/hora | ALTA: el cálculo del cohete se daba por más exacto de lo que es; el rumbo solo coincide a medias | no |
| ca933-mongolia-interior-1985 | omisión | MEDIA: AP y Good sitúan el avión sobre Lanzhou, a 380 km de las coordenadas | no |
| ca933-mongolia-interior-1985 | atribución | MEDIA: la traducción no es del CUFOS, y quien dijo que no había aviones fue la Fuerza Aérea | no |
| ca933-mongolia-interior-1985 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| changping-1980 | omisión | ALTA: según una versión el objeto desapareció a los 40 minutos, con Venus todavía a la vista | no |
| changping-1980 | atribución | BAJA: lo de primera foto lo decía el diario, no consta que fuera el titular | no |
| changping-1980 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| roosevelt-rio-1956 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| paraiba-do-sul-1954 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| sao-sebastiao-1956 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| naviero-1967 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| paracuru-1960 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| via-anchieta-1961 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| cheliabinsk-l29-1989 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| murmansk-globo-1990 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| konantsevo-1989 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| moscu-1980 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| roosevelt-rio-1956 | omisión | ALTA: la búsqueda en los libros del buque es general, no de julio de 1956, y Grusinski sostiene que los incidentes se quitaron | no |
| roosevelt-rio-1956 | omisión | La propia página presenta los dos relatos como sucesos distintos, y Treadwell escribe que el contacto por radar fue casi imposible | no |
| paraiba-do-sul-1954 | cifra/hora | La ficha exageraba los cambios de una versión a otra y fechaba mal la noticia de Keyhoe: la supo el mismo 21 de noviembre | no |
| paraiba-do-sul-1954 | atribución | La carta de Fontes se conoce en extracto y no dice si habló con los tripulantes | no |
| naviero-1967 | omisión | Los testigos descartaron una ballena y un submarino corriente | no |
| naviero-1967 | ausencia | El diario de navegación: la fuente no lo cita, no dice que no se publicara | no |
| sao-sebastiao-1956 | omisión | ALTA: faltaba O Globo del 17 de agosto de 1957, con cazas y tres militares en la playa y un hotelero que vio el aparato | no |
| sao-sebastiao-1956 | omisión | ALTA: Guimarães también dio conferencias; la ficha decía que era distinto de los demás | no |
| sao-sebastiao-1956 | atribución | La frase de Time solo se conoce por la cita de la SBEDV | no |
| paracuru-1960 | cifra/hora | ALTA: eran 18 kilómetros, no 8; la perforación de la página tapaba el 1 | no |
| paracuru-1960 | omisión | ALTA: a la misma hora se vieron luces en ciudades muy alejadas; el orquestador halló además un Titan I lanzado hacia Ascensión 35 minutos antes | no |
| paracuru-1960 | atribución | Más de cien vecinos confirmaron el suceso a la Folha, que no los nombra; Fontes cita una fuente confidencial | no |
| via-anchieta-1961 | omisión | ALTA: O Globo dice que el objeto maniobró tres horas, y a las 5:30 todavía era de noche | no |
| via-anchieta-1961 | léxico/voz | Los «fiscais» son inspectores, no fiscales | no |
| murmansk-globo-1990 | omisión | ALTA: StratoCat dice que el globo siguió unos días hacia el sur después de Múrmansk, y no encaja con el derribo del día siguiente | no |
| murmansk-globo-1990 | atribución | La hipótesis de la vigilancia de Plesetsk se dedujo de las características del globo, según NVO | no |
| moscu-1980 | ausencia | ALTA: «la prensa soviética no publicó nada» no lo dice ninguna fuente, y en 1977 sí publicó | no |
| moscu-1980 | cifra/hora | La estimación previa de Oberg era de 65 grados y la del satélite, 62,8; el artículo es de enero de 1983 | no |
| konantsevo-1989 | atribución | ALTA: la hipnosis la hizo el equipo de Milkhiker, no el grupo de Yaroslavl | no |
| konantsevo-1989 | omisión | ALTA: el boletín de Yaroslavl concluyó que los sucesos ocurrieron; la ficha solo contaba su duda | no |
| konantsevo-1989 | atribución | La sospecha del cine fue de otro periodista, no del autor de la crónica | no |
| cheliabinsk-l29-1989 | omisión | ALTA: Haines anotó que el tamaño aparente daba un objeto demasiado grande | no |
| cheliabinsk-l29-1989 | omisión | ALTA: Haines cambió de opinión sobre las microondas entre un artículo y otro | no |
| cheliabinsk-l29-1989 | atribución | Ninguna fuente da horas de vuelo; solo años de experiencia | no |
| murmansk-globo-1990 | visual | El orquestador preparó una recreación y E53 la frenó: había documento de la CIA; abre con un recorte de su relato | sí |
| barbados-1984 | atribución | ALTA: «nadie vio los objetos, según el cable»; el cable no dice nada sobre testigos a simple vista | no |
| barbados-1984 | cifra/hora | ALTA: «rumbo y velocidad coherentes durante dos horas»; el cable da la velocidad solo al principio y el grupo se divide | no |
| barbados-1984 | atribución | El rechazo de las hipótesis es del primer ministro y del jefe del Estado Mayor; Keaney defendió lo que vio en el radar | no |
| barbados-1984 | clasificación | La lectura de las estelas como efecto del radar era una inferencia dada como conclusión | no |
| barbados-1984 | omisión | Un lector del blog dijo en 2011 haber visto luces; también había un portaaviones francés en la región | no |
| la-paz-illimani-1973 | atribución | La confusión entre F-86 y F-100 por el nombre es una posibilidad, no un hecho | no |
| la-paz-illimani-1973 | cifra/hora | Altura de Venus: entre 39 y 65 grados según la hora | no |
| lago-qarun-1977 | omisión | ALTA: el GCAT anota tres caídas el 7 de marzo, no dos, y las dos etapas iban casi hacia el este | no |
| lago-qarun-1977 | cifra/hora | La página impresa de IUR es la 2, no la 3; el punto del mapa estaba a 55 km del lago y no a 100 | no |
| chortiatis-1981 | omisión | ALTA: algunos vecinos pensaron en un truco turco, ruso o estadounidense, y la ficha decía que solo hubo una explicación | no |
| chortiatis-1981 | atribución | ALTA: el resumen decía que la policía no halló nada; varias patrullas dijeron ver las luces | no |
| chortiatis-1981 | atribución | El título unía los ecos del radar y las luces, que la revista pide no dar por el mismo objeto | no |
| chortiatis-1981 | cifra/hora | Édessa está a unos 90 km de la base, no a 75 | no |
| lituania-vuelo-831-1976 | atribución | La fuente está tachada: no consta que fuera una persona ni cuándo se recogió el relato | no |
| lituania-vuelo-831-1976 | omisión | El informe no da el huso; con la hora de Londres el Sol ya se había puesto | no |
| maiquetia-1976 | atribución | El X-15 no desmiente a los expertos: la nota habla de lo que volaba en 1976 | no |
| maiquetia-1976 | atribución | El Nacional solo se conoce a través de la agencia DPA, y el resumen no lo decía | no |
| maiquetia-1976 | ausencia | La falta de estampido no prueba nada sin la altura, que el despacho no da | no |
| maiquetia-1976 | cifra/hora | 5.000 km/h son casi 1,4 km por segundo; el servicio de recortes es un número doble, abril y mayo | no |
| barbados-1984 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| la-paz-illimani-1973 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| lago-qarun-1977 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| chortiatis-1981 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| lituania-vuelo-831-1976 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| maiquetia-1976 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| pork-chop-delta-1953 | atribución | ALTA: el expediente de Blue Book trata solo de los objetos del radar; el objeto blanco no aparece en él | no |
| pork-chop-delta-1953 | atribución | ALTA: la descripción sale de extractos del informe de inteligencia que entregó un portavoz, no de una entrevista del corresponsal | no |
| pork-chop-delta-1953 | atribución | ALTA: el 20 de abril preguntó el Mando de Defensa Aérea; la petición del centro de Blue Book es del 29 | no |
| pork-chop-delta-1953 | ausencia | MEDIA: «nadie volvió a preguntarles» no lo dice ninguna fuente | no |
| sinuiju-b29-1952 | atribución | ALTA: «sobre Antung» es del resumen del centro de inteligencia; los cables y el informe dan la misma cuadrícula | no |
| sinuiju-b29-1952 | atribución | ALTA: el informe no dice que faltara tiempo para analizar las señales, sino que no se pudieron contrarrestar | no |
| sinuiju-b29-1952 | atribución | MEDIA: ningún documento dice que el navegante estuviera deslumbrado | no |
| sinuiju-b29-1952 | clasificación | El reparto daba demasiado peso a la causa corriente frente al misil que propone la fuente | no |
| takala-1956 | cifra/hora | ALTA: el 26 de enero es la retransmisión desde Washington, no la salida del cable de Kabul | no |
| takala-1956 | atribución | ALTA: la nota de Bakhtar la envió el agregado aéreo, no la embajada | no |
| kimpo-disco-1952 | atribución | MEDIA: el informe no dice quién dibujó los croquis | no |
| kimpo-disco-1952 | omisión | MEDIA: faltaban el avance contra el viento y el cambio de tamaño aparente, y dos de los cuatro croquis no están en la copia | no |
| nemuro-radar-1978 | cifra/hora | ALTA: las tres salidas no acabaron igual; en la primera el objeto siguió en las pantallas de tierra | no |
| nemuro-radar-1978 | atribución | MEDIA: la nota no dice si se buscó a simple vista, y cita a Takanashi como fuente, no como autor | no |
| chitose-radar-1947 | omisión | MEDIA: se indicó que era más de un objeto, y el memorando apoya su conclusión en la pericia de los operadores | no |
| chitose-radar-1947 | clasificación | El reparto daba demasiado peso a causas que ninguna fuente examinó | no |
| tsushima-radar-1952 | omisión | MEDIA: el informe y uno de los operadores no coinciden en cuánto duraban los ecos | no |
| tsushima-radar-1952 | atribución | MEDIA: el rebote era una explicación del redactor que solo vale con una geometría que el informe no da | no |
| korat-1954 | ausencia | MEDIA: «llegaron muy pocos avisos» no lo dice ninguna fuente, y el boletín habla de un aumento | no |
| saigon-1967 | atribución | MEDIA: Hynek no preguntó lo que decía la ficha, y el testigo no negó la estela ni las chispas: no las mencionó | no |
| saigon-1967 | cifra/hora | MEDIA: la ventana horaria de dos restos espaciales incluye el suceso; lo que los descarta es la velocidad | no |
| al-mukalla-1974 | cifra/hora | MEDIA: la Luna salió una hora y media después del ocaso, y el punto del mapa caía en el mar | no |
| al-mukalla-1974 | léxico/voz | MEDIA: la contradicción de las medidas se afirmaba sin reserva; puede haber un triángulo en cada sitio | no |
| takala-1956 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| sinuiju-b29-1952 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| pork-chop-delta-1953 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| kimpo-disco-1952 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| nemuro-radar-1978 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| chitose-radar-1947 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| tsushima-radar-1952 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| korat-1954 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| saigon-1967 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| al-mukalla-1974 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| pork-chop-delta-1953 | visual | E53 frenó la recreación por el expediente del radar; se exime porque no trata del objeto que vieron los aviadores | sí |
| lisboa-tap-1976 | cifra/hora | ALTA: la hora del catálogo va al menos cuatro minutos por delante de la caída calculada, y la ficha decía que coincidía | no |
| lisboa-tap-1976 | omisión | ALTA: el dibujo llena de luces las dos ventanillas; tampoco encaja el tamaño, no solo la distancia | no |
| lisboa-tap-1976 | omisión | Weinstein habla de filas de luces rojas y blancas, y Molczan da otra hora de caída, la 01:29 | no |
| lisboa-tap-1976 | ausencia | La carta de vuelo lleva dos firmas ilegibles; el informe del controlador está en los archivos de Bosga | no |
| lisboa-tap-1976 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| maastricht-swissair-1977 | atribución | ALTA: la velocidad la dio un radar militar, no los controladores, y ninguna fuente dice que la señal diera vueltas | no |
| maastricht-swissair-1977 | omisión | ALTA: RR0 da las dos velocidades; la ficha las presentaba como versiones sucesivas | no |
| maastricht-swissair-1977 | atribución | Los resúmenes del documental no dicen que Schmid fuera entrevistado | no |
| maastricht-swissair-1977 | atribución | Solo el segundo destello lo vieron los tres tripulantes | no |
| maastricht-swissair-1977 | léxico/voz | E52 frenó «eco» y «blanco» por jerga; quedó «señal» | sí |
| maastricht-swissair-1977 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| checoslovaquia-aerodromo-1959 | atribución | ALTA: el libro de Timothy Good citado era otro: Need to Know (2007), no Above Top Secret | no |
| checoslovaquia-aerodromo-1959 | atribución | ALTA: el artículo no declara ironía; que el final sea una broma es una lectura | no |
| checoslovaquia-aerodromo-1959 | omisión | La revista sostiene que la veracidad de los testigos excluye todo error | no |
| checoslovaquia-aerodromo-1959 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| elmas-1977 | omisión | ALTA: Gente añadió que aquella tarde no navegaba ningún portaaviones por la zona | no |
| elmas-1977 | atribución | ALTA: el relato del posquemador no es un resumen acreditado del informe de Zoppi; no cita su fuente | no |
| elmas-1977 | atribución | ALTA: las cartas a la prensa eran una campaña del propio Centro Ufologico Nazionale | no |
| elmas-1977 | omisión | A Gente, Zoppi le habló de un efecto óptico, no de un reactor | no |
| elmas-1977 | cifra/hora | La primera observación es a las 17:35 o a las 17:48 según la fuente | no |
| elmas-1977 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| san-benedetto-1978 | cifra/hora | ALTA: de los cinco tripulantes de la patrullera, uno iba en la sala de máquinas | no |
| san-benedetto-1978 | atribución | ALTA: «slave» es eslavas: la interferencia se atribuyó a una estación yugoslava | no |
| san-benedetto-1978 | omisión | ALTA: L'Espresso habla de cargas submarinas detonadas en la zona | no |
| san-benedetto-1978 | atribución | La idea de la bengala la da un artículo de 2019, no la tripulación | no |
| san-benedetto-1978 | omisión | Hay dos versiones de lo que hicieron las luces de Pallesca | no |
| san-benedetto-1978 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| goose-bay-2016 | atribución | El título unía los tres avisos a una luz giratoria; Lufthansa solo vio «algo» | no |
| goose-bay-2016 | ausencia | «Ninguna fuerza aérea reconoció tener un avión allí» pasó a forma impersonal | no |
| goose-bay-2016 | omisión | El registro oficial advierte que sus datos son preliminares | no |
| goose-bay-2016 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| columbia-britanica-2016 | cifra/hora | El Sol se había puesto una hora antes, no «hacía poco» | no |
| columbia-britanica-2016 | ausencia | Que nadie entrevistara a la tripulación vale solo para los documentos publicados | no |
| columbia-britanica-2016 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| lago-ontario-2016 | omisión | Unos correos que leyó CTV dicen que un radar militar pudo captar el objeto | no |
| lago-ontario-2016 | ausencia | «Nadie recogió restos» pasó a forma impersonal | no |
| lago-ontario-2016 | cifra/hora | Porter habló ese mismo día, no esa misma mañana; la autonomía de los drones no tenía fuente | no |
| lago-ontario-2016 | clasificación | La causa ordinaria bajó de 0,92 a 0,88 por ser el globo una propuesta débil | no |
| lago-ontario-2016 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| fort-macleod-1956 | atribución | Maccabee descartó el falso sol y el lago; el plasma solo le pareció difícil de sostener | no |
| fort-macleod-1956 | cifra/hora | A las 19:20 el Sol estaba a unos 10 grados, no a veinte minutos de ponerse | no |
| fort-macleod-1956 | cifra/hora | La luz duró al menos 45 segundos, no 45 segundos | no |
| fort-macleod-1956 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| ramore-1953 | omisión | Los dos dentistas, no uno, dijeron ver la Luna aparte | no |
| ramore-1953 | atribución | En el artículo de Ruppelt las cajas eran de botellas vacías y las halló el oficial de inteligencia | no |
| ramore-1953 | omisión | Varios testigos señalaron el nordeste, no el este-sureste | no |
| ramore-1953 | atribución | La ilusión por las nubes la propone el instructor; el capitán Savino no la aceptó | no |
| ramore-1953 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| thunder-bay-737-1987 | atribución | La velocidad la dan las fuentes, no la pantalla | no |
| thunder-bay-737-1987 | atribución | El caso no depende solo de la revista: el comandante habló con la prensa local | no |
| thunder-bay-737-1987 | cifra/hora | El 6 de mayo puede ser la fecha del vuelo o la del diario | no |
| thunder-bay-737-1987 | ausencia | El alcance de la pantalla no consta | no |
| thunder-bay-737-1987 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| anglia-oriental-1984 | cifra/hora | La pista 27 se aproxima hacia el oeste, casi contra el viento: el globo encaja peor de lo escrito | no |
| anglia-oriental-1984 | atribución | La frase de «caso creíble» es de David Clarke en AP, no de la prensa | no |
| anglia-oriental-1984 | omisión | Los otros dos controladores dijeron primero al jefe que se equivocaba | no |
| anglia-oriental-1984 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| leicestershire-1978 | omisión | Existe un informe local con 67 avisos, tres fotos y una película; la ficha se reescribió con él | no |
| leicestershire-1978 | ausencia | Se negaban pruebas y respuestas del aeropuerto que el informe recoge | no |
| leicestershire-1978 | atribución | Las luces perdían y ganaban intensidad; no bajaban y subían | no |
| leicestershire-1978 | tier | B a A: decenas de testigos independientes y prensa con nombres a los dos días | no |
| leicestershire-1978 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| girdle-ness-thrift-1963 | cifra/hora | Flying Saucer Review lo publicó en marzo-abril de 1964, no en enero-febrero | no |
| girdle-ness-thrift-1963 | cifra/hora | El capitán buscó casi tres horas; las ocho de retraso incluyen el mal tiempo | no |
| girdle-ness-thrift-1963 | omisión | El viento del norte haría improbable una luz arrastrada hacia la popa | no |
| girdle-ness-thrift-1963 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| silpho-1957 | omisión | La cubierta tenía un trozo fundido de metal y plástico | no |
| silpho-1957 | atribución | Las altas temperaturas las descartó un metalúrgico, no el laboratorio de Manchester | no |
| silpho-1957 | ausencia | «La única parte cuyo paradero se conoce» pasó a forma impersonal | no |
| silpho-1957 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| haselbach-1950 | atribución | ALTA: la declaración jurada solo se conoce por la prensa; el expediente de Blue Book no guarda copia | no |
| haselbach-1950 | cifra/hora | La edad y los hijos de Linke venían de la prensa: tenía 49 años recién cumplidos y cuatro hijos en 1950 | no |
| haselbach-1950 | omisión | Bloecher cuenta el viaje al revés y 25 minutos de observación; «sartén» era un calentador de cama | no |
| haselbach-1950 | atribución | El parecido con Spitzbergen lo notó antes Loren Gross; Bloecher lo dio por auténtico, no solo por sincero | no |
| haselbach-1950 | atribución | Lo dicho por Kevin Randle no tenía su fuente en la lista | no |
| haselbach-1950 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| essen-1943 | atribución | ALTA: Cockcroft era piloto con nivel de instructor enviado a observar una técnica, no un alumno | no |
| essen-1943 | atribución | Los reflectores y el humo no estaban en la carta | no |
| essen-1943 | omisión | Dudaba del número de aberturas y de si había otra fila; un Ju 88 los atacó | no |
| essen-1943 | cifra/hora | La fecha de la incursión, del 27 al 28 de mayo, no tenía fuente en la lista | no |
| essen-1943 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| ramstein-1962 | ausencia | ALTA: «el radar no aportó datos»: el mensaje no menciona ningún radar | no |
| ramstein-1962 | atribución | ALTA: Lowery comparó el tamaño con el de un misil, no con el de un dardo | no |
| ramstein-1962 | atribución | La tarjeta dice que debió comprobarse en la base, no que nadie lo comprobara | no |
| ramstein-1962 | atribución | La tarjeta descarta también los misiles guiados por radar | no |
| ramstein-1962 | cifra/hora | «Al mediodía» eran las 13:35 | no |
| ramstein-1962 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| gesten-1957 | omisión | ALTA: Flying Saucer Review habla de seres dentro del objeto de Jordrup | no |
| gesten-1957 | atribución | ALTA: el cruce del camino y la posible parada solo están en una de las dos versiones | no |
| gesten-1957 | cifra/hora | El 21 de noviembre fue jueves, y choca con «no habló hasta el jueves» | no |
| gesten-1957 | atribución | «Poco común entre los avisos daneses» no lo decía ninguna fuente | no |
| gesten-1957 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| bergen-1959 | cifra/hora | «Cinco veces en media hora»: la noticia no da la duración total | no |
| bergen-1959 | atribución | El apellido tomado del lugar era una suposición | no |
| bergen-1959 | cifra/hora | Un paso de satélite por lo alto dura unos siete minutos; los rumbos del Sputnik 3 estaban mal dichos | no |
| bergen-1959 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| matosinhos-1965 | omisión | La testigo dijo que venía del mar, pero señaló al noreste, cerca de donde brillaba Júpiter | no |
| matosinhos-1965 | omisión | En la versión de Associated Press el objeto está a bastante altura, no sobre los árboles | no |
| matosinhos-1965 | atribución | La radio hizo un ruido fuerte, no un zumbido; la testigo se impresionó, no se asustó | no |
| matosinhos-1965 | atribución | Ninguna fuente dice que la coincidencia con las Azores causara la difusión | no |
| matosinhos-1965 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| norrtalje-1960 | atribución | ALTA: las fotos conocidas se describen como manchas y discos con cúpula, no como puntos de luz | no |
| norrtalje-1960 | atribución | «Muchos aficionados» buscando el satélite: ninguna fuente lo dice | no |
| norrtalje-1960 | omisión | Esa noche seguían en órbita el Sputnik 3 y el Discoverer 8 | no |
| norrtalje-1960 | atribución | «1960 Alpha» no consta como nombre provisional | no |
| norrtalje-1960 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| backsjon-1999 | atribución | ALTA: Jansson confirmó las entrevistas y la búsqueda, no las versiones falsas | no |
| backsjon-1999 | omisión | El testigo que cruzó en bote, la aerolínea que dudaba del hielo y el fondo que pudo ocultar el objeto | no |
| backsjon-1999 | atribución | El blanco de ejercicios perdido no lo propone ninguna fuente | no |
| backsjon-1999 | cifra/hora | La búsqueda empieza el 12 o el 13 de septiembre según la fuente | no |
| backsjon-1999 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera en los dos idiomas | no |
| hallett-1962 | omisión | MEDIA: los analistas de Blue Book echaban en falta la ruptura y los tonos rojos de una reentrada | no |
| hallett-1962 | atribución | Sparks sugirió la reentrada y Molczan la incluye en una lista; la ficha decía «identifican» | no |
| hallett-1962 | ausencia | «No tenía cómo saberlo»: un mensaje de junio de 1962 había desclasificado la correspondencia sobre el satélite | no |
| hallett-1962 | clasificación | Tier S por las reglas 3 y 7: fotografía de la cámara de auroras de la base, con su operador científico (Gadsden) y el parte naval del mismo día | no |
| epsom-hotel-retreat-1965 | cifra/hora | ALTA: el resumen lo fechaba el 23 de mayo; fue pasada la medianoche, el 24 | no |
| epsom-hotel-retreat-1965 | omisión | ALTA: faltaba que la Fuerza Aérea dijo que nadie le había pedido investigar, en contra de NICAP | no |
| epsom-hotel-retreat-1965 | atribución | El anillo lo midió la policía, no Norman; Tilse escribió que el suelo no estaba chamuscado | no |
| epsom-hotel-retreat-1965 | ausencia | «Las pruebas nunca se analizaron» no tenía fuente | no |
| wonthaggi-1963 | omisión | ALTA: faltaba la respuesta del Departamento del Aire a Norman, en el mismo expediente | no |
| wonthaggi-1963 | atribución | Que no había globos ni aviones solo consta por Sylvia Sutton, no por una declaración oficial | no |
| wonthaggi-1963 | cifra/hora | La Luna se puso a las 19:24, no estaba a punto de ponerse a las 18:45 | no |
| kalgoorlie-1976 | atribución | Las 12:15 de una revista eran la hora de la medición, no la del objeto | no |
| kalgoorlie-1976 | ausencia | «Nadie más vio los óvalos» pasa a «no se conoce otro testigo» | no |
| darling-downs-1969 | atribución | ALTA: la aviación civil y la oficina meteorológica lo plantearon como posible, no lo afirmaron | no |
| darling-downs-1969 | omisión | Brunt advirtió que un globo de Christchurch habría tenido que dar casi la vuelta al mundo | no |
| haiti-pan-am-440-1980 | omisión | ALTA: las tres tripulaciones ponían la luz a su altura o por debajo, muy bajo para un meteoro | no |
| haiti-pan-am-440-1980 | atribución | La revista habló con un tripulante de cada avión, no con las tres tripulaciones | no |
| haiti-pan-am-440-1980 | clasificación | Tier A bajado a B: solo Garber tiene nombre y no hay documento oficial | no |
| groendal-1978 | omisión | ALTA: tres trabajadores forestales estaban ese feriado a unos dos kilómetros | no |
| groendal-1978 | atribución | ALTA: las ocho marcas son del sargento, las nueve del geólogo y los 200 metros de la madre | no |
| groendal-1978 | cifra/hora | De las nueve huellas solo cuatro eran casi ovaladas | no |
| silverton-bronkhorstspruit-1965 | omisión | Otros avisos de esa noche en la misma revista, entre ellos una «bola roja» hacia Pretoria | no |
| silverton-bronkhorstspruit-1965 | atribución | El encaje de la gasolina con el color y los diez segundos era razonamiento sin fuente | no |
| rosmead-1972 | ausencia | ALTA: «el resultado del análisis no se conoce» era falso; el laboratorio de la policía habló de marcas de pico | no |
| rosmead-1972 | atribución | ALTA: ninguna fuente dice que Van Heerden no consiguiera imitar los agujeros con una pala | no |
| rosmead-1972 | clasificación | ALTA: la clase pasa de fenómeno natural a posible fraude, con segundo paso de verificación | no |
| hallett-1962 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera | no |
| epsom-hotel-retreat-1965 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera | no |
| wonthaggi-1963 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera | no |
| kalgoorlie-1976 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera | no |
| darling-downs-1969 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera | no |
| haiti-pan-am-440-1980 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera | no |
| groendal-1978 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera | no |
| silverton-bronkhorstspruit-1965 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera | no |
| rosmead-1972 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa entera | no |
| punta-medanos-1963 | cifra/hora | ALTA: las agujas se desviaron 25° a estribor, no hacia el este | no |
| punta-medanos-1963 | atribución | ALTA: la ficha daba por simultáneos el desvío y el avistamiento; el informe solo dice que la mayor desviación coincidió con el paso del objeto | no |
| punta-medanos-1963 | atribución | Pagani era capitán de corbeta, no «capitán» | no |
| punta-medanos-1963 | cifra/hora | La latitud leída por extracción automática es 43° 35' S, no 43 justos | no |
| punta-medanos-1963 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa de los dos idiomas | no |
| rally-bahia-blanca-1978 | omisión | ALTA: los tres primeros puestos de control no vieron pasar el auto, y Vera habló en 2023 de una grúa o un camión | no |
| rally-bahia-blanca-1978 | omisión | Moya vio a Acevedo rígido al principio; la ficha decía que dejó de verlo | no |
| rally-bahia-blanca-1978 | cifra/hora | La llegada a la estación va de las 4:47 a las 5:10 según la fuente | no |
| rally-bahia-blanca-1978 | omisión | El encargado de la estación no dio importancia al episodio | no |
| rally-bahia-blanca-1978 | cifra/hora | El tanque auxiliar es de 200 litros en Crónica y de 40 en UFO Press | no |
| rally-bahia-blanca-1978 | atribución | El memorando empieza a las 5:00 sin decir que sea la hora de llegada | no |
| rally-bahia-blanca-1978 | omisión | Las versiones tardías cambian la hora y el tanque que apareció vacío | no |
| rally-bahia-blanca-1978 | omisión | Faltaba el corredor ecuatoriano al que le impresionaron la hora y el cuentakilómetros | no |
| rally-bahia-blanca-1978 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa de los dos idiomas | no |
| viedma-1976 | cifra/hora | ALTA: las observaciones del aeropuerto muestran una baja de presión gradual, no brusca | no |
| viedma-1976 | cifra/hora | A las 7 Júpiter seguía visible y el Sol salía a las 8:36; la hora del diario no encaja | no |
| viedma-1976 | omisión | Según los meteorólogos, todas las luces tenían destellos rojos y verdes | no |
| viedma-1976 | omisión | Uno de los objetos era mayor y los otros dos lo escoltaban | no |
| viedma-1976 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa de los dos idiomas | no |
| chascomus-teletransportacion-1968 | atribución | Salió en varios diarios el mismo día; la ficha solo nombraba La Razón | no |
| chascomus-teletransportacion-1968 | omisión | El comisario dijo que gente sensata daba el hecho por cierto, sin hallar testigos | no |
| chascomus-teletransportacion-1968 | omisión | Chionetti cuenta que Uset usó una agencia de noticias y el servicio de inteligencia | no |
| chascomus-teletransportacion-1968 | cifra/hora | La confesión a Chionetti es de comienzos de los ochenta; «décadas después» no valía | no |
| chascomus-teletransportacion-1968 | atribución | La cita de Uset está publicada en inglés y no se puede dar como literal en español | no |
| chascomus-teletransportacion-1968 | atribución | El cable es de Reuters; la que desmiente es la embajada | no |
| chascomus-teletransportacion-1968 | léxico/voz | «La fuente del engaño» podía leerse como su autor | no |
| chascomus-teletransportacion-1968 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa de los dos idiomas | no |
| villa-carlos-paz-1968 | léxico/voz | «Su padre» podía leerse como el de la joven; era el del investigador | no |
| villa-carlos-paz-1968 | omisión | El jefe de la comisaría creía sincera a la testigo | no |
| villa-carlos-paz-1968 | omisión | En la versión de 1968 el murmullo era ininteligible; en 1981 hablaba en español | no |
| villa-carlos-paz-1968 | cifra/hora | La cabeza quedó a 20 o 25 cm del suelo | no |
| villa-carlos-paz-1968 | omisión | Unos lugareños situaban dos luces rojas a las 22 de la víspera | no |
| villa-carlos-paz-1968 | cifra/hora | El baldío lindaba con la casa de la vecina y con la zona de las luces | no |
| villa-carlos-paz-1968 | atribución | La sospecha de fraude es una sola frase del artículo de 1986 | no |
| villa-carlos-paz-1968 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa de los dos idiomas | no |
| duas-pontes-1962 | atribución | El juez sospechaba que el padre inventó la historia con ayuda del niño, no el niño solo | no |
| duas-pontes-1962 | cifra/hora | El área limpia de metro y medio es del día en que el niño volvió con las autoridades | no |
| duas-pontes-1962 | omisión | La traducción del Diário de Minas da otras medidas y otra distancia | no |
| duas-pontes-1962 | atribución | Lo de los asesinatos sin autor conocido es de un blog local | no |
| duas-pontes-1962 | omisión | Chico Prata figura como amigo de Rivalino y como uno de los cazadores | no |
| duas-pontes-1962 | omisión | La vecina no dio importancia al aviso al principio | no |
| duas-pontes-1962 | omisión | Un análisis identificó las gotas como sangre humana | no |
| duas-pontes-1962 | léxico/voz | Muletilla de prominencia en «Por qué importa» | no |
| duas-pontes-1962 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa de los dos idiomas | no |
| represa-funil-1970 | omisión | ALTA: algunos médicos se inclinaban por un episodio alucinatorio | no |
| represa-funil-1970 | atribución | El funcionario de Furnas ofreció la visita si no se publicaba nada sobre ovnis, y el grupo la rechazó | no |
| represa-funil-1970 | omisión | La APRO dice que otros guardias vieron el objeto y que hubo un tercer disparo | no |
| represa-funil-1970 | omisión | Una noticia fue desmentida después por los diarios | no |
| represa-funil-1970 | omisión | O Dia ya mencionaba el círculo seco el 3 de septiembre | no |
| represa-funil-1970 | omisión | Almiro declaró el 1 de septiembre en el ministerio | no |
| represa-funil-1970 | omisión | El cuestionario marca personalidad «ostentativa» y deja «normal» sin marcar | no |
| represa-funil-1970 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa de los dos idiomas | no |
| duque-de-caxias-1966 | atribución | Fontes cita a uno de los presentes, no a varios | no |
| duque-de-caxias-1966 | omisión | La orden era proteger la planta y combatir si hacía falta | no |
| duque-de-caxias-1966 | atribución | Ninguna fuente prueba que las cronologías copien la errata de la hora | no |
| duque-de-caxias-1966 | ausencia | «No hubo prensa» pasa a forma impersonal | no |
| duque-de-caxias-1966 | ausencia | La falta de causa propuesta pasa a forma impersonal | no |
| duque-de-caxias-1966 | atribución | El boletín de la APRO omite y cambia frases del texto de Fontes | no |
| duque-de-caxias-1966 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa de los dos idiomas | no |
| pirassununga-1969 | omisión | ALTA: hay dos versiones de quién halló a Machado desmayado | no |
| pirassununga-1969 | omisión | ALTA: en 1973 un administrador de hacienda dijo haber visto la nave posada el mismo día | no |
| pirassununga-1969 | omisión | Faltaba el testimonio de Fioco, recogido cuatro años después | no |
| pirassununga-1969 | atribución | Machado y las vecinas dijeron que el médico apenas lo examinó; la ficha solo daba la versión del médico | no |
| pirassununga-1969 | omisión | Fue Machado quien descubrió los tres huecos | no |
| pirassununga-1969 | cifra/hora | La ficha fechaba en 2014 unas declaraciones que la fuente da sin fecha | no |
| pirassununga-1969 | atribución | Faltaba que la Fuerza Aérea dice guardar un relato personal sin membrete ni fecha | no |
| pirassununga-1969 | ausencia | La falta de análisis de las huellas pasa a forma impersonal | no |
| pirassununga-1969 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa de los dos idiomas | no |
| pratinha-sacramento-1971 | cifra/hora | ALTA: la posición y los 50 minutos que faltaban dan 200 km/h o más según cómo se lea la noticia | no |
| pratinha-sacramento-1971 | cifra/hora | ALTA: el cálculo propio de distancias no cuadraba con los 20 minutos | no |
| pratinha-sacramento-1971 | léxico/voz | Ninguna fuente dice que las palanganas estuvieran unidas por el borde | no |
| pratinha-sacramento-1971 | atribución | El Brazil Herald se publicaba en inglés: no es una traducción | no |
| pratinha-sacramento-1971 | atribución | Ninguna fuente dice que fuera un avión de línea | no |
| pratinha-sacramento-1971 | ausencia | La falta de causa propuesta se limita a las fuentes consultadas | no |
| pratinha-sacramento-1971 | cifra/hora | De Pratinha a la represa hay 104 km, no los que daba la ficha | no |
| pratinha-sacramento-1971 | lectura | El lector ciego no corre en la nube (falta sesión); el orquestador releyó la prosa de los dos idiomas | no |
