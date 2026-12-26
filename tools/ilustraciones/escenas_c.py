"""Escenas de casos.py, tercera serie: de la 61 a la 100 de la lista de 100."""
from escenas_b import avioneta, bosque, carretera, edificio, patrulla, pico, suelo, valla
from piezas import *  # noqa: F403 (solo siluetas y colores)

W = 1080


def ninos(xs, y, h=130, c=PAPEL):
    return "".join((mujer if i % 2 else persona)(x, y + i % 3 * 6, h - i % 3 * 8, c) for i, x in enumerate(xs))


def todmorden():
    filas = "".join(casa(x, 490, 130, "#4a5560") for x in (60, 190, 890, 1020))
    return estrellas(61) + filas + carretera() + poli([(540, 150), (690, 270), (540, 350), (390, 270)], "#8e979b") + elipse(540, 335, 95, 20, "#6b7680") + rect(420, 262, 240, 12, AMBAR) + patrulla(230, 580, 250)


def finlandia():
    cupula = rect(440, 420, 200, 140, "#d6d9d4") + f'<path d="M485 420 C485 330 595 330 595 420 Z" fill="#7f9a78"/>' + rect(536, 320, 8, 40, "#7f9a78") + "".join(rect(x, 430, 10, 130, GRIS) for x in range(460, 630, 32))
    return estrellas(62) + cola(120, 90, 860, 230, 24, AMBAR) + "".join(edificio(x, 560, w, h, "#2b3947") for x, w, h in ((40, 150, 110), (210, 190, 90), (690, 170, 100), (880, 160, 130))) + cupula + mar(555)


def cecconi():
    return pico(200, 600, 700, 130, "#8fa58a") + pico(820, 600, 900, 160, "#7d9273") + caza(330, 340, 440, "#53606c") + rect(790, 150, 74, 230, TINTA, 'rx="14"')


def centaurus():
    nubes = "".join(elipse(x, y, 190, 26, "#c98f6f") for x, y in ((150, 500), (520, 540), (880, 500)))
    return punto(850, 470, 90, "#f0b265") + nubes + avion(270, 240, 420, PAPEL) + elipse(800, 230, 130, 46, TINTA) + elipse(830, 200, 60, 44, TINTA) + "".join(punto(x, y, 11, TINTA) for x, y in ((590, 235), (625, 235), (655, 235), (950, 235), (985, 235), (1020, 235)))


def stclair():
    return estrellas(65) + suelo(500) + bosque(505, (40, 110, 980, 1050), 110, "#0c1218") + poli([(360, 250), (980, 250), (920, 200), (440, 180)], "#5b6b78") + luces(((420, 255), (670, 255), (920, 255)), 18) + luz(670, 200, 9, "#e8374f") + patrulla(180, 570, 230) + patrulla(470, 575, 230) + patrulla(760, 570, 230)


def bomba(x, y, e, c):
    return poli([(x - 26 * e, y), (x, y - 100 * e), (x + 26 * e, y)], c) + linea(x - 80 * e, y - 80 * e, x + 75 * e, y - 120 * e, c, 11 * e) + rect(x + 62 * e, y - 128 * e, 22 * e, 42 * e, c) + rect(x - 92 * e, y - 100 * e, 30 * e, 38 * e, c)


def kuwait():
    return estrellas(66) + suelo(500, "#5a4a36") + bomba(180, 520, 1.5, "#0c1218") + bomba(420, 510, 1, "#0c1218") + rect(690, 330, 260, 175, "#8e979b", 'rx="10"') + f'<path d="M700 334 C710 240 930 240 940 334 Z" fill="#aeb6ba"/>' + luz(820, 250, 16, "#e8374f") + persona(560, 565, 130) + persona(620, 565, 130)


