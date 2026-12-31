"""Dibujos hechos con código que abren la ficha de los casos principales.

Uso: python3 tools/ilustraciones/casos.py [id ...]   (necesita Node, Playwright y Pillow)
Escribe web/public/pursue/<id>-esquema.png (español) y <id>-esquema-en.png (inglés).

Todos llevan la misma estructura: una escena con siluetas planas, una frase de dos renglones
como máximo y un pie con el número del caso. La frase y lo que aparece salen de la ficha; las
siluetas son simples a propósito, para que nadie las tome por una foto del suceso.
La frase dice quién lo cuenta y no agrega misterio.
"""
import json, os, subprocess, sys, tempfile

from PIL import Image, ImageFont

from escenas_b import CASOS_B
from escenas_c import CASOS_C
from escenas_cripto import CASOS_CRIPTO
from escenas_d import CASOS_D
from esquemas import RAIZ, SALIDA
from piezas import (AMBAR, BRUMA, CERCA, CLARO, GRIS, LEJOS, NOCHE, PAPEL, ROJO, TINTA, VERDE, antena, avion, buque, casa, caza, cerro,
                    disco, dron, elipse, esfera, estrellas, linea, luces, luz, haz, mar, meseta, mujer, palmera, persona, punto, rect, ser,
                    torre, tripode, vaca)

W, H, ESCENA, PIE = 1080, 860, 600, 66
EN = False


def kinross():
    return estrellas(2) + mar(440) + avion(790, 170, 270, CLARO) + caza(330, 300, 330, PAPEL)


def phoenix():
    ciudad = "".join(rect(x, 600 - h, w, h, CERCA) for x, w, h in (
        (0, 90, 70), (100, 70, 120), (180, 110, 90), (300, 60, 170), (370, 90, 130), (470, 70, 210), (550, 90, 150), (650, 60, 190), (720, 110, 110), (840, 70, 140), (920, 160, 80)))
    return cerro(300, 600, 1100, 190, LEJOS) + cerro(900, 600, 800, 230, LEJOS) + ciudad + luces(((540, 330), (420, 240), (660, 240), (300, 150), (780, 150)), 17)


def jal():
    return estrellas(3) + cerro(200, 600, 800, 150, LEJOS) + cerro(620, 600, 700, 200, LEJOS) + cerro(980, 600, 600, 130, LEJOS) + avion(390, 330, 560) + luces(
        ((830, 170), (880, 170), (930, 170), (830, 215), (880, 215), (930, 215)), 12, AMBAR) + luces(((880, 330), (930, 330), (980, 330), (880, 375), (930, 375), (980, 375)), 12, AMBAR)


def kaikoura():
    return estrellas(4) + mar(470) + avion(300, 260, 380) + luz(850, 330, 34) + haz(850, 470, 850, 600, 60)


def ilkley():
    return (rect(0, 0, W, ESCENA, BRUMA) + cerro(780, 600, 1300, 330, "#a9a99c") + cerro(150, 620, 1000, 200, "#7d8273")
            + persona(250, 545, 270, TINTA) + rect(278, 325, 44, 30, TINTA) + rect(320, 332, 16, 16, TINTA) + ser(790, 470, 165, VERDE))


def skinwalker():
    cerca = "".join(rect(x, 470, 10, 90, CERCA) for x in range(20, 1080, 90)) + rect(0, 490, W, 8, CERCA) + rect(0, 525, W, 8, CERCA)
    return estrellas(5) + meseta(760, 470, 760, 210) + rect(0, 460, W, 140, "#26313c") + casa(300, 475, 230, "#5b6b78") + tripode(880, 470, 170) + vaca(610, 475, 150, CLARO) + cerca


def dulce():
    pisos = "".join(rect(300 + k * 14, 256 + k * 48, 480 - k * 28, 32, "#d9b27c") for k in range(7))
    return rect(0, 230, W, 370, "#5a4636") + meseta(820, 232, 620, 130, "#8a6a4e") + rect(520, 200, 40, 400, "#d9b27c") + pisos + persona(170, 232, 80, TINTA)


def mosul():
    casas = "".join(rect(x, 600 - h, w, h, c) for x, w, h, c in ((0, 150, 120, "#b99a72"), (140, 110, 170, "#a88860"), (250, 160, 110, "#b99a72"), (400, 120, 190, "#a88860"),
                    (510, 180, 130, "#b99a72"), (680, 110, 210, "#a88860"), (790, 150, 120, "#b99a72"), (930, 150, 170, "#a88860")))
    return casas + rect(620, 300, 26, 300, "#93754f") + elipse(633, 300, 24, 34, "#93754f") + esfera(760, 200, 62)


