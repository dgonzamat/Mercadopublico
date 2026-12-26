"""Esquemas dibujados con código que abren la ficha de los casos principales.

Uso: python3 tools/ilustraciones/casos.py [id ...]   (necesita Node, Playwright y Pillow)
Escribe web/public/pursue/<id>-esquema.png (español) y <id>-esquema-en.png (inglés).
Cada cifra sale de la ficha y no se recrea la escena: ver CLAUDE.md, «Visuales y
documentos». Un idioma por imagen y letra de 34 px o más, para que se lea en un móvil.
"""
import json, math, os, subprocess, sys, tempfile

from PIL import Image

from esquemas import CLARO, GRIS, PERSONA, RAIZ, ROJO, SALIDA, TINTA, flecha, forma, linea, t

W, H, PIE = 1080, 810, 70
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
    e, x = 980 / 666, 50
    s = titulo("El objeto creció de un relato al otro", "The object grew from one account to the next")
    filas = ((170, 70.6, TINTA, "La noche del vuelo: como un 747 o mayor", "Night of the flight: a 747's size or larger", "71 m", "232 ft"),
             (365, 333, GRIS, "Para comparar: un portaaviones", "For comparison: an aircraft carrier", "333 m", "1,092 ft"),
             (560, 666, ROJO, "Enero de 1987: «dos veces» un portaaviones", "January 1987: “two times” an aircraft carrier", "unos 670 m", "about 2,200 ft"))
    for y, m, c, es, en, mm, ft in filas:
        s += nota(x, y, es, en, TINTA, "start", 36, 700)
        s += f'<rect x="{x}" y="{y+24}" width="{m*e:.1f}" height="62" fill="{c}"/>'
        dentro = m > 300
        s += t(x + m * e - 20 if dentro else x + m * e + 20, y + 68, L(mm, ft), 38, FONDO if dentro else c, "end" if dentro else "start", 700)
    return s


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
    # Acimut de salida de Venus calculado con su declinación (~-17°) y la latitud (-43°): ~113°.
    # La ficha sitúa la luz entre 40 y 60 grados más al norte.
    s = titulo("La luz no estaba donde saldría Venus", "The light was not where Venus would rise")
    ox, oy, R = 310, 440, 490
    P = lambda az, r: (ox + r * math.sin(math.radians(az)), oy - r * math.cos(math.radians(az)))
    a, b = P(53, R), P(73, R)
    s += f'<path d="M{ox} {oy} L{a[0]:.1f} {a[1]:.1f} A{R} {R} 0 0 1 {b[0]:.1f} {b[1]:.1f} Z" fill="{ROJO}" opacity="0.8"/>'
    v = P(113, R)
    s += linea(ox, oy, *v, TINTA, 5, 'stroke-dasharray="14 12"') + f'<circle cx="{v[0]:.1f}" cy="{v[1]:.1f}" r="17" fill="{TINTA}"/>'
    c, d = P(73, 235), P(113, 235)
    s += f'<path d="M{c[0]:.1f} {c[1]:.1f} A235 235 0 0 1 {d[0]:.1f} {d[1]:.1f}" fill="none" stroke="{TINTA}" stroke-width="4"/>'
    m = P(93, 255)
    s += t(m[0], m[1] + 12, L("40 a 60 grados", "40 to 60 degrees"), 36, TINTA, "start", 700)
    s += f'<g transform="translate({ox} {oy}) rotate(40)"><path d="M0 -62 C9 -52 9 -34 9 -20 L74 6 L74 20 L9 8 L7 40 L28 54 L28 64 L0 56 L-28 64 L-28 54 L-7 40 L-9 8 L-74 20 L-74 6 L-9 -20 C-9 -34 -9 -52 0 -62 Z" fill="{TINTA}"/></g>'
    s += nota(ox - 40, oy + 120, "El avión, hacia|Blenheim", "The aircraft, bound|for Blenheim", TINTA, "middle", 34)
    s += nota(1030, 175, "2:19|Luz filmada", "2:19 a.m.|Filmed light", ROJO, "end", 34, 700)
    s += nota(1030, 698, "Venus sale unos 50 minutos después", "Venus rises about 50 minutes later", TINTA, "end", 34, 700)
    s += flecha(110, 330, 110, 190) + t(110, 172, "N", 38, TINTA, "middle", 700)
    return s


def ilkley():
    s = titulo("La figura que describió el testigo, a escala", "The figure the witness described, to scale")
    e, y = 285, 655
    s += linea(50, y, 1030, y, TINTA, 3) + forma(PERSONA, 215, y, 1.7 * e / 107, relleno=GRIS)
    k = 1.2 * e / 100
    # Cabeza grande y brazos largos y delgados, como en su relato; sin rasgos, porque la foto no los muestra.
    s += (f'<g transform="translate(560 {y}) scale({k:.3f})" fill="{TINTA}" stroke="{TINTA}" stroke-linecap="round" stroke-linejoin="round">'
          '<ellipse cx="0" cy="-83" rx="16" ry="17" stroke="none"/><path d="M-8 -62 L8 -62 L6 -32 L-6 -32 Z" stroke-width="6"/>'
          '<path d="M-10 -61 L-19 -40 L-19 -14 M10 -61 L19 -40 L19 -14" fill="none" stroke-width="5"/>'
          '<path d="M-4 -30 L-6 -3 M4 -30 L6 -3" fill="none" stroke-width="7"/></g>')
    s += t(215, y - 1.7 * e - 22, L("1,70 m", "5 ft 7 in"), 38, GRIS, "middle", 700) + t(560, y - 1.2 * e - 22, L("1,2 m", "4 ft"), 40, ROJO, "middle", 700)
    s += nota(215, y + 48, "Una persona", "A person", GRIS) + nota(560, y + 48, "La figura", "The figure", TINTA)
    s += nota(700, 330, "Hay una sola foto,|muy borrosa", "There is one photo,|very blurred", TINTA, "start", 34, 700)
    s += nota(700, 450, "Kodak no vio trucaje;|los escépticos creen|que es un montaje", "Kodak saw no fakery;|skeptics think it|was staged", TINTA, "start", 34)
    return s


CASOS = {"jal1628-1986": jal, "coyne-1973": coyne, "kinross-incident-1953": kinross, "phoenix-lights-1997": phoenix,
         "kaikoura-1978": kaikoura, "ilkley-moor-1987": ilkley}


def svg(cid):
    num = json.load(open(os.path.join(RAIZ, "web", "data", "cases", cid + ".json"), encoding="utf8"))["num"]
    pie = (f'<rect x="0" y="{H-PIE}" width="{W}" height="{PIE}" fill="{TINTA}"/>'
           + t(50, H - 23, L(f"Caso nº {num}", f"Case No. {num}"), 32, FONDO, "start", 700)
           + t(W - 50, H - 23, L("Esquema hecho con código, no es un registro", "Code-drawn diagram, not a record of the event"), 30, CLARO, "end"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Liberation Sans, Arial, sans-serif">'
            f'<rect width="{W}" height="{H}" fill="{FONDO}"/>{CASOS[cid]()}{pie}</svg>')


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