def reses():
    aves = "".join(curva(f"M{x-34} {y-12} Q{x-14} {y-24} {x} {y} Q{x+14} {y-24} {x+34} {y-12}", TINTA, 7) for x, y in ((430, 130), (560, 80), (660, 160), (800, 110)))
    coyote = lambda x, y, e: f'<g transform="translate({x} {y}) scale({e})">' + poli([(-60, -48), (30, -52), (44, -78), (54, -66), (86, -52), (50, -38), (38, -22), (36, 0), (26, 0), (24, -22), (-40, -22), (-44, 0), (-54, 0), (-54, -26), (-96, -8), (-88, -20)], "#6b4a2e") + "</g>"
    return meseta(780, 480, 700, 170, "#b8795a") + rect(0, 475, W, 125, "#c9b07a") + vaca(600, 560, 320, TINTA) + coyote(300, 545, 1.3) + coyote(930, 560, 1.1) + aves


def patio():
    muro = rect(0, 380, W, 140, "#8a7460")
    return estrellas(68) + cola(980, 40, 640, 150, 22, "#7ddc86") + muro + suelo(515, "#4a4238") + casa(150, 540, 330, "#b99a72") + ser(760, 540, 330, "#5f7f6b") + ser(900, 540, 310, "#5f7f6b") + persona(390, 570, 150) + mujer(460, 570, 140) + persona(530, 570, 150)


def voronezh():
    robot = rect(790, 455, 60, 70, GRIS) + rect(800, 420, 40, 32, GRIS) + rect(800, 525, 14, 35, GRIS) + rect(826, 525, 14, 35, GRIS)
    return bosque(500, (40, 120, 980, 1050), 210, "#5a6d4a") + rect(0, 495, W, 105, "#8a9a68") + punto(620, 290, 150, "#c44a3f") + linea(560, 420, 540, 520, "#8a3a32", 10) + linea(680, 420, 700, 520, "#8a3a32", 10) + persona(930, 565, 330, "#6b7680") + robot + ninos((130, 200, 270, 340), 575, 130, TINTA)


def dalnegorsk():
    return estrellas(70) + pico(720, 540, 900, 360, LEJOS) + cola(150, 90, 640, 200, 26, "#e8574a") + "".join(luz(x, y, 6, AMBAR) for x, y in ((730, 150), (770, 190), (690, 130), (780, 140))) + suelo(530) + "".join(edificio(x, 560, w, h, "#2b3947") for x, w, h in ((620, 130, 80), (770, 170, 100), (960, 120, 70))) + persona(150, 580, 130) + persona(220, 580, 120)


def maury():
    donas = "".join(elipse(x, y, 74, 28, "#6b7680") + elipse(x, y, 28, 10, "#b9cdd6") for x, y in ((240, 110), (420, 70), (620, 90), (800, 70), (930, 150), (560, 200)))
    escoria = "".join(rect(x, y, 16, 14, TINTA) for x, y in ((520, 260), (560, 300), (600, 270), (540, 350), (610, 360), (575, 400)))
    return cerro(880, 440, 640, 130, "#5e7a6b") + donas + escoria + mar(435) + poli([(330, 470), (610, 470), (570, 520), (370, 520)], PAPEL) + rect(400, 425, 90, 48, PAPEL) + rect(415, 438, 24, 20, MAR) + persona(545, 475, 90, TINTA)


def gulf():
    vigas = "".join(linea(540, 20, x, 600, "#6b4a2e", 16) for x in (-120, 240, 840, 1200))
    maqueta = elipse(560, 390, 150, 34, "#cfd6d2") + f'<path d="M455 384 C470 290 650 290 665 384 Z" fill="#cfd6d2"/>' + "".join(rect(x, 340, 26, 22, TINTA) for x in (485, 527, 569, 611)) + elipse(560, 418, 60, 14, AMBAR)
    foto = rect(810, 330, 170, 200, PAPEL) + rect(825, 345, 140, 130, NOCHE) + disco(895, 415, 90, "#cfd6d2")
    return rect(0, 0, W, 600, "#8d6b48") + vigas + rect(0, 520, W, 80, "#5c422a") + rect(360, 430, 400, 90, "#b08a60") + maqueta + foto + persona(170, 575, 300, TINTA)


