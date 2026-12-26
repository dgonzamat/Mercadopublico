"""Esquemas dibujados con código que abren la ficha de los casos principales.

Uso: python3 tools/ilustraciones/casos.py [id ...]   (necesita Node, Playwright y Pillow)
Escribe web/public/pursue/<id>-esquema.png (español) y <id>-esquema-en.png (inglés).
Cada cifra sale de la ficha y no se recrea la escena: ver CLAUDE.md, «Visuales y
documentos». Un idioma por imagen y letra de 34 px o más, para que se lea en un móvil.
"""
import json, math, os, subprocess, sys, tempfile

from PIL import Image, ImageFont

from esquemas import CLARO, GRIS, PERSONA, RAIZ, ROJO, SALIDA, TINTA, flecha, forma, linea, t

W, H, PIE = 1080, 1010, 70
FILA = 725  # donde empieza la franja de datos; el dibujo va entre 100 y 700
FONDO = "#f2f3f1"  # el fondo del sitio (tailwind.config.ts, `bg`)
EN = False


def L(es, en):
    return en if EN else es


def titulo(es, en):
    return t(50, 72, L(es, en), 42, TINTA, "start", 700)


def nota(x, y, es, en, color=TINTA, ancla="middle", tam=34, peso=400):
    """Rótulo en el idioma de la imagen; «|» separa renglones."""
    return "".join(t(x, y + i * tam * 1.2, r, tam, color, ancla, peso) for i, r in enumerate(L(es, en).split("|")))


# ── Un esquema por caso ─────────────────────────────────────────────────────

def jal():
    # 747-200F: 70,6 m; portaaviones clase Nimitz: 333 m. Son referencias, no datos del caso.
    # Siluetas en metros, con la proa a la derecha y el origen en la popa.
    e, x = 980 / 666, 50
    avion = ("M1 -8 L-1 -19 L6 -19 L15 -9 L50 -9.5 C55 -13 62 -12.5 66 -9 C69 -7.5 70.6 -6 70.6 -5 C70 -3 66 -2.5 62 -2.5 L44 -2.5 "
             "L30 1.5 L25 1.5 L33 -2.5 L16 -3 Z")
    buque = ("M0 -20 L333 -20 L329 -15 L310 0 L12 0 L4 -9 Z M96 -20 L96 -33 L103 -33 L103 -43 L109 -43 L109 -58 L111 -58 L111 -43 L121 -43 L121 -33 L131 -33 L131 -20 Z")
    s = titulo("El objeto creció de un relato al otro", "The object grew from one account to the next")
    s += nota(x, 160, "La noche del vuelo: como un 747 o mayor", "Night of the flight: a 747's size or larger", TINTA, "start", 36, 700)
    s += forma(avion, x + 2, 232, e) + t(x + 71 * e + 25, 230, L("71 m", "232 ft"), 36, TINTA, "start", 700)
    s += nota(x, 325, "En enero de 1987: «dos veces» un portaaviones", "January 1987: “two times” an aircraft carrier", ROJO, "start", 36, 700)
    s += f'<rect x="{x}" y="355" width="{666*e:.1f}" height="150" fill="{ROJO}" opacity="0.13"/><rect x="{x}" y="355" width="{666*e:.1f}" height="150" fill="none" stroke="{ROJO}" stroke-width="4" stroke-dasharray="14 10"/>'
    s += forma(buque, x, 480, e) + forma(buque, x + 333 * e, 480, e)
    s += linea(x, 545, x + 666 * e, 545, ROJO, 4) + linea(x, 532, x, 558, ROJO, 4) + linea(x + 666 * e, 532, x + 666 * e, 558, ROJO, 4)
    s += t(W / 2, 600, L("unos 670 m", "about 2,200 ft"), 42, ROJO, "middle", 700)
    return s + nota(W / 2, 672, "Todo está dibujado a la misma escala", "Everything is drawn to the same scale", GRIS)


