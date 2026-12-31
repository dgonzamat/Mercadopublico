import json,re
src=open('/tmp/ref/e/fichas1.py').read();exec(src[:src.index("D={")])
D={
'pascagoula-1973':dict(jpg='pascagoula.jpg',title='Recreación · Hickson y Parker ante los tres seres que salen del aparato, en el muelle',title_en='Recreation · Hickson and Parker facing the three beings that come out of the craft, on the pier',
 description='El muelle es de otro lugar; los seres siguen el relato de Hickson y los dibujos que se hicieron con él.',description_en='The pier is somewhere else; the beings follow Hickson’s account and the drawings made with him.',**PH),
'santo-domingo-los-rios-1978':dict(jpg='santo.jpg',title='Recreación · Las dos figuras cónicas y los bultos de forma humana ante el auto detenido',title_en='Recreation · The two cone-shaped figures and the human-shaped forms in front of the stopped car',
 description='La avenida es de otro lugar y el modelo del auto no consta. Las testigos lo vieron desde unos 250 metros; aquí se ve de cerca, con dos de los tres bultos. La silueta de las figuras sigue el croquis de la revista «Stendek».',description_en='The avenue is somewhere else and the car model is not recorded. The witnesses watched from about 250 meters away; here the scene is seen close up, with two of the three forms. The outline of the figures follows the sketch in the magazine “Stendek”.',
 **P('auto','car','Herranderssvensson','CC BY-SA 3.0'),fallbackUrl=W+'Volvo_144_white.jpg'),
'shirleys-bay-1954':dict(jpg='shirleys.jpg',title='Recreación · El gravímetro traza la desviación y afuera solo hay niebla',title_en='Recreation · The gravimeter traces the deviation, and outside there is only fog',
 description='El interior de la caseta y el trazo del papel son una suposición: ninguna fuente consultada reproduce el gráfico original.',description_en='The interior of the hut and the trace on the paper are an assumption: none of the sources consulted reproduces the original chart.',
 source='Dibujo de UAP Codex',source_en='UAP Codex drawing'),
'plesetsk-medusa-2026':dict(jpg='plesetsk.jpg',title='Recreación · Vecinos graban la «medusa» de luz del cohete al caer la noche',title_en='Recreation · Local people film the rocket’s “jellyfish” of light at nightfall',
 description='El campo es de otro lugar; las dos personas son figuras inventadas.',description_en='The field is somewhere else; the two people are invented figures.',**PH),
'popocatepetl-1992':dict(jpg='popo.jpg',title='Recreación · La forma alargada que pareció caer en el cráter el 25 de octubre de 2012',title_en='Recreation · The elongated shape that seemed to fall into the crater on 25 October 2012',
 description='La forma sigue el video de Televisa. El volcán está fotografiado de día desde el Paso de Cortés, en febrero de 2012; la cámara que grabó la forma estaba en Altzomoni.',description_en='The shape follows the Televisa video. The volcano was photographed by day from Paso de Cortés in February 2012; the camera that recorded the shape was at Altzomoni.',
 **F('Cvmontuy'),license='CC BY-SA 3.0',fallbackUrl=W+'Popocatepetl_pasodecortez.JPG'),
'sabah-medusa-larga-marcha-2026':dict(jpg='sabah.jpg',title='Recreación · La nube de luz del Larga Marcha 12 sobre Kota Kinabalu',title_en='Recreation · The Long March 12’s cloud of light over Kota Kinabalu',
 description='La costanera de Kota Kinabalu está fotografiada al comienzo de una noche de 2024; el suceso fue antes del amanecer.',description_en='The Kota Kinabalu waterfront was photographed early one evening in 2024; the event took place before dawn.',
 **F('Bahnfrend'),license='CC BY-SA 4.0',fallbackUrl=W+'Kota_Kinabalu_waterfront,_2024_(03).jpg')}
json.dump(D,open('/tmp/ref/e/fichas.json','w'),ensure_ascii=False,indent=1)