def campeche():
    plataforma = lambda x: rect(x - 45, 425, 90, 14, CERCA) + rect(x - 36, 435, 8, 50, CERCA) + rect(x + 28, 435, 8, 50, CERCA) + linea(x + 20, 425, x + 40, 375, CERCA, 6) + luz(x + 42, 362, 13, AMBAR)
    return estrellas(73) + mar(465) + "".join(plataforma(x) for x in (520, 660, 800, 940)) + avion(240, 170, 330) + rect(600, 60, 430, 210, "#0c1218", 'stroke="#c9c5ba" stroke-width="7" rx="8"') + "".join(punto(635 + i * 36, 170 + (i * 5) % 3 * 16 - 16, 9) for i in range(11))


def navalchile():
    # Reflejada para que el helicóptero mire hacia el avión.
    escena = cerro(180, 500, 700, 130, "#8fa58a") + mar(490) + heli(760, 290, 420, "#35465a") + rect(20, 130, 230, 9, PAPEL) + rect(20, 146, 230, 9, PAPEL) + avion(270, 145, 130, "#53606c") + trazo(350, 165, 640, 270, ROJO)
    return f'<g transform="translate(1080 0) scale(-1 1)">{escena}</g>'


def gyatt():
    delta = poli([(1000, 130), (800, 80), (830, 130), (800, 180)], CLARO)
    return estrellas(75) + rect(560, 112, 230, 8, CLARO, 'opacity="0.4"') + rect(620, 142, 170, 8, CLARO, 'opacity="0.4"') + delta + caza(300, 230, 250, "#8fa0b0") + mar(430) + buque(560, 485, 520, "#8fa0b0")


def valdes():
    fuego = poli([(520, 545), (545, 470), (565, 510), (585, 450), (605, 515), (625, 480), (645, 545)], "#f09a3e") + rect(505, 543, 155, 12, "#4a3a2c")
    return estrellas(76) + pico(250, 470, 800, 250, LEJOS, True) + pico(870, 470, 800, 300, LEJOS, True) + suelo(465, "#2c2620") + elipse(700, 360, 60, 34, "#b48ad0") + luces(((640, 362), (760, 362)), 9, "#e8374f") + luz(440, 330, 14) + fuego + "".join(persona(x, y, 130) for x, y in ((180, 560), (260, 575), (340, 565), (420, 580), (740, 580), (820, 565), (900, 575), (980, 560)))


def kecksburg():
    return estrellas(77) + cola(980, 40, 560, 170, 30, "#f09a3e") + cerro(540, 560, 1300, 170, LEJOS) + bosque(520, range(300, 1080, 62), 200, "#16202b") + suelo(515) + casa(130, 540, 190, "#5b6b78") + "".join(persona(x, 580, 110) for x in (260, 320))


def kofu():
    vides = "".join(rect(x, 480, 7, 80, "#4a3a2c") + elipse(x + 4, 475, 48, 20, "#3f5a3a") for x in range(30, 1080, 96))
    return estrellas(78) + pico(800, 480, 900, 240, LEJOS, True) + suelo(475) + luz(250, 130, 18, "#f09a3e") + disco(660, 420, 300, "#f09a3e") + rect(580, 425, 8, 60, "#c9762a") + rect(730, 425, 8, 60, "#c9762a") + vides + persona(150, 585, 130) + persona(220, 585, 120)


def fliers():
    c, x, y = PAPEL, 420, 210
    biplano = rect(x - 150, y - 14, 270, 28, c, 'rx="14"') + rect(x - 40, y - 74, 150, 12, c) + rect(x - 40, y + 30, 150, 12, c) + rect(x - 25, y - 66, 6, 100, c) + rect(x + 85, y - 66, 6, 100, c) + poli([(x - 150, y), (x - 172, y - 62), (x - 132, y - 62), (x - 105, y - 8)], c) + rect(x + 126, y - 48, 7, 96, c) + punto(x + 20, y + 62, 15, c)
    r = random.Random(79)
    nieve = "".join(punto(r.randint(0, 1080), r.randint(0, 560), 4, CLARO) for _ in range(70))
    return pico(180, 520, 700, 220, LEJOS, True) + pico(860, 520, 900, 260, LEJOS, True) + rect(0, 515, W, 85, "#dfe5e8") + haz(560, 215, 900, 530, 190, AMBAR) + biplano + casa(830, 560, 130, "#7a3b32") + nieve