def coyne():
    s = titulo("El helicóptero bajaba y acabó subiendo", "The helicopter was descending, then it climbed")
    Y = lambda pies: 660 - (pies - 1500) * 0.205
    for p, m in ((1700, "520 m"), (2500, "760 m"), (3500, "1.070 m")):
        s += linea(200, Y(p), 1030, Y(p), CLARO, 2) + t(185, Y(p) + 12, L(m, f"{p:,} ft"), 34, GRIS, "end")
    pts = [(215, 2500), (370, 2500), (570, 1700), (640, 1700), (890, 3500)]
    s += '<polyline points="' + " ".join(f"{x},{Y(p):.1f}" for x, p in pts) + f'" fill="none" stroke="{TINTA}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>'
    s += linea(890, Y(3500), 975, Y(3800), TINTA, 6, 'stroke-dasharray="4 14" stroke-linecap="round"')
    s += f'<circle cx="605" cy="{Y(2500):.1f}" r="22" fill="{ROJO}"/>'
    s += nota(575, Y(2500) - 88, "La luz roja se detiene|encima un instante", "The red light pauses|overhead for a moment", ROJO, "middle", 34, 700)
    s += nota(385, Y(1700) + 62, "Coyne desciende para esquivarla", "Coyne descends to avoid it", TINTA, "middle", 34)
    s += nota(1030, Y(2300), "Sube con el|mando en lo|más bajo", "Climbs with|the lever at|its lowest", TINTA, "end", 34)
    s += nota(1030, Y(3800) - 26, "Según Zeidman, hasta 1.160 m", "Per Zeidman, up to 3,800 ft", GRIS, "end", 34)
    return s


def kinross():
    s = titulo("Lo que se vio en la pantalla del radar", "What the radar screen showed")
    r, y = 145, 300
    # El objetivo cruza de oeste a este; el caza se le acerca desde el sureste.
    for i, (es, en) in enumerate((("El caza se acerca|a un avión fuera|de su ruta", "The fighter nears|an aircraft off|its flight plan"),
                                  ("Los dos puntos|se funden en uno", "The two blips|merge into one"),
                                  ("Un punto sigue|su ruta; el caza no|vuelve a aparecer", "One blip flies on;|the fighter never|reappears"))):
        x = 190 + i * 350
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{TINTA}"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r*k}" fill="none" stroke="{GRIS}" stroke-width="1.5"/>' for k in (.33, .66))
        s += linea(x - r, y, x + r, y, GRIS, 1.5) + linea(x, y - r, x, y + r, GRIS, 1.5)
        px = x + (-70, 0, 85)[i]
        s += linea(x - 130, y - 30, px, y - 30, FONDO, 3, 'stroke-dasharray="6 8"')
        if i < 2:
            cx, cy = ((x + 62, y + 80), (x, y - 30))[i]
            s += linea(x + 75, y + 100, cx, cy, ROJO, 4, 'stroke-dasharray="6 8"')
        s += f'<circle cx="{px}" cy="{y-30}" r="13" fill="{FONDO}"/>'
        if i == 0:
            s += f'<circle cx="{x+62}" cy="{y+80}" r="13" fill="{ROJO}"/>'
        if i == 1:
            s += f'<circle cx="{px}" cy="{y-30}" r="20" fill="none" stroke="{ROJO}" stroke-width="7"/>'
        s += nota(x, y + r + 58, es, en, TINTA, "middle", 34)
    s += f'<circle cx="65" cy="690" r="13" fill="{ROJO}"/>' + nota(90, 702, "Caza F-89", "F-89 fighter", TINTA, "start", 34, 700)
    s += f'<circle cx="400" cy="690" r="12" fill="{FONDO}" stroke="{TINTA}" stroke-width="3"/>' + nota(425, 702, "Avión canadiense, según la USAF", "Canadian plane, per the USAF", TINTA, "start", 34, 700)
    return s


def phoenix():
    s = titulo("Una noche, dos sucesos distintos", "One night, two separate events")
    s += f'<rect x="50" y="120" width="475" height="380" fill="{TINTA}"/><rect x="555" y="120" width="475" height="380" fill="{TINTA}"/>'
    # Cinco luces en V, hacia el sur (abajo); el número sale del primer aviso a NUFORC.
    for x, y in ((287, 370), (222, 295), (352, 295), (157, 220), (417, 220)):
        s += f'<circle cx="{x}" cy="{y}" r="13" fill="{FONDO}"/>'
    s += flecha(287, 400, 287, 470, ROJO) + t(320, 455, L("sur", "south"), 34, FONDO, "start")
    for i, (x, y) in enumerate(((620, 250), (700, 240), (780, 246), (860, 262), (940, 285))):
        s += f'<path d="M{x-24} {y-52} a24 20 0 0 1 48 0 z" fill="{GRIS}"/>' + linea(x - 22, y - 52, x, y, GRIS, 2) + linea(x + 22, y - 52, x, y, GRIS, 2)
        s += f'<circle cx="{x}" cy="{y}" r="13" fill="{FONDO}"/>' + linea(x, y + 26, x, y + 85, GRIS, 3, 'stroke-dasharray="5 9"')
    s += f'<path d="M555 500 L555 455 L640 420 L730 462 L820 405 L910 450 L1030 415 L1030 500 Z" fill="{GRIS}"/>'
    for x, h, a, b in ((50, "20:00", "Luces en V que cruzan|de norte a sur|Sin explicación oficial", "V of lights crossing|from north to south|No official explanation"),
                       (555, "22:00", "Luces suspendidas|Bengalas de aviones|A-10 en un campo de tiro", "Hanging lights|Flares from A-10 aircraft|over a gunnery range")):
        s += t(x, 565, L(h, {"20:00": "8 p.m.", "22:00": "10 p.m."}[h]), 48, ROJO, "start", 700) + nota(x, 616, a, b, TINTA, "start", 34)
    return s