def colares():
    return estrellas(6) + mar(520) + rect(0, 500, 760, 100, CERCA) + palmera(90, 505, 300) + palmera(690, 505, 250) + casa(300, 505, 220, "#4a5a63") + haz(520, 130, 545, 500, 170, AMBAR) + luz(520, 120, 32, AMBAR) + persona(545, 502, 135)


def buga():
    detector = linea(352, 390, 470, 520, TINTA, 9) + elipse(485, 524, 46, 11, TINTA)
    return cerro(820, 480, 1000, 210, "#7f9a78") + cerro(150, 480, 700, 150, "#90a988") + rect(0, 470, W, 130, "#5f7a58") + persona(310, 530, 290, TINTA) + detector + esfera(700, 485, 60)


def utsuro():
    barco = elipse(620, 380, 215, 95, "#8b3f34") + rect(405, 372, 430, 16, "#5c2a23") + f'<path d="M455 330 C470 210 770 210 785 330 Z" fill="#c8b99a"/>'
    ventanas = "".join(rect(x, 262, 62, 46, "#5b7f8c") for x in (508, 590, 672))
    return punto(900, 130, 60, "#c96f55") + mar(400) + barco + ventanas + rect(0, 520, W, 80, "#c9b48a") + mujer(220, 560, 260) + rect(228, 408, 44, 34, "#8b3f34")


def rs33():
    return estrellas(7) + f'<path d="M140 600 V330 Q540 60 940 330 V600 Z" fill="#6b7680"/><path d="M230 600 V360 Q540 160 850 360 V600 Z" fill="#111820"/>' + disco(540, 500, 420, "#aeb6ba") + rect(330, 545, 420, 14, GRIS) + rect(390, 510, 14, 50, GRIS) + rect(676, 510, 14, 50, GRIS) + persona(180, 600, 150, PAPEL) + persona(905, 600, 150, PAPEL)


def friendship():
    return cerro(760, 420, 520, 210, "#5e7a6b") + cerro(930, 420, 420, 150, "#4d6759") + mar(410) + buque(690, 470, 250) + rect(0, 520, 420, 80, "#3c4a42") + casa(250, 525, 190, "#8d6b52") + antena(95, 525, 260, TINTA)


def varginha():
    muro = rect(520, 330, 560, 190, "#b8795a") + "".join(rect(520 + (k % 2) * 45 + j * 90, 330 + k * 38, 4, 38, "#9c6248") for k in range(5) for j in range(7)) + "".join(rect(520, 330 + k * 38, 560, 4, "#9c6248") for k in range(5))
    agachada = elipse(800, 480, 52, 58, "#4a2e25") + punto(800, 412, 34, "#4a2e25") + elipse(765, 515, 30, 16, "#4a2e25") + elipse(835, 515, 30, 16, "#4a2e25")
    return cerro(300, 520, 900, 170, "#8fa58a") + muro + rect(0, 515, W, 85, "#7c8b62") + agachada + mujer(130, 560, 240, TINTA) + mujer(235, 560, 250, "#5c2a23") + mujer(340, 560, 235, "#35465a")


def washington():
    cupula = (rect(250, 470, 580, 90, CLARO) + rect(420, 420, 240, 60, CLARO) + rect(465, 350, 150, 80, CLARO) + f'<path d="M455 352 C460 235 620 235 625 352 Z" fill="{CLARO}"/>' + rect(530, 215, 20, 50, CLARO)
              + "".join(rect(x, 485, 12, 60, GRIS) for x in range(275, 820, 38)))
    return estrellas(8) + cupula + rect(0, 555, W, 45, CERCA) + luces(((160, 150), (260, 230), (390, 120), (700, 130), (820, 220), (930, 140), (960, 290)), 13) + caza(190, 360, 170, "#8fa0b0")


def talavera():
    figura = [(0, -300), (-22, -285), (22, -285), (-22, -258), (22, -258), (0, -245)] + [(s * a, b) for s in (-1, 1) for a, b in ((20, -220), (46, -222), (72, -222), (98, -222), (124, -222), (25, -185), (25, -145), (24, -105), (26, -65), (27, -25))]
    valla = "".join(rect(x, 330, 8, 190, "#3d4a57") for x in range(30, 1080, 100)) + "".join(rect(0, y, W, 4, "#3d4a57") for y in (350, 395, 440, 485))
    return estrellas(9) + valla + rect(0, 515, W, 85, CERCA) + "".join(punto(800 + a, 520 + b, 8, "#8fd48a") for a, b in figura) + persona(190, 545, 170) + persona(290, 555, 170) + persona(390, 545, 170)