def napolitano():
    puente = rect(560, 440, 520, 14, "#5b6b78") + rect(770, 270, 60, 290, "#5b6b78") + rect(788, 320, 24, 60, NOCHE) + curva("M560 300 Q680 440 800 275 Q930 440 1080 330", "#5b6b78", 6) + "".join(rect(x, 375, 4, 66, "#5b6b78") for x in range(580, 1080, 40))
    return estrellas(80) + mar(530) + puente + edificio(40, 600, 230, 480, "#2b3947") + haz(420, 95, 420, 330, 190, "#7fb4e0") + disco(420, 90, 260, "#8e979b") + mujer(420, 300, 110) + "".join(ser(x, 305, 70, "#a9b79a") for x in (352, 380, 470))


def brown():
    return estrellas(81) + "".join(cerro(x, 460, w, h, c) for x, w, h, c in ((200, 800, 170, "#2c3a4c"), (850, 900, 200, "#2c3a4c"), (520, 1100, 130, LEJOS))) + rect(0, 455, W, 145, "#16202b") + luz(400, 250, 16, AMBAR) + luz(620, 210, 14) + luz(760, 270, 14, "#e8596c") + rect(0, 556, W, 6, GRIS) + "".join(rect(x, 510, 130, 42, "#53606c") for x in (120, 258)) + rect(396, 500, 120, 52, "#53606c") + luz(520, 538, 9, AMBAR) + auto(900, 556, 150, "#53606c") + luz(973, 535, 8, AMBAR)


def popo():
    humo = "".join(elipse(x, y, r, r * .6, "#8a94a0", 'opacity="0.7"') for x, y, r in ((560, 170, 50), (610, 130, 70), (690, 95, 80)))
    volcan = poli([(80, 600), (470, 220), (620, 220), (1010, 600)], LEJOS) + poli([(470, 220), (620, 220), (690, 288), (640, 300), (600, 270), (550, 310), (500, 275), (440, 300), (400, 288)], PAPEL)
    cam = rect(110, 420, 130, 62, CLARO) + rect(236, 434, 30, 34, CLARO) + rect(166, 480, 14, 120, CLARO)
    return estrellas(82) + humo + volcan + cola(880, 30, 600, 190, 13) + cam


def ariel():
    cerca = rect(0, 470, W, 5, "#6b4a2e") + "".join(rect(x, 440, 8, 60, "#6b4a2e") for x in range(20, 1080, 80))
    return cerro(300, 420, 900, 90, "#a9ad78") + rect(0, 415, W, 185, "#c9b07a") + bosque(430, (420, 500, 1010), 90, "#7d8b52") + disco(640, 395, 190, "#aeb6ba") + disco(880, 410, 150, "#aeb6ba") + persona(760, 450, 75, TINTA) + cerca + ninos(range(60, 1040, 76), 580, 125, "#35465a")


def minot():
    silos = "".join(rect(x, 545, 110, 14, GRIS) + rect(x + 20, 537, 70, 8, GRIS) for x in (140, 830))
    return estrellas(84) + suelo(530) + avion(620, 220, 560) + rect(590, 225, 60, 22, PAPEL, 'rx="10"') + luz(220, 250, 34, AMBAR) + silos + valla(585, 60, "#53606c") + persona(420, 580, 120) + persona(490, 580, 120)


def cosford():
    hangar = f'<path d="M640 520 V430 Q800 330 960 430 V520 Z" fill="#5b6b78"/>' + rect(700, 440, 200, 80, CERCA)
    return estrellas(85) + luces(((430, 170), (600, 170)), 24) + suelo(515) + hangar + valla(560, 70, "#53606c") + persona(170, 585, 190) + persona(270, 585, 190)


def hill():
    return estrellas(86) + pico(200, 490, 800, 300, LEJOS) + pico(840, 490, 900, 340, LEJOS) + suelo(485) + bosque(500, (40, 110, 180, 900, 970, 1040), 160, "#0c1218") + rect(0, 535, W, 65, "#3b4754") + "".join(rect(x, 566, 60, 6, AMBAR) for x in range(20, 1080, 130)) + auto(520, 555, 280, "#8fa0b0") + luz(658, 530, 11, AMBAR) + luz(400, 150, 28)


