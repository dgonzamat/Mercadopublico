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

from esquemas import RAIZ, SALIDA
from piezas import (AMBAR, BRUMA, CERCA, CLARO, LEJOS, NOCHE, PAPEL, ROJO, TINTA, VERDE, avion, caza, cerro, estrellas,
                    haz, heli, luces, luz, mar, persona, rect, ser)

W, H, ESCENA, PIE = 1080, 860, 600, 66
EN = False


def coyne():
    return (estrellas(1) + cerro(250, 600, 900, 130, LEJOS) + cerro(850, 600, 900, 90, CERCA)
            + luz(560, 175, 34, ROJO) + heli(570, 400, 400))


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


# id: (color del cielo, escena, frase en español, frase en inglés)
CASOS = {
    "coyne-1973": (NOCHE, coyne, "Una luz roja se detuvo sobre el helicóptero, según sus cuatro tripulantes",
                   "A red light stopped above the helicopter, according to its four crew members"),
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
}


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
    ids = sys.argv[1:] or list(CASOS)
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
