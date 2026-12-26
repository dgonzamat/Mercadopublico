"""Siluetas planas para las escenas de casos.py, sobre un lienzo de 1080 x 600."""
import random

from esquemas import PERSONA, forma, linea

PAPEL, TINTA, ROJO, GRIS, CLARO = "#f2f3f1", "#1a1a1a", "#c41e3a", "#8a8378", "#c9c5ba"
NOCHE, CIELO, BRUMA, LEJOS, CERCA, MAR, VERDE, AMBAR = "#1f2a38", "#9fb4bf", "#d6d4c8", "#35465a", "#111820", "#2f4a5e", "#4c6b45", "#ffcf87"
FONDO = PAPEL

AVION = ("M1 -8 L-1 -19 L6 -19 L15 -9 L50 -9.5 C55 -13 62 -12.5 66 -9 C69 -7.5 70.6 -6 70.6 -5 C70 -3 66 -2.5 62 -2.5 L44 -2.5 "
         "L30 1.5 L25 1.5 L33 -2.5 L16 -3 Z")
CAZA = "M0 -8 L3 -26 L12 -26 L22 -12 L48 -14 C54 -20 62 -19 68 -13 L100 -6 L70 -2 L56 -1 L30 6 L24 6 L36 -2 L4 -2 Z"
SER = ("M0 -100 C13 -100 17 -90 16 -82 C15 -73 9 -67 4 -65 L4 -61 C9 -60 12 -57 13 -51 C15 -42 17 -33 18 -22 C18.5 -18 14 -17 13.5 -21 C12 -31 10.5 -38 8.5 -45 "
       "C8 -37 8 -31 8.5 -24 C9 -16 8.5 -8 8 -2 C8 1 2.5 1 2.5 -2 C2.5 -10 1.5 -18 0 -25 C-1.5 -18 -2.5 -10 -2.5 -2 C-2.5 1 -8 1 -8 -2 C-8.5 -8 -9 -16 -8.5 -24 "
       "C-8 -31 -8 -37 -8.5 -45 C-10.5 -38 -12 -31 -13.5 -21 C-14 -17 -18.5 -18 -18 -22 C-17 -33 -15 -42 -13 -51 C-12 -57 -9 -60 -4 -61 L-4 -65 C-9 -67 -15 -73 -16 -82 C-17 -90 -13 -100 0 -100 Z")
BUQUE = "M0 -12 L100 -12 L92 0 L8 0 Z M30 -12 V-22 H44 V-32 H48 V-22 H62 V-12 Z"
VACA = "M0 -40 L10 -48 L62 -48 L72 -56 L86 -52 L94 -40 L86 -36 L74 -38 L70 -24 L70 0 L63 0 L62 -20 L22 -20 L20 0 L13 0 L11 -24 Q4 -30 4 -38 L2 -18 L-1 -18 Z"
AUTO = "M0 -10 Q0 -22 14 -23 L26 -36 H62 L76 -23 Q98 -22 100 -10 L100 -6 H0 Z"


def luz(x, y, r=12, c=FONDO):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r*k}" fill="{c}" opacity="{o}"/>' for k, o in ((2.4, .18), (1.6, .35), (1, 1)))


def luces(pts, r=8, c=FONDO):
    return "".join(luz(x, y, r, c) for x, y in pts)


def punto(x, y, r=9, c=FONDO):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'