def walton():
    camion = rect(60, 475, 180, 60, "#8d6b52") + rect(240, 440, 90, 95, "#8d6b52") + rect(262, 452, 52, 34, CLARO) + punto(110, 540, 26, TINTA) + punto(285, 540, 26, TINTA)
    return estrellas(87) + bosque(510, list(range(20, 1080, 75)), 260, "#16202b") + suelo(505) + disco(740, 190, 330, AMBAR) + haz(740, 215, 740, 545, 90, "#9fd3e6") + persona(740, 550, 150) + camion + "".join(persona(x, y, 80) for x, y in ((85, 478), (125, 478), (165, 478), (205, 478))) + persona(380, 560, 130) + persona(440, 560, 130)


def chiles():
    return estrellas(88) + suelo(560) + avion(260, 380, 360) + poli([(480, 200), (330, 160), (330, 240)], "#f0763e") + cigarro(720, 200, 520, "#aeb6ba", .22) + "".join(rect(x, 172, 34, 24, "#fff3cf") for x in range(560, 900, 58)) + "".join(rect(x, 212, 34, 20, "#fff3cf") for x in range(560, 900, 58))


def genkai():
    reactores = "".join(rect(x, 400, 130, 120, CLARO) + f'<path d="M{x} 402 C{x} 330 {x+130} 330 {x+130} 402 Z" fill="{CLARO}"/>' for x in (420, 580)) + rect(730, 440, 260, 80, GRIS) + rect(770, 330, 16, 110, GRIS)
    return estrellas(89) + cerro(900, 520, 700, 170, LEJOS) + reactores + suelo(515) + luces(((420, 170), (560, 130), (700, 180)), 17) + persona(130, 580, 180) + persona(220, 580, 180) + valla(590, 50, "#53606c")


def mezcala():
    return estrellas(90) + cerro(650, 540, 1100, 330, LEJOS) + luz(650, 165, 34) + "".join(linea(650 + a * 60, 165 + b * 60, 650 + a * 100, 165 + b * 100, PAPEL, 5) for a, b in ((1, 0), (-1, 0), (.7, -.7), (-.7, -.7), (0, -1))) + suelo(530) + "".join(casa(x, 575, 120, c) for x, c in ((90, "#a8705a"), (240, "#8d7a5a"), (840, "#a8705a"), (990, "#6b7d85"))) + ninos((400, 460, 520, 580), 585, 110)


def petare():
    furgon = rect(60, 440, 200, 110, CLARO) + rect(260, 475, 80, 75, CLARO) + rect(275, 485, 45, 30, NOCHE) + punto(110, 555, 24, TINTA) + punto(290, 555, 24, TINTA)
    peludo = "".join(linea(770 + dx, y, 770 + dx * 1.35, y + 10, "#4a3424", 5) for y in range(440, 550, 13) for dx in (-34, 34)) + elipse(770, 495, 40, 58, "#6b4a2e") + punto(770, 425, 30, "#6b4a2e") + luces(((760, 420), (781, 420)), 4, AMBAR)
    return estrellas(91) + "".join(casa(x, 510, w, "#3b4754") for x, w in ((430, 150), (930, 180))) + suelo(505, "#28323d") + disco(620, 190, 330, AMBAR) + furgon + persona(640, 565, 180) + peludo


def salyut():
    ventana = f'<defs><clipPath id="v"><circle cx="620" cy="290" r="235"/></clipPath></defs><g clip-path="url(#v)">{rect(380, 50, 480, 480, "#070b12")}{elipse(620, 640, 520, 240, "#3f6f94")}{elipse(560, 480, 120, 30, "#c9a66b")}{elipse(560, 260, 52, 36, "#cfd6d2")}{elipse(690, 230, 52, 36, "#cfd6d2")}{linea(600, 252, 650, 240, "#cfd6d2", 12)}</g>'
    pernos = "".join(punto(620 + 262 * a, 290 + 262 * b, 9, "#53606c") for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (.707, .707), (-.707, .707), (.707, -.707), (-.707, -.707)))
    return rect(0, 0, W, 600, "#8e979b") + punto(620, 290, 285, "#aeb6ba") + pernos + ventana + persona(180, 610, 430, TINTA)


