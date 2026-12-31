"""Esquemas dibujados con código para las fichas de críptidos sin imagen libre.

Uso: python3 tools/ilustraciones/esquemas.py [id ...]   (necesita Node y Playwright)
Escribe web/public/pursue/<id>-esquema.png. Cada medida sale de la ficha y no se
recrea la escena: ver CLAUDE.md, «Visuales y documentos».
"""
import json, math, os, subprocess, sys, tempfile

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SALIDA = os.path.join(RAIZ, "web", "public", "pursue")
W, H = 1200, 750
FONDO, TINTA, ROJO, GRIS, CLARO = "#f7f2e8", "#1a1a1a", "#c41e3a", "#8b8478", "#d9d1c1"
SUELO = 610


def t(x, y, s, tam=22, color=TINTA, ancla="middle", peso=400, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{tam}" fill="{color}" text-anchor="{ancla}" font-weight="{peso}" {extra}>{s}</text>'


def par(x, y, es, en, tam=22, color=TINTA, ancla="middle"):
    """Rótulo en español con su par en inglés debajo."""
    return t(x, y, es, tam, color, ancla, 700) + t(x, y + tam * 1.15, en, tam * 0.82, GRIS, ancla, 400, 'font-style="italic"')


def linea(x1, y1, x2, y2, color=TINTA, g=2, extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{g}" {extra}/>'


def cota(x1, y1, x2, y2, texto, lado=-14, color=ROJO, tam=26):
    """Línea de medida con topes y su cifra."""
    a = math.atan2(y2 - y1, x2 - x1)
    dx, dy = 9 * math.sin(a), 9 * math.cos(a)
    s = linea(x1, y1, x2, y2, color, 2.5)
    for x, y in ((x1, y1), (x2, y2)):
        s += linea(x - dx, y + dy, x + dx, y - dy, color, 2.5)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    if abs(x2 - x1) >= abs(y2 - y1):
        return s + t(mx, my + (lado if lado < 0 else lado + tam * 0.75), texto, tam, color, "middle", 700)
    return s + t(mx + lado, my + tam * 0.35, texto, tam, color, "end" if lado < 0 else "start", 700)


def suelo(y=SUELO, x1=60, x2=W - 60):
    return linea(x1, y, x2, y, TINTA, 2)


def forma(d, x, y, ex, ey=None, relleno=TINTA, extra=""):
    """Dibuja un trazado en coordenadas propias, escalado y trasladado."""
    ey = ex if ey is None else ey
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({ex:.4f} {ey:.4f})"><path d="{d}" fill="{relleno}" {extra}/></g>'


# Persona de pie: alto 100, origen entre los pies.
PERSONA = ("M0 -100 a7.2 7.2 0 1 1 -.01 0 Z M-9 -83 h18 q6 0 6 6 v29 q0 3 -3 3 t-3 -3 v-24 h-1.5 v69 q0 3.5 -3.5 3.5 t-3.5 -3.5 v-39 h-1 v39 "
           "q0 3.5 -3.5 3.5 t-3.5 -3.5 v-69 h-1.5 v24 q0 3 -3 3 t-3 -3 v-29 q0 -6 6 -6 Z")


def persona(x, alto_px, y=SUELO, color=GRIS, rotulo=True):
    s = forma(PERSONA, x, y, alto_px / 100, relleno=color)
    if rotulo:
        s += par(x, y + 30, "Persona de 1.70 m", "Person, 5 ft 7 in", 19)
    return s


def huella(x, y, largo, ancho, color=TINTA, talon=None, girar=0, espejo=1):
    """Huella de pie vista desde arriba; (x, y) es el centro, largo y ancho en píxeles."""
    a, l = ancho / 2, largo
    tl = (talon or ancho * 0.62) / 2
    d = (f"M{-tl:.1f} {l*.36:.1f} C{-tl:.1f} {l*.53:.1f} {tl:.1f} {l*.53:.1f} {tl:.1f} {l*.36:.1f} "
         f"C{tl:.1f} {l*.12:.1f} {a:.1f} {-l*.04:.1f} {a:.1f} {-l*.2:.1f} C{a:.1f} {-l*.36:.1f} {-a:.1f} {-l*.4:.1f} {-a:.1f} {-l*.22:.1f} "
         f"C{-a:.1f} {-l*.02:.1f} {-tl:.1f} {l*.12:.1f} {-tl:.1f} {l*.36:.1f} Z")
    s = f'<path d="{d}" fill="{color}"/>'
    for i, (px, py, r) in enumerate(((-.36, -.415, .17), (-.1, -.44, .115), (.1, -.425, .1), (.27, -.395, .09), (.41, -.345, .08))):
        s += f'<ellipse cx="{px*ancho:.1f}" cy="{py*l:.1f}" rx="{r*ancho*.8:.1f}" ry="{min(r*ancho, (0.5+py)*l):.1f}" fill="{color}"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({girar}) scale({espejo} 1)">{s}</g>'


def felino(x, y, e):
    """Felino de perfil hacia la izquierda; cuerpo de 113 y cola de 73 unidades (cm)."""
    d = ("M0 -52 C2 -60 8 -64 14 -63 L16 -72 L22 -64 C28 -62 32 -58 38 -58 C55 -60 75 -56 92 -58 C104 -59 112 -54 114 -46 "
         "C116 -36 112 -28 114 -20 L117 -4 L117 0 L108 0 L104 -16 C102 -22 98 -26 94 -28 L92 -14 L93 0 L84 0 L83 -14 L82 -30 "
         "C70 -27 58 -27 48 -30 L47 -14 L48 0 L39 0 L38 -14 L36 -28 L33 -14 L33 0 L24 0 L25 -16 L25 -36 C22 -42 18 -44 12 -44 C6 -44 0 -46 0 -52 Z")
    cola = "M111 -52 C130 -54 138 -34 150 -24 C160 -16 172 -16 184 -22"
    return (f'<g transform="translate({x} {y}) scale({e})"><path d="{d}" fill="{TINTA}"/>'
            f'<path d="{cola}" fill="none" stroke="{TINTA}" stroke-width="6" stroke-linecap="round"/></g>')


def flecha(x1, y1, x2, y2, color=TINTA):
    a = math.atan2(y2 - y1, x2 - x1)
    p = " ".join(f"{x2 - 14*math.cos(a+k):.1f},{y2 - 14*math.sin(a+k):.1f}" for k in (0.45, -0.45))
    return linea(x1, y1, x2 - 8 * math.cos(a), y2 - 8 * math.sin(a), color, 2.5) + f'<polygon points="{x2:.1f},{y2:.1f} {p}" fill="{color}"/>'


# ── Un esquema por ficha ────────────────────────────────────────────────────

def arteaga():
    pasos = [("Aviso al 911", "911 call"), ("Llega Protección Civil", "Civil Protection arrives"), ("Solo está el vecino", "Only the caller is there")]
    s = par(W / 2, 70, "Lo que el vecino dijo haber visto: mitad ave, mitad humano", "What the caller said he saw: half bird, half human", 27)
    cx, y0, e = 600, 440, 2.7
    s += f'<clipPath id="iz"><rect x="{cx-260}" y="100" width="260" height="360"/></clipPath><clipPath id="de"><rect x="{cx}" y="100" width="300" height="360"/></clipPath>'
    s += f'<g clip-path="url(#iz)">{forma(PERSONA, cx, y0, e, relleno=GRIS)}</g>'
    ave = ("M0 -92 C10 -96 18 -92 22 -85 L34 -81 L21 -78 C19 -72 20 -68 24 -64 C40 -62 56 -48 60 -20 L52 -26 L52 -12 L44 -22 L42 -8 L35 -20 "
           "C30 -18 24 -18 20 -18 L14 0 L22 3 L8 3 L10 0 L10 -16 L0 -14 Z")
    s += f'<g clip-path="url(#de)">{forma(ave, cx, y0, e, relleno=TINTA)}</g>'
    s += linea(cx, 150, cx, 460, ROJO, 2, 'stroke-dasharray="7 7"')
    for i, (es, en) in enumerate(pasos):
        x = 230 + i * 370
        s += f'<rect x="{x-150}" y="510" width="300" height="100" fill="none" stroke="{ROJO if i == 2 else TINTA}" stroke-width="2.5"/>' + par(x, 555, es, en, 23)
        if i < 2:
            s += flecha(x + 156, 560, x + 214, 560)
    return s


def bluff():
    e = 8.8
    s = par(W / 2, 62, "Huellas atribuidas a la figura de Bluff Creek, a la misma escala", "Tracks attributed to the Bluff Creek figure, to the same scale", 27)
    base = 580
    for x, l, a, c, es, en in ((270, 45.7, 23.3, TINTA, "Molde del museo de Arizona", "Arizona museum cast"),
                               (640, 35.6, 15, TINTA, "Huellas de la película corta", "Tracks in the short film"),
                               (960, 26, 9.6, GRIS, "Pie humano de 26 cm", "26 cm human foot")):
        s += huella(x, base - l * e / 2, l * e, a * e, c)
        s += cota(x - a * e / 2 - 26, base - l * e, x - a * e / 2 - 26, base, {45.7: "45.7 cm", 35.6: "35.6 cm", 26: "26 cm"}[l], -12) + par(x, 625, es, en, 21)
    return s + cota(270 - 23.3 * e / 2, base - 45.7 * e - 14 + 0, 270 + 23.3 * e / 2, base - 45.7 * e - 14, "23.3 cm", -8, tam=22)


def bluff58():
    e = 11.6
    s = par(W / 2, 62, "La huella de Bluff Creek y un pie humano, a la misma escala", "The Bluff Creek footprint and a human foot, to the same scale", 27)
    base = 580
    for x, l, a, c, es, en in ((430, 40.6, 17.8, TINTA, "Molde de Jerry Crew, según AP", "Jerry Crew's cast, per AP"),
                               (840, 26, 9.6, GRIS, "Pie humano de 26 cm", "Human foot, 26 cm (10 in)")):
        s += huella(x, base - l * e / 2, l * e, a * e, c)
        s += cota(x - a * e / 2 - 30, base - l * e, x - a * e / 2 - 30, base, {40.6: "40.6 cm (16 in)", 26: "26 cm"}[l], -12) + par(x, 625, es, en, 21)
    return s + t(560, 330, "17.8 cm (7 in)", 22, ROJO, "start", 700) + t(560, 356, "de ancho / wide", 18, GRIS, "start")


def catalina():
    e, x0, y = 185, 90, 265
    L = 5.27 * e
    s = par(W / 2, 70, "El pez remo de Toyon Bay, a escala", "The Toyon Bay oarfish, to scale", 27)
    arr, aba = [], []
    for i in range(61):
        u = i / 60
        yy = y + 13 * math.sin(u * 7)
        g = 27 * (1 - u) ** 0.55 + 2 if u > .06 else 14 + 14 * (u / .06)
        arr.append((x0 + u * L, yy - g)); aba.append((x0 + u * L, yy + g))
    s += '<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in arr + aba[::-1]) + f'" fill="{GRIS}"/>'
    for i in range(3, 60):
        a, b = arr[i]
        s += linea(a, b, a + 6, b - (13 if i > 5 else 60), ROJO, 2)
    s += f'<circle cx="{x0+26}" cy="{arr[2][1]+15:.1f}" r="7" fill="{FONDO}"/><circle cx="{x0+26}" cy="{arr[2][1]+15:.1f}" r="3.5" fill="{TINTA}"/>'
    s += f'<path d="M{x0+78} {y+26} q14 60 6 118" fill="none" stroke="{ROJO}" stroke-width="4" stroke-linecap="round"/>'
    s += cota(x0, 170, x0 + L, 170, "5.27 m")
    ph = 1.7 * e
    s += persona(960, ph, 665, CLARO, False)
    s += par(840, 560, "Persona de 1.70 m", "Person, 5 ft 7 in", 21, ancla="end") + par(x0 + 120, 480, "Regalecus russelii", "17.3 ft", 21, ancla="start")
    return s


def juarez():
    s = par(W / 2, 70, "Lo que se propuso para la silueta de los videos", "What was proposed for the silhouette in the videos", 27)
    pt = ("M0 0 C14 -10 30 -20 52 -26 L118 -30 L160 -14 L122 -18 C100 -10 80 2 62 8 C44 12 24 14 8 16 L6 34 L0 26 L-6 34 L-8 16 C-24 14 -44 12 -62 8 "
          "C-80 2 -100 -10 -122 -18 L-160 -14 L-118 -30 L-52 -26 C-30 -20 -14 -10 0 0 Z M-5 2 L-5 -14 L-20 -40 L0 -26 L30 -44 L7 -14 L5 4 Z")
    ga = ("M0 0 C16 -12 34 -26 62 -28 C96 -28 124 -14 150 4 C124 0 112 4 100 10 C84 6 74 14 62 18 C44 14 26 18 9 18 L5 40 L11 86 L4 88 L0 46 L-4 88 L-11 86 L-5 40 L-9 18 "
          "C-26 18 -44 14 -62 18 C-74 14 -84 6 -100 10 C-112 4 -124 0 -150 4 C-124 -14 -96 -28 -62 -28 C-34 -26 -16 -12 0 0 Z M-7 2 C-8 -12 -2 -20 3 -24 L30 -29 L8 -14 L8 4 Z")
    s += forma(pt, 310, 310, 1.55) + forma(ga, 890, 285, 1.55, relleno=GRIS)
    s += par(310, 470, "Pteranodonte", "Pteranodon", 27) + par(310, 535, "Jaime Maussan, noviembre de 2026", "Jaime Maussan, November 2026", 20)
    s += par(890, 470, "Garza", "Heron", 27) + par(890, 535, "Especialistas sin nombre, SDPNoticias", "Unnamed specialists, SDPNoticias", 20)
    s += linea(600, 150, 600, 580, CLARO, 2)
    return s + par(W / 2, 630, "Siluetas sin escala común; EFE Verifica no pudo confirmar qué era", "Silhouettes not to a common scale; EFE Verifica could not confirm what it was", 20, ROJO)


def jenglot():
    e, base = 7.2, 600
    s = par(W / 2, 70, "Los tres jenglots analizados en Malasia, a escala", "The three jenglots tested in Malaysia, to scale", 27) + suelo(base, 150, 1080)
    fig = ("M-9 -64 C-12 -72 -10 -84 0 -85 C10 -84 12 -72 9 -64 L4 -60 L4 -57 C12 -56 15 -50 16 -42 L22 -26 L18 -24 L11 -38 L9 -30 L11 -16 L10 0 L4 0 L3 -18 L0 -26 "
           "L-3 -18 L-4 0 L-10 0 L-11 -16 L-9 -30 L-11 -38 L-18 -24 L-22 -26 L-16 -42 C-15 -50 -12 -56 -4 -57 L-4 -60 Z")
    for x, h, m in ((290, 16.8, "C"), (545, 32, "A, B"), (890, 61.3, "D")):
        k = h * e / 88
        s += f'<g transform="translate({x} {base}) scale({k:.3f})">'
        for i in range(-9, 10):
            s += f'<path d="M{i*.9:.1f} -84 C{i*2.6:.1f} -92 {i*2.9:.1f} -60 {i*2.6:.1f} {-34+abs(i)*1.2:.1f}" fill="none" stroke="{ROJO}" stroke-width="{1.1:.2f}"/>'
        s += f'<path d="{fig}" fill="{GRIS}"/><circle cx="-4" cy="-75" r="2" fill="{TINTA}"/><circle cx="4" cy="-75" r="2" fill="{TINTA}"/></g>'
        s += cota(x - 26 * k - 24, base - h * e, x - 26 * k - 24, base, f"{h:g} cm", -12) + par(x, base + 32, f"Pelo: muestra {m}" if len(m) == 1 else f"Pelo: muestras {m}", f"Hair: sample {m}" if len(m) == 1 else f"Hair: samples {m}", 20)
    return s + par(170, 190, "En rojo, el pelo: humano", "In red, the hair: human", 23, ROJO, "start")


def perro(x, y, e, color=TINTA):
    d = ("M0 -58 L14 -66 L18 -78 L28 -70 C34 -68 38 -60 46 -54 C62 -50 88 -52 106 -50 C114 -48 118 -42 118 -34 L116 -24 L122 -12 L120 0 L112 0 L112 -10 "
         "L104 -24 C98 -26 92 -28 86 -28 C74 -24 64 -22 56 -24 L54 -12 L55 0 L46 0 L46 -14 L44 -28 L38 -14 L38 0 L30 0 L32 -16 L33 -34 C30 -42 26 -48 20 -49 L4 -50 Z")
    return (f'<g transform="translate({x} {y}) scale({e})"><path d="{d}" fill="{color}"/>'
            f'<path d="M114 -46 C126 -50 134 -60 138 -72" fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round"/></g>')


def leon():
    x, y, e = 390, 500, 3.3
    s = par(W / 2, 70, "Lo que describieron las radios y lo que halló la universidad", "What the radio stations described and what the university found", 27)
    s += perro(x, y, e, GRIS) + suelo(y, 300, 900)
    s += f'<path d="M{x+60} {y-262} l14 -34 l12 28 l16 -34 l12 40 l18 -26 l8 44" fill="none" stroke="{ROJO}" stroke-width="4" stroke-dasharray="8 6"/>'
    s += f'<path d="M{x+14} {y-210} l-6 -40 l26 28" fill="none" stroke="{ROJO}" stroke-width="4" stroke-dasharray="8 6"/>'
    s += par(x - 40, y - 290, "Cuerno pequeño", "Small horn", 22, ROJO, "end") + linea(x - 34, y - 288, x + 4, y - 254, ROJO)
    s += par(x + 230, y - 330, "Cresta como la de un gallo", "Crest like a rooster's", 22, ROJO, "start") + linea(x + 222, y - 326, x + 142, y - 290, ROJO)
    return s + par(W / 2, 570, "Perro común, según la UNAN (septiembre de 2000)", "A common dog, according to UNAN (September 2000)", 25)


def mapinguari():
    e = 215
    s = par(W / 2, 70, "El animal que proponía Oren, a escala", "The animal Oren proposed, to scale", 27) + suelo(600, 90, 1110)
    d = ("M-8 -100 C2 -104 12 -98 14 -92 C18 -88 18 -84 14 -82 C20 -74 24 -66 26 -58 L40 -52 L52 -56 L48 -50 L55 -48 L47 -46 L50 -40 L40 -43 L22 -46 C24 -34 26 -24 24 -14 L32 -4 L36 0 L2 0 "
         "C-2 -4 -4 -8 -6 -8 C-14 -4 -26 0 -44 0 C-38 -6 -32 -12 -30 -22 C-34 -44 -28 -66 -16 -80 C-18 -90 -16 -98 -8 -100 Z")
    h = 1.8 * e
    s += forma(d, 380, 600, h / 102) + f'<circle cx="{380+4*h/102:.1f}" cy="{600-93*h/102:.1f}" r="4" fill="{FONDO}"/>'
    s += cota(180, 600 - h, 180, 600, "1.8 m", -12) + par(380, 632, "Perezoso terrestre propuesto", "Proposed ground sloth", 20)
    s += persona(720, 1.7 * e, 600)
    k = 9
    s += huella(960, 470 - 28 * k / 2 + 60, 28 * k, 13 * k, GRIS) + cota(960 - 85, 530 - 28 * k, 960 - 85, 530, "28 cm", -10, tam=22) + cota(960 - 13 * k / 2, 262, 960 + 13 * k / 2, 262, "13 cm", -8, tam=22)
    return s + par(960, 555, "Huella hallada por su equipo", "Track found by his team", 20) + par(960, 632, "(ampliada)", "(enlarged)", 17, GRIS)


def metepec():
    s = par(W / 2, 70, "El «ser de Metepec» resultó ser un tití", 'The "Metepec creature" turned out to be a marmoset', 27)
    d = ("M0 -60 C-3 -72 6 -84 20 -84 C34 -84 42 -74 40 -62 C54 -58 74 -46 84 -28 C90 -16 88 -6 82 0 L58 0 C56 -4 60 -8 66 -8 C62 -16 54 -20 46 -20 L36 -8 L34 0 L14 0 C14 -4 18 -6 22 -6 "
         "L24 -30 C22 -38 20 -44 18 -48 C8 -48 2 -52 0 -60 Z")
    x, y, e = 420, 510, 3.6
    s += f'<path d="M{x+80*e} {y-8} C{x+430} {y+10} {x+470} {y-150} {x+400} {y-230}" fill="none" stroke="{TINTA}" stroke-width="20" stroke-linecap="round"/>'
    s += f'<path d="M{x+80*e} {y-8} C{x+430} {y+10} {x+470} {y-150} {x+400} {y-230}" fill="none" stroke="{GRIS}" stroke-width="20" stroke-dasharray="16 22"/>'
    s += forma(d, x, y, e)
    s += f'<path d="M{x+36*e} {y-78*e} l34 -26 l-8 40 z M{x+40*e} {y-66*e} l36 4 l-28 20 z" fill="{GRIS}"/>'
    s += f'<circle cx="{x+13*e}" cy="{y-66*e}" r="8" fill="{FONDO}"/><circle cx="{x+13*e}" cy="{y-66*e}" r="4" fill="{TINTA}"/>'
    s += suelo(y, 300, 960)
    return s + par(W / 2, 565, "Tití (Callitrichidae), dibujado sin escala", "Marmoset (Callitrichidae), not drawn to scale", 22) + par(W / 2, 630, "Documental de Channel 4, 2012", "Channel 4 documentary, 2012", 19, ROJO)


def momias():
    x, base, e = 600, 610, 7.6
    h = 60 * e
    s = par(W / 2, 62, "De qué estaban hechos los muñecos, según el peritaje", "What the dolls were made of, according to the forensic report", 27)
    k = h / 100
    s += f'<g transform="translate({x} {base}) scale({k:.3f})">'
    s += f'<path d="M-9 -80 C-16 -92 -10 -101 0 -100 C10 -101 16 -92 9 -80 L4 -75 L-4 -75 Z" fill="{GRIS}"/><circle cx="-5" cy="-88" r="3" fill="{FONDO}"/><circle cx="5" cy="-88" r="3" fill="{FONDO}"/>'
    huesos = [(0, -75, 0, -38), (-13, -69, 13, -69), (-13, -69, -17, -50), (-17, -50, -14, -32), (13, -69, 17, -50), (17, -50, 14, -32), (-7, -38, 7, -38), (-6, -38, -8, -18), (-8, -18, -6, 0), (6, -38, 8, -18), (8, -18, 6, 0)]
    for a, b, c, d in huesos:
        s += f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{TINTA}" stroke-width="2.6" stroke-linecap="round"/>'
    for i in range(5):
        s += f'<path d="M-9 {-64+i*5} Q0 {-60+i*5} 9 {-64+i*5}" fill="none" stroke="{TINTA}" stroke-width="1.4"/>'
    s += f'<rect x="-5" y="-62" width="10" height="8" fill="{ROJO}"/><rect x="-5" y="-48" width="10" height="7" fill="{ROJO}"/></g>'
    s += cota(330, base - h, 330, base, "60 cm", -12) + suelo(base, 300, 900)
    for yy, es, en, xx in ((base - 90 * k, "Cráneo de mamífero", "Mammal skull", 10), (base - 58 * k, "Placas de metal", "Metal plates", 5), (base - 28 * k, "Huesos de ave y pegamento", "Bird bones and glue", 8)):
        s += linea(x + xx * k + 4, yy, 800, yy, TINTA, 1.5) + par(812, yy + 4, es, en, 23, ancla="start")
    return s


def nessiteras():
    s = par(W / 2, 62, "Lo que el equipo de Rines dedujo de las fotos, a escala", "What Rines' team inferred from the photos, to scale", 27)
    for i, (a, b, es, en, tx) in enumerate(((13.7, 18.3, "Largo del animal propuesto", "Length of the proposed animal", "13.7 a 18.3 m · 45–60 ft"), (5.5, 6.1, "Torso y cuello visibles, 1975", "Visible torso and neck, 1975", "5.5 a 6 m · 18–20 ft"), (1.2, 1.8, "Aleta, 1972", "Flipper, 1972", "1.2 a 1.8 m · 4–6 ft"))):
        y = 175 + i * 120
        e = 40
        s += f'<rect x="365" y="{y}" width="{a*e:.0f}" height="42" fill="{TINTA}"/><rect x="{365+a*e:.0f}" y="{y}" width="{(b-a)*e:.0f}" height="42" fill="{GRIS}"/>'
        s += par(347, y + 18, es, en, 19, ancla="end") + t(365 + (b * e + 14 if i else 14), y + 29, tx, 21, ROJO if i else FONDO, "start", 700)
    s += persona(395, 1.7 * 40, 610, GRIS, False) + par(435, 585, "Persona de 1.70 m", "Person, 5 ft 7 in", 20, ancla="start")
    r = 62
    s += f'<g transform="translate(930 520) rotate(-28)"><path d="M{-r*1.5} 0 L0 {-r} L{r*1.5} 0 L0 {r} Z" fill="none" stroke="{ROJO}" stroke-width="4"/></g>'
    return s + par(930, 628, "Forma de rombo que dio nombre a rhombopteryx", "The rhombus that gave rhombopteryx its name", 18)


def rastro(n, x0, y, paso, l, a, color=TINTA):
    return "".join(huella(x0 + i * paso, y + (-1) ** i * a * .8, l, a, color, girar=90, espejo=(-1) ** i) for i in range(n))


def plains():
    e, base = 9.6, 555
    s = par(W / 2, 70, "Las huellas de Plains, según las medidas de los vecinos", "The Plains tracks, from the neighbors' measurements", 27)
    s += huella(230, base - 21 * e, 42 * e, 22 * e, TINTA, 10 * e) + cota(100, base - 42 * e, 100, base, "42 cm", 14 - 26, tam=24)
    s += cota(230 - 11 * e, base - 42 * e - 12, 230 + 11 * e, base - 42 * e - 12, "22 cm", -8, tam=22) + cota(230 - 5 * e, base + 16, 230 + 5 * e, base + 16, "10 cm", 10, tam=20)
    s += huella(450, base - 13 * e, 26 * e, 9.6 * e, GRIS) + par(450, base + 32, "Pie humano de 26 cm", "26 cm human foot", 19)
    p = 1.5 * 104
    s += rastro(4, 620, 330, p, .42 * 104, .22 * 104) + cota(620, 250, 620 + p, 250, "1.5 m", tam=24)
    return s + par(620 + p * 1.5, 430, "Paso medio, según el pie de foto de 2003", "Average step, from the 2003 photo caption", 20)


def onza():
    e = 4.7
    s = par(W / 2, 58, "El felino de San Ignacio, con las medidas de la disección de 1986", "The San Ignacio cat, with the 1986 dissection measurements", 27)
    x, y = 160, 560
    s += felino(x, y, e) + suelo(y)
    s += cota(x, 150, x + 186 * e, 150, "186 cm", tam=24) + cota(x + 113 * e, 282, x + 186 * e, 282, "73 cm", tam=24)
    s += par(x + 113 * e, 200, "Cola, muy larga para su tamaño", "Tail, very long for its size", 20, ancla="start")
    return s + par(W / 2, 612, "Hembra de unos 27 kg; el ADN la identificó como puma en 1996", "Female of about 27 kg (60 lb); DNA identified it as a puma in 1996", 22)


def sykes():
    g = [("Osos", "Bears", 10), ("Caballos", "Horses", 4), ("Cánidos", "Canids", 4), ("Vacas", "Cows", 4), ("Mapaches", "Raccoons", 2), ("Serau", "Serow", 1), ("Tapir", "Tapir", 1), ("Oveja", "Sheep", 1), ("Puercoespín", "Porcupine", 1), ("Ciervo", "Deer", 1), ("Ser humano", "Human", 1)]
    assert sum(n for *_, n in g) == 30
    s = par(W / 2, 62, "De quién eran los 30 pelos que dieron ADN", "Whose were the 30 hairs that yielded DNA", 27)
    for i, (es, en, n) in enumerate(g):
        y = 150 + i * 47
        s += t(400, y + 8, es, 23, TINTA, "end", 700) + t(196, y + 8, en, 19, GRIS, "end", 400, 'font-style="italic"')
        for j in range(n):
            x = 445 + j * 56
            s += f'<path d="M{x} {y+17} C{x-10} {y} {x+22} {y-4} {x+8} {y-21}" fill="none" stroke="{ROJO if i == 0 else TINTA}" stroke-width="5" stroke-linecap="round"/>'
        s += t(445 + n * 56 + 4, y + 8, str(n), 23, GRIS, "start", 700)
    return s


def tecolutla():
    e = 200
    x, y = 80, 345
    L, a, z, pm, oc = 3.2 * e, 1.63 * e / 2, 1.955 * e / 2, .46 * e / 2, .68 * e / 2
    s = par(W / 2, 62, "El cráneo de Casitas visto desde arriba, con las medidas de Villa-Ramírez", "The Casitas skull from above, with Villa-Ramírez's measurements", 25)
    s += (f'<path d="M{x} {y-pm*.5} C{x+L*.4} {y-a*.55} {x+L*.75} {y-a*.8} {x+L} {y-a} L{x+L+30} {y-z} C{x+L+90} {y-z} {x+L+110} {y-z*.7} {x+L+110} {y-oc} L{x+L+135} {y-oc} L{x+L+135} {y+oc} '
          f'L{x+L+110} {y+oc} C{x+L+110} {y+z*.7} {x+L+90} {y+z} {x+L+30} {y+z} L{x+L} {y+a} C{x+L*.75} {y+a*.8} {x+L*.4} {y+a*.55} {x} {y+pm*.5} Z" fill="{GRIS}"/>')
    s += f'<path d="M{x+10} {y} C{x+L*.4} {y-pm} {x+L*.8} {y-pm} {x+L} {y-pm*.4} L{x+L} {y+pm*.4} C{x+L*.8} {y+pm} {x+L*.4} {y+pm} {x+10} {y} Z" fill="{TINTA}"/>'
    s += cota(x, 590, x + L, 590, "3.20 m", -10) + cota(x + L + 175, y - z, x + L + 175, y + z, "1.96 m", 10, tam=24)
    s += par(x, 155, "Región del hocico, exhibida como «el pico»", 'Rostrum, displayed as "the beak"', 22, ancla="start")
    return s + persona(1075, 1.7 * e, 590)


def terranova():
    e, cx, cy = 68, 470, 370
    s = par(W / 2, 62, "La masa de St. Bernard's vista desde arriba, a escala", "The St. Bernard's mass from above, to scale", 27)
    a, b = 5.6 * e / 2, 5 * e / 2
    pts = []
    for i in range(240):
        th = 2 * math.pi * i / 240
        r = 1 - (.1 * (1 - abs(math.cos((th) * 7.5 / 1.0))) if 0 < th < math.pi else .03 * (1 + math.sin(3 * th)))
        pts.append((cx + a * r * math.cos(th), cy + b * r * math.sin(th)))
    s += '<polygon points="' + " ".join(f"{p:.1f},{q:.1f}" for p, q in pts) + f'" fill="{CLARO}" stroke="{TINTA}" stroke-width="3"/>'
    for i in range(4, 118, 3):
        p, q = pts[i]
        dx, dy = p - cx, q - cy
        n = math.hypot(dx, dy)
        s += linea(p, q, p + dx / n * 15 + 3, q + dy / n * 15, GRIS, 2)
    s += cota(cx - a, 175, cx + a, 175, "5.6 m") + cota(cx - a - 40, cy - b, cx - a - 40, cy + b, "5.0 m", -12)
    s += par(cx, cy - 6, "Sin cabeza ni cola", "No head or tail", 23) + par(cx, 610, "Siete u ocho lóbulos y un fleco de tejido", "Seven or eight lobes and a fringe of tissue", 21)
    s += f'<g transform="translate(790 {cy}) rotate(90)">{forma(PERSONA, 0, 0, 1.7*e/100, relleno=GRIS)}</g>'
    return s + par(790 + 58, cy + 58, "Persona de 1.70 m", "Person, 5 ft 7 in", 20) + par(860, 225, "ADN de cachalote (99.6 %)", "Sperm whale DNA (99.6%)", 23, ROJO)


def ubate():
    s = par(W / 2, 62, "Las muertes de animales, de diciembre de 2015 a noviembre de 2016", "The animal deaths, December 2015 to November 2016", 27)
    x0, x1, y = 90, 1110, 345
    meses = "dic ene feb mar abr may jun jul ago sep oct nov".split()
    p = (x1 - x0) / 12
    s += linea(x0, y, x1, y, TINTA, 4)
    for i, m in enumerate(meses):
        s += linea(x0 + i * p, y - 8, x0 + i * p, y + 8) + t(x0 + (i + .5) * p, y + 32, m, 19, GRIS)
    s += linea(x1, y - 8, x1, y + 8)
    hitos = [(0.4, -75, "Primer ataque, Fúquene", "First attack, Fúquene", 0), (3.1, 75, "La CAR abre investigación", "CAR opens an inquiry", 1), (5.98, -160, "Más de 70 denuncias", "More than 70 reports", 1),
             (6.3, 75, "17 ovejas en Caldas (Boyacá)", "17 sheep in Caldas, Boyacá", 0), (8.1, -75, "Video de una jauría", "Video of a dog pack", 0), (11.55, 150, "2 ovejas en Chocontá", "2 sheep in Chocontá", 1)]
    for k, l, es, en, fin in hitos:
        x, yy = x0 + k * p, y + l
        s += linea(x, y, x, yy, ROJO, 2) + f'<circle cx="{x:.1f}" cy="{y}" r="9" fill="{ROJO}"/>'
        s += par(x + (6 if fin else -6), yy + (-34 if l < 0 else 24), es, en, 21, ancla="end" if fin else "start")
    return s + par(W / 2, 630, "Más de 200 animales muertos en total, según CONtexto Ganadero", "More than 200 animals dead in all, according to CONtexto Ganadero", 23)


def umatilla():
    e, base = 9.6, 540
    s = par(W / 2, 70, "Las huellas de Low Creek, según el memorando de 1982", "The Low Creek tracks, from the 1982 memorandum", 27)
    for x, a, es, en, m in ((170, 16.5, "Izquierda", "Left", 1), (400, 18, "Derecha", "Right", -1)):
        s += huella(x, base - 19 * e, 38 * e, a * e, TINTA, espejo=-m) + par(x, base + 32, es, en, 20) + cota(x - a * e / 2, base - 38 * e - 14, x + a * e / 2, base - 38 * e - 14, f"{a:g} cm", -8, tam=22)
    s += cota(285, base - 38 * e, 285, base, "", 0) + t(285, base + 26, "38 cm", 22, ROJO, "middle", 700)
    p = 1.2 * 118
    s += rastro(5, 590, 330, p, .38 * 118, .17 * 118) + cota(590, 250, 590 + p, 250, "1.2 m", tam=24)
    return s + par(590 + 2 * p, 430, "El paso no cambiaba con la pendiente", "The step did not change with the slope", 21) + par(590 + 2 * p, 490, "Fraude muy hábil, según el rastreador Hardin", "A very skilled hoax, according to tracker Hardin", 19, ROJO)


def zuiyo():
    e = 98
    x = 110
    s = par(W / 2, 62, "El cadáver con las medidas de Yano y un tiburón peregrino, a escala", "The carcass with Yano's measurements and a basking shark, to scale", 25)
    y = 270
    L = 10 * e
    c, q = 1.5 * e, 2 * e
    s += (f'<path d="M{x} {y-12} C{x+14} {y-26} {x+40} {y-22} {x+50} {y-14} L{x+50+c-20} {y-20} C{x+c+130} {y-72} {x+L-q-150} {y-70} {x+L-q} {y-20} L{x+L} {y-3} L{x+L} {y+3} L{x+L-q} {y+18} '
          f'C{x+L-q-120} {y+48} {x+c+150} {y+52} {x+50+c-20} {y+14} L{x+50} {y+8} C{x+34} {y+18} {x+8} {y+14} {x} {y-12} Z" fill="{GRIS}"/>')
    for xx in (x + c + 130, x + L - q - 110):
        s += f'<path d="M{xx} {y+28} L{xx+70} {y+26} L{xx+92} {y+100} Z" fill="{GRIS}"/>'
    s += cota(x, 160, x + L, 160, "10 m") + cota(x + 45, 225, x + 45 + c, 225, "1.5 m", -8, tam=21) + cota(x + L - q, 225, x + L, 225, "2 m", -8, tam=21)
    s += par(x + 5, 350, "Cadáver del Zuiyō Maru", "Zuiyō Maru carcass", 20, ancla="start")
    y = 475
    s += (f'<path d="M{x} {y-4} C{x+60} {y-34} {x+160} {y-62} {x+340} {y-66} L{x+430} {y-128} L{x+462} {y-62} C{x+640} {y-52} {x+760} {y-28} {x+870} {y-12} L{x+L} {y-104} L{x+930} {y+2} L{x+960} {y+56} L{x+866} {y+12} '
          f'C{x+720} {y+34} {x+560} {y+50} {x+420} {y+54} L{x+330} {y+116} L{x+290} {y+56} C{x+200} {y+56} {x+110} {y+48} {x+40} {y+24} C{x+70} {y+14} {x+30} {y+2} {x} {y-4} Z" fill="{TINTA}"/>')
    for i in range(5):
        s += f'<path d="M{x+168+i*18} {y-46} q-10 46 0 88" fill="none" stroke="{FONDO}" stroke-width="3"/>'
    s += f'<circle cx="{x+62}" cy="{y-20}" r="5" fill="{FONDO}"/>'
    s += par(x + 5, 640, "Tiburón peregrino, dibujado del mismo largo", "Basking shark, drawn at the same length", 20, ancla="start")
    s += persona(x + 660, 1.7 * e, 685, ROJO, False)
    return s + par(x + 705, 625, "Persona de 1.70 m", "Person, 5 ft 7 in", 19, ancla="start")


def cirujano():
    s = par(W / 2, 50, "Cuatro tamaños para el mismo cuello, a escala", "Four sizes for the same neck, to scale", 27)
    e, y = 172, 575
    s += suelo(y) + persona(140, 1.7 * e, y, GRIS, False) + par(140, y + 30, "Persona de 1.70 m", "Person, 5 ft 7 in", 18)
    cuello = "M-11 0 C-9 -30 -12 -62 -6 -82 C-3 -95 6 -101 16 -98 C25 -96 32 -91 33 -87 C27 -83 15 -86 9 -82 C4 -66 9 -30 13 0 Z"
    for x, m, es, en, tx in ((350, 0.9, "Wilson, 1934", "Wilson, 1934", "0.9 m · 3 ft"), (560, 0.7, "Campbell, 1984", "Campbell, 1984", "0.7 m · 2.3 ft"),
                             (790, 1.2, "LeBlond y Collins, 1987", "LeBlond and Collins, 1987", "1.2 m · 4 ft"), (1050, 0.3, "Modelo de Spurling", "Spurling's model", "0.3 m · 1 ft")):
        s += forma(cuello, x, y, m * e / 99, relleno=ROJO if m == 0.3 else TINTA) + par(x, y + 30, es, en, 18)
        s += t(x + 8, y - m * e - 14, tx, 22, ROJO, "middle", 700)
    s += cota(895, y - 0.6 * e, 895, y - 2.4 * e, "", 14)
    s += t(910, y - 2.4 * e + 8, "2.4 m · 8 ft", 18, ROJO, "start", 700) + t(910, y - 0.6 * e + 6, "0.6 m · 2 ft", 18, ROJO, "start", 700)
    s += par(910, y - 1.75 * e, "Margen del cálculo", "Range of the calculation", 17, ancla="start")
    return s


def champ():
    s = par(W / 2, 48, "Un mismo objeto, seis tamaños: ancho a la altura del agua, a escala", "One object, six sizes: width at the waterline, to scale", 26)
    e, x0 = 48, 330
    for i, (a, b, es, en, tx) in enumerate(((None, 17.2, "LeBlond, 1982: máximo", "LeBlond, 1982: maximum", "17.2 m · 56 ft"), (None, 4.8, "LeBlond, 1982: mínimo", "LeBlond, 1982: minimum", "4.8 m · 16 ft"),
                                            (4.6, 6.1, "Anthony Mansi", "Anthony Mansi", "4.6–6.1 m · 15–20 ft"), (3.7, 4.6, "Los Mansi, según Radford", "The Mansis, per Radford", "3.7–4.6 m · 12–15 ft"),
                                            (None, 2.1, "Radford, 2003", "Radford, 2003", "2.1 m · 7 ft"),
                                            (None, 1.3, "Raynor, 2015", "Raynor, 2015", "1.3 m · 4 ft"))):
        y = 105 + i * 76
        c = ROJO if i > 3 else TINTA
        s += par(x0 - 20, y + 16, es, en, 19, ancla="end") + f'<rect x="{x0}" y="{y}" width="{(a or b) * e:.1f}" height="34" fill="{c}"/>'
        if a:
            s += f'<rect x="{x0 + a * e:.1f}" y="{y}" width="{(b - a) * e:.1f}" height="34" fill="{GRIS}"/>'
        s += t(x0 + b * e - 14, y + 25, tx, 21, FONDO, "end", 700) if b > 10 else t(x0 + b * e + 14, y + 25, tx, 21, ROJO, "start", 700)
    y = 655
    s += suelo(y, x0, x0 + 17.2 * e) + persona(x0 + 40, 1.7 * e, y, GRIS, False) + par(x0 + 80, y - 40, "Persona de 1.70 m", "Person, 5 ft 7 in", 18, ancla="start")
    return s


def dinsdale():
    s = par(W / 2, 48, "¿Iba más rápido que un bote? Lo que midió cada análisis", "Was it faster than a boat? What each analysis measured", 27)
    e, x0 = 58, 500
    s += f'<rect x="{x0 + 6.5 * e:.1f}" y="112" width="{0.5 * e:.1f}" height="450" fill="{ROJO}" opacity="0.22"/>'
    for i, (v, es, en, tx, c) in enumerate(((10, "RAF, 1966: al alejarse de la cámara", "RAF, 1966: moving away from the camera", "10 mph · 16 km/h", TINTA),
                                            (7, "RAF, 1966: de lado, como mínimo", "RAF, 1966: crossing the view, at least", "7 mph · 11 km/h", TINTA),
                                            (6.6, "Raynor, 2013: de lado", "Raynor, 2013: crossing the view", "6.6 mph · 10.6 km/h", ROJO),
                                            (6.5, "RAF, 1966: el bote de comparación", "RAF, 1966: the comparison boat", "6.5 mph · 10.5 km/h", GRIS),
                                            (4.7, "Raynor, 2013: el bote de comparación", "Raynor, 2013: the comparison boat", "4.7 mph · 7.6 km/h", GRIS))):
        y = 130 + i * 88
        s += par(x0 - 20, y + 18, es, en, 20, ancla="end") + f'<rect x="{x0}" y="{y}" width="{v * e:.1f}" height="42" fill="{c}"/>'
        s += t(x0 + v * e - 14, y + 29, tx, 21, FONDO, "end", 700)
    s += par(x0 + 6.75 * e, 596, "Tope de un bote de 14 pies según la RAF: 6.5–7 mph", "Top speed of a 14-ft boat, per the RAF: 6.5–7 mph", 19, ROJO)
    return s


def huella3(x, y, largo, ancho, color=TINTA):
    """Huella de tres dedos sueltos, almohadilla ancha y talón separado, como el esquema de The State (15 ago 1988)."""
    def o(dx, dy, rx, ry, giro=0):
        cx, cy = x + dx * ancho, y + dy * largo
        return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx * ancho:.1f}" ry="{ry * largo:.1f}" fill="{color}" transform="rotate({giro} {cx:.1f} {cy:.1f})"/>'
    return o(-.33, -.31, .13, .13, -8) + o(0, -.37, .13, .13) + o(.33, -.31, .13, .13, 8) + o(0, -.02, .5, .165) + o(0, .36, .3, .14)


def lagarto():
    e, base, m = 10, 530, 175
    s = par(W / 2, 66, "Las cifras del Hombre Lagarto, a escala", "The Lizard Man's figures, to scale", 27)
    s += huella3(230, base - 17.8 * e, 35.6 * e, 17.8 * e) + cota(110, base - 35.6 * e, 110, base, "36 cm", 14 - 26, tam=24)
    s += cota(230 - 8.9 * e, base - 35.6 * e - 14, 230 + 8.9 * e, base - 35.6 * e - 14, "18 cm", -8, tam=22)
    s += par(200, base + 40, "Huella de tres dedos", "Three-toed track", 19) + t(200, base + 88, "Según The State, 1988 · After The State", 16, GRIS)
    s += huella(480, base - 13 * e, 26 * e, 9.6 * e, GRIS) + par(480, base + 40, "Pie humano de 26 cm", "26 cm human foot", 19)
    s += suelo(base, 640, W - 40) + persona(750, 1.7 * m, base, GRIS, False) + par(750, base + 40, "Persona de 1.70 m", "Person, 5 ft 7 in", 19)
    s += linea(660, base - 2.13 * m, W - 40, base - 2.13 * m, ROJO, 3, 'stroke-dasharray="12 8"') + cota(1030, base - 2.13 * m, 1030, base, "2.1 m", 14, tam=26)
    return s + par(1030, base + 40, "Estatura según Davis", "Height according to Davis", 19)


def lakeworth():
    m, base = 104, 335
    s = par(W / 2, 48, "Las cifras del monstruo del lago Worth, a escala", "The Lake Worth Monster's figures, to scale", 26)
    s += suelo(base, 60, 610) + persona(150, 1.7 * m, base, GRIS, False) + par(150, base + 26, "Persona de 1.70 m", "Person, 5 ft 7 in", 17)
    s += linea(80, base - 2.13 * m, 600, base - 2.13 * m, ROJO, 3, 'stroke-dasharray="12 8"') + cota(430, base - 2.13 * m, 430, base, "2.1 m", 14, tam=24)
    s += par(430, base + 26, "Estatura según Jack Harris", "Height according to Jack Harris", 17)
    s += cota(850, 250, 850 + .457 * m, 250, "46 cm", -14, tam=24) + par(877, base - 46, "Arañazo en el auto de John Reichert", "Scratch on John Reichert's car", 17)
    e, y, x0 = 6, 560, 190
    s += f'<path d="M60 {y - 9.1 * e:.1f} L{x0} {y - 9.1 * e:.1f} L{x0 + 4} {y} L{W - 60} {y}" fill="none" stroke="{TINTA}" stroke-width="3"/>'
    s += cota(x0 - 26, y - 9.1 * e, x0 - 26, y, "9 m", -12, GRIS, 20) + cota(x0, y - 9.1 * e - 26, x0 + 152.4 * e, y - 9.1 * e - 26, "152 m", -12, tam=26)
    s += persona(x0 + 152.4 * e, 1.7 * e, y, TINTA, False)
    s += par(x0 + 76 * e, y - 24, "Lo que voló la rueda según Harris", "How far the tire flew, according to Harris", 18)
    return s + par(W / 2, y + 40, "Barranco de unos 9 m según Rick Pratt; él cuenta que la rueda bajó rodando y recorrió menos",
                   "A cliff of about 30 ft, per Rick Pratt, who says the tire was rolled down and went less far", 17)


def enfield():
    m, base = 120, 340
    s = par(W / 2, 48, "Las cifras del monstruo de Enfield, a escala", "The Enfield Monster's figures, to scale", 26)
    s += suelo(base, 60, 1140) + persona(190, 1.7 * m, base, GRIS, False) + par(190, base + 28, "Persona de 1.70 m", "Person, 5 ft 7 in", 18)
    for x, h, tx, es, en in ((560, 1.37, "1.4 m · 4.5 ft", "Estatura mínima, según McDaniel", "Least height, per McDaniel"),
                             (930, 1.52, "1.5 m · 5 ft", "Estatura máxima, según McDaniel", "Greatest height, per McDaniel")):
        s += linea(x - 110, base - h * m, x + 110, base - h * m, ROJO, 3, 'stroke-dasharray="12 8"') + cota(x - 60, base - h * m, x - 60, base, tx, 14, tam=22)
        s += par(x, base + 28, es, en, 18)
    e, x0 = 26, 470
    s += par(W / 2, 440, "Distancia que cubrió en tres saltos, según cada crónica", "Distance covered in three jumps, according to each story", 22)
    for y, d, tx, es, en in ((495, 15.2, "15 m · 50 ft", "Associated Press, abril de 1973", "Associated Press, April 1973"),
                             (580, 22.9, "23 m · 75 ft", "Reading Eagle, agosto de 1973", "Reading Eagle, August 1973")):
        s += par(x0 - 20, y + 20, es, en, 19, ancla="end") + f'<rect x="{x0}" y="{y}" width="{d * e:.1f}" height="44" fill="{TINTA}"/>'
        s += t(x0 + d * e - 14, y + 30, tx, 21, FONDO, "end", 700)
    return s


def bigmuddy():
    m, base = 165, 530
    s = par(W / 2, 48, "Las cifras de los partes policiales de 1973, a escala", "Figures from the 1973 police reports, to scale", 26)
    s += suelo(base, 50, 640) + persona(125, 1.7 * m, base, GRIS, False) + par(125, base + 32, "Persona de 1.70 m", "Person, 5 ft 7 in", 17)
    for x, h, tx, es, en in ((330, 2.13, "2.1 m · 7 ft", "25 de junio", "June 25"), (520, 2.44, "2.4 m · 8 ft", "26 de junio, máximo", "June 26, maximum")):
        s += linea(x - 80, base - h * m, x + 80, base - h * m, ROJO, 3, 'stroke-dasharray="12 8"') + cota(x - 55, base - h * m, x - 55, base, tx, 12, tam=20)
        s += par(x, base + 32, es, en, 17)
    e = 9
    x, y = 800, 270
    s += f'<rect x="{x - 3.8 * e:.1f}" y="{y - 15.25 * e:.1f}" width="{7.6 * e:.1f}" height="{30.5 * e:.1f}" rx="{3.8 * e:.1f}" fill="{TINTA}"/>'
    s += cota(x - 58, y - 15.25 * e, x - 58, y + 15.25 * e, "30 cm", -10, tam=20) + cota(x - 3.8 * e, y + 15.25 * e + 20, x + 3.8 * e, y + 15.25 * e + 20, "8 cm", 6, tam=20)
    s += par(x, y + 15.25 * e + 76, "Marca más larga", "Longest mark", 17)
    s += huella(1020, y + 2.2 * e, 26 * e, 9.6 * e, GRIS) + par(1020, y + 15.25 * e + 76, "Pie de 26 cm", "26 cm human foot", 17)
    s += cota(790, 570, 790 + 1.83 * 165, 570, "1.8 m · 6 ft", -12, tam=20)
    return s + par(790 + 1.83 * 82, 602, "Mayor separación entre marcas (otra escala)", "Widest gap between marks (different scale)", 17)


def dover():
    m, base = 190, 430
    s = par(W / 2, 48, "El ser de Dover: estatura, horas y color de los ojos", "The Dover creature: height, times and eye color", 26)
    s += suelo(base, 60, 1140) + persona(170, 1.7 * m, base, GRIS, False) + par(170, base + 28, "Persona de 1.70 m", "Person, 5 ft 7 in", 18)
    for x, h, tx, es, en, c in ((440, 1.22, "1.2 m · 4 ft", "Según el Globe, 2006", "Per the Globe, 2006", TINTA), (700, 1.07, "1.1 m · 3.5 ft", "Según AP, 1977", "Per AP, 1977", TINTA),
                                (980, .69, "0.7 m · 27 in", "Búho nival, como máximo", "Snowy owl, at most", ROJO)):
        s += f'<rect x="{x - 45}" y="{base - h * m:.1f}" width="90" height="{h * m:.1f}" fill="{c}"/>' + t(x, base - h * m - 14, tx, 21, ROJO, "middle", 700) + par(x, base + 28, es, en, 18)
    y = 590
    s += linea(150, y, 1050, y, TINTA, 3)
    for x, es, en, o1, o2 in ((200, "21 de abril, 22:30", "April 21, 10:30 p.m.", "Ojos naranjas", "Orange eyes"), (600, "22 de abril, 0:30", "April 22, 12:30 a.m.", "Dos manchas claras", "Two lighter spots"),
                              (1000, "Medianoche del 22 al 23", "Midnight, April 22-23", "Ojos verdes", "Green eyes")):
        s += f'<circle cx="{x}" cy="{y}" r="10" fill="{ROJO}"/>' + par(x, y - 42, es, en, 18) + par(x, y + 40, o1, o2, 18)
    return s


def georgia():
    m, base = 125, 430
    s = par(W / 2, 48, "El Bigfoot de Georgia: lo anunciado y lo que dieron las pruebas", "The Georgia Bigfoot: the claim and what the tests showed", 26)
    s += suelo(base, 60, 530) + persona(140, 1.7 * m, base, GRIS, False) + par(140, base + 28, "Persona de 1.70 m", "Person, 5 ft 7 in", 18)
    s += f'<rect x="325" y="{base - 2.4 * m:.1f}" width="110" height="{2.4 * m:.1f}" fill="none" stroke="{TINTA}" stroke-width="3" stroke-dasharray="9 7"/>'
    s += t(380, base - 2.4 * m / 2 - 8, "227 kg", 24, ROJO, "middle", 700) + t(380, base - 2.4 * m / 2 + 20, "500 lb", 20, GRIS)
    s += cota(455, base, 455, base - 2.4 * m, "2.4 m", 14) + t(469, base - 1.2 * m + 34, "8 ft", 20, GRIS, "start") + par(380, base + 28, "Según el comunicado", "Per the press release", 18)
    s += par(860, 118, "Tres muestras de ADN", "Three DNA samples", 22)
    for x, a, es, en in ((655, "100 %", "Humano", "Human"), (860, "96 %", "Zarigüeya", "Opossum"), (1065, "—", "Sin resultado", "Inconclusive")):
        s += f'<rect x="{x - 90}" y="170" width="180" height="215" rx="10" fill="{CLARO}"/>' + t(x, 265, a, 44, ROJO, "middle", 700) + par(x, 325, es, en, 22)
    y = 590
    s += linea(130, y, 1070, y, TINTA, 3)
    for x, es, en, o1, o2 in ((170, "Julio de 2008", "July 2008", "Anuncio en YouTube", "YouTube claim"), (457, "15 de agosto", "August 15", "Ante la prensa", "Press conference"),
                              (743, "17 de agosto", "August 17", "Un pie de goma", "A rubber foot"), (1030, "20 de agosto", "August 20", "Lo admiten en TV", "Admitted on TV")):
        s += f'<circle cx="{x}" cy="{y}" r="10" fill="{ROJO}"/>' + par(x, y - 42, es, en, 18) + par(x, y + 40, o1, o2, 18)
    return s


def delhi():
    m, base = 125, 380
    s = par(W / 2, 48, "El hombre mono de Delhi: estaturas denunciadas y llamadas", "The Monkey Man of Delhi: reported heights and calls to police", 26)
    s += suelo(base, 60, 1140) + persona(170, 1.7 * m, base, GRIS, False) + par(170, base + 28, "Persona de 1.70 m", "Person, 5 ft 7 in", 18)
    for x, h, tx, es, en in ((440, 1.2, "1.2 m · 4 ft", "Lo más repetido", "Most often reported"), (700, 1.5, "1.5 m · 5 ft", "Un mono negro", "A black monkey"),
                             (980, 2.1, "Más de 2.1 m · over 7 ft", "Con luces verdes por ojos", "With green lights for eyes")):
        s += f'<rect x="{x - 40}" y="{base - h * m:.1f}" width="80" height="{h * m:.1f}" fill="{TINTA}"/>' + t(x, base - h * m - 12, tx, 21, ROJO, "middle", 700) + par(x, base + 28, es, en, 18)
    x0, y, a = 150, 520, 900
    f = a * 303 / 379
    s += par(W / 2, y - 48, "379 llamadas a la policía, según su informe", "379 calls to police, according to their report", 20)
    s += f'<rect x="{x0}" y="{y}" width="{f:.1f}" height="50" fill="{CLARO}" stroke="{TINTA}"/><rect x="{x0 + f:.1f}" y="{y}" width="{a - f:.1f}" height="50" fill="{ROJO}"/>'
    s += t(x0 + f / 2, y + 33, "303 falsas · 303 bogus", 21, TINTA, "middle", 700) + t(x0 + f + (a - f) / 2, y + 33, "76 más · 76 more", 17, FONDO, "middle", 700)
    return s + par(W / 2, y + 98, "Médicos forenses examinaron a 18 heridos; 14 tenían arañazos paralelos", "Forensic doctors examined 18 of the injured; 14 had parallel scratches", 18)


def loveland():
    m, base = 165, 390
    s = par(W / 2, 48, "El animal de Loveland: medidas y final, según el año", "The Loveland animal: size and fate, by year", 26)
    s += suelo(base, 60, 1140) + persona(150, 1.7 * m, base, GRIS, False) + par(150, base + 28, "Persona de 1.70 m", "Person, 5 ft 7 in", 18)
    for x, h, tx, es, en in ((370, .91, "0.9 m · 3 ft", "Shockey, 1972", "Shockey, 1972, at most"), (590, 1.22, "1.2 m · 4 ft", "Mathews, 1972", "Mathews, 1972, at most"), (810, 1.22, "1.2 m · 4 ft", "Relato posterior", "Shockey, later account")):
        s += f'<rect x="{x - 40}" y="{base - h * m:.1f}" width="80" height="{h * m:.1f}" fill="{TINTA}"/>' + t(x, base - h * m - 12, tx, 21, ROJO, "middle", 700) + par(x, base + 28, es, en, 18)
    l = 1.07 * m
    s += f'<rect x="{1035 - l / 2:.1f}" y="{base - 26}" width="{l:.1f}" height="26" fill="{ROJO}"/>' + t(1035, base - 38, "1.07 m · 3.5 ft", 21, ROJO, "middle", 700) + par(1035, base + 28, "Iguana, largo, 2016", "Length of the iguana, 2016", 18)
    y = 590
    s += par(W / 2, y - 90, "Qué pasó tras los disparos, según Mathews", "What happened after the shots, according to Mathews", 20) + linea(200, y, 1000, y, TINTA, 3)
    for x, a, es, en in ((200, "1972", "Falló, al parecer", "Apparently missed"), (600, "2001", "Herido, escapó", "Hit, but got away"), (1000, "2016", "Muerto, en su auto", "Dead, in his car")):
        s += f'<circle cx="{x}" cy="{y}" r="10" fill="{ROJO}"/>' + t(x, y - 20, a, 20, ROJO, "middle", 700) + par(x, y + 38, es, en, 18)
    return s


ESQUEMAS = {
    "georgia-bigfoot-2008": georgia, "hombre-mono-delhi-2001": delhi, "loveland-frogman-1972": loveland,
    "enfield-monstruo-1973": enfield, "big-muddy-murphysboro-1973": bigmuddy, "dover-demon-1977": dover,
    "lake-worth-monstruo-1969": lakeworth,
    "hombre-lagarto-scape-ore-1988": lagarto,
    "bluff-creek-huellas-1958": bluff58,
    "champ-mansi-1977": champ, "ness-dinsdale-1960": dinsdale,
    "arteaga-hombre-pajaro-2021": arteaga, "bluff-creek-patterson-gimlin-1967": bluff, "catalina-pez-remo-2013": catalina,
    "ciudad-juarez-pterodactilo-2026": juarez, "jenglot-2009": jenglot, "leon-nicaragua-chupacabras-2000": leon,
    "mapinguari-oren-1993": mapinguari, "metepec-ser-2007": metepec, "momias-lima-peritaje-2024": momias,
    "ness-foto-cirujano-1934": cirujano, "ness-nessiteras-1975": nessiteras, "plains-huellas-2003": plains, "sinaloa-onza-1986": onza,
    "sykes-pelos-anomalos-2014": sykes, "tecolutla-monstruo-casitas-1969": tecolutla, "terranova-globster-2001": terranova,
    "ubate-chupacabras-2015": ubate, "umatilla-huellas-1982": umatilla, "zuiyo-maru-1977": zuiyo,
}


def svg(cuerpo):
    pie = (f'<rect x="0" y="{H-56}" width="{W}" height="56" fill="{TINTA}"/>'
           + t(40, H - 21, "Ilustración hecha con código; no es un registro del suceso", 19, FONDO, "start", 700)
           + t(W - 40, H - 21, "Code-drawn illustration; not a record of the event", 19, CLARO, "end", 400, 'font-style="italic"'))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">'
            f'<rect width="{W}" height="{H}" fill="{FONDO}"/>{cuerpo}{pie}</svg>')


def main():
    ids = sys.argv[1:] or list(ESQUEMAS)
    with tempfile.TemporaryDirectory() as tmp:
        lista = []
        for i in ids:
            f = os.path.join(tmp, i + ".html")
            open(f, "w", encoding="utf8").write("<!doctype html><meta charset=utf8><style>body{margin:0}</style>" + svg(ESQUEMAS[i]()))
            lista.append([f, os.path.join(SALIDA, i + "-esquema.png")])
        js = ("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:%d,height:%d}});"
              "for(const[f,o]of %s){await p.goto('file://'+f);await p.screenshot({path:o})}await b.close()})()") % (W, H, json.dumps(lista))
        subprocess.run(["node", "-e", js], check=True)


if __name__ == "__main__":
    main()