def kumburgaz():
    return estrellas(10) + mar(400) + rect(0, 520, W, 80, CERCA) + luz(790, 235, 24, AMBAR) + persona(250, 550, 300) + rect(284, 305, 66, 40, PAPEL) + rect(348, 314, 22, 22, PAPEL)


def langley():
    return estrellas(11) + rect(0, 500, W, 100, CERCA) + torre(930, 505, 260, "#5b6b78") + caza(300, 480, 380, "#8fa0b0") + dron(200, 150, 130) + dron(430, 230, 90) + dron(610, 110, 150) + dron(780, 250, 100) + dron(960, 130, 80)


def hudson():
    pts = ((300, 210), (380, 175), (460, 143), (540, 115), (620, 143), (700, 175), (780, 210))
    return estrellas(12) + cerro(200, 520, 900, 170, LEJOS) + cerro(900, 520, 800, 140, LEJOS) + rect(0, 510, W, 90, CERCA) + "".join(
        casa(x, 545, w, "#5b6b78") for x, w in ((150, 130), (330, 110), (760, 120), (930, 140))) + "".join(luz(x, y, 14, c) for (x, y), c in zip(pts, (PAPEL, AMBAR, "#8fd48a", PAPEL, "#e8596c", AMBAR, PAPEL)))


def manises():
    costa = "".join(punto(x, 470 + (x * 7) % 40, 4, AMBAR) for x in range(20, 520, 26))
    return estrellas(13) + mar(440) + f'<path d="M0 440 H470 C560 480 420 540 560 600 H0 Z" fill="{CERCA}"/>' + costa + avion(690, 260, 460) + luz(170, 180, 22, ROJO) + luz(290, 230, 22, ROJO)


# id: (color del cielo, escena, frase en español, frase en inglés)
CASOS = {
    "kinross-incident-1953": (NOCHE, kinross, "El caza salió a identificar otro avión y desapareció sobre el lago",
                              "The fighter went to identify another plane and vanished over the lake"),
    "phoenix-lights-1997": (NOCHE, phoenix, "Miles de personas vieron pasar una V de luces sobre Arizona",
                            "Thousands of people watched a V of lights cross Arizona"),
    "jal1628-1986": (NOCHE, jal, "Dos grupos de luces acompañaron a un avión de carga sobre Alaska",
                     "Two clusters of lights kept pace with a cargo plane over Alaska"),
    "kaikoura-1978": (NOCHE, kaikoura, "Un equipo de televisión filmó una luz desde un avión de carga",
                      "A television crew filmed a light from a cargo plane"),
    "ilkley-moor-1987": (BRUMA, ilkley, "Un ex policía dijo haber fotografiado a un ser verde de 1,2 metros",
                         "A former police officer said he photographed a green being 4 feet tall"),
    "aawsap-skinwalker-2008": (NOCHE, skinwalker, "Una empresa pagada por el Pentágono vigiló este rancho de Utah",
                               "A company paid by the Pentagon kept watch on this ranch in Utah"),
    "dulce-schneider-1979": ("#e3c9a0", dulce, "Phil Schneider contó un tiroteo en una base subterránea, sin aportar pruebas",
                             "Phil Schneider told of a shootout in an underground base, but offered no proof"),
    "mosul-orb-2016": ("#e6d5b4", mosul, "De la esfera de Mosul solo se conoce una imagen, difundida en 2023",
                       "Only one image of the Mosul sphere is known, released in 2023"),
    "colares-1977": (NOCHE, colares, "Los vecinos contaban que unas luces les lanzaban haces de noche",
                     "Residents said that lights shone beams on them at night"),
    "buga-esfera-2025": ("#cfe0e2", buga, "Buscaba monedas y dijo haber visto volar una esfera, que luego recogió",
                         "He was looking for coins and said he saw a sphere fly, then picked it up"),
    "utsuro-bune-1803": ("#e8dcc0", utsuro, "Textos japoneses cuentan que del mar llegó un barco hueco con una mujer",
                         "Japanese texts tell of a hollow boat that came from the sea with a woman"),
    "rs33-magenta-1933": (NOCHE, rs33, "Unos papeles anónimos hablan de una nave guardada en un hangar italiano",
                          "Anonymous papers tell of a craft kept in an Italian hangar"),
    "friendship-island-chile-1984": ("#cfdcdf", friendship, "Radioaficionados decían recibir mensajes de una comunidad que nadie halló",
                                     "Radio amateurs said they got messages from a community no one ever found"),
    "varginha-1996": ("#d9e0d3", varginha, "Tres jóvenes dijeron ver una criatura; el Ejército lo atribuyó a un vecino",
                      "Three young women reported a creature; the Army thought it was a local man"),
    "washington-dc-1952": (NOCHE, washington, "Los radares siguieron señales sobre la capital; los cazas solo vieron luces",
                           "Radars tracked signals over the capital; the fighters only saw lights"),
    "talavera-la-real-1976": (NOCHE, talavera, "Un soldado de guardia describió una figura hecha de puntos de luz verde",
                              "A soldier on guard described a figure made of points of green light"),
    "kumburgaz-2007": (NOCHE, kumburgaz, "Un vigilante filmó luces sobre el mar; no se pudo saber qué eran",
                       "A night watchman filmed lights over the sea; what they were is not known"),
    "langley-drones-2023": (NOCHE, langley, "Durante 17 noches, drones sin identificar volaron sobre una base de cazas",
                            "For 17 nights, unidentified drones flew over a fighter base"),
    "hudson-valley-1983": (NOCHE, hudson, "Miles vieron un gran bumerán de luces; la policía lo atribuyó a avionetas",
                           "Thousands saw a boomerang of lights; police said it was small planes"),
    "manises-1979": (NOCHE, manises, "Dos luces rojas parecían seguir al avión, que se desvió a Valencia",
                     "Two red lights seemed to follow the plane, which diverted to Valencia"),
}