def kaikoura():
    # Mirando al este, con el norte a la izquierda. Horas y ángulo, de la ficha; las alturas son esquemáticas.
    s = titulo("Cuando filmaron la luz, Venus no había salido", "Venus had not risen when the light was filmed")
    h = 430
    s += f'<rect x="50" y="120" width="980" height="{h-120}" fill="{TINTA}"/><rect x="50" y="{h}" width="980" height="150" fill="{GRIS}"/>'
    s += f'<circle cx="300" cy="300" r="62" fill="{FONDO}" opacity="0.18"/><circle cx="300" cy="300" r="40" fill="{FONDO}" opacity="0.35"/><circle cx="300" cy="300" r="22" fill="{FONDO}"/>'
    s += nota(300, 178, "2:19, la luz filmada", "2:19 a.m., filmed light", FONDO, "middle", 36, 700)
    s += f'<circle cx="800" cy="530" r="17" fill="none" stroke="{FONDO}" stroke-width="4" stroke-dasharray="7 6"/>'
    s += flecha(800, 500, 800, 345, FONDO) + f'<circle cx="800" cy="322" r="15" fill="{FONDO}"/>'
    s += nota(800, 222, "Venus sale unos|50 minutos después", "Venus rises about|50 minutes later", FONDO, "middle", 36, 700)
    s += t(70, h + 45, L("Horizonte este", "Eastern horizon"), 34, FONDO, "start")
    s += linea(300, 625, 800, 625, ROJO, 4) + linea(300, 611, 300, 639, ROJO, 4) + linea(800, 611, 800, 639, ROJO, 4)
    return s + nota(550, 690, "Entre 40 y 60 grados de separación", "Between 40 and 60 degrees apart", ROJO, "middle", 38, 700)


def ilkley():
    s = titulo("La figura que describió el testigo, a escala", "The figure the witness described, to scale")
    e, y = 275, 640
    s += linea(50, y, 1030, y, TINTA, 3) + forma(PERSONA, 240, y, 1.7 * e / 107, relleno=GRIS)
    # Solo la altura, la cabeza y los brazos son del relato; sin rasgos, porque la foto no los muestra.
    d = ("M0 -100 C13 -100 17 -90 16 -82 C15 -73 9 -67 4 -65 L4 -61 C9 -60 12 -57 13 -51 C15 -42 17 -33 18 -22 C18.5 -18 14 -17 13.5 -21 C12 -31 10.5 -38 8.5 -45 "
         "C8 -37 8 -31 8.5 -24 C9 -16 8.5 -8 8 -2 C8 1 2.5 1 2.5 -2 C2.5 -10 1.5 -18 0 -25 C-1.5 -18 -2.5 -10 -2.5 -2 C-2.5 1 -8 1 -8 -2 C-8.5 -8 -9 -16 -8.5 -24 "
         "C-8 -31 -8 -37 -8.5 -45 C-10.5 -38 -12 -31 -13.5 -21 C-14 -17 -18.5 -18 -18 -22 C-17 -33 -15 -42 -13 -51 C-12 -57 -9 -60 -4 -61 L-4 -65 C-9 -67 -15 -73 -16 -82 C-17 -90 -13 -100 0 -100 Z")
    s += forma(d, 570, y, 1.2 * e / 100, relleno=TINTA)
    s += t(240, y - 1.7 * e - 14, L("1,70 m", "5 ft 7 in"), 38, GRIS, "middle", 700) + t(570, y - 1.2 * e - 18, L("1,2 m", "4 ft"), 40, ROJO, "middle", 700)
    for yy, x2, es, en in ((350, 632, "Cabeza grande", "Large head"), (445, 625, "Verde oscura", "Dark green"), (540, 640, "Brazos largos", "Long arms")):
        s += linea(x2, yy, 715, yy, ROJO, 3) + nota(730, yy + 12, es, en, TINTA, "start", 36)
    return s + nota(240, y + 46, "Una persona", "A person", GRIS) + nota(570, y + 46, "La figura", "The figure", TINTA)