def allagash():
    canoa = f'<path d="M150 470 Q180 530 330 530 H560 Q710 530 740 470 Q640 500 445 500 Q250 500 150 470 Z" fill="#8d4a34"/>'
    gente = "".join(punto(x, 432, 17) + rect(x - 18, 450, 36, 56, PAPEL, 'rx="10"') for x in (270, 380, 500, 610))
    return estrellas(93) + bosque(405, range(20, 1080, 62), 140, "#16202b") + mar(400) + haz(860, 150, 640, 480, 230, AMBAR) + luz(860, 140, 42, AMBAR) + gente + canoa


def flatwoods():
    buho = elipse(760, 215, 46, 62, "#5c4a3d") + poli([(722, 175), (730, 140), (752, 165)], "#5c4a3d") + poli([(798, 175), (790, 140), (768, 165)], "#5c4a3d") + luces(((743, 195), (778, 195)), 11, AMBAR)
    rama = rect(850, 60, 46, 480, "#0c1218") + rect(690, 272, 180, 16, "#0c1218") + elipse(760, 420, 95, 130, "#0c1218") + "".join(elipse(x, y, 90, 60, "#0c1218") for x, y in ((900, 70), (980, 110), (830, 60)))
    return estrellas(94) + cerro(800, 600, 1300, 130, LEJOS) + suelo(530) + poli([(505, 505), (700, 160), (830, 260)], AMBAR, 'opacity="0.35"') + rama + buho + ninos((90, 155, 220, 285, 350, 415), 585, 135) + persona(490, 585, 160)


def marfa():
    return estrellas(95) + pico(250, 430, 700, 110, LEJOS) + pico(800, 430, 900, 140, LEJOS) + rect(0, 425, W, 175, "#1b222b") + poli([(520, 430), (530, 430), (760, 600), (420, 600)], "#3b4754") + luces(((505, 405), (535, 405), (560, 418), (590, 418)), 9, AMBAR) + luz(530, 455, 13) + luz(552, 455, 13) + persona(170, 580, 190) + persona(260, 580, 190)


def noite():
    return estrellas(96) + cerro(500, 600, 1500, 120, CERCA) + luces(((180, 120), (360, 200), (560, 90), (760, 170), (920, 100)), 17, AMBAR) + "".join(caza(x, y, 210, "#8fa0b0") for x, y in ((170, 380), (380, 320), (610, 400), (830, 330), (960, 450)))


def valentich():
    return estrellas(97) + luces(((590, 110), (680, 90), (770, 90), (860, 110)), 18, "#8fd48a") + avioneta(430, 310, 330) + mar(460) + cerro(950, 465, 330, 50, CERCA)


def exeter():
    return estrellas(98) + bosque(490, (40, 110, 180, 980, 1050), 190, "#0c1218") + suelo(485) + casa(860, 500, 170, "#4a5560") + luces(((360, 190), (450, 215), (540, 240), (630, 265), (720, 290)), 21, "#e8374f") + patrulla(220, 575, 220) + persona(420, 580, 140) + persona(490, 580, 140) + persona(560, 580, 135)


def california():
    return estrellas(99) + cola(90, 60, 760, 200, 34, "#9fd3e6") + mar(440) + f'<path d="M1080 440 H620 C560 480 700 520 600 600 H1080 Z" fill="{CERCA}"/>' + "".join(punto(x, 460 + (x * 7) % 110, 4, AMBAR) for x in range(720, 1070, 22)) + persona(690, 580, 120)


def belga():
    casas = "".join(casa(x, 580, w, "#3b4754") for x, w in ((90, 130), (230, 110), (860, 120), (1000, 140))) + rect(500, 470, 60, 120, "#3b4754") + poli([(490, 470), (530, 370), (570, 470)], "#3b4754")
    return estrellas(100) + triangulo(560, 200, 320, "#0c1218", 17) + luz(560, 215, 10, "#e8374f") + suelo(570) + casas + caza(170, 330, 230, "#8fa0b0") + caza(240, 420, 230, "#8fa0b0")


