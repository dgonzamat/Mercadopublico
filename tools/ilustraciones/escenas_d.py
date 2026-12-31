"""Escenas de casos.py, cuarta serie: fichas sin expediente ni imagen propia alojada (26 dic 2026)."""
import math

from escenas_b import avioneta, bosque, carretera, edificio, patrulla, pico, suelo, valla
from escenas_c import ninos
from piezas import *  # noqa: F403 (solo siluetas y colores)

W = 1080
DIA, ALBA, PRADO, ARENA, NIEVE, OSCURO = "#cfe0e2", "#e9c9a8", "#8fa06c", "#d9b27c", "#e4eaec", "#0c1218"
VERDELUZ, AZULADA, NARANJA, ROJIZA = "#7ddc86", "#a9d3f0", "#f0a24a", "#e8574a"


def ciudad(y=600, c=OSCURO, xs=((0, 130, 120), (150, 110, 190), (280, 150, 90), (450, 100, 150), (570, 160, 110), (750, 100, 200), (870, 210, 100))):
    return "".join(edificio(x, y, w, h, c) for x, w, h in xs)


def noche(s, y=510):
    return estrellas(s) + suelo(y)


def espiral(x, y, r, vueltas=4, c=PAPEL, g=9):
    pts = [(x + r * t / 160 * math.cos(t / 160 * vueltas * 2 * math.pi), y + r * t / 160 * math.sin(t / 160 * vueltas * 2 * math.pi)) for t in range(161)]
    return curva("M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts), c, g, 'opacity="0.85"') + luz(x, y, 12, c)


def medusa(x, y, e=1, c=AZULADA):
    return (f'<path d="M{x-190*e} {y+90*e} C{x-170*e} {y-110*e} {x+170*e} {y-110*e} {x+190*e} {y+90*e} Q{x} {y+20*e} {x-190*e} {y+90*e} Z" fill="{c}" opacity="0.6"/>'
            + "".join(curva(f"M{x+k*38*e} {y+55*e} Q{x+k*26*e} {y+130*e} {x+k*8*e} {y+230*e}", c, 5, 'opacity="0.6"') for k in range(-3, 4)) + luz(x, y + 30 * e, 14 * e))


def globo(x, y, r, c=PAPEL):
    return punto(x, y, r, c) + poli([(x - r * .7, y + r * .7), (x + r * .7, y + r * .7), (x, y + r * 1.7)], c) + linea(x, y + r * 1.6, x, y + r * 2.6, c, 3) + rect(x - r * .22, y + r * 2.6, r * .44, r * .34, c)


def pantallas(x, y, r, pts):
    return radar(x, y, r) + "".join(punto(x + a, y + b, 8, "#8fd48a") for a, b in pts)


def nubes(pts, c=PAPEL):
    return "".join(elipse(x, y, 150, 34, c) + elipse(x + 50, y - 24, 80, 34, c) for x, y in pts)


def ventana(x, y, w, h, c, marco="#6f5038"):
    return rect(x, y, w, h, c) + rect(x + w / 2 - 5, y, 10, h, marco) + rect(x, y + h / 2 - 5, w, 10, marco) + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{marco}" stroke-width="14"/>'


def andes(c=LEJOS):
    return pico(130, 600, 560, 190, c, True) + pico(520, 600, 680, 240, c, True) + pico(940, 600, 600, 200, c, True)


def vuelo(s, luces_, fondo="", x=300, y=330, w=460):
    """Avión de línea de noche frente a unas luces."""
    return estrellas(s) + fondo + avion(x, y, w) + luces_


def fila(x, y, n, dx, dy, r=8, c=PAPEL):
    return luces([(x + i * dx, y + i * dy) for i in range(n)], r, c)


def helice(x, y):
    return elipse(x, y, 7, 46, TINTA)


CASOS_D = {
    "andreasson-ashburnham-1967": ("#3a3330", lambda: ventana(380, 90, 320, 260, "#f0b0a0") + poli([(380, 350), (700, 350), (900, 600), (180, 600)], "#f0b0a0", 'opacity="0.25"') + rect(700, 440, 330, 16, "#8a7460") + rect(730, 456, 14, 144, "#8a7460") + rect(985, 456, 14, 144, "#8a7460") + persona(130, 580, 260, OSCURO) + mujer(230, 580, 240, OSCURO) + mujer(310, 580, 170, OSCURO),
        "La familia contó que se fue la luz y un resplandor entró por la cocina", "The family said the power failed and a glow came in through the kitchen"),
    "min-min-lights-1838": (NOCHE, lambda: noche(202, 470) + rect(0, 468, W, 6, "#5a4a36") + luz(760, 400, 34) + elipse(760, 478, 120, 9, CLARO, 'opacity="0.4"') + persona(210, 560, 180) + arbol(420, 480, 60, OSCURO) + arbol(960, 480, 50, OSCURO),
        "Viajeros de Queensland cuentan que una luz los sigue y no se deja alcanzar", "Travelers in Queensland tell of a light that follows them, always out of reach"),
    "new-zealand-airships-1909": (DIA, lambda: cerro(200, 520, 900, 170, "#7d9273") + cerro(900, 520, 800, 210, "#8fa58a") + rect(0, 515, W, 85, PRADO) + cigarro(600, 190, 420, "#7d6648", .26) + linea(600, 135, 600, 70, "#5a4a36", 8) + helice(830, 190) + casa(150, 555, 190, "#b99a72") + ninos((400, 460, 520, 580), 570, 110, TINTA),
        "Escolares de Kelso dijeron ver pasar una nave con mástil y hélice", "Schoolchildren in Kelso said they saw a craft with a mast and propeller"),
    "soesterberg-1979": (NOCHE, lambda: noche(204, 500) + rect(0, 545, W, 6, AMBAR) + triangulo(600, 200, 360, "#35465a", 16) + luz(600, 280, 9, ROJO) + torre(960, 505, 210, "#5b6b78") + "".join(persona(x, 580, 110) for x in (90, 150, 210, 270, 330, 390)),
        "Doce militares vieron un gran triángulo con luces sobre la pista", "Twelve servicemen saw a large triangle with lights above the runway"),
    "china-spiral-1981": (NOCHE, lambda: estrellas(205) + espiral(600, 220, 190) + ciudad(600) + "".join(persona(x, 600, 90, "#5b6b78") for x in range(60, 1080, 90)),
        "Una multitud vio abrirse en el cielo una enorme espiral de luz", "A crowd watched an enormous spiral of light open in the sky"),
    "chulucanas-2001": (NOCHE, lambda: noche(206, 500) + luces(((420, 120), (530, 160), (650, 110), (760, 170), (880, 130)), 15, NARANJA) + rect(500, 390, 120, 90, "#7a3b32") + poli([(490, 390), (560, 330), (630, 390)], AMBAR) + "".join(persona(x, 580, 130, "#5b6b78") + luz(x + 22, 490, 5, AMBAR) for x in range(60, 1080, 110)),
        "Un video muestra luces naranjas y rojas sobre una procesión en Perú", "A video shows orange and red lights over a religious procession in Peru"),
    "f15e-jellyfish-drones-iran-2026": (NOCHE, lambda: estrellas(207) + pico(300, 600, 900, 120) + pico(880, 600, 800, 150) + caza(230, 330, 330) + "".join(dron(x, y, 120) for x, y in ((640, 120), (770, 90), (900, 120))) + "".join(dron(x, y, 56) for x, y in ((650, 220), (710, 270), (770, 230), (830, 275), (890, 225), (730, 340), (810, 345))),
        "El piloto habló de drones que se movían juntos, como una medusa", "The pilot spoke of drones moving as one, like a jellyfish"),
    "haynesville-1966": (NOCHE, lambda: estrellas(209) + luz(700, 400, 60, NARANJA) + bosque(525, range(330, 1080, 62), 230, OSCURO) + suelo(495) + auto(200, 560, 260, "#8fa0b0"),
        "Un físico y su familia vieron pulsar una luz entre los árboles", "A physicist and his family saw a light pulsing among the trees"),
    "knowles-nullarbor-1988": (ALBA, lambda: rect(0, 470, W, 130, "#b98a5a") + poli([(0, 530), (W, 510), (W, 570), (0, 590)], "#4a4238") + auto(560, 540, 330, PAPEL) + elipse(560, 360, 46, 60, AMBAR) + elipse(560, 412, 66, 16, PAPEL) + curva("M500 440 q-20 -40 10 -70 M625 440 q25 -40 -5 -70", "#8a8378", 9),
        "La familia dijo que un objeto con forma de huevo levantó su auto", "The family said an egg-shaped object lifted their car"),
    "langenargen-1977": (NOCHE, lambda: estrellas(211) + pico(300, 440, 700, 130) + pico(850, 440, 800, 160) + mar(435) + luz(520, 170, 36, AZULADA) + luz(720, 210, 36, AZULADA) + rect(0, 540, W, 60, OSCURO) + persona(180, 590, 170) + persona(270, 590, 170),
        "Dos hombres vieron dos objetos de luz muy intensa junto al lago", "Two men saw two intensely bright objects by the lake"),
    "pascagoula-1973": (NOCHE, lambda: estrellas(212) + mar(430) + rect(0, 520, W, 80, OSCURO) + elipse(740, 330, 200, 72, "#8fb0c4") + luces(((640, 330), (740, 340), (840, 330)), 12, "#5f8fd0") + "".join(ser(x, 540, 150, "#aeb6ba") for x in (590, 680, 770)) + persona(170, 570, 150) + persona(260, 570, 150) + linea(280, 480, 420, 400, CLARO, 4),
        "Dos pescadores contaron que tres seres los metieron en una nave", "Two fishermen said three beings took them into a craft"),
    "valensole-1965": (ALBA, lambda: cerro(850, 380, 900, 130, "#a99a8a") + rect(0, 375, W, 225, "#8d7bb0") + "".join(linea(540 + (x - 540) * .25, 378, x, 600, "#6f5e96", 12) for x in range(-600, 1700, 130)) + elipse(700, 330, 130, 80, "#d6d9d4") + "".join(linea(700, 400, 700 + d, 455, TINTA, 6) for d in (-90, 0, 90)) + ser(440, 510, 100, TINTA) + ser(500, 520, 100, TINTA) + persona(190, 580, 250, TINTA),
        "Un agricultor contó que halló un objeto posado en su campo de lavanda", "A farmer said he found an object resting in his lavender field"),
    "yukon-1996": (NOCHE, lambda: estrellas(214) + cerro(300, 520, 900, 120, LEJOS) + cerro(900, 520, 800, 150, LEJOS) + fila(140, 250, 13, 66, -6, 13, AMBAR) + rect(0, 510, W, 90, NIEVE) + bosque(520, (40, 110, 970, 1040), 130, OSCURO) + auto(470, 575, 220, TINTA) + persona(650, 580, 110, TINTA) + persona(710, 580, 105, TINTA),
        "Veintidós testigos vieron pasar una enorme hilera de luces", "Twenty-two witnesses watched a huge row of lights go by"),
    "bolivia-el-taire-1978": ("#e6d5b4", lambda: pico(220, 520, 700, 250, "#96796a") + pico(820, 520, 900, 330, "#a5835f") + rect(0, 515, W, 85, "#8a9a68") + cola(1040, 40, 600, 300, 30, "#8a8378") + elipse(590, 310, 60, 40, "#6b7680") + persona(170, 580, 120, TINTA) + persona(240, 580, 120, TINTA),
        "La prensa habló de un objeto caído en la frontera; nadie lo encontró", "The press told of an object that fell by the border; no one found it"),
    "mutilaciones-ganado-2002": ("#d6d4c8", lambda: rect(0, 400, W, 200, "#a9b07c") + valla(440, 60, "#6f5038") + f'<g transform="rotate(180 650 470)">{vaca(650, 555, 330, "#4a3a30")}</g>' + persona(250, 580, 230, TINTA) + hoja(300, 460, 40),
        "Veterinarios revisaron animales muertos: los cortes eran de zorros y roedores", "Vets examined the dead cattle: the cuts came from foxes and rodents"),
    "tananarive-1954": ("#d9b9a0", lambda: luz(880, 170, 30, "#6fbf7a") + cigarro(560, 200, 330, "#8e979b", .22) + cola(120, 220, 400, 203, 14, ROJIZA) + cerro(300, 600, 900, 190, "#8a5f4a") + cerro(900, 600, 700, 150, "#7a5240") + "".join(casa(x, 560, 110, "#c98f6f") for x in (120, 270, 420, 700, 850, 1000)) + "".join(persona(x, 600, 70, TINTA) for x in range(40, 1080, 60)),
        "Miles de personas vieron una luz verde seguida de un objeto metálico", "Thousands saw a green light followed by a metallic object"),
    "copiapo-chamonate-2022": (NOCHE, lambda: vuelo(218, luz(820, 210, 26) + luz(930, 250, 26), andes()),
        "Tres tripulaciones vieron dos luces lentas; el radar no registró nada", "Three crews saw two slow lights; radar showed nothing"),
    "delta-dl500-oklahoma-2026": (NOCHE, lambda: vuelo(219, "".join(luz(800 + 130 * math.cos(k * 1.047), 160 + 60 * math.sin(k * 1.047), 11, PAPEL if k % 2 else ROJO) for k in range(6)), y=430) + "".join(punto(x, 575 + x % 13, 4, AMBAR) for x in range(30, 1080, 48)),
        "La tripulación avisó de luces que parecían girar, muy por encima", "The crew reported lights that seemed to circle, far above them"),
    "dr-x-1968": (NOCHE, lambda: noche(220, 520) + disco(700, 190, 250, PAPEL) + haz(700, 210, 330, 430, 150) + casa(260, 560, 270, "#5b6b78") + cerro(950, 525, 500, 120, LEJOS),
        "Un médico francés contó que un disco lanzó un haz hacia su casa", "A French doctor said a disc shone a beam at his house"),
    "emilcin-1978": (DIA, lambda: rect(0, 480, W, 120, PRADO) + bosque(490, range(560, 1080, 70), 230, "#4c6b45") + rect(690, 230, 300, 90, PAPEL, 'rx="26"') + rect(330, 465, 190, 50, "#7d6648") + punto(370, 535, 34, TINTA) + punto(480, 535, 34, TINTA) + vaca(210, 565, 200, "#4a3a30") + persona(420, 465, 120, TINTA) + ser(480, 465, 100, "#5f7f6b") + ser(350, 465, 100, "#5f7f6b"),
        "Un granjero polaco contó que dos seres subieron a su carro", "A Polish farmer said two beings climbed onto his cart"),
    "fh227-pluna-1975": (NOCHE, lambda: estrellas(222) + avion(330, 300, 480) + luz(870, 270, 34, AMBAR) + "".join(punto(x, 575 + x % 11, 3, AMBAR) for x in range(40, 700, 70)),
        "El piloto vio una luz que subió a su altura y acompañó al avión", "The pilot saw a light climb to his altitude and keep pace with the plane"),
    "fort-beaufort-1972": (DIA, lambda: rect(0, 470, W, 130, "#a99a68") + bosque(480, range(540, 1080, 64), 130, "#5a6d4a") + esfera(780, 260, 70, ROJIZA) + persona(180, 570, 190, TINTA) + linea(195, 460, 330, 410, TINTA, 9) + persona(300, 580, 190, "#35465a") + linea(315, 470, 450, 420, TINTA, 9),
        "Un granjero y un policía dispararon contra un objeto que volaba bajo", "A farmer and a police officer shot at a low-flying object"),
    "galilea-frontera-libano-2026": (NOCHE, lambda: noche(224, 520) + cerro(300, 525, 900, 170, LEJOS) + cerro(900, 525, 700, 130, LEJOS) + valla(530, 70) + punto(620, 190, 13, PAPEL) + trazo(820, 130, 640, 185) + antena(180, 520, 180) + persona(400, 585, 140) + persona(460, 585, 140),
        "Un objeto cruzó desde el Líbano y activó las alertas; no se halló", "An object crossed from Lebanon and set off the alerts; it was not found"),
    "minsk-aeroflot-1984": (NOCHE, lambda: vuelo(226, haz(860, 150, 640, 520, 170) + haz(860, 150, 980, 520, 130) + luz(860, 150, 30)),
        "La tripulación vio una luz que lanzaba haces y cambiaba de forma", "The crew saw a light that cast beams and changed shape"),
    "moody-alamogordo-1975": (NOCHE, lambda: estrellas(227) + pico(850, 500, 900, 170) + suelo(490, "#4a3d30") + disco(720, 330, 330, "#8e979b") + auto(260, 560, 290, PAPEL),
        "Un sargento dijo que un disco se detuvo frente a su auto averiado", "A sergeant said a disc stopped in front of his stalled car"),
    "pampa-soledad-1974": (NOCHE, lambda: estrellas(228) + cerro(800, 500, 1100, 90, "#4a3d30") + suelo(490, "#3a3028") + poli([(0, 545), (W, 520), (W, 565), (0, 595)], "#20262d") + auto(760, 555, 270, PAPEL) + luz(230, 330, 30) + luz(330, 270, 14, AMBAR) + luz(150, 240, 12, AMBAR),
        "Cinco artistas contaron que unas luces siguieron su auto por el desierto", "Five performers said lights followed their car across the desert"),
    "robert-taylor-livingston-1979": ("#d6d4c8", lambda: bosque(505, range(20, 1080, 75), 280, "#5a6d4a") + rect(0, 470, W, 130, PRADO) + f'<path d="M560 480 C570 260 930 260 940 480 Z" fill="#6b7680"/>' + rect(530, 470, 440, 20, "#53606c") + "".join(punto(x, 545, 32, TINTA) + "".join(linea(x, 545, x + 52 * math.cos(a), 545 + 52 * math.sin(a), TINTA, 6) for a in (0, .8, 1.6, 2.4, 3.1, 3.9, 4.7, 5.5)) for x in (400, 530)) + persona(230, 585, 230, TINTA),
        "Un guardabosques contó que dos esferas con púas lo arrastraron", "A forester said two spiked spheres dragged him along"),
    "tinley-park-lights-2004": (NOCHE, lambda: estrellas(230) + luz(560, 110, 22, ROJIZA) + luz(380, 250, 22, ROJIZA) + luz(740, 250, 22, ROJIZA) + suelo(530) + "".join(casa(x, 555, 140, "#3b4754") for x in (110, 300, 780, 970)) + "".join(persona(x, 590, 110) for x in (450, 510, 570, 630)),
        "Más de cien personas vieron tres luces rojizas en silencio", "More than a hundred people saw three silent reddish lights"),
    "uruguay-luces-starlink-2026": (NOCHE, lambda: estrellas(231) + fila(200, 130, 15, 48, 12, 7) + mar(430) + rect(0, 535, W, 65, "#8a7a5a") + persona(180, 590, 150) + mujer(250, 590, 145, PAPEL) + palmera(980, 600, 260),
        "Varias filas de luces vistas en Uruguay eran satélites Starlink", "Several rows of lights seen in Uruguay were Starlink satellites"),
    "cando-spain-1994": (ALBA, lambda: cola(1000, 40, 560, 250, 34, PAPEL) + cerro(280, 520, 1000, 210, "#6f8268") + cerro(880, 520, 800, 160, "#5a6d4a") + rect(0, 510, W, 90, "#4c6b45") + bosque(560, (60, 130, 200, 860, 940, 1020), 150, "#2f4a35") + elipse(540, 550, 150, 30, "#7d6648"),
        "Muchos vieron bajar una luz al amanecer; después apareció un hoyo", "Many saw a light come down at dawn; later a crater was found"),
    "carp-guardian-1991": (NOCHE, lambda: noche(233, 490) + bosque(500, range(20, 1080, 85), 130, OSCURO) + disco(640, 440, 300, "#8e979b") + luz(640, 370, 14, "#5f8fd0") + luces(((400, 540), (480, 555), (820, 550), (900, 535)), 13, ROJO) + camara(190, 520, 130),
        "Un anónimo envió un video y documentos falsos sobre un objeto posado", "An anonymous sender mailed a video and fake documents on a landed object"),
    "clarenville-1978": (NOCHE, lambda: estrellas(234) + mar(430) + cerro(850, 435, 600, 110, OSCURO) + elipse(760, 220, 150, 48, PAPEL) + luces(((670, 220), (850, 220)), 13, ROJO) + luz(760, 220, 13, "#5f8fd0") + rect(0, 535, W, 65, OSCURO) + tripode(330, 585, 180) + persona(200, 590, 220),
        "Un policía miró por un telescopio un objeto ovalado sobre una isla", "A police officer watched an oval object over an island through a telescope"),
    "communion-1985": ("#2a2c38", lambda: ventana(120, 90, 220, 240, "#5d7c91") + rect(480, 440, 540, 90, "#6b7680", 'rx="18"') + rect(480, 400, 130, 50, PAPEL, 'rx="18"') + rect(480, 520, 540, 30, "#4a3a30") + punto(550, 390, 34, CLARO) + ser(330, 580, 260, "#aeb6ba") + ser(220, 580, 230, "#aeb6ba"),
        "Un escritor contó que unos seres lo sacaron de su cabaña de noche", "A writer said that beings took him from his cabin at night"),
    "council-bluffs-1977": (NOCHE, lambda: estrellas(236) + mar(470) + cola(880, 40, 560, 330, 26, ROJIZA) + poli([(180, 600), (320, 480), (820, 480), (960, 600)], "#2b2620") + elipse(560, 482, 100, 16, NARANJA) + "".join(curva(f"M{x} 460 q-14 -26 0 -54", ROJIZA, 7) for x in (510, 560, 610)) + persona(345, 490, 100) + persona(405, 490, 100),
        "Cayó una masa roja y sobre el dique quedó metal fundido ardiendo", "A red mass fell and left burning molten metal on the levee"),
    "cussac-1967": (DIA, lambda: rect(0, 430, W, 170, PRADO) + "".join(punto(x, 425, 34, "#5a6d4a") for x in range(0, 1100, 48)) + esfera(760, 340, 90, PAPEL) + "".join(ser(x, 480, 100, OSCURO) for x in (590, 650, 870, 930)) + persona(170, 580, 170, "#35465a") + mujer(250, 580, 140, "#7a3b32") + vaca(420, 580, 180, "#8a5f4a"),
        "Dos niños contaron que cuatro figuras negras subieron a una esfera", "Two children said four black figures climbed into a sphere"),
    "delphos-ring-1971": (NOCHE, lambda: noche(238, 480) + casa(170, 530, 210, "#5b6b78") + rect(640, 230, 100, 130, "#8e979b") + elipse(690, 230, 170, 62, "#8e979b") + luces(((570, 235), (690, 245), (810, 235)), 11, ROJIZA) + elipse(690, 530, 200, 36, "none", f'stroke="{PAPEL}" stroke-width="13"') + persona(400, 580, 180),
        "Un joven dijo ver un hongo luminoso; en el suelo quedó un anillo", "A teenager told of a glowing mushroom shape; a ring was left on the ground"),
    "france-wave-1990": (NOCHE, lambda: estrellas(239) + poli([(860, 120), (300, 190), (420, 330)], PAPEL, 'opacity="0.13"') + luz(860, 120, 20) + luz(300, 190, 18) + luz(420, 330, 18) + "".join(cola(x - 170, y + 45, x, y, 5) for x, y in ((600, 190), (680, 160), (640, 240))) + poli([(520, 600), (560, 380), (570, 300), (580, 380), (620, 600)], OSCURO) + ciudad(600, xs=((0, 180, 80), (200, 260, 60), (660, 200, 70), (880, 200, 90))),
        "Francia vio pasar un «triángulo»: eran restos de un cohete al reentrar", "France saw a “triangle” go by: it was a rocket stage reentering"),
    "malaysia-tiny-humanoids-1970": (DIA, lambda: rect(0, 430, W, 170, PRADO) + rect(560, 260, 470, 180, "#d9c9a0") + poli([(530, 260), (795, 170), (1060, 260)], "#a8593f") + "".join(rect(x, 310, 50, 60, "#6b7680") for x in (600, 690, 850, 950)) + ninos((90, 160, 230, 300, 370, 440), 575, 170, TINTA) + disco(700, 560, 110, "#8e979b") + "".join(ser(x, 588, 26, ROJO) for x in (770, 795, 820, 845, 870)),
        "Seis alumnos contaron que de un platillo diminuto bajaron hombrecitos", "Six pupils said tiny men came out of a saucer the size of a plate"),
    "maracaibo-1886": (NOCHE, lambda: suelo(510) + luz(560, 230, 90, AMBAR) + nubes(((200, 90), (820, 70)), "#35465a") + rect(420, 340, 280, 180, "#7d6648") + poli([(370, 350), (560, 220), (750, 350)], "#a08a50") + rect(530, 410, 70, 110, PAPEL) + palmera(150, 560, 330) + palmera(960, 560, 300) + "".join(linea(x, 120, x - 26, 190, "#8fa0b0", 3) for x in range(60, 1080, 80)),
        "Una familia despertó con un zumbido y una luz que llenó la choza", "A family woke to a hum and a light that filled their hut"),
    "oloron-gaillac-1952": (DIA, lambda: f'<g transform="rotate(-30 700 170)">{cigarro(700, 170, 320, PAPEL, .2)}</g>' + "".join(punto(x, y, 15, ROJO) + elipse(x, y, 32, 8, "none", 'stroke="#d9a520" stroke-width="5"') for x, y in ((140, 180), (210, 215), (290, 150), (360, 190), (430, 130), (500, 175), (250, 280), (330, 300))) + "".join(casa(x, 580, 190, "#b99a72") for x in (130, 380, 640, 900)) + "".join(curva(f"M{x} 400 q18 30 -6 60 q-20 30 6 60", PAPEL, 4) for x in range(50, 1080, 90)),
        "Vecinos vieron un cilindro y esferas rojas mientras caían filamentos", "Townspeople saw a cylinder and red spheres while threads fell"),
    "omdurman-2015": (NOCHE, lambda: noche(244, 520) + luz(720, 170, 24) + "".join(trazo(x, 520, 690 + d, 200, NARANJA, 6) for x, d in ((230, -20), (300, 10), (370, 40))) + "".join(edificio(x, 560, w, h, "#3a3028") for x, w, h in ((480, 120, 70), (640, 150, 90), (840, 190, 60))) + rect(200, 505, 210, 26, "#5b6b78") + luz(610, 270, 14, ROJIZA),
        "La defensa antiaérea de Sudán disparó de noche contra una luz", "Sudan's air defenses fired at a light in the night"),
    "pucallpa-2008": (NOCHE, lambda: noche(245, 510) + luces(((330, 170), (540, 120), (760, 190)), 24, AMBAR) + "".join(palmera(x, 560, h) for x, h in ((70, 330), (980, 350))) + "".join(rect(x, 440, 130, 90, "#7d6648") + poli([(x - 25, 445), (x + 65, 370), (x + 155, 445)], "#a08a50") for x in (220, 640)) + "".join(persona(x, 590, 120) for x in (420, 480, 540)),
        "Un caserío de la selva pidió ayuda a la Fuerza Aérea por unas luces", "A jungle hamlet asked the Air Force for help over strange lights"),
    "quarouble-1954": (NOCHE, lambda: noche(246, 480) + rect(0, 520, W, 8, GRIS) + rect(0, 560, W, 8, GRIS) + "".join(rect(x, 510, 16, 68, "#4a3a30") for x in range(20, 1080, 70)) + disco(700, 490, 360, "#53606c") + ser(440, 560, 120, "#8e979b") + ser(510, 560, 120, "#8e979b") + casa(110, 500, 180, "#5b6b78") + persona(280, 590, 210),
        "Un obrero contó que halló un objeto sobre las vías y dos figuras", "A steelworker said he found an object on the tracks and two figures"),
    "rosa-lotti-cennina-1954": (DIA, lambda: bosque(505, range(20, 1080, 80), 290, "#5a6d4a") + rect(0, 470, W, 130, PRADO) + poli([(720, 180), (810, 350), (720, 540), (630, 350)], "#8e979b") + rect(695, 370, 50, 80, "#cfe0e2") + ser(500, 560, 130, "#6b7680") + ser(570, 570, 130, "#6b7680") + mujer(230, 585, 240, TINTA) + "".join(punto(x, y, 10, ROJO) for x, y in ((280, 440), (296, 428), (312, 440), (288, 456), (306, 458))),
        "Una campesina contó que dos seres pequeños le quitaron sus claveles", "A farm woman said two small beings took her carnations"),
    "spitsbergen-1952": ("#b9c9d2", lambda: pico(200, 480, 700, 260, "#7f94a3", True) + pico(800, 480, 900, 320, "#6b8294", True) + rect(0, 475, W, 125, PAPEL) + f'<g transform="rotate(-12 620 500)">{disco(620, 500, 360, "#53606c")}</g>' + avion(260, 130, 200, "#35465a"),
        "Un diario publicó que hallaron un platillo en el Ártico; no hay pruebas", "A newspaper said a saucer was found in the Arctic; there is no proof"),
    "westall-1966": (DIA, lambda: rect(0, 470, W, 130, PRADO) + bosque(485, range(640, 1080, 55), 210, "#4c6b45") + disco(620, 210, 210, "#aeb6ba") + avioneta(270, 140, 130, "#7a3b32") + avioneta(910, 120, 110, "#35465a") + ninos((70, 140, 210, 280, 350, 420, 490), 580, 150, TINTA),
        "Alumnos y un profesor vieron un objeto bajar tras los pinos", "Pupils and a teacher saw an object come down behind the pines"),
    "amarante-nancy-1982": (DIA, lambda: rect(0, 460, W, 140, PRADO) + casa(180, 500, 260, "#c9b08a") + elipse(640, 440, 110, 60, "#8e979b") + elipse(640, 420, 100, 32, AZULADA) + "".join(linea(x, 580, x, 500, "#4c6b45", 7) + elipse(x, 480, 15, 38, "#8d3a55") for x in (800, 850, 900, 950, 1000)) + persona(400, 585, 230, TINTA),
        "Un biólogo contó que un objeto flotó veinte minutos en su jardín", "A biologist said an object hovered in his garden for twenty minutes"),
    "american-cosmic-2017": (ARENA, lambda: meseta(850, 420, 600, 170, "#b8795a") + rect(0, 415, W, 185, "#c9a06c") + mujer(330, 560, 270, TINTA) + persona(470, 560, 280, TINTA) + "".join(rect(x - 27, y, 54, 14, ROJO) for x, y in ((330, 304), (470, 308))) + poli([(700, 560), (760, 520), (840, 535), (870, 570)], "#8e979b") + linea(600, 580, 660, 430, "#6f5038", 11),
        "Una profesora y un científico fueron llevados a ciegas a un sitio secreto", "A professor and a scientist were taken blindfolded to a secret site"),
    "bogota-t33-1964": ("#c4d3d6", lambda: pico(250, 520, 800, 230, "#7d9273") + pico(850, 520, 800, 270, "#6f8268") + rect(0, 515, W, 85, "#6b7680") + torre(230, 540, 340, PAPEL) + punto(420, 130, 40, "#e8b62e") + caza(800, 230, 280, "#53606c", True),
        "Un controlador contó que un objeto amarillo estuvo sobre la torre de Bogotá", "A controller said a yellow object hung above the Bogotá tower"),
    "chicago-ohare-2006": ("#a9b4ba", lambda: rect(0, 0, W, 120, "#8b979e") + nubes(((150, 120), (480, 128), (950, 122)), "#8b979e") + elipse(700, 118, 60, 26, "#cfe0e2") + disco(700, 215, 170, "#4a5560") + rect(0, 500, W, 100, "#6b7680") + rect(760, 400, 320, 110, "#4a5560") + avion(330, 510, 480, PAPEL) + persona(640, 575, 100, "#e8b62e") + persona(700, 575, 100, "#e8b62e"),
        "Empleados de una aerolínea vieron un disco gris sobre la puerta C17", "Airline workers saw a gray disc above gate C17"),
    "ilopango-el-salvador-2009": ("#c9d0d2", lambda: nubes(((200, 100), (650, 140), (960, 80))) + cerro(800, 480, 900, 170, "#7d9273") + rect(0, 475, W, 125, "#8e979b") + elipse(520, 180, 28, 9, TINTA) + avion(300, 520, 380, "#53606c") + caza(780, 530, 300, "#53606c"),
        "Una foto de los aviones mostró una mancha que nadie había visto", "A photo of the planes showed a speck no one had noticed"),
    "ireland-iaa-2018": (NOCHE, lambda: vuelo(255, cola(1040, 330, 800, 120, 18) + luz(930, 90, 10) + luz(1000, 130, 10), mar(500)),
        "Dos tripulaciones avisaron de luces muy rápidas junto a Irlanda", "Two crews reported very fast lights near Ireland"),
    "lake-michigan-1994": (NOCHE, lambda: estrellas(256) + mar(420) + luces(((400, 180), (500, 150), (600, 175), (700, 150)), 17, AMBAR) + luz(550, 215, 12, ROJO) + luz(650, 210, 12, VERDELUZ) + rect(0, 530, W, 70, OSCURO) + casa(180, 560, 180, "#3b4754") + "".join(persona(x, 590, 120) for x in (360, 420, 480)) + pantallas(930, 450, 110, ((-30, -40), (10, -60), (40, -20))),
        "Vecinos llamaron a la policía por luces de colores en el cielo", "Residents called the police about colored lights in the sky"),
    "mystery-drones-east-coast-2024": (NOCHE, lambda: estrellas(257) + "".join(dron(x, y, w) for x, y, w in ((180, 140, 150), (420, 220, 110), (640, 110, 170), (860, 230, 120), (980, 120, 90))) + ciudad(600) + persona(500, 600, 120) + persona(560, 600, 115),
        "Miles de avisos de drones de noche en Nueva Jersey y la costa este", "Thousands of reports of drones at night in New Jersey and the East Coast"),
    "norwegian-spiral-2009": (NOCHE, lambda: estrellas(258) + curva("M760 480 Q700 380 610 230", "#6fb6e0", 13) + espiral(600, 200, 170, 4, CLARO) + pico(200, 520, 600, 220, LEJOS, True) + pico(880, 520, 700, 250, LEJOS, True) + mar(515) + cerro(150, 602, 900, 60, OSCURO) + casa(130, 560, 110, "#7a3b32") + casa(260, 570, 110, "#7a3b32"),
        "Miles vieron una espiral en el cielo: era un misil ruso fallido", "Thousands saw a spiral in the sky: it was a failed Russian missile"),
    "orcas-island-1994": (NOCHE, lambda: estrellas(259) + cerro(850, 440, 700, 110, OSCURO) + mar(435) + luces(((380, 110), (500, 160), (620, 100)), 26, "#6fb6e0") + curva("M760 90 L800 170 L740 220 L800 300", PAPEL, 6) + luz(800, 300, 13) + rect(0, 540, W, 60, "#5a4f40") + "".join(persona(x, 590, 120) for x in (120, 180, 240, 300, 360, 420)),
        "Un grupo en la playa vio destellos azules y una luz en zigzag", "A group on the beach saw blue flashes and a light that zigzagged"),
    "pretoria-mamelodi-1996": (NOCHE, lambda: estrellas(260) + luz(800, 190, 56, AMBAR) + f'<g transform="translate(660 0) scale(-1 1)">{heli(330, 300, 330)}</g>' + trazo(520, 270, 700, 215) + ciudad(600) + patrulla(560, 590, 190),
        "Un helicóptero de la policía persiguió un disco de luz en Pretoria", "A police helicopter chased a disc of light over Pretoria"),
    "pudahuel-torre-2008": (DIA, lambda: pico(200, 520, 700, 230, "#a9b7bd", True) + pico(760, 520, 900, 290, "#9aabb3", True) + rect(0, 515, W, 85, "#8e979b") + torre(260, 545, 370, "#53606c") + esfera(690, 140, 17, PAPEL) + linea(690, 100, 690, 85, PAPEL, 5) + linea(730, 140, 745, 140, PAPEL, 5) + linea(650, 140, 635, 140, PAPEL, 5) + avion(780, 545, 330, PAPEL),
        "Desde la torre vieron derivar 20 minutos un pequeño objeto plateado", "From the tower they watched a small silver object drift for 20 minutes"),
    "shirleys-bay-1954": ("#c9c5ba", lambda: rect(0, 500, W, 100, "#8a7460") + rect(300, 110, 480, 400, "#53606c", 'rx="14"') + '<path d="M350 380 A190 190 0 0 1 730 380 Z" fill="#f2f3f1"/>' + "".join(linea(540 + 165 * math.cos(a), 380 - 165 * math.sin(a), 540 + 185 * math.cos(a), 380 - 185 * math.sin(a), TINTA, 5) for a in (.3, .7, 1.1, 1.57, 2.04, 2.44, 2.84)) + linea(540, 380, 665, 270, ROJO, 9) + punto(540, 380, 16, TINTA) + punto(400, 450, 22, PAPEL) + punto(680, 450, 22, PAPEL) + persona(150, 590, 330, TINTA),
        "El instrumento marcó una desviación; nadie vio nada y no hay gráfico", "The instrument showed a deflection; no one saw anything and no chart exists"),
    "trans-en-provence-1981": ("#dcd8bd", lambda: cerro(850, 400, 900, 170, "#8fa58a") + rect(0, 395, W, 205, "#b9a878") + rect(0, 360, 460, 60, "#a08a70") + casa(150, 400, 200, "#d9b99a") + elipse(720, 400, 150, 42, "#7f8a90") + elipse(720, 425, 150, 42, "#6b7680") + rect(560, 408, 320, 12, "#4a5560") + elipse(720, 540, 160, 28, "none", 'stroke="#7d6648" stroke-width="12"') + persona(330, 585, 230, TINTA),
        "Un vecino contó que un objeto se posó y dejó una marca en el suelo", "A local man said an object landed and left a mark on the ground"),
    "bosque-chile-2010": (DIA, lambda: pico(250, 560, 800, 230, "#a9b7bd", True) + pico(850, 560, 800, 260, "#9aabb3", True) + "".join(caza(x, y, 160, "#53606c") for x, y in ((380, 150), (230, 220), (230, 90), (90, 150))) + elipse(700, 260, 20, 9, TINTA) + rect(0, 540, W, 60, PRADO) + "".join(persona(x, 600, 80, TINTA) for x in range(40, 1080, 66)),
        "El objeto solo se vio después, al pasar despacio la grabación", "The object was only noticed later, playing the footage slowly"),
    "hong-kong-2010": (NOCHE, lambda: nubes(((180, 80), (540, 60), (900, 90)), "#35465a") + "".join(curva(f"M{x} 100 L{x-30} 190 L{x+15} 200 L{x-25} 310", PAPEL, 7) for x in (330, 760)) + ciudad(600, xs=((0, 90, 260), (110, 80, 330), (210, 100, 220), (330, 80, 300), (640, 90, 340), (750, 80, 250), (850, 100, 310), (970, 110, 230))) + linea(520, 600, 520, 330, GRIS, 9) + linea(520, 335, 580, 325, GRIS, 9) + luz(585, 338, 24, AMBAR),
        "Hubo ocho avisos en noche de tormenta; tres señalaban un farol", "Eight reports came in on a stormy night; three pointed to a street lamp"),
    "ladakh-itbp-2012": (NOCHE, lambda: estrellas(266) + pico(220, 470, 700, 270, LEJOS, True) + pico(820, 470, 900, 330, LEJOS, True) + luces(((560, 170), (640, 110)), 24, AMBAR) + mar(465) + rect(0, 550, W, 50, "#5a4f40") + poli([(80, 580), (170, 490), (260, 580)], VERDE) + persona(330, 590, 130) + persona(390, 590, 130) + antena(520, 580, 130),
        "Guardias fronterizos anotaron más de cien avisos de esferas de luz", "Border guards logged more than a hundred sightings of glowing spheres"),
    "samudra-tapu-2004": (ALBA, lambda: pico(200, 600, 800, 380, "#8e9fae", True) + pico(760, 600, 1000, 480, "#7f94a3", True) + poli([(0, 600), (W, 600), (W, 540), (0, 500)], PAPEL) + punto(690, 330, 20, PAPEL) + punto(720, 340, 20, PAPEL) + rect(690, 350, 30, 60, PAPEL) + poli([(90, 560), (190, 460), (290, 560)], "#d08a2e") + "".join(persona(x, 580, 120, TINTA) for x in (340, 400, 460)),
        "Glaciólogos vieron bajar un objeto blanco hacia su campamento", "Glaciologists saw a white object come down the slope toward their camp"),
    "val-johnson-1979": (NOCHE, lambda: estrellas(268) + carretera() + luz(520, 300, 80) + patrulla(540, 590, 330),
        "Una luz se lanzó sobre el patrullero, que quedó con daños", "A light rushed at the patrol car, which was left damaged"),
    "aalborg-haesum-1976": (NOCHE, lambda: noche(269, 510) + luz(700, 150, 26) + trazo(700, 480, 700, 200) + casa(200, 550, 220, "#5b6b78") + persona(370, 585, 140) + mujer(430, 585, 135, PAPEL) + persona(485, 585, 90),
        "Una familia danesa vio subir una luz blanca y avisó a la base aérea", "A Danish family saw a white light rise and called the air base"),
    "angren-starlink-2025": (NOCHE, lambda: estrellas(270) + fila(180, 260, 18, 40, -9, 6) + pico(250, 600, 900, 260) + pico(850, 600, 800, 210) + ciudad(600, xs=((80, 130, 60), (260, 150, 90), (620, 120, 70), (800, 160, 50))),
        "La fila de luces grabada en Uzbekistán eran satélites Starlink", "The row of lights filmed in Uzbekistan was Starlink satellites"),
    "broad-haven-1977": ("#d3dcd8", lambda: cerro(800, 420, 1000, 90, "#8fa58a") + rect(0, 415, W, 185, PRADO) + cigarro(760, 420, 300, "#aeb6ba", .22) + elipse(760, 385, 60, 32, "#8e979b") + luz(760, 350, 9, ROJO) + ser(560, 450, 80, "#8e979b") + valla(500, 60, "#6f5038") + ninos((80, 150, 220, 290, 360, 430), 590, 150, TINTA),
        "Quince alumnos dijeron ver un objeto plateado junto al patio", "Fifteen pupils said they saw a silver object by the playground"),
    "falcon-lake-1967": (DIA, lambda: bosque(495, range(20, 1080, 75), 280, "#5a6d4a") + rect(0, 460, W, 140, "#a9a08a") + disco(690, 450, 400, "#8e979b") + rect(530, 440, 60, 22, TINTA) + poli([(530, 451), (375, 415), (360, 455), (375, 490)], NARANJA, 'opacity="0.85"') + persona(330, 580, 250, TINTA),
        "Un prospector contó que tocó un disco y un chorro de gas lo quemó", "A prospector said he touched a disc and a blast of gas burned him"),
    "isla-robert-1956": ("#c4d3d6", lambda: pico(250, 480, 700, 220, "#8fa3b0", True) + pico(850, 480, 700, 180, "#8fa3b0", True) + rect(0, 475, W, 125, PAPEL) + "".join(rect(x, y, 46, 210, "#53606c", 'rx="23"') for x, y in ((520, 60), (700, 110))) + casa(170, 540, 190, ROJO) + "".join(persona(x, 580, 110, TINTA) for x in (320, 375, 430, 485)),
        "Cuatro chilenos en la Antártica contaron que vieron dos cilindros", "Four Chileans in Antarctica said they saw two upright cylinders"),
    "kadima-israel-1993": (NOCHE, lambda: noche(274, 510) + casa(250, 560, 330, "#8a7460") + persona(740, 580, 420, "#c9d0d2") + mujer(520, 580, 210, AMBAR) + palmera(980, 580, 330),
        "Cuatro mujeres dijeron haberse encontrado con gigantes de traje plateado", "Four women said they met giants in silvery suits"),
    "plesetsk-medusa-2026": (NOCHE, lambda: estrellas(275) + medusa(560, 150, 1.25) + bosque(600, range(20, 1080, 80), 110, OSCURO) + ciudad(600, xs=((330, 120, 80), (480, 160, 110), (670, 110, 70))),
        "La forma de medusa coincidió con el lanzamiento de un cohete Soyuz", "The jellyfish shape matched the launch of a Soyuz rocket"),
    "sts48-1991": ("#0c1218", lambda: elipse(540, 760, 1000, 420, "#2f4a5e") + elipse(540, 772, 1000, 420, "#16202b") + luces(((240, 180), (400, 250), (860, 140), (930, 270)), 8) + luz(620, 220, 11) + curva("M300 330 L620 220 L700 60", CLARO, 4, 'stroke-dasharray="4 12"'),
        "Una cámara del Discovery grabó puntos que cambiaban de rumbo", "A camera on Discovery filmed specks that changed course"),
    "ubatuba-1957": (DIA, lambda: cerro(900, 380, 600, 150, "#5a7d5a") + mar(375, "#5d8fa6") + rect(0, 490, W, 110, "#e0c896") + disco(540, 170, 190, "#8e979b") + "".join(poli([(540, 170), (540 + 210 * math.cos(a), 170 + 130 * math.sin(a)), (540 + 210 * math.cos(a + .25), 170 + 130 * math.sin(a + .25))], NARANJA, 'opacity="0.8"') for a in (0, .8, 1.6, 2.4, 3.2, 4, 4.8, 5.6)) + "".join(poli([(x, y), (x + 22, y - 8), (x + 15, y + 14)], "#6b7680") for x, y in ((330, 330), (450, 390), (620, 350), (740, 400), (560, 520), (660, 545))) + persona(170, 580, 150, TINTA),
        "Una carta anónima habló de un disco que explotó sobre la playa", "An anonymous letter told of a disc that exploded over the beach"),
    "west-freugh-1957": ("#28323d", lambda: "".join(pantallas(x, 270, 145, p) for x, p in ((190, ((30, -70),)), (540, ((-20, -80),)), (890, ((-60, -40),)))) + rect(0, 480, W, 120, "#1a222b") + "".join(persona(x, 600, 170, "#5b6b78") for x in (190, 540, 890)),
        "Tres radares siguieron durante 36 minutos el mismo objeto", "Three radars tracked the same object for 36 minutes"),
    "buff-ledge-1968": (NOCHE, lambda: estrellas(279) + pico(850, 430, 900, 100) + mar(425) + luces(((640, 90), (780, 140), (920, 100)), 12) + luz(660, 290, 40) + rect(0, 500, 480, 16, "#6f5038") + "".join(rect(x, 510, 12, 90, "#6f5038") for x in (60, 240, 430)) + persona(300, 502, 160) + mujer(380, 502, 150, PAPEL),
        "Dos jóvenes contaron que una luz se acercó al muelle del campamento", "Two young people said a light came up to the camp dock"),
    "cergy-pontoise-1979": (NOCHE, lambda: ciudad(500, "#2b3947", ((60, 120, 300), (220, 120, 240), (760, 120, 280), (920, 140, 330))) + suelo(495) + auto(540, 560, 340, "#8fa0b0") + elipse(540, 500, 330, 90, CLARO, 'opacity="0.55"') + luces(((330, 420), (560, 390), (740, 430)), 17),
        "Dos jóvenes dijeron que su amigo desapareció en una niebla con luces", "Two young men said their friend vanished in a mist full of lights"),
    "falconbridge-norad-1975": (NOCHE, lambda: noche(281, 520) + luz(760, 140, 34, AMBAR) + trazo(760, 330, 760, 200, AMBAR) + rect(140, 420, 220, 110, "#5b6b78") + punto(250, 390, 85, CLARO) + "".join(persona(x, 580, 130) for x in (440, 500, 560)),
        "Tres militares canadienses vieron el objeto que seguía el radar", "Three Canadian servicemen saw the object the radar was tracking"),
    "ingolstadt-1979": (NOCHE, lambda: estrellas(282) + "".join(poli([(x + (r if k % 2 == 0 else r * .42) * math.sin(k * math.pi / 5), y - (r if k % 2 == 0 else r * .42) * math.cos(k * math.pi / 5)) for k in range(10)], CLARO) for x, y, r in ((420, 150, 50), (620, 210, 38), (810, 130, 50))) + luz(500, 240, 9, ROJO) + luz(720, 150, 9, AMBAR) + suelo(520) + bosque(525, (40, 110, 990, 1050), 120, OSCURO) + patrulla(330, 580, 230) + patrulla(700, 580, 230),
        "Policías de varias localidades vieron luces plateadas de cinco puntas", "Police in several towns saw silvery five-pointed lights"),
    "kyiv-mao-observations-2022": (DIA, lambda: nubes(((220, 130), (880, 90))) + "".join(punto(x, y, 11, TINTA) for x, y in ((420, 170), (640, 110), (760, 240))) + luces(((520, 270), (330, 60)), 9, PAPEL) + rect(0, 520, W, 80, PRADO) + rect(390, 430, 300, 110, "#d6d9d4") + f'<path d="M400 435 C410 290 670 290 680 435 Z" fill="#8e979b"/>' + f'<g transform="rotate(35 540 330)">{rect(520, 250, 40, 130, TINTA)}</g>',
        "Astrónomos de Kyiv grabaron manchas y puntos rápidos de día", "Kyiv astronomers recorded fast dark spots and points by day"),
    "orange-caritat-1951": (DIA, lambda: pico(250, 600, 900, 280, "#9aabb3", True) + pico(860, 600, 900, 340, "#8fa3b0", True) + caza(230, 260, 280, "#53606c") + caza(420, 360, 280, "#53606c") + elipse(870, 130, 62, 24, PAPEL),
        "Dos pilotos persiguieron un objeto plateado que subió y se alejó", "Two pilots chased a silver object that climbed and drew away"),
    "ota-f84-1957": (NOCHE, lambda: estrellas(285) + "".join(caza(x, y, 220) for x, y in ((150, 300), (310, 370), (330, 230), (490, 300))) + luz(850, 150, 44, AMBAR) + "".join(punto(x, y, 14, "#e8d24a") for x, y in ((760, 260), (840, 285), (920, 280), (990, 250))),
        "Cuatro pilotos vieron una luz de la que salieron círculos amarillos", "Four pilots saw a light from which yellow circles emerged"),
    "paposo-tripulaciones-2023": (NOCHE, lambda: vuelo(286, luces(((760, 110), (860, 90), (820, 180), (930, 170)), 13), andes(), y=340),
        "Tres tripulaciones avisaron de luces altas que aparecían y desaparecían", "Three crews reported high lights that came and went"),
    "pori-finnish-air-force-1969": (DIA, lambda: "".join(punto(x, y, 24, "#e8c65a") for x, y in ((520, 110), (610, 80), (700, 110), (790, 80), (880, 110), (640, 180), (770, 180))) + caza(220, 330, 330, "#53606c") + rect(0, 520, W, 80, "#8e979b") + bosque(525, range(600, 1080, 60), 90, "#5a6d4a") + torre(150, 540, 150, "#53606c"),
        "Un piloto fue a ver siete objetos amarillentos, que se alejaron", "A pilot went to look at seven yellowish objects, which sped away"),
    "portage-county-1966": ("#2a3446", lambda: estrellas(288) + carretera() + elipse(560, 180, 170, 60, PAPEL) + haz(560, 220, 560, 440, 190) + patrulla(560, 590, 300),
        "Dos policías persiguieron la luz unos 138 kilómetros antes del alba", "Two deputies chased the light for some 86 miles before dawn"),
    "vaddo-1956": (NOCHE, lambda: estrellas(289) + bosque(525, range(20, 1080, 75), 250, "#16202b") + suelo(490) + poli([(0, 540), (W, 520), (W, 575), (0, 595)], "#3b4754") + elipse(760, 440, 190, 72, AMBAR) + rect(150, 460, 170, 90, "#5b6b78") + rect(320, 490, 90, 60, "#5b6b78") + punto(200, 555, 26, TINTA) + punto(360, 555, 26, TINTA),
        "Dos carpinteros contaron que un objeto se posó delante de su camioneta", "Two carpenters said an object landed in front of their van"),
    "vernon-1954": (NOCHE, lambda: estrellas(290) + rect(300, 80, 80, 270, ROJIZA, 'rx="40"') + "".join(elipse(x, y, 42, 14, "#f0b265") for x, y in ((470, 330), (570, 260), (680, 300), (790, 210), (920, 250))) + mar(480) + rect(0, 455, W, 26, "#5b6b78") + "".join(rect(x, 480, 34, 90, "#5b6b78") for x in (120, 360, 600, 840)) + casa(960, 455, 130, "#3b4754"),
        "Un joven dijo ver un cigarro rojo del que salieron cinco discos", "A young man said he saw a red cigar shape release five discs"),
    "aveley-1974": (NOCHE, lambda: estrellas(291) + carretera() + luz(850, 130, 26, AZULADA) + elipse(540, 440, 420, 95, "#6fae7a", 'opacity="0.75"') + auto(540, 595, 300, PAPEL),
        "Una familia contó que atravesó una niebla verde en la carretera", "A family said they drove through a green mist on the road"),
    "berwyn-mountain-1974": (NOCHE, lambda: estrellas(292) + cola(130, 50, 620, 190, 20, AMBAR) + cerro(300, 540, 1000, 230, LEJOS) + cerro(860, 540, 900, 280, "#2b3947") + suelo(530) + "".join(casa(x, 580, 120, "#5b6b78") for x in (110, 260, 410)) + curva("M640 555 l25 -24 l25 44 l25 -62 l25 66 l25 -40 l25 16 h150", ROJO, 7),
        "Hubo un estruendo y una luz: un terremoto y un meteoro la misma noche", "A boom and a light: an earthquake and a meteor on the same night"),
    "candarli-2001": (DIA, lambda: mar(470, "#5d8fa6") + cerro(150, 475, 500, 90, "#a99a68") + caza(430, 290, 330, "#53606c") + poli([(780, 130), (840, 230), (720, 230)], "#aeb6ba") + elipse(780, 232, 92, 24, "#aeb6ba") + curva("M700 250 C640 420 300 420 240 270 C230 190 420 140 660 180", TINTA, 4, 'stroke-dasharray="6 14"'),
        "Dos pilotos turcos dijeron que un objeto brillante rodeó su avión", "Two Turkish pilots said a bright object circled their plane"),
    "coyhaique-carabineros-2020": (NOCHE, lambda: estrellas(294) + andes() + avioneta(300, 330, 330) + elipse(790, 170, 90, 50, "#5fc4b8") + elipse(790, 170, 56, 28, PAPEL, 'opacity="0.6"'),
        "Un piloto de Carabineros vio una luz ovalada de color azul verde", "A Chilean police pilot saw an oval, blue-green light"),
    "cuba-mig-1967": (DIA, lambda: mar(490, "#5d8fa6") + caza(230, 330, 320, "#53606c") + punto(560, 230, 62, NARANJA) + punto(560, 230, 36, AMBAR) + "".join(poli([(560 + a, 230 + b), (582 + a, 222 + b), (575 + a, 246 + b)], TINTA) for a, b in ((-90, 40), (-60, 90), (20, 100), (80, 60), (70, -50))) + esfera(870, 150, 48),
        "Un exespecialista anónimo contó que un caza cubano se desintegró", "An anonymous former specialist said a Cuban fighter broke apart"),
    "fort-itaipu-1957": (NOCHE, lambda: estrellas(296) + mar(450) + disco(690, 190, 330, NARANJA) + haz(690, 210, 420, 440, 300, NARANJA) + rect(0, 470, 620, 130, "#4a4238") + "".join(rect(x, 445, 40, 30, "#4a4238") for x in range(0, 620, 80)) + persona(330, 470, 130) + persona(430, 470, 130),
        "Dos centinelas habrían sufrido quemaduras bajo un disco anaranjado", "Two sentries were said to have been burned beneath an orange disc"),
    "greece-haf-radar-1985": (NOCHE, lambda: estrellas(297) + cigarro(620, 160, 330, ROJIZA, .16) + cola(60, 230, 470, 168, 24, NARANJA) + mar(430) + "".join(cerro(x, 440, 260, 70, OSCURO) + torre(x, 380, 100, CLARO) for x in (150, 540, 930)),
        "Tres controladores griegos avisaron de un «cigarro de fuego»", "Three Greek controllers reported a “cigar of fire”"),
    "imphal-airport-2023": (DIA, lambda: cerro(250, 520, 900, 200, "#8fa58a") + cerro(850, 520, 900, 240, "#7d9273") + rect(0, 515, W, 85, "#8e979b") + torre(330, 545, 330, "#53606c") + esfera(400, 90, 28, PAPEL) + avion(790, 550, 400, PAPEL),
        "Un objeto blanco sobre la torre cerró el aeropuerto casi tres horas", "A white object above the tower shut the airport for almost three hours"),
    "la-serena-tripulaciones-2014": (NOCHE, lambda: vuelo(299, cola(740, 330, 880, 130, 12) + cola(820, 340, 880, 130, 12), mar(500), y=330),
        "Cinco tripulaciones vieron subir sobre el mar un objeto de dos colas", "Five crews saw an object with two tails rise over the ocean"),
    "langenburg-1974": (DIA, lambda: rect(0, 380, W, 220, "#dcc04e") + "".join(f'<path d="M{x-w/2} {y} C{x-w*.45} {y-w*.62} {x+w*.45} {y-w*.62} {x+w/2} {y} Z" fill="#8e979b"/>' + elipse(x, y + 10, w * .62, w * .11, "#a89036") for x, y, w in ((420, 420, 110), (560, 400, 100), (700, 410, 110), (840, 440, 120), (970, 480, 130))) + persona(200, 585, 260, TINTA),
        "Un agricultor contó que cinco cuencos giraban sobre su campo de colza", "A farmer said five bowl shapes were spinning over his canola field"),
    "nagora-steiermark-1971": (DIA, lambda: cerro(200, 520, 900, 170, "#7d9273") + cerro(880, 520, 900, 230, "#8fa58a") + rect(0, 515, W, 85, PRADO) + disco(640, 170, 200, "#aeb6ba") + persona(240, 585, 260, TINTA) + rect(262, 360, 50, 40, TINTA) + mujer(370, 585, 230, "#7a3b32"),
        "Un músico tomó doce fotos de un disco; dos críticos creen que lo lanzó", "A musician took twelve photos of a disc; two critics say he threw it"),
    "patagonia-lan081-2019": (NOCHE, lambda: vuelo(302, luz(620, 130, 9) + luz(740, 150, 14) + luz(860, 172, 9) + luz(980, 194, 14) + trazo(560, 118, 1040, 206), andes(), y=350),
        "El capitán vio cruzar un objeto con destellos frente a su avión", "The captain saw a flashing object cross in front of his plane"),
    "sabah-medusa-larga-marcha-2026": (NOCHE, lambda: estrellas(303) + poli([(560, 90), (380, 380), (740, 380)], AZULADA, 'opacity="0.45"') + elipse(560, 380, 180, 42, AZULADA, 'opacity="0.6"') + luz(560, 95, 16) + pico(880, 520, 700, 210, OSCURO) + mar(515) + palmera(90, 600, 330),
        "La luz en forma de cono coincidió con un cohete chino", "The cone of light matched the launch of a Chinese rocket"),
    "sasovo-1991": (NOCHE, lambda: estrellas(304) + ciudad(470, "#2b3947", ((40, 150, 150), (210, 130, 210), (800, 120, 180), (940, 120, 130))) + rect(0, 465, W, 135, "#5a5040") + elipse(540, 535, 290, 52, "#3a3028") + elipse(540, 545, 220, 36, "#1c1712") + punto(540, 380, 70, NARANJA) + punto(540, 380, 42, AMBAR) + "".join(linea(540 + 95 * math.cos(a), 380 + 95 * math.sin(a), 540 + 150 * math.cos(a), 380 + 150 * math.sin(a), NARANJA, 8) for a in (3.3, 3.8, 4.3, 4.8, 5.3, 5.8, 6.2)),
        "Una explosión nocturna dejó un cráter de 28 metros junto a la ciudad", "A night explosion left a crater 92 feet wide near the town"),
    "bianchi-magallanes-2012": (NOCHE, lambda: estrellas(305) + pico(200, 500, 700, 150, LEJOS, True) + pico(900, 500, 700, 170, LEJOS, True) + carretera() + luz(560, 240, 40) + anillo(560, 240, 95, PAPEL, 4, 'stroke-dasharray="60 40" opacity="0.7"') + auto(540, 595, 290, "#8fa0b0"),
        "Un senador contó que una luz giratoria le apagó el auto", "A senator said a spinning light shut down his car"),
    "bulawayo-1985": ("#d99a6c", lambda: rect(0, 510, W, 90, "#6f5038") + torre(180, 530, 210, "#4a3a30") + "".join(arbol(x, 520, 60, "#4a3a30") for x in (860, 930, 1010)) + caza(400, 330, 280, TINTA) + caza(560, 410, 280, TINTA) + luz(870, 130, 34, "#ffb35c") + trazo(790, 250, 850, 170),
        "Dos cazas salieron hacia una luz naranja que subió y se alejó", "Two fighters flew toward an orange light that climbed and left"),
    "colombia-globo-2023": ("#a9c4d0", lambda: globo(720, 130, 80) + caza(260, 380, 300, "#53606c") + pico(200, 600, 700, 120, "#7d9273") + pico(820, 600, 900, 150, "#6f8268"),
        "Colombia siguió un objeto parecido a un globo hasta que salió del país", "Colombia tracked a balloon-like object until it left the country"),
    "haderslev-maarup-1970": (NOCHE, lambda: estrellas(308) + carretera() + bosque(490, (40, 110, 980, 1050), 140, OSCURO) + elipse(540, 160, 230, 58, "#8e979b") + haz(540, 180, 540, 590, 420, AZULADA) + patrulla(540, 585, 280),
        "Un policía danés contó que una luz envolvió y detuvo su auto", "A Danish police officer said a light enveloped and stopped his car"),
    "lisbon-radar-2004": (NOCHE, lambda: estrellas(309) + cola(300, 330, 720, 130, 26) + elipse(420, 290, 150, 32, CLARO, 'opacity="0.35"') + mar(470) + pantallas(910, 460, 120, ((-20, -60), (0, -30), (20, 0))) + persona(130, 600, 160) + persona(200, 600, 160),
        "Una luz con humo cruzó Portugal; Francia ensayó un misil esa noche", "A smoking light crossed Portugal; France tested a missile that night"),
    "petorca-dabit-2018": (NOCHE, lambda: vuelo(310, luces(((560, 110), (640, 100), (820, 80), (900, 70)), 10, ROJIZA) + trazo(500, 118, 1000, 58, ROJIZA), andes(), y=340),
        "El comandante vio destellos rojos que cruzaban a gran altura", "The captain saw red flashes crossing at high altitude"),
    "rebep-avion-ambulancia-2022": (NOCHE, lambda: estrellas(311) + andes() + avioneta(280, 350, 320) + cola(520, 190, 900, 110, 14),
        "El piloto avisó de una luz rápida a gran altura; el radar no la vio", "The pilot reported a fast light high above; radar did not see it"),
    "villers-luxeuil-2019": ("#4a4a5e", lambda: suelo(510) + "".join(casa(x, 560, 180, "#6b6a78") for x in (120, 330, 960)) + poli([(620, 90), (820, 290), (420, 290)], OSCURO) + luz(620, 130, 14) + luz(620, 270, 14, ROJO) + auto(640, 590, 230, CLARO),
        "Un matrimonio vio un triángulo negro deslizarse sobre su pueblo", "A couple saw a black triangle glide over their village"),
    "vranov-dyji-1987": (DIA, lambda: cerro(150, 480, 700, 170, "#5a6d4a") + cerro(920, 480, 800, 200, "#4c6b45") + mar(475, "#5d8fa6") + f'<g transform="translate(600 0) scale(-1 1)">{heli(300, 230, 360, "#4c5a3d")}</g>' + cigarro(780, 200, 260, TINTA, .2) + "".join(punto(x, 545 + x % 3 * 12, 9, AMBAR) for x in range(120, 900, 110)),
        "La tripulación no disparó al cilindro porque abajo había bañistas", "The crew held fire on the cylinder because of the swimmers below"),
    "algeria-min-defense-1975": (NOCHE, lambda: estrellas(314) + luces(((620, 130), (860, 190)), 20) + "".join(f'<path d="M{x-w} 600 Q{x} {600-h} {x+w} 600 Z" fill="{c}"/>' for x, w, h, c in ((250, 420, 300, "#7a5f3e"), (820, 500, 360, "#8a6d48"))) + pantallas(170, 220, 125, ((30, -50), (50, -20), (-40, 30))),
        "Argelia preguntó a Washington por unas máquinas vistas cinco veces", "Algeria asked Washington about machines sighted five times"),
    "colbun-2010": (NOCHE, lambda: estrellas(315) + cerro(780, 440, 900, 230, LEJOS) + luz(740, 170, 30, AMBAR) + mar(435) + rect(0, 540, W, 60, OSCURO) + tripode(390, 590, 170) + "".join(persona(x, 595, 130) for x in (80, 140, 200, 260, 480, 540)),
        "Dos equipos de televisión vieron una luz sobre un cerro durante 20 minutos", "Two TV crews watched a light above a hill for 20 minutes"),
    "faridpur-objeto-derribado-2026": ("#c4d3d6", lambda: nubes(((200, 100), (820, 130))) + caza(330, 220, 300, "#53606c") + rect(0, 500, W, 100, PRADO) + "".join(poli([(x, y), (x + 34, y - 12), (x + 24, y + 20)], "#53606c") for x, y in ((620, 230), (700, 310), (780, 260), (860, 350), (740, 400))) + "".join(palmera(x, 560, 200, "#4c6b45") for x in (100, 230)),
        "La Fuerza Aérea dijo haber derribado un objeto; no aclaró qué era", "The Air Force said it shot down an object, but not what it was"),
    "hoeven-van-den-broeke-2018": (NOCHE, lambda: noche(317, 520) + arbol(830, 560, 460, "#16202b") + rect(330, 130, 190, 350, TINTA, f'stroke="{CLARO}" stroke-width="10" rx="26"') + disco(425, 270, 130, "#8e979b") + linea(425, 295, 425, 400, PAPEL, 5) + rect(400, 390, 50, 70, "#d9b99a", 'rx="20"') + persona(160, 590, 240),
        "Según el documentalista, los videos muestran recortes ante la cámara", "The filmmaker says the clips show cutouts held in front of the lens"),
    "soroca-globo-2023": ("#b4bcc0", lambda: globo(700, 130, 50) + nubes(((180, 130), (450, 230), (940, 240)), "#d6d9d4") + rect(0, 510, W, 90, "#8a9a68") + f'<g transform="translate(150 510)">{"".join(rect(x, -120, 60, 130, "#a08a70") + "".join(rect(x + d, -138, 14, 20, "#a08a70") for d in (0, 23, 46)) for x in (0, 220))}{rect(50, -90, 180, 100, "#b99a72")}</g>',
        "Moldavia cerró su espacio aéreo por un objeto parecido a un globo", "Moldova closed its airspace over an object that looked like a balloon"),
    # Las doce que quedaban sin imagen inicial (26 dic 2026): estas nueve no tienen material del suceso que se pueda mostrar.
    "bariloche-1995": (NOCHE, lambda: vuelo(320, luz(800, 250, 30), pico(200, 560, 700, 200, LEJOS, True) + pico(850, 560, 800, 230, LEJOS, True) + mar(555)),
        "La tripulación avisó de un objeto a su derecha, en pleno apagón", "The crew reported an object on their right, during a blackout"),
    "big-sur-vandenberg-1964": ("#28323d", lambda: estrellas(321) + poli([(470, 190), (590, 215), (470, 240)], PAPEL) + rect(250, 190, 225, 50, "#aeb6ba") + cola(20, 360, 250, 215, 24, AMBAR) + disco(810, 130, 170, "#8e979b") + "".join(linea(780, 145, x, y, NARANJA, 5) for x, y in ((560, 195), (580, 212), (560, 232), (530, 205))) + pico(850, 600, 700, 130, OSCURO) + tripode(180, 590, 170) + persona(310, 595, 150),
        "Un teniente contó que un disco lanzó haces contra la ojiva de un misil", "A lieutenant said a disc fired beams at a missile warhead"),
    "capilla-del-monte-1986": (NOCHE, lambda: estrellas(322) + cerro(700, 540, 1100, 300, "#4a5a45") + elipse(640, 400, 120, 30, "#1c1712") + disco(640, 240, 300, "#8e979b") + luces(((560, 250), (640, 255), (720, 250)), 9, AMBAR) + suelo(535) + casa(140, 570, 150, "#7d6648") + persona(260, 590, 130) + persona(320, 590, 90),
        "Vecinos dijeron ver posarse una nave; la marca pudo dejarla un rayo", "Locals said a craft landed; lightning may have left the mark"),
    "farmington-1950": (ARENA, lambda: "".join(elipse(x, y, 30, 10, PAPEL) for x, y in ((180, 110), (270, 170), (330, 80), (420, 150), (500, 220), (520, 90), (610, 160), (680, 80), (720, 220), (240, 250))) + elipse(850, 140, 44, 15, ROJO) + meseta(860, 480, 420, 110, "#b8795a") + rect(0, 475, W, 125, "#c08a5c") + "".join(casa(x, 540, 130, "#a8694a") for x in (110, 270, 430)) + "".join(persona(x, 590, 100, TINTA) for x in (540, 600, 660, 720, 780)),
        "Decenas de vecinos dijeron ver discos plateados de día; uno era rojo", "Dozens of townspeople said they saw silver discs by day; one was red"),
    "tulsa-foto-1965": (NOCHE, lambda: noche(324, 510) + elipse(720, 190, 130, 62, "#f0b265") + poli([(675, 131), (700, 128), (690, 252), (665, 246)], NOCHE) + poli([(755, 130), (780, 136), (770, 246), (745, 251)], NOCHE) + poli([(780, 136), (830, 160), (850, 190), (830, 222), (770, 246)], "#6fb6e0") + casa(130, 550, 190, "#5b6b78") + persona(350, 585, 190) + rect(368, 420, 44, 28, PAPEL),
        "Un repartidor de diarios fotografió de noche un óvalo de colores", "A newspaper carrier photographed a colored oval at night"),
    "arica-chacalluta-2018": (NOCHE, lambda: noche(325, 520) + rect(0, 560, W, 5, AMBAR) + torre(200, 545, 330, "#5b6b78") + luz(560, 130, 32) + f'<g transform="translate(1660 0) scale(-1 1)">{avioneta(830, 300, 230)}</g>',
        "La torre y un piloto vieron una luz blanca; el radar no la captó", "The tower and a pilot saw a white light; radar did not pick it up"),
    "caleta-lobos-tres-marias-2024": (NOCHE, lambda: vuelo(326, luz(700, 90, 9) + luz(760, 75, 9) + luz(820, 60, 9) + luces(((690, 220), (780, 250), (870, 200), (940, 260)), 13, AZULADA), mar(510), y=380),
        "Tres tripulaciones vieron luces muy altas; quizá eran satélites", "Three crews saw lights very high up; they may have been satellites"),
    "kerekere-congo-1965": (ALBA, lambda: cola(1040, 60, 660, 170, 26, NARANJA) + punto(640, 175, 56, NARANJA) + punto(640, 175, 32, AMBAR) + "".join(poli([(640 + a, 175 + b), (664 + a, 165 + b), (656 + a, 193 + b)], TINTA) for a, b in ((-120, 40), (-80, 110), (0, 140), (70, 100))) + cerro(250, 500, 900, 130, "#5a7d5a") + rect(0, 495, W, 105, "#4c6b45") + "".join(palmera(x, 580, h, "#2f4a35") for x, h in ((90, 260), (980, 300))) + poli([(470, 570), (500, 540), (560, 535), (590, 565), (550, 582)], "#53606c"),
        "Según un informe, un objeto explotó y dejó un trozo de metal", "According to a report, an object exploded and left a piece of metal"),
    "mainbrace-1952": (DIA, lambda: mar(400, "#5d7c91") + buque(330, 460, 540, "#35465a") + buque(880, 430, 260, "#4a5a68") + punto(760, 170, 26, PAPEL) + avion(250, 150, 170, "#6b7680"),
        "En plenas maniobras navales hubo varios avisos de objetos en el cielo", "Several objects in the sky were reported during the naval exercise"),
    # Sus videos tienen derechos de autor: abren con dibujo y el video va debajo.
    "calama-learjet-2023": (NOCHE, lambda: vuelo(327, luz(880, 190, 26), andes(), y=290) + rect(0, 595, W, 5, OSCURO),
        "Un piloto avisó de una luz que, según dijo, los estaba siguiendo", "A pilot reported a light, saying it was following them"),
    "anchorage-jellyfish-2026": ("#c9d3da", lambda: "".join(curva(f"M-40 {470-k*13} Q520 {-90-k*13} 1120 {430-k*13}", c, 13, 'opacity="0.55"') for k, c in enumerate(("#8a6fb0", "#6fa0d0", "#7dbb80", AMBAR, ROJIZA))) + pico(250, 600, 800, 210, "#7d8f8a", True) + pico(820, 600, 900, 240, "#6d807b", True) + elipse(620, 250, 62, 44, TINTA) + "".join(curva(f"M{620+k*17} 275 q{k*7-14} 50 {k*9+8} 105", TINTA, 9) for k in range(-3, 4)) + "".join(arbol(x, 600, h, OSCURO) for x, h in ((60, 150), (150, 110), (930, 130), (1020, 170))),
        "Una turista filmó una forma oscura con brazos; quizá era un volantín", "A visitor filmed a dark shape with arms; it may have been a kite"),
    "port-st-john-esfera-2026": ("#c3cdd3", lambda: nubes(((200, 110), (880, 90)), "#d9dfe2") + "".join(arbol(x, 480, h, "#4c6b45") for x, h in ((40, 240), (130, 200), (220, 170), (850, 170), (940, 200), (1040, 240))) + rect(0, 478, W, 122, "#7d8f5e") + poli([(500, 478), (580, 478), (860, 600), (220, 600)], "#4d565c") + poli([(536, 490), (544, 490), (556, 600), (524, 600)], AMBAR) + linea(560, 190, 720, 500, TINTA, 2) + esfera(560, 150, 48) + auto(400, 580, 150, OSCURO),
        "Desde un auto grabaron una esfera brillante; quizá era un globo atado", "People in a car filmed a shiny sphere; it may have been a tethered balloon"),
    "norte-chile-cohete-2026": (NOCHE, lambda: estrellas(329) + "".join(poli([(420, 190), (420 + a, 190 - b), (420 + a, 190 + b)], AZULADA, 'opacity="0.22"') for a, b in ((420, 150), (330, 95), (230, 50))) + luz(420, 190, 17) + cerro(840, 520, 900, 130, "#26323c") + ciudad(560) + rect(0, 555, W, 45, OSCURO) + "".join(persona(x, 595, 105, PAPEL) for x in (380, 430, 700)),
        "En el norte de Chile filmaron un abanico de luz: lo atribuyen a un cohete", "People in northern Chile filmed a fan of light, attributed to a rocket"),
    "starship-vuelo-15-centroamerica-2026": (NOCHE, lambda: estrellas(330) + "".join(poli([(700, 170), (700 - a, 170 - b + a * .22), (700 - a, 170 + b + a * .22)], PAPEL, 'opacity="0.2"') for a, b in ((400, 130), (300, 85), (190, 45))) + luz(700, 170, 18) + cerro(300, 560, 900, 150, "#26323c") + suelo(545) + "".join(palmera(x, 575, h) for x, h in ((80, 260), (1000, 300))) + "".join(casa(x, 560, 110, "#5b6b78") for x in (240, 860)) + "".join(persona(x, 592, 100, PAPEL) for x in (480, 530, 600)),
        "Desde varios países filmaron una luz con cono: era la nave Starship", "People in several countries filmed a light with a cone: it was Starship"),
    # Su único papel propio son unas líneas entre datos personales (Detroit) o una lista de aviones (Stephenville).
    "detroit-dome-object-1958": (NOCHE, lambda: estrellas(331) + elipse(720, 163, 58, 44, AZULADA, 'opacity="0.75"') + elipse(720, 190, 130, 26, "#aeb6ba") + luces(((640, 192), (720, 200), (800, 192)), 8, AMBAR) + ciudad(560) + rect(0, 555, W, 45, OSCURO) + persona(330, 595, 130, PAPEL),
        "Un joven llamó al FBI: dijo ver un objeto redondo con una cúpula", "A young man called the FBI: he said he saw a round object with a dome"),
    "stephenville-2008": ("#4a4a66", lambda: rect(0, 330, W, 200, "#c98a68", 'opacity="0.55"') + luces(((330, 170), (450, 150), (570, 140), (690, 150), (810, 170)), 14) + suelo(510) + valla(570) + casa(170, 545, 150, OSCURO) + "".join(persona(x, 592, h, PAPEL) for x, h in ((500, 130), (560, 125), (640, 110), (700, 130))),
        "Decenas de vecinos dijeron ver algo enorme y silencioso al anochecer", "Dozens of residents said they saw something huge and silent at dusk"),
    "lehi-pat-roach-1973": (NOCHE, lambda: estrellas(332) + cerro(780, 520, 900, 170, LEJOS) + suelo(510) + casa(330, 560, 300, "#6b6a78") + rect(212, 440, 56, 50, AMBAR) + patrulla(870, 590, 270) + mujer(560, 590, 150, PAPEL) + persona(625, 592, 95, PAPEL) + persona(665, 592, 75, PAPEL),
        "Avisó a la policía de un intruso; dos años después habló de seres", "She reported an intruder; two years later she spoke of beings"),
    "santo-domingo-los-rios-1978": (NOCHE, lambda: estrellas(333) + luz(770, 262, 26, AZULADA) + cerro(800, 520, 900, 230, LEJOS) + suelo(510) + casa(210, 560, 280, "#6b6a78") + persona(420, 592, 88, PAPEL) + mujer(465, 592, 100, PAPEL) + "".join(poli([(x, 420), (x + 38, 585), (x - 38, 585)], "#c9c5ba", 'opacity="0.85"') + luz(x, 505, 10, c) for x, c in ((690, AMBAR), (800, "#e07a5f"))) + auto(965, 590, 190, GRIS),
        "Cinco testigos contaron un apagón y dos figuras con luces en la calle", "Five witnesses described a blackout and two figures with lights"),
    # Su único papel libre trata de otra película (Woomera), no de la foto.
    "solway-firth-spaceman-1964": (DIA, lambda: nubes(((230, 100), (780, 140))) + cerro(300, 420, 900, 90, "#7d8f9a") + rect(0, 400, W, 60, "#5d8fa6") + rect(0, 450, W, 150, "#8a9a68") + poli([(560, 600), (640, 530), (820, 510), (1080, 480), (1080, 505), (840, 540), (700, 600)], "#5d8fa6") + auto(900, 470, 90, "#53606c") + persona(330, 590, 330, TINTA) + camara(385, 345, 96, PAPEL),
        "Un bombero halló una figura blanca en la foto de su hija; quizá era su esposa", "A firefighter found a white figure in a photo of his daughter; it may be his wife"),
    "oregon-f15-2017": ("#6b7f95", lambda: rect(0, 330, W, 225, "#d9a37c", 'opacity="0.6"') + pico(880, 560, 700, 190, "#4d5a68", True) + cerro(260, 560, 900, 110, "#3b4753") + avion(800, 130, 230, "#ffffff") + avion(230, 220, 330, "#35465a") + caza(560, 400, 170, OSCURO, True) + caza(720, 450, 170, OSCURO, True) + rect(0, 555, W, 45, OSCURO),
        "Varios pilotos vieron un avión blanco; los cazas no lo encontraron", "Several pilots saw a white plane; the fighters could not find it"),
    "san-jose-valderas-1967": (ALBA, lambda: nubes(((900, 90),), "#f3dcc2") + rect(0, 490, W, 110, "#8d7a55")
        + rect(130, 350, 330, 150, "#6f5038") + "".join(rect(x, 290, 60, 210, "#6f5038") + "".join(rect(x + k * 24, 274, 13, 18, "#6f5038") for k in range(3)) for x in (100, 265, 430))
        + "".join(rect(x, 390, 24, 44, "#e9c9a8") for x in (185, 225, 350, 390))
        + disco(690, 190, 330, "#53606c")
        + elipse(690, 212, 95, 22, "#c9c5ba") + curva("M664 200 Q676 212 664 224", TINTA, 5) + curva("M716 200 Q704 212 716 224", TINTA, 5) + linea(671, 212, 709, 212, TINTA, 4) + linea(690, 202, 690, 222, TINTA, 4)
        + persona(890, 580, 220, TINTA) + camara(862, 400, 56, "#5b6b78"),
        "Un fotógrafo que nadie conoció envió al diario el platillo de Ummo", "An unknown photographer sent the paper pictures of the Ummo saucer"),
    "alto-nanay-pelacaras-2023": (NOCHE, lambda: estrellas(905) + "".join(elipse(x, 400, 95, 120 + (x * 7) % 50, "#16202b") for x in range(20, 1100, 110)) + rect(0, 400, W, 80, "#16202b") + palmera(600, 480, 300, "#16202b") + palmera(985, 480, 260, "#16202b") + mar(470)
        + f'<path d="M0 490 H560 C640 505 660 560 700 600 H0 Z" fill="{CERCA}"/>'
        + "".join(rect(x, 440, 10, 80, "#6f5038") for x in (70, 150, 230)) + casa(150, 450, 190, "#5b6b78")
        + "".join(persona(x, 585, 150, "#8fa0b0") + linea(x + 24, 505, x + 70, 490, PAPEL, 8) for x in (330, 430)) + haz(505, 488, 850, 330, 120, AMBAR)
        + persona(860, 400, 200, "#0c1218") + elipse(860, 222, 24, 44, "#0c1218") + luces(((851, 214), (869, 214)), 4, AMBAR) + luces(((848, 406), (872, 406)), 7, ROJO),
        "La comunidad ikitu contó que encapuchados flotaban de noche", "The Ikitu community said hooded figures floated at night"),
}