# La estructura es la misma en todos: título, dibujo, franja con tres datos y pie con el
# número del caso. Cada caso elige uno de cinco tipos de dibujo y llena los tres datos.
TIPOS = {
    "recorrido": "por dónde se movió algo y a qué altura",
    "tamano": "cuánto medía, junto a algo conocido",
    "cielo": "dónde estaba la luz y qué astro o aeronave había cerca",
    "radar": "qué mostró la pantalla y en qué orden",
    "secuencia": "los pasos del suceso; vale para cualquier caso sin medidas",
}
CAMPOS = (("Testigos", "Witnesses"), ("Registro", "Record"), ("Explicación", "Explanation"))
CASOS = {
    "jal1628-1986": ("tamano", jal, ("Tres tripulantes de un carguero", "Three crew members of a cargo plane"),
                     ("Ecos de radar, solo a ratos", "Radar returns, on and off"), ("Radar: eco doble del 747, según la FAA", "Radar: double echo of the 747, per the FAA")),
    "coyne-1973": ("recorrido", coyne, ("Cuatro militares y vecinos en tierra", "Four soldiers and people on the ground"),
                   ("Informe del Ejército firmado por los cuatro", "Army report signed by all four"), ("Un meteoro, según el escéptico Klass", "A meteor, according to skeptic Klass")),
    "kinross-incident-1953": ("radar", kinross, ("Controladores de radar en tierra", "Radar controllers on the ground"),
                              ("Informe de accidente de la Fuerza Aérea", "Air Force accident report"), ("Probable caída del caza al lago", "The fighter probably crashed in the lake")),
    "phoenix-lights-1997": ("secuencia", phoenix, ("Miles de personas en Arizona", "Thousands of people across Arizona"),
                            ("Videos de aficionados; nada en el radar", "Amateur videos; nothing on radar"), ("Bengalas a las 22:00; antes, en disputa", "Flares at 10 p.m.; earlier lights disputed")),
    "kaikoura-1978": ("cielo", kaikoura, ("Tripulación y equipo de televisión", "Flight crew and a television team"),
                      ("Película en color y radar de a bordo", "Color film and onboard radar"), ("Venus, según el informe oficial", "Venus, according to the official report")),
    "ilkley-moor-1987": ("tamano", ilkley, ("Un ex policía, con seudónimo", "A former police officer, under a pseudonym"),
                         ("Una sola foto, muy borrosa", "A single, very blurred photo"), ("Un montaje, según los escépticos", "Staged, according to skeptics")),
}


def renglones(texto, ancho, tam):
    """Parte el texto en renglones que caben; falla si pasa de tres, para no salirse de la plantilla."""
    f = ImageFont.truetype("LiberationSans-Regular.ttf", tam)
    out = [""]
    for p in texto.split():
        if f.getlength(f"{out[-1]} {p}".strip()) <= ancho:
            out[-1] = f"{out[-1]} {p}".strip()
        else:
            out.append(p)
    if len(out) > 3:
        raise ValueError(f"más de tres renglones: {texto}")
    return "|".join(out)


def franja(datos):
    s = linea(50, FILA, W - 50, FILA, TINTA, 4)
    for i, (campo, dato) in enumerate(zip(CAMPOS, datos)):
        x = 50 + i * 337
        s += t(x, FILA + 48, L(*campo), 34, ROJO, "start", 700)
        s += "".join(t(x, FILA + 96 + n * 40, r, 34, TINTA, "start") for n, r in enumerate(renglones(L(*dato), 306, 34).split("|")))
    return s


def svg(cid):
    assert CASOS[cid][0] in TIPOS, cid
    num = json.load(open(os.path.join(RAIZ, "web", "data", "cases", cid + ".json"), encoding="utf8"))["num"]
    pie = (f'<rect x="0" y="{H-PIE}" width="{W}" height="{PIE}" fill="{TINTA}"/>'
           + t(50, H - 23, L(f"Caso nº {num}", f"Case No. {num}"), 32, FONDO, "start", 700)
           + t(W - 50, H - 23, L("Esquema hecho con código, no es un registro", "Code-drawn diagram, not a record of the event"), 30, CLARO, "end"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Liberation Sans, Arial, sans-serif">'
            f'<rect width="{W}" height="{H}" fill="{FONDO}"/>{CASOS[cid][1]()}{franja(CASOS[cid][2:])}{pie}</svg>')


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
        for _, o in lista:  # Paleta de 64 colores: ~25 KB por imagen en vez de ~70.
            Image.open(o).convert("RGB").quantize(64, dither=Image.Dither.NONE).save(o, optimize=True)


if __name__ == "__main__":
    main()
