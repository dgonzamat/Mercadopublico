"""Escenas de casos.py, segunda serie: de la 21 a la 60 de la lista de 100."""
from piezas import *  # noqa: F403 (solo siluetas y colores)

W = 1080


def suelo(y=510, c=CERCA):
    return rect(0, y, W, 600 - y, c)


def bosque(y, xs, h=150, c=CERCA):
    return "".join(arbol(x, y, h * (1 + (x * 7 % 5) / 12), c) for x in xs)


def pico(x, y, w, h, c=LEJOS, nieve=False):
    n = poli([(x, y - h), (x - w * .09, y - h * .82), (x - w * .03, y - h * .86), (x + w * .03, y - h * .8), (x + w * .09, y - h * .82)], PAPEL) if nieve else ""
    return poli([(x - w / 2, y), (x, y - h), (x + w / 2, y)], c) + n


def edificio(x, y, w, h, c=LEJOS, v=AMBAR):
    return rect(x, y - h, w, h, c) + "".join(rect(x + 14 + i * 28, y - h + 16 + j * 34, 12, 16, v, 'opacity="0.8"') for i in range(int((w - 14) // 28)) for j in range(int((h - 20) // 34)) if (i * 3 + j * 5 + x) % 4)


def patrulla(x, y, w):
    return auto(x, y, w, PAPEL) + rect(x - w * .1, y - w * .43, w * .1, w * .07, ROJO) + rect(x, y - w * .43, w * .1, w * .07, "#5f8fd0")


def avioneta(x, y, w, c=PAPEL):
    e = w / 100
    return (poli([(x - 50 * e, y - 6 * e), (x - 42 * e, y - 20 * e), (x - 34 * e, y - 7 * e)], c) + poli([(x - 50 * e, y - 6 * e), (x + 10 * e, y - 12 * e), (x + 40 * e, y - 5 * e), (x + 44 * e, y + 4 * e), (x + 5 * e, y + 9 * e)], c)
            + poli([(x - 10 * e, y - 11 * e), (x - 4 * e, y - 20 * e), (x + 16 * e, y - 20 * e), (x + 22 * e, y - 9 * e)], c) + rect(x - 16 * e, y - 23 * e, 46 * e, 4 * e, c) + rect(x + 45 * e, y - 13 * e, 2.5 * e, 26 * e, c)
            + linea(x + 8 * e, y + 8 * e, x + 5 * e, y + 17 * e, c, 2 * e) + punto(x + 5 * e, y + 18 * e, 4 * e, c) + punto(x + 30 * e, y + 15 * e, 4 * e, c))


def valla(y, h=60, c="#0c1218"):
    return "".join(rect(x, y - h, 7, h, c) for x in range(20, 1080, 90)) + rect(0, y - h * .8, W, 5, c) + rect(0, y - h * .45, W, 5, c)


def lazar():
    return estrellas(21) + meseta(560, 520, 1000, 330, "#5b4a3d") + rect(300, 330, 520, 190, "#e8d6ae") + disco(560, 440, 330, "#7f8a90") + rect(480, 478, 10, 40, GRIS) + rect(630, 478, 10, 40, GRIS) + suelo(518) + persona(230, 560, 170)


def hessdalen():
    return estrellas(22) + pico(160, 480, 700, 300, LEJOS, True) + pico(900, 480, 800, 340, LEJOS, True) + suelo(475, "#dfe5e8") + casa(200, 520, 110, "#7a3b32") + casa(330, 540, 130, "#5b6b78") + bosque(530, (860, 930, 1010), 110) + luz(500, 250, 20) + luz(610, 330, 16, AMBAR) + luz(690, 210, 15, "#e8596c")


def kalahari():
    return cerro(200, 600, 900, 150, "#c98d55") + cerro(800, 600, 1100, 120, "#b87a45") + disco(800, 330, 230, "#6b7680") + curva("M820 260 q30 -60 10 -110", "#8a8378", 14) + caza(270, 160, 260, TINTA) + caza(430, 270, 220, TINTA)


def dirigibles():
    casas = "".join(casa(x, 560, w, "#3b4754") for x, w in ((90, 150), (270, 120), (470, 160), (680, 130), (960, 170)))
    return estrellas(24) + haz(420, 230, 270, 540, 200, AMBAR) + cigarro(540, 170, 520, "#b59a72", .26) + rect(440, 240, 200, 34, "#7d6648") + curva("M470 215 V245 M610 215 V245", "#7d6648", 5) + rect(812, 110, 8, 120, "#7d6648") + suelo(555) + casas


def lakenheath():
    return estrellas(25) + suelo(530) + radar(250, 330, 170) + punto(310, 270, 9, "#8fd48a") + punto(215, 395, 7, "#8fd48a") + punto(170, 280, 6, "#8fd48a") + caza(820, 260, 330) + luz(570, 290, 22)


def collahuasi():
    mina = "".join(rect(420 + k * 45, 430 + k * 30, 660 - k * 45, 32, c) for k, c in enumerate(("#b98f66", "#a67c55", "#926a47", "#7e5a3b")))
    obreros = "".join(persona(x, 570, 190, TINTA) + poli([(x - 27, 401), (x - 20, 378), (x + 20, 378), (x + 27, 401)], AMBAR) for x in (130, 240))
    return pico(200, 480, 700, 200, "#a58c78", True) + pico(700, 480, 900, 260, "#96796a", True) + rect(0, 478, W, 80, "#a5835f") + mina + rect(0, 550, W, 50, "#6f5038") + obreros + disco(700, 140, 170, "#6b7680")


def cluj():
    return rect(0, 470, W, 130, "#8fa06c") + bosque(480, range(380, 1080, 62), 170, "#4c6b45") + esfera(730, 170, 66) + persona(150, 565, 230, TINTA) + rect(168, 382, 40, 26, TINTA) + mujer(290, 565, 215, "#5c2a23")


def jackson():
    return estrellas(28) + mar(420) + buque(270, 450, 430, "#8fa0b0") + rect(760, 235, 90, 40, PAPEL, 'rx="20"') + trazo(805, 290, 805, 420) + elipse(805, 432, 80, 10, "#8fb0c4") + luces(((620, 130), (770, 100), (930, 140)), 14)


def canarias():
    return estrellas(29) + elipse(720, 450, 300, 300, "#5d7c91", 'opacity="0.55"') + elipse(720, 450, 215, 215, "#9fc0cf", 'opacity="0.6"') + luz(720, 330, 26) + mar(450) + cerro(110, 455, 420, 110, CERCA) + buque(330, 490, 230, "#c9c5ba")


def hangzhou():
    return estrellas(30) + suelo(480, "#28323d") + rect(0, 540, W, 6, AMBAR) + torre(170, 490, 330, "#5b6b78") + avion(480, 500, 270) + avion(850, 500, 270) + luz(720, 150, 30)


def florencia():
    grada = "".join(rect(0, 360 + k * 36, W, 36, c) for k, c in enumerate(("#a08a70", "#8f7a62", "#7e6b55")))
    gente = "".join(punto(20 + i * 34 + (k % 2) * 17, 372 + k * 36, 10, ("#4a2e25", "#1a1a1a", "#5c4a3d")[(i + k) % 3]) for k in range(3) for i in range(32))
    hilos = "".join(curva(f"M{x} {y} q14 24 0 46 q-12 20 2 40", PAPEL, 4) for x, y in ((180, 170), (330, 230), (520, 190), (690, 240), (860, 180), (980, 240)))
    return grada + gente + rect(0, 468, W, 132, "#6d9160") + rect(536, 468, 6, 132, PAPEL) + persona(300, 575, 110, "#6a4a9c") + persona(760, 575, 110, ROJO) + punto(560, 560, 11, PAPEL) + cigarro(300, 90, 150, "#6b7680") + cigarro(560, 70, 150, "#6b7680") + cigarro(810, 100, 150, "#6b7680") + hilos


def tractor(x, y, e, c):
    return punto(x, y - 42 * e, 42 * e, c) + punto(x, y - 42 * e, 16 * e, CLARO) + punto(x + 118 * e, y - 25 * e, 25 * e, c) + rect(x, y - 82 * e, 130 * e, 40 * e, ROJO) + rect(x + 92 * e, y - 120 * e, 8 * e, 40 * e, c) + rect(x - 22 * e, y - 96 * e, 44 * e, 10 * e, c)


def vilas():
    surcos = "".join(linea(540 + (k - 6) * 40, 480, 540 + (k - 6) * 170, 600, "#4a3a2c", 7) for k in range(13))
    return estrellas(32) + rect(0, 480, W, 120, "#2f261e") + surcos + tractor(190, 560, 1.4, "#0c1218") + elipse(770, 310, 190, 95, "#8e979b") + luces(((620, 335), (720, 350), (820, 350), (920, 335)), 10, "#e8596c") + linea(690, 370, 640, 510, "#8e979b", 9) + linea(850, 370, 900, 510, "#8e979b", 9) + linea(770, 380, 770, 520, "#8e979b", 9)


def imjarvi():
    esquis = linea(90, 566, 270, 566, TINTA, 7) + linea(250, 576, 430, 576, TINTA, 7)
    return bosque(480, range(20, 1080, 90), 260, "#4a6070") + rect(0, 470, W, 130, PAPEL) + elipse(760, 190, 260, 90, "#d98f8f", 'opacity="0.45"') + disco(760, 180, 260, "#6b7680") + haz(760, 210, 760, 520, 150, AMBAR) + ser(760, 520, 130, "#4c6b45") + rect(745, 440, 30, 24, TINTA) + esquis + persona(180, 562, 200, TINTA) + persona(340, 572, 200, "#5c2a23")


def mascaras():
    m = lambda x: elipse(x, 440, 105, 62, "#6b7680") + curva(f"M{x-105} 432 q-40 -10 -60 10 M{x+105} 432 q40 -10 60 10", "#4a5258", 7)
    return cerro(540, 600, 1300, 420, "#7d9273") + rect(0, 520, W, 80, "#5f7a58") + m(340) + m(740) + hoja(540, 530, 80)


def petrozavodsk():
    rayos = "".join(linea(540, 190, x, 420, "#9fc0cf", 5, 'opacity="0.6"') for x in range(300, 800, 40))
    return estrellas(35) + rayos + elipse(540, 190, 190, 80, "#9fc0cf", 'opacity="0.55"') + luz(540, 180, 34) + "".join(edificio(x, 600, w, h, CERCA) for x, w, h in ((0, 160, 130), (170, 120, 190), (310, 180, 120), (510, 130, 160), (660, 190, 110), (870, 210, 170)))


def vietnam():
    return estrellas(36) + mar(420) + cerro(980, 425, 420, 110, CERCA) + buque(300, 470, 400, "#8fa0b0") + buque(760, 520, 170, "#8fa0b0") + luces(((190, 160), (380, 220), (560, 130), (740, 210), (910, 150)), 13)


def bethune():
    nubes = "".join(elipse(x, y, 150, 28, "#53687c") for x, y in ((120, 400), (400, 440), (690, 400), (960, 440)))
    return estrellas(37) + mar(500) + nubes + avion(330, 190, 420) + luz(800, 330, 46, "#e88a3a") + punto(800, 330, 42, AMBAR)


def trancas():
    vias = rect(0, 400, W, 26, "#4b4033") + rect(0, 394, W, 6, "#8a8378")
    return estrellas(38) + vias + "".join(disco(x, 365, 105, AMBAR) for x in (400, 530, 660, 790, 920)) + suelo(426) + casa(180, 540, 260, "#8d6b52") + disco(620, 470, 180, PAPEL) + poli([(540, 470), (330, 420), (330, 500)], AMBAR, 'opacity="0.35"')


def aztec():
    return meseta(230, 480, 420, 190, "#b8795a") + meseta(860, 480, 560, 250, "#a86b4e") + rect(0, 475, W, 125, "#d9b27c") + f'<g transform="rotate(-14 460 460)">{disco(460, 460, 420, "#8e979b")}</g>' + elipse(450, 545, 250, 20, "#a5794c") + hoja(880, 470, 150) + cruz(880, 470, 60)


def betz():
    tablas = "".join(linea(0, y, W, y, "#8d6b48", 4) for y in (430, 480, 540))
    return rect(0, 390, W, 210, "#b08a60") + tablas + rect(90, 90, 220, 190, "#cfe0e2") + rect(196, 90, 8, 190, PAPEL) + rect(90, 181, 220, 8, PAPEL) + trazo(330, 495, 590, 495, TINTA, 6) + esfera(690, 465, 80) + persona(930, 570, 330, TINTA)


def circulos():
    return rect(0, 250, W, 350, "#d9b95f") + cerro(250, 255, 800, 90, "#8fa06c") + cerro(850, 255, 700, 70, "#7d9160") + elipse(640, 420, 290, 105, "#b8943e") + elipse(640, 420, 190, 68, "#d9b95f") + elipse(640, 420, 120, 42, "#b8943e") + "".join(
        persona(x, y, 200, TINTA) + rect(x - 75, y - 8, 150, 13, "#6b4a2e") + linea(x - 70, y - 5, x - 20, y - 95, TINTA, 4) + linea(x + 70, y - 5, x + 20, y - 95, TINTA, 4) for x, y in ((170, 560), (380, 530)))


def eclipse():
    return punto(640, 170, 96, "#5b6b80") + punto(640, 170, 78, PAPEL) + punto(640, 170, 70, "#0c1218") + luz(850, 260, 13) + "".join(edificio(x, 600, w, h, CERCA) for x, w, h in ((420, 110, 150), (540, 90, 220), (640, 150, 130), (800, 100, 260), (910, 170, 160))) + suelo(570) + persona(200, 590, 300) + rect(232, 345, 74, 42, PAPEL) + rect(304, 354, 20, 22, PAPEL)


def bushman():
    marco = rect(560, 100, 330, 390, PAPEL, 'stroke="#1a1a1a" stroke-width="6"') + rect(585, 125, 280, 290, "#33424f") + ser(725, 412, 260, "#a9b79a")
    calabaza = elipse(980, 520, 62, 50, "#d9822b") + rect(973, 455, 14, 22, VERDE) + poli([(950, 510), (962, 492), (974, 510)], TINTA) + poli([(986, 510), (998, 492), (1010, 510)], TINTA) + curva("M950 532 q30 20 60 0", TINTA, 7)
    return rect(0, 530, W, 70, "#a08a70") + marco + persona(430, 575, 390, TINTA) + calabaza


def ellsworth():
    return estrellas(44) + suelo(490) + elipse(660, 170, 330, 80, "#5b6b78") + luces(((420, 190), (580, 215), (740, 215), (900, 190)), 13, AMBAR) + rect(560, 478, 210, 22, "#8a8378") + valla(520, 90, "#53606c") + auto(190, 565, 230, "#8fa0b0") + persona(350, 565, 140) + "".join(ser(x, 545, 85, "#a9b79a") for x in (780, 840, 900))


def nalchik():
    return estrellas(45) + pico(850, 520, 900, 260, LEJOS, True) + "".join(edificio(x, 540, w, h, "#2b3947") for x, w, h in ((40, 190, 220), (260, 170, 170))) + suelo(530) + luz(560, 130, 26, "#e8596c") + luces(((700, 90), (780, 90), (860, 90), (700, 160), (780, 160), (860, 160)), 12, "#8fd48a") + "".join(persona(x, 585, 110) for x in (560, 630, 700))


def coyne():
    return estrellas(46) + suelo(540) + bosque(545, (60, 140, 900, 990, 1060), 70, "#0c1218") + heli(370, 330, 420) + cigarro(780, 230, 240, "#6b7680", .28) + luz(885, 230, 24, "#e8374f")


def byelokoroviche():
    paracaidas = lambda x, y: f'<path d="M{x-34} {y} Q{x} {y-52} {x+34} {y} Z" fill="{CLARO}"/>' + linea(x - 30, y, x, y + 50, CLARO, 3) + linea(x + 30, y, x, y + 50, CLARO, 3) + luz(x, y + 60, 13, AMBAR)
    return estrellas(47) + bosque(520, range(20, 1080, 80), 120, "#16202b") + suelo(515) + "".join(paracaidas(x, y) for x, y in ((520, 120), (660, 180), (800, 110), (930, 190))) + cohete(230, 545, 300) + rect(180, 548, 100, 60, CERCA) + rect(160, 540, 140, 14, GRIS) + persona(390, 580, 130)


def virginia():
    r = random.Random(48)
    pts = [(r.randint(30, 1050), r.randint(25, 340)) for _ in range(100)]
    return "".join(punto(x, y, 6, TINTA) for x, y in pts) + mar(430) + buque(300, 475, 380, "#d6d9d4") + buque(800, 460, 260, "#c9c5ba") + poli([(560, 545), (690, 545), (670, 565), (580, 565)], TINTA) + poli([(900, 555), (1030, 555), (1010, 575), (920, 575)], TINTA)


def skinny():
    perf = "".join(rect(20 + i * 62, y, 34, 26, "#c9c5ba", 'rx="5"') for i in range(18) for y in (70, 500))
    ray = "".join(linea(x, 120, x + d, 480, "#b8b3a6", 2, 'opacity="0.7"') for x, d in ((420, 6), (640, -8), (710, 4)))
    return rect(0, 50, W, 496, "#0c1218") + perf + rect(40, 120, 300, 360, "#5f625f") + rect(370, 120, 340, 360, "#7d807b") + rect(740, 120, 300, 360, "#5f625f") + ser(540, 478, 320, "#2c2f2e") + ser(190, 478, 260, "#3a3d3b") + ser(890, 478, 260, "#3a3d3b") + ray


def girardeau():
    return estrellas(50) + bosque(520, range(560, 1080, 80), 190, "#16202b") + suelo(515) + f'<g transform="rotate(12 720 500)">{disco(720, 500, 330, "#6b7680")}</g>' + persona(210, 565, 260) + rect(228, 400, 34, 44, ROJO) + persona(400, 560, 220, "#53606c") + luz(440, 470, 16, AMBAR)


def rb47():
    ondas = "".join(curva(f"M{x} {y1} Q{x+30} 330 {x} {y2}", ROJO, 6) for x, y1, y2 in ((640, 290, 370), (680, 265, 395), (720, 240, 420)))
    return estrellas(51) + suelo(550) + "".join(punto(x, 575 + x % 13, 4, AMBAR) for x in range(30, 1080, 48)) + avion(330, 320, 520) + luz(890, 210, 28) + ondas


def sandia():
    return estrellas(52) + cola(120, 130, 480, 165, 24, "#7ddc86") + cola(560, 230, 960, 260, 28, "#7ddc86") + meseta(220, 500, 520, 150, LEJOS) + meseta(860, 500, 620, 190, LEJOS) + suelo(495) + torre(420, 520, 170, "#5b6b78") + casa(560, 530, 100, "#5b6b78") + valla(565, 60, "#53606c")


def shag():
    return estrellas(53) + mar(410) + luces(((560, 160), (650, 215), (740, 270), (830, 325)), 17, AMBAR) + trazo(870, 350, 930, 405, AMBAR) + elipse(945, 425, 80, 12, CLARO) + f'<path d="M0 600 V500 H330 Q420 520 440 600 Z" fill="{CERCA}"/>' + persona(130, 560, 180) + persona(230, 565, 180) + mujer(330, 575, 170, CLARO)


def gorman():
    return estrellas(54) + "".join(edificio(x, 600, w, h, CERCA) for x, w, h in ((0, 140, 90), (160, 100, 130), (280, 160, 80), (620, 120, 110), (760, 90, 150), (870, 210, 90))) + caza(330, 300, 380) + rect(516, 262, 8, 60, PAPEL) + curva("M560 290 Q760 330 830 210", CLARO, 4, 'stroke-dasharray="6 12"') + luz(840, 180, 20)


def carretera():
    return suelo(480) + poli([(480, 480), (560, 480), (820, 600), (260, 600)], "#3b4754") + poli([(516, 490), (524, 490), (548, 600), (518, 600)], AMBAR)


def schirmer():
    return estrellas(55) + carretera() + bosque(490, (40, 120, 960, 1040), 150, "#0c1218") + elipse(530, 330, 230, 75, "#8e979b") + luces(((370, 335), (450, 355), (530, 360), (610, 355), (690, 335)), 11, "#e8596c") + patrulla(240, 580, 250)


def europa():
    return estrellas(56) + suelo(500, "#28323d") + rect(0, 555, W, 6, AMBAR) + torre(900, 510, 330, "#5b6b78") + avion(330, 525, 440) + dron(250, 170, 130) + dron(490, 110, 100) + dron(680, 220, 150)


def meng():
    return pico(700, 500, 1000, 380, "#7d9273") + luz(700, 250, 26, PAPEL) + poli([(655, 262), (745, 262), (720, 282), (680, 282)], "#6b7680") + bosque(510, list(range(420, 1080, 70)), 170, "#4c6b45") + rect(0, 500, W, 100, "#5f7a58") + persona(210, 560, 270, TINTA) + linea(245, 440, 330, 350, "#6b4a2e", 12) + poli([(305, 345), (335, 320), (365, 360), (340, 380)], "#8a8378")


def bledsoe():
    orilla = f'<path d="M0 600 V490 H420 Q520 530 560 600 Z" fill="{CERCA}"/>'
    return estrellas(58) + bosque(400, range(20, 1080, 65), 130, "#16202b") + mar(395) + luces(((620, 190), (760, 250), (900, 180)), 26, "#f09a3e") + orilla + "".join(persona(x, 560, 150) for x in (60, 140, 220, 300, 380)) + curva("M400 490 L530 400 V500", CLARO, 4)


def greifswald():
    central = "".join(rect(x, 420, 70, 60, "#53606c") for x in (60, 140, 220)) + rect(300, 330, 18, 150, "#53606c")
    return estrellas(59) + mar(470) + rect(0, 470, 420, 24, CERCA) + central + luces(((560, 200), (640, 160), (720, 190), (800, 150), (640, 250), (740, 270), (840, 230)), 17, AMBAR) + rect(0, 565, W, 35, CERCA) + persona(150, 590, 130) + persona(230, 590, 130)


def santos():
    return pico(180, 600, 700, 210, "#7f9aa3") + pico(840, 600, 900, 260, "#718c95") + avioneta(530, 310, 400, TINTA) + disco(230, 230, 190, "#6b7680") + disco(860, 230, 190, "#6b7680") + disco(560, 460, 190, "#6b7680")


CASOS_B = {
    "bob-lazar-s4-1989": (NOCHE, lazar, "Bob Lazar dijo que estudió platillos en una base; nunca presentó pruebas", "Bob Lazar said he studied saucers at a base; he never offered proof"),
    "hessdalen-1981": (NOCHE, hessdalen, "En este valle noruego se ven luces desde 1981; su causa no está confirmada", "Lights have appeared in this Norwegian valley since 1981; no cause is confirmed"),
    "kalahari-1989": ("#ead2a8", kalahari, "Unos papeles falsos contaban que dos cazas derribaron un platillo", "Fake papers claimed that two fighters shot down a saucer"),
    "mystery-airships-1896": (NOCHE, dirigibles, "Los diarios de 1896 hablaban de un dirigible; muchos vieron Venus o globos", "Newspapers of 1896 told of an airship; many had seen Venus or balloons"),
    "lakenheath-bentwaters-1956": (NOCHE, lakenheath, "Los radares siguieron algo muy rápido; un piloto dijo tenerlo detrás", "Radars tracked something very fast; a pilot said it got behind him"),
    "collahuasi-2013": ("#cfe0e2", collahuasi, "Trabajadores de una mina chilena fotografiaron un disco en el altiplano", "Workers at a Chilean mine photographed a disc over the high plateau"),
    "cluj-barnea-1968": ("#cfe0e2", cluj, "Emil Barnea fotografió un objeto redondo; él mismo creyó que era un globo", "Emil Barnea photographed a round object; he himself thought it was a balloon"),
    "uss-jackson-2023": (NOCHE, jackson, "Un suboficial contó al Congreso que vio una luz salir del mar", "A Navy petty officer told Congress he saw a light come out of the sea"),
    "canary-islands-1976": (NOCHE, canarias, "Una luz formó una esfera enorme; se atribuye a misiles de EE. UU.", "A light grew into a huge sphere; it is attributed to US missiles"),
    "hangzhou-2010": (NOCHE, hangzhou, "Una luz sin identificar cerró el aeropuerto de Hangzhou una noche de 2010", "An unidentified light closed Hangzhou airport one night in 2010"),
    "florence-stadium-1954": ("#cfe0e2", florencia, "El partido se detuvo: el público miraba unos objetos sobre el estadio", "The match stopped: the crowd was watching objects over the stadium"),
    "vilas-boas-1957": (NOCHE, vilas, "Un agricultor contó que unas figuras lo sacaron de su tractor", "A farmer said that some figures dragged him off his tractor"),
    "imjarvi-1970": ("#b9cdd6", imjarvi, "Dos esquiadores contaron que una figura bajó en un haz de luz", "Two skiers said that a figure came down in a beam of light"),
    "lead-masks-niteroi-1966": ("#e3dcc6", mascaras, "Dos técnicos murieron en este cerro con máscaras de plomo; no se sabe por qué", "Two technicians died on this hill with lead masks; no one knows why"),
    "petrozavodsk-1977": (NOCHE, petrozavodsk, "La «medusa» de luz se atribuyó al lanzamiento de un cohete soviético", "The “jellyfish” of light was attributed to a Soviet rocket launch"),
    "vietnam-dmz-1968": (NOCHE, vietnam, "Unas luces nocturnas causaron una alarma que acabó en fuego amigo", "Lights in the night set off an alarm that ended in friendly fire"),
    "atlantico-bethune-1951": (NOCHE, bethune, "La tripulación vio acercarse una luz; pudo ser la luna o una aurora", "The crew saw a light approach; it may have been the moon or an aurora"),
    "trancas-1963": (NOCHE, trancas, "Una familia argentina vio seis objetos luminosos junto a su finca", "A family in Argentina saw six glowing objects by their farm"),
    "aztec-1948": ("#cfe0e2", aztec, "El choque de este platillo lo inventaron dos estafadores, según la prensa", "Two swindlers made up this saucer crash, according to the press"),
    "betz-sphere-1974": ("#e8dcc0", betz, "La bola que rodaba sola era una pieza de tubería, según la Marina", "The ball that rolled by itself was a pipe valve part, the Navy said"),
    "bower-chorley-crop-circles-1991": ("#cfe0e2", circulos, "Doug Bower y Dave Chorley confesaron que hacían círculos con una tabla", "Doug Bower and Dave Chorley confessed to making circles with a plank"),
    "mexico-eclipse-1991": ("#2c3a4c", eclipse, "Muchos grabaron un punto brillante en el eclipse; casi siempre era Venus", "Many filmed a bright dot during the eclipse; it was nearly always Venus"),
    "boyd-bushman-2014": ("#d9d4c6", bushman, "El extraterrestre de sus fotos se parecía mucho a un muñeco de Halloween", "The alien in his photos looked very much like a Halloween doll"),
    "ellsworth-woods-1977": (NOCHE, ellsworth, "Un guardia de misiles contó que halló un objeto enorme y seres pequeños", "A missile guard told of finding a huge object and small beings"),
    "nalchik-1989": (NOCHE, nalchik, "Unos escolares vieron un objeto rojo dividirse en seis luces verdes", "Schoolchildren saw a red object split into six green lights"),
    "coyne-1973": (NOCHE, coyne, "Cuatro militares dijeron que una luz roja casi choca con su helicóptero", "Four soldiers said a red light nearly hit their helicopter"),
    "byelokoroviche-1982": (NOCHE, byelokoroviche, "Las luces sobre la base eran bengalas de un ejercicio, según la comisión", "The lights over the base were flares from an exercise, the inquiry found"),
    "virginia-coast-swarm-2025": ("#b9cdd6", virginia, "La Marina informó de unos cien objetos frente a la costa de Virginia", "The Navy reported about a hundred objects off the coast of Virginia"),
    "skinny-bob-abbott-2026": ("#26313c", skinny, "El video de «Skinny Bob» parece antiguo, pero el daño es un efecto digital", "The “Skinny Bob” video looks old, but the film damage is a digital effect"),
    "cape-girardeau-1941": (NOCHE, girardeau, "Una mujer contó que su abuelo pastor vio una nave estrellada en 1941", "A woman said her grandfather, a pastor, saw a crashed craft in 1941"),
    "rb47-1957": (NOCHE, rb47, "Un avión espía captó una señal de radar mientras los pilotos veían una luz", "A spy plane picked up a radar signal while its pilots watched a light"),
    "sandia-1948": (NOCHE, sandia, "Bolas de fuego verdes cruzaban el cielo cerca de las bases nucleares", "Green fireballs crossed the sky near the nuclear bases"),
    "shag-harbour-1967": (NOCHE, shag, "Varios testigos vieron bajar luces hacia el mar; los buzos no hallaron nada", "Several witnesses saw lights go down to the sea; divers found nothing"),
    "gorman-dogfight-1948": (NOCHE, gorman, "Un piloto persiguió una luz durante 27 minutos; pudo ser un globo", "A pilot chased a light for 27 minutes; it may have been a balloon"),
    "schirmer-ashland-1967": (NOCHE, schirmer, "Un policía dijo que vio un objeto ovalado sobre la carretera", "A police officer said he saw an oval object above the road"),
    "european-drone-incursions-2025": (NOCHE, europa, "Avisos de drones cerraron aeropuertos en Europa; no se halló ninguno", "Drone reports closed airports across Europe; not one was recovered"),
    "meng-zhaoguo-1994": ("#cfe0e2", meng, "Un leñador fue a ver un brillo en el monte y dijo que algo lo golpeó", "A logger went to check a glint on the mountain and said something hit him"),
    "bledsoe-cape-fear-2007": (NOCHE, bledsoe, "Cinco pescadores contaron que vieron tres objetos anaranjados junto al río", "Five men out fishing said they saw three orange objects by the river"),
    "greifswald-1990": (NOCHE, greifswald, "Decenas de testigos vieron luces sobre el Báltico; quizá eran bengalas", "Dozens of witnesses saw lights over the Baltic; they may have been flares"),
    "carlos-de-los-santos-1975": ("#cfe0e2", santos, "Un piloto dijo que tres discos rodearon su avioneta en pleno vuelo", "A pilot said three discs surrounded his small plane in mid-flight"),
}