CASOS.update(CASOS_B | CASOS_C | CASOS_D | CASOS_CRIPTO)


def renglones(texto, ancho, tam, maximo):
    """Parte el texto en renglones que caben; falla si no cabe, para no salirse de la plantilla."""
    f = ImageFont.truetype("LiberationSans-Bold.ttf", tam)
    out = [""]
    for p in texto.split():
        if f.getlength(f"{out[-1]} {p}".strip()) <= ancho:
            out[-1] = f"{out[-1]} {p}".strip()
        else:
            out.append(p)
    if len(out) > maximo:
        raise ValueError(f"más de {maximo} renglones: {texto}")
    return out


def rotulo(x, y, s, tam, color, ancla="start", peso=700):
    return f'<text x="{x}" y="{y}" font-size="{tam}" fill="{color}" text-anchor="{ancla}" font-weight="{peso}">{s}</text>'


def svg(cid):
    cielo, escena, es, en = CASOS[cid]
    num = json.load(open(os.path.join(RAIZ, "web", "data", "cases", cid + ".json"), encoding="utf8"))["num"]
    frase = "".join(rotulo(50, ESCENA + 78 + i * 60, r, 48, TINTA) for i, r in enumerate(renglones(en if EN else es, W - 100, 48, 2)))
    pie = (rotulo(50, H - 32, f"Case No. {num}" if EN else f"Caso nº {num}", 34, ROJO)
           + rotulo(W - 50, H - 32, "Drawing, not a photo of the event" if EN else "Dibujo, no es una foto del suceso", 34, "#5a5d5f", "end", 400))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Liberation Sans, Arial, sans-serif">'
            f'<rect width="{W}" height="{H}" fill="#f2f3f1"/><svg width="{W}" height="{ESCENA}">{rect(0, 0, W, ESCENA, cielo)}{escena()}</svg>{frase}{pie}</svg>')


def main():
    global EN
    # Sin argumentos, solo las fichas que aún usan su dibujo: las que tienen material real lo dejaron (26 dic 2026).
    ids = sys.argv[1:] or [i for i in CASOS if f"{i}-esquema.png" in open(os.path.join(RAIZ, "web", "data", "cases", i + ".json"), encoding="utf8").read()]
    with tempfile.TemporaryDirectory() as tmp:
        lista = []
        for i in ids:
            for EN in (False, True):
                f = os.path.join(tmp, f"{i}{EN}.html")
                open(f, "w", encoding="utf8").write("<!doctype html><meta charset=utf8><style>body{margin:0}</style>" + svg(i))
                lista.append([f, os.path.join(SALIDA, f"{i}-esquema{'-en' if EN else ''}.png")])
        js = ("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:%d,height:%d}});"
              "for(const[f,o]of %s){await p.goto('file://'+f);await p.screenshot({path:o})}await b.close()})()") % (W, H, json.dumps(lista))
        subprocess.run(["node", "-e", js], check=True)
        for _, o in lista:  # Paleta de 64 colores: pesa la mitad.
            Image.open(o).convert("RGB").quantize(64, dither=Image.Dither.NONE).save(o, optimize=True)


if __name__ == "__main__":
    main()
