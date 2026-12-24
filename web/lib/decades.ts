import { cases } from "@/lib/data";
import type { UAPCase } from "@/lib/types";

/**
 * Páginas por década (/cases/decade/1950s/). Existen para que cada ficha tenga
 * un listado corto que la enlace: /cases/ reúne más de 600 y es el único camino
 * a casi todas. Lo anterior a 1940 son una veintena de casos y se queda allí. Las décadas y sus cifras salen de los datos; la introducción la
 * escribe un redactor, y una década sin texto rompe el build.
 */
export type Decade = {
  slug: string;
  start: number;
  end: number;
  /** Nombre dentro del título: «Casos de los años cincuenta». */
  es: string;
  en: string;
  introEs: string[];
  introEn: string[];
  cases: UAPCase[];
};

const TEXT: Record<string, Pick<Decade, "es" | "en" | "introEs" | "introEn">> = {
  "1940s": {
    es: "los años cuarenta",
    en: "the 1940s",
    introEs: [
      "El 24 de junio de 1947, el piloto Kenneth Arnold dijo haber visto nueve objetos brillantes junto al monte Rainier, y la prensa empezó a hablar de «platillos volantes». Dos semanas después, la base de Roswell anunció que había recuperado un «disco volador», que esa misma tarde se identificó como un globo con reflector de radar.",
      "La década empieza antes: en 1942 la artillería disparó sobre Los Ángeles en una alarma que después se atribuyó a globos meteorológicos, los pilotos de la guerra contaron luces que seguían a sus aviones, y en 1946 Suecia reunió cerca de mil avisos de «cohetes fantasma». La mayoría de estos casos son de Estados Unidos y se conservan en los expedientes de su Fuerza Aérea.",
    ],
    introEn: [
      "On June 24, 1947, the pilot Kenneth Arnold said he had seen nine bright objects near Mount Rainier, and the press began to write about \"flying saucers.\" Two weeks later the Roswell air base announced that it had recovered a \"flying disc,\" which was identified that same afternoon as a balloon with a radar reflector.",
      "The decade's story starts earlier: in 1942 antiaircraft guns opened fire over Los Angeles in an alarm later attributed to weather balloons, wartime pilots reported lights that followed their planes, and in 1946 Sweden collected about a thousand reports of \"ghost rockets.\" Most of these cases come from the United States and survive in its Air Force's files.",
    ],
  },
  "1950s": {
    es: "los años cincuenta",
    en: "the 1950s",
    introEs: [
      "En marzo de 1952, la Fuerza Aérea de Estados Unidos llamó Proyecto Libro Azul a la oficina que reunía los informes de ovnis. En enero de 1953, un grupo de científicos convocado en Washington, el Panel Robertson, revisó una selección de casos y respondió que nada indicaba visitas de otro mundo.",
      "Buena parte de los casos de esta página sale de los expedientes de esa oficina. Son años de radares nuevos y cazas nocturnos: en varios casos el radar mostró algo que nadie llegó a ver, y en otros los pilotos persiguieron una luz que después se atribuyó a un planeta, un globo o un fallo del equipo.",
    ],
    introEn: [
      "In March 1952 the U.S. Air Force gave the name Project Blue Book to the office that collected UFO reports. In January 1953 a group of scientists called to Washington, the Robertson Panel, reviewed a selection of cases and replied that nothing pointed to visits from another world.",
      "Many of the cases on this page come from that office's files. These were years of new radars and night fighters: in several cases radar showed something nobody managed to see, and in others pilots chased a light that was later put down to a planet, a balloon or an equipment fault.",
    ],
  },
  "1960s": {
    es: "los años sesenta",
    en: "the 1960s",
    introEs: [
      "En 1961, Betty y Barney Hill contaron que una luz siguió su auto en New Hampshire, y más tarde, bajo hipnosis, relataron una abducción. En 1964, el policía Lonnie Zamora vio un objeto posado cerca de Socorro, en Nuevo México, uno de los casos que la Fuerza Aérea dejó como «desconocido».",
      "Más de la mitad de los casos de esta página cita los expedientes del Proyecto Libro Azul, la oficina de ovnis de la Fuerza Aérea de Estados Unidos. Un estudio de la Universidad de Colorado, el Informe Condon, revisó parte de ellos y llegó a una conclusión general escéptica. El proyecto cerró a fines de 1969.",
    ],
    introEn: [
      "In 1961, Betty and Barney Hill said that a light followed their car in New Hampshire, and later, under hypnosis, they described an abduction. In 1964, police officer Lonnie Zamora saw an object on the ground near Socorro, New Mexico, one of the cases the Air Force left as \"unknown.\"",
      "More than half of the cases on this page cite the files of Project Blue Book, the U.S. Air Force's UFO office. A University of Colorado study, the Condon Report, reviewed some of them and reached a skeptical overall conclusion. The project closed at the end of 1969.",
    ],
  },
  "1970s": {
    es: "los años setenta",
    en: "the 1970s",
    introEs: [
      "Con el Proyecto Libro Azul cerrado, los casos de esta década vienen de más países y de archivos muy distintos. España investigó con jueces militares las luces de Canarias y el desvío de un avión a Manises; la Fuerza Aérea de Brasil envió un equipo a Colares, y la de Nueva Zelanda estudió las luces de Kaikōura.",
      "Varias de las grandes oleadas tuvieron un origen humano. La «medusa» luminosa de Petrozavodsk, en 1977, se atribuyó al lanzamiento de un satélite soviético, y la campana de luz que miles de personas vieron en Canarias en 1979, a misiles lanzados desde un submarino. De estos años son también relatos de abducción muy conocidos, como el de Travis Walton.",
    ],
    introEn: [
      "With Project Blue Book closed, this decade's cases come from more countries and from very different archives. Spain assigned military judges to the Canary Islands lights and to an airliner's diversion to Manises; Brazil's air force sent a team to Colares, and New Zealand's studied the Kaikōura lights.",
      "Several of the best-known mass sightings had a human origin. The glowing \"jellyfish\" over Petrozavodsk in 1977 was attributed to a Soviet satellite launch, and the bell of light that thousands saw from the Canary Islands in 1979 to missiles fired from a submarine. These years also produced famous abduction accounts, such as Travis Walton's.",
    ],
  },
  "1980s": {
    es: "los años ochenta",
    en: "the 1980s",
    introEs: [
      "En los años ochenta varios gobiernos investigaron casos con sus propios medios. En Francia, la agencia espacial analizó el suelo de Trans-en-Provence; en Estados Unidos, la autoridad de aviación revisó los radares del vuelo 1628 de Japan Airlines, y en Bélgica despegaron dos cazas F-16 durante una oleada de avistamientos.",
      "Que hubiera radares no siempre aclaró las cosas. En el caso japonés, la señal se atribuyó a una imagen duplicada del propio avión, y en el belga, los pilotos nunca vieron lo que marcaban sus aparatos. La década terminó con relatos sin documentos que los respalden, como el de Bob Lazar sobre el Área 51.",
    ],
    introEn: [
      "In the 1980s several governments investigated cases with their own resources. In France the space agency analyzed the soil at Trans-en-Provence; in the United States the aviation authority reviewed the radar data from Japan Airlines Flight 1628, and in Belgium two F-16 fighters took off during a wave of sightings.",
      "Radar did not always settle matters. In the Japanese case the signal was put down to a duplicate image of the airliner itself, and in the Belgian one the pilots never saw what their instruments showed. The decade ended with stories that have no documents behind them, such as Bob Lazar's account of Area 51.",
    ],
  },
  "1990s": {
    es: "los años noventa",
    en: "the 1990s",
    introEs: [
      "El 5 de noviembre de 1990, miles de personas en Francia vieron cruzar un gran triángulo de luces: era la última etapa de un cohete soviético que caía a la atmósfera. El 13 de marzo de 1997, miles de vecinos de Arizona vieron las luces de Phoenix, que fueron dos sucesos distintos; el segundo, unas bengalas militares.",
      "En estos años las cámaras de video domésticas empezaron a grabar lo que antes solo se contaba, y el transbordador espacial aportó sus propias imágenes. Otros casos dependen casi por completo de los testigos, como el de los alumnos de la escuela Ariel, en Zimbabue, o el de las tres jóvenes de Varginha, en Brasil.",
    ],
    introEn: [
      "On November 5, 1990, thousands of people in France watched a large triangle of lights cross the sky: it was the last stage of a Soviet rocket falling back into the atmosphere. On March 13, 1997, thousands of people in Arizona saw the Phoenix Lights, which were two separate events; the second was a set of military flares.",
      "In these years home video cameras began to record what had previously only been described, and the space shuttle supplied images of its own. Other cases rest almost entirely on witnesses, such as the pupils of the Ariel School in Zimbabwe or the three young women of Varginha, Brazil.",
    ],
  },
  "2000s": {
    es: "los años 2000",
    en: "the 2000s",
    introEs: [
      "El caso más conocido de esta década tardó años en salir a la luz. En noviembre de 2004, pilotos del portaaviones Nimitz vieron un objeto blanco con forma de Tic Tac frente a Baja California; el gran público lo supo en 2017, y el Pentágono publicó el video en 2020, sin identificar el objeto.",
      "Las cámaras infrarrojas pasan al centro de varios casos, y con ellas llega un problema nuevo: interpretar lo que muestran. Los once puntos que grabó un avión militar mexicano en Campeche, en 2004, coinciden con las llamas de unas plataformas petroleras. La espiral que se vio en Noruega en 2009 era un misil ruso averiado.",
    ],
    introEn: [
      "This decade's best-known case took years to come to light. In November 2004, pilots from the carrier Nimitz saw a white, Tic Tac-shaped object off Baja California; the general public learned of it in 2017, and the Pentagon released the video in 2020 without identifying the object.",
      "Infrared cameras move to the center of several cases, and with them comes a new problem: reading what they show. The eleven points recorded by a Mexican military plane at Campeche in 2004 match the flames of offshore oil platforms. The spiral seen over Norway in 2009 was a failed Russian missile.",
    ],
  },
  "2010s": {
    es: "los años 2010",
    en: "the 2010s",
    introEs: [
      "En enero de 2015, pilotos de la Marina de Estados Unidos grabaron en el Atlántico los videos Gimbal y GoFast, que se hicieron públicos años después. En 2025, la oficina del Pentágono dedicada a estos casos concluyó que el objeto de GoFast iba despacio, con el viento, aunque no lo identificó.",
      "Chile es, junto con Estados Unidos, el país con más casos en esta página, porque su comité oficial reunía avisos de pilotos, controladores y marinos. También hay sucesos astronómicos bien medidos: el meteoro que estalló sobre Cheliábinsk en 2013 y ʻOumuamua, el primer objeto interestelar confirmado, en 2017.",
    ],
    introEn: [
      "In January 2015, U.S. Navy pilots recorded the Gimbal and GoFast videos over the Atlantic; both became public years later. In 2025, the Pentagon office for these cases concluded that the GoFast object was moving slowly, with the wind, although it did not identify it.",
      "Chile, along with the United States, has the most cases on this page, because its official committee collected reports from pilots, controllers and sailors. There are also well-measured astronomical events: the meteor that exploded over Chelyabinsk in 2013, and ʻOumuamua, the first confirmed interstellar object, in 2017.",
    ],
  },
  "2020s": {
    es: "los años 2020",
    en: "the 2020s",
    introEs: [
      "En febrero de 2023, Estados Unidos derribó un globo de vigilancia chino y, en los días siguientes, tres objetos más pequeños que la Casa Blanca consideró probables globos comerciales o de investigación. A fines de 2024, miles de avisos de drones en Nueva Jersey resultaron ser, en buena parte, aviones y drones corrientes, según el Gobierno.",
      "Cerca de la mitad de los casos de esta página se apoya en documentos y videos que el Gobierno de Estados Unidos publicó en 2026. Muchos son grabaciones militares breves, sin lugar exacto y sin explicación oficial. Que un objeto figure como no identificado no significa que haya mostrado algo extraordinario: a menudo faltan los datos para saber qué era.",
    ],
    introEn: [
      "In February 2023 the United States shot down a Chinese surveillance balloon and, in the days that followed, three smaller objects that the White House considered likely commercial or research balloons. In late 2024, thousands of drone reports in New Jersey turned out to be largely ordinary aircraft and drones, according to the government.",
      "About half of the cases on this page draw on documents and videos released by the U.S. government in 2026. Many are short military recordings with no exact location and no official explanation. An object listed as unidentified did not necessarily do anything extraordinary: often the data needed to tell what it was is missing.",
    ],
  },
};

const FIRST = 1940;
const LAST = Math.floor(Math.max(...cases.map((c) => c.year_start)) / 10) * 10;

export const decades: Decade[] = [];
for (let start = FIRST; start <= LAST; start += 10) {
  const slug = `${start}s`;
  const text = TEXT[slug];
  if (!text) throw new Error(`decades: falta la introducción de ${slug}`);
  decades.push({
    slug,
    start,
    end: start + 9,
    ...text,
    cases: cases
      .filter((c) => c.year_start >= start && c.year_start <= start + 9)
      .sort((a, b) => a.year_start - b.year_start || a.num - b.num),
  });
}