CASOS_C = {
    "todmorden-godfrey-1980": (NOCHE, todmorden, "Un policía contó que vio un objeto en forma de rombo sobre la carretera", "A police officer said he saw a diamond-shaped object above the road"),
    "finland-ghost-rockets-1946": (NOCHE, finlandia, "Una luz dejó una estela de humo sobre Helsinki; pudo ser un meteoro", "A light left a trail of smoke over Helsinki; it may have been a meteor"),
    "cecconi-treviso-1979": ("#cfe0e2", cecconi, "Un piloto fotografió un cilindro negro; el ministerio dijo que era un globo", "A pilot photographed a black cylinder; the ministry said it was a balloon"),
    "boac-centaurus-1954": ("#e3b48c", centaurus, "La tripulación vio un objeto oscuro con otros seis; quizá un espejismo", "The crew saw a dark object with six others; perhaps a mirage"),
    "st-clair-triangle-2000": (NOCHE, stclair, "Tres policías vieron de cerca, uno tras otro, un objeto grande con luces", "Three police officers, one after another, saw a large object with lights"),
    "kuwait-oil-fields-1978": (NOCHE, kuwait, "Técnicos petroleros contaron que vieron un cilindro con cúpula y luz roja", "Oil technicians said they saw a cylinder with a dome and a red light"),
    "new-mexico-cattle-mutilations-1979": ("#ead9b4", reses, "Se habló de reses mutiladas; el informe lo atribuyó a animales carroñeros", "There was talk of mutilated cattle; the report blamed scavengers"),
    "las-vegas-patio-2023": (NOCHE, patio, "Una familia dijo ver dos seres en su patio; la policía no halló nada", "A family said they saw two beings in their yard; police found nothing"),
    "voronezh-1989": ("#e3cdb0", voronezh, "Unos niños contaron que un objeto rojo se posó en un parque", "A group of children said a red object landed in a park"),
    "dalnegorsk-1986": (NOCHE, dalnegorsk, "Dos escolares vieron una bola roja chocar con la cima de un cerro", "Two schoolboys saw a red ball hit the top of a hill"),
    "maury-island-1947": ("#b9cdd6", maury, "Un patrón de barco dijo que un objeto soltó escoria; para el FBI, un engaño", "A boatman said an object dropped slag; the FBI judged it a hoax"),
    "gulf-breeze-1987": ("#8d6b48", gulf, "En la antigua casa del fotógrafo apareció una maqueta casi igual al objeto", "A model almost identical to the object turned up in the photographer’s old house"),
    "campeche-2004": (NOCHE, campeche, "Once puntos de calor en un video militar: parecen llamas de plataformas", "Eleven hot spots in a military video: they look like oil platform flares"),
    "naval-chile-2014": ("#cfe0e2", navalchile, "Lo que filmó el helicóptero sería un avión de línea, según los análisis", "What the helicopter filmed was probably an airliner, the analyses say"),
    "puerto-rico-gyatt-1964": (NOCHE, gyatt, "Un destructor siguió un objeto muy veloz; la CIA pensó en un caza", "A destroyer tracked a very fast object; the CIA thought it was a fighter"),
    "valdes-1977": (NOCHE, valdes, "Un cabo y siete conscriptos vieron dos luces que nadie ha explicado", "A corporal and seven conscripts saw two lights no one has explained"),
    "kecksburg-1965": (NOCHE, kecksburg, "Pasó un bólido y unos vecinos dijeron que algo cayó en el bosque", "A fireball passed, and some residents said something fell in the woods"),
    "kofu-japan-1975": (NOCHE, kofu, "Dos niños contaron que un objeto naranja aterrizó en un viñedo", "Two boys said that an orange object landed in a vineyard"),
    "scandinavian-ghost-fliers-1933": (NOCHE, fliers, "En el Ártico se avisó de aviones nocturnos que los ejércitos nunca hallaron", "People in the Arctic reported night planes that the armies never found"),
    "napolitano-brooklyn-1989": (NOCHE, napolitano, "Linda Napolitano dijo que un haz de luz la sacó de su casa en Manhattan", "Linda Napolitano said a beam of light took her from her Manhattan home"),
    "brown-mountain-lights-1913": (NOCHE, brown, "Un estudio de 1922 atribuyó muchas de estas luces a trenes y autos", "A 1922 study put many of these lights down to trains and cars"),
    "popocatepetl-1992": (NOCHE, popo, "Las cámaras del volcán captan luces; la más famosa sería un meteoro", "The volcano’s cameras catch lights; the best known was probably a meteor"),
    "ariel-school-1994": ("#dfe6dc", ariel, "Más de 60 alumnos dijeron que vieron objetos plateados junto a la escuela", "More than 60 pupils said they saw silver objects next to their school"),
    "minot-afb-1968": (NOCHE, minot, "La tripulación de un B-52 y los guardias en tierra vieron una luz", "The crew of a B-52 and the guards on the ground saw a light"),
    "cosford-1993": (NOCHE, cosford, "Una patrulla vio dos luces la noche en que reentró un cohete ruso", "A patrol saw two lights on the night a Russian rocket re-entered"),
    "hill-1961": (NOCHE, hill, "Betty y Barney Hill contaron que una luz siguió su auto entre montañas", "Betty and Barney Hill said a light followed their car in the mountains"),
    "walton-1975": (NOCHE, walton, "Seis compañeros contaron que un haz de luz alcanzó a Travis Walton", "Six coworkers said that a beam of light struck Travis Walton"),
    "chiles-whitted-1948": (NOCHE, chiles, "Dos pilotos vieron pasar un objeto con resplandor; pudo ser un bólido", "Two pilots saw a glowing object go by; it may have been a fireball"),
    "genkai-nuclear-2025": (NOCHE, genkai, "Los guardias vieron tres luces sobre la central; serían aviones", "Guards saw three lights over the nuclear plant; they were probably planes"),
    "mezcala-2007": (NOCHE, mezcala, "Los vecinos vieron una luz quedarse más de un día sobre el cerro", "Residents watched a light stay over the hill for more than a day"),
    "petare-1954": (NOCHE, petare, "Un repartidor contó que forcejeó con un ser pequeño y peludo", "A delivery man said he struggled with a small hairy being"),
    "kovalyonok-salyut6-1981": ("#8e979b", salyut, "Un cosmonauta contó que vio por la ventanilla un objeto partirse en dos", "A cosmonaut said he saw an object split in two through the window"),
    "allagash-1976": (NOCHE, allagash, "Cuatro amigos relataron una abducción; uno dijo después que fue inventada", "Four friends told of an abduction; one later said it was made up"),
    "flatwoods-1952": (NOCHE, flatwoods, "Siete vecinos vieron una figura de ojos brillantes; quizá era una lechuza", "Seven residents saw a figure with glowing eyes; perhaps it was an owl"),
    "marfa-lights-1883": (NOCHE, marfa, "Las luces de Marfa que observaron unos estudiantes eran faros de autos", "The Marfa lights that a group of students observed were car headlights"),
    "noite-oficial-1986": (NOCHE, noite, "Cinco cazas brasileños salieron a buscar las luces que veía el radar", "Five Brazilian fighters went looking for the lights seen on radar"),
    "valentich-1978": (NOCHE, valentich, "Un piloto avisó por radio de unas luces y desapareció en el mar", "A pilot radioed about some lights and vanished over the sea"),
    "exeter-1965": (NOCHE, exeter, "Un joven y dos policías vieron unas luces rojas flotar sin ruido", "A young man and two police officers saw red lights float in silence"),
    "bolido-sur-california-1957": (NOCHE, california, "Seis personas avisaron de una luz azulada; se concluyó que era un meteoro", "Six people reported a bluish light; it was judged to be a meteor"),
    "belgian-wave-1989": (NOCHE, belga, "Los radares marcaban algo, pero los pilotos de los F-16 no vieron nada", "Radars were showing something, but the F-16 pilots saw nothing"),
}