def anillo(x, y, r, c=ROJO, g=5, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{g}" {extra}/>'


def elipse(x, y, rx, ry, c=FONDO, extra=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'


def rect(x, y, w, h, c=GRIS, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'


def poli(pts, c=GRIS, extra=""):
    return f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{c}" {extra}/>'


def curva(d, c=FONDO, g=5, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{g}" stroke-linecap="round" {extra}/>'


def trazo(x1, y1, x2, y2, c=FONDO, g=4):
    return linea(x1, y1, x2, y2, c, g, 'stroke-dasharray="6 10" stroke-linecap="round"')


def disco(x, y, w, c=FONDO):
    return elipse(x, y - w * .1, w * .24, w * .17, c) + elipse(x, y, w / 2, w * .13, c)


def cigarro(x, y, w, c=FONDO, h=.24):
    return rect(x - w / 2, y - w * h / 2, w, w * h, c, f'rx="{w*h/2}"')


def triangulo(x, y, w, c=GRIS, r=9):
    p = [(x, y - w * .45), (x - w / 2, y + w * .35), (x + w / 2, y + w * .35)]
    return poli(p, c) + luces([(x, y - w * .3), (x - w * .36, y + w * .25), (x + w * .36, y + w * .25)], r)


def avion(x, y, w, c=FONDO, izq=False):
    e = w / 71
    return forma(AVION, x + (w / 2 if izq else -w / 2), y + 5 * e, -e if izq else e, e, c)


def caza(x, y, w, c=FONDO, izq=False):
    e = w / 100
    return forma(CAZA, x + (w / 2 if izq else -w / 2), y + 8 * e, -e if izq else e, e, c)


def heli(x, y, w, c=FONDO):
    e = w / 100
    return (elipse(x - 12 * e, y, 24 * e, 14 * e, c) + rect(x + 5 * e, y - 6 * e, 48 * e, 6 * e, c) + rect(x + 47 * e, y - 18 * e, 6 * e, 18 * e, c)
            + rect(x - 14 * e, y - 22 * e, 4 * e, 10 * e, c) + rect(x - 55 * e, y - 25 * e, 86 * e, 4 * e, c) + rect(x - 36 * e, y + 21 * e, 50 * e, 4 * e, c) + rect(x - 26 * e, y + 8 * e, 3 * e, 14 * e, c) + rect(x - e, y + 8 * e, 3 * e, 14 * e, c))


def persona(x, y, h=90, c=FONDO):
    return forma(PERSONA, x, y, h / 107, relleno=c)


def ser(x, y, h=80, c=ROJO):
    return forma(SER, x, y, h / 100, relleno=c)


def buque(x, y, w, c=FONDO):
    return forma(BUQUE, x - w / 2, y, w / 100, relleno=c)


def vaca(x, y, w, c=FONDO):
    return forma(VACA, x - w / 2, y, w / 95, relleno=c)


def auto(x, y, w, c=FONDO):
    return forma(AUTO, x - w / 2, y, w / 100, relleno=c) + punto(x - w * .29, y - w * .06, w * .09, c) + punto(x + w * .29, y - w * .06, w * .09, c)


def casa(x, y, w, c=GRIS):
    return rect(x - w / 2, y - w * .6, w, w * .6, c) + poli([(x - w * .6, y - w * .6), (x, y - w), (x + w * .6, y - w * .6)], c) + rect(x - w * .1, y - w * .35, w * .2, w * .35, TINTA)


def torre(x, y, h, c=GRIS):
    return poli([(x - h * .12, y), (x - h * .07, y - h * .75), (x + h * .07, y - h * .75), (x + h * .12, y)], c) + rect(x - h * .16, y - h, h * .32, h * .25, c)


def arbol(x, y, h, c=GRIS):
    return poli([(x - h * .28, y - h * .12), (x, y - h), (x + h * .28, y - h * .12)], c) + rect(x - h * .04, y - h * .14, h * .08, h * .14, c)


def cerro(x, y, w, h, c=GRIS):
    return f'<path d="M{x-w/2} {y} C{x-w*.2} {y-h*.3} {x-w*.18} {y-h} {x} {y-h} C{x+w*.18} {y-h} {x+w*.2} {y-h*.3} {x+w/2} {y} Z" fill="{c}"/>'


def haz(x, y, x2, y2, w, c=FONDO):
    return poli([(x - 5, y), (x + 5, y), (x2 + w / 2, y2), (x2 - w / 2, y2)], c, 'opacity="0.35"')


def hoja(x, y, w, c=FONDO, n=5):
    h = w * 1.3
    return rect(x - w / 2, y - h / 2, w, h, c) + "".join(linea(x - w * .35, y - h * .3 + k * h * .15, x + w * (.35 if k < n - 1 else .05), y - h * .3 + k * h * .15, GRIS, 4) for k in range(n))


def camara(x, y, w, c=FONDO):
    return rect(x - w / 2, y - w * .3, w, w * .6, c, f'rx="{w*.08}"') + rect(x - w * .2, y - w * .42, w * .4, w * .14, c) + punto(x, y, w * .2, TINTA) + anillo(x, y, w * .12, c, 4)


def pantalla(x, y, w, dentro="", c=FONDO):
    h = w * .66
    return rect(x - w / 2, y - h / 2, w, h, TINTA, f'stroke="{c}" stroke-width="7" rx="8"') + dentro + linea(x - w * .2, y + h / 2 + 14, x + w * .2, y + h / 2 + 14, c, 7)


def radar(x, y, r):
    return punto(x, y, r, "#000") + "".join(anillo(x, y, r * k, GRIS, 2) for k in (1, .66, .33)) + linea(x - r, y, x + r, y, GRIS, 2) + linea(x, y - r, x, y + r, GRIS, 2)


def antena(x, y, h, c=FONDO):
    return linea(x, y, x, y - h, c, 6) + linea(x - h * .25, y, x, y - h * .6, c, 5) + linea(x + h * .25, y, x, y - h * .6, c, 5) + "".join(
        curva(f"M{x+s*h*k*.7} {y-h-h*k*.7} A{h*k} {h*k} 0 0 {int(s>0)} {x+s*h*k*.7} {y-h+h*k*.7}", ROJO, 5) for k in (.25, .45) for s in (-1, 1))


def cohete(x, y, h, c=FONDO):
    return poli([(x - h * .1, y), (x - h * .1, y - h * .7), (x, y - h), (x + h * .1, y - h * .7), (x + h * .1, y)], c) + poli([(x - h * .08, y + 4), (x, y + h * .35), (x + h * .08, y + 4)], ROJO)


def satelite(x, y, w, c=FONDO):
    return rect(x - w * .12, y - w * .12, w * .24, w * .24, c) + rect(x - w / 2, y - w * .08, w * .32, w * .16, c) + rect(x + w * .18, y - w * .08, w * .32, w * .16, c)


def luna(x, y, r, c=CLARO):
    return punto(x, y, r, c) + punto(x + r * .28, y - r * .2, r * .13, GRIS) + punto(x - r * .3, y + r * .25, r * .18, GRIS)


def cruz(x, y, r, c=ROJO):
    return linea(x - r, y - r, x + r, y + r, c, 9) + linea(x - r, y + r, x + r, y - r, c, 9)


def cola(x1, y1, x2, y2, w=16, c=FONDO):
    """Bólido: la cabeza en (x2, y2) y la estela hacia (x1, y1)."""
    n = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    dx, dy = -(y2 - y1) / n * w, (x2 - x1) / n * w
    return poli([(x1, y1), (x2 + dx, y2 + dy), (x2 - dx, y2 - dy)], c, 'opacity="0.55"') + luz(x2, y2, w * .9, c)


def mar(y, c=MAR):
    ondas = "".join(curva(f"M{x} {y+30+f*38} q16 -11 32 0", "#5d7c91", 4) for f in range(4) for x in range(20 + f % 2 * 60, 1080, 120))
    return rect(0, y, 1080, 600 - y, c) + ondas


def estrellas(semilla):
    r = random.Random(semilla)
    return "".join(punto(r.randint(10, 1070), r.randint(10, 400), r.choice((2, 2, 3)), "#8fa0b0") for _ in range(38))


def meseta(x, y, w, h, c=LEJOS):
    return poli([(x - w / 2, y), (x - w * .34, y - h), (x + w * .34, y - h), (x + w / 2, y)], c)


def esfera(x, y, r, c="#8e979b"):
    return punto(x, y, r, c) + elipse(x - r * .3, y - r * .35, r * .36, r * .24, PAPEL, 'opacity="0.75"')


def palmera(x, y, h, c="#0c1218"):
    hojas = "".join(curva(f"M{x+h*.06} {y-h*.92} q{a*h*.2} {-h*.16+b*h} {a*h*.34} {b*h+h*.04}", c, 11) for a, b in ((-1, .1), (-1, -.03), (1, .1), (1, -.03), (-.5, .2), (.5, .2)))
    return curva(f"M{x} {y} q{-h*.05} {-h*.5} {h*.06} {-h*.92}", c, 13) + hojas


def tripode(x, y, h, c=PAPEL):
    return linea(x, y - h * .7, x - h * .28, y, c, 6) + linea(x, y - h * .7, x + h * .28, y, c, 6) + linea(x, y - h * .7, x, y, c, 6) + rect(x - h * .3, y - h, h * .5, h * .32, c) + rect(x - h * .42, y - h * .92, h * .13, h * .16, c)


def mujer(x, y, h, c=TINTA):
    e = h / 100
    d = "M0 -100 a9 9 0 1 1 -.01 0 Z M-8 -80 H8 L13 -52 L10 -51 L7 -64 L15 -18 H-15 L-7 -64 L-10 -51 L-13 -52 Z M-7 -18 H-2 V0 H-7 Z M2 -18 H7 V0 H2 Z"
    return forma(d, x, y, e, relleno=c)


def dron(x, y, w, c=PAPEL):
    brazos = linea(x - w * .4, y - w * .08, x + w * .4, y - w * .08, c, w * .05)
    helices = "".join(rect(x + s * w * .4 - w * .19, y - w * .17, w * .38, w * .035, c) + rect(x + s * w * .4 - w * .02, y - w * .16, w * .04, w * .1, c) for s in (-1, 1))
    return brazos + helices + rect(x - w * .15, y - w * .14, w * .3, w * .16, c, f'rx="{w*.05}"') + punto(x, y + w * .06, w * .05, ROJO)
