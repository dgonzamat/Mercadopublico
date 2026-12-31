"""Escenas de casos.py para críptidos: el ser o la escena que cuenta la ficha, sin cifras ni gráficos.

Ningún testigo menor de edad aparece dibujado; se muestra lo que dijo ver.
"""
from escenas_b import patrulla
from piezas import *  # noqa: F403 (solo siluetas y colores)

W = 1080


def pelaje(pts, c, largo=16, semilla=1):
    """Contorno cerrado con mechones: mancha peluda."""
    r = random.Random(semilla)
    out = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        n = max(1, int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5 / 13))
        d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5 or 1
        for k in range(n):
            a, b = x1 + (x2 - x1) * k / n, y1 + (y2 - y1) * k / n
            out.append((round(a, 1), round(b, 1)))
            m, q = k + .5, r.uniform(.5, 1) * largo
            out.append((round(x1 + (x2 - x1) * m / n + (y2 - y1) / d * q, 1), round(y1 + (y2 - y1) * m / n - (x2 - x1) / d * q, 1)))
    return poli(out, c)


def georgia():
    """El congelador abierto, el traje en el hielo y el pie de goma que asomó con las lámparas."""
    pelo, goma, hielo = "#4a3428", "#8d7a68", "#bfdbe4"

    def lampara(x, y, giro):
        return (linea(x, 0, x, y - 40, TINTA, 5) + f'<g transform="translate({x} {y}) rotate({giro})">' + poli([(-46, 10), (46, 10), (20, -42), (-20, -42)], ROJO) + elipse(0, 10, 46, 9, AMBAR) + "</g>")

    fondo = rect(0, 0, W, 600, "#c9c0ae") + rect(0, 500, W, 100, "#8b8478")
    luzc = poli([(294, 130), (386, 130), (560, 330), (180, 330)], AMBAR, 'opacity="0.28"') + poli([(694, 82), (786, 82), (900, 330), (580, 330)], AMBAR, 'opacity="0.28"')
    tapa = poli([(170, 322), (910, 322), (880, 176), (200, 176)], "#e4e6e2") + poli([(196, 306), (884, 306), (860, 192), (220, 192)], "#cdd1cd")
    # Bloque de hielo que sobresale del congelador, con la forma peluda dentro.
    bloque = poli([(208, 352), (222, 268), (300, 246), (520, 254), (700, 244), (846, 268), (872, 352)], hielo)
    cuerpo = pelaje([(262, 352), (270, 300), (318, 276), (372, 292), (420, 280), (540, 272), (640, 288), (700, 312), (716, 352)], pelo, 13, 4)
    cara = elipse(318, 312, 34, 30, "#6b5141") + elipse(307, 304, 4, 4, TINTA) + elipse(329, 304, 4, 4, TINTA) + curva("M305 324 H331", TINTA, 4)
    velo = poli([(208, 352), (222, 268), (300, 246), (520, 254), (700, 244), (846, 268), (872, 352)], hielo, 'opacity="0.22"') + curva("M250 290 L300 266", PAPEL, 5, 'opacity="0.8"') + curva("M470 276 L560 268", PAPEL, 5, 'opacity="0.8"')
    # El pie, fuera del hielo: liso, con costura en el tobillo.
    pie = (pelaje([(690, 352), (700, 292), (764, 286), (772, 352)], pelo, 11, 9)
           + f'<path d="M700 292 C702 262 700 236 706 214 C708 186 716 168 736 166 C768 164 782 182 780 208 C778 236 768 262 766 290 Z" fill="{goma}"/>'
           + "".join(elipse(x, y, rx, ry, goma) for x, y, rx, ry in ((713, 160, 13, 17), (734, 151, 10, 14), (752, 152, 9, 13), (768, 159, 8, 12), (781, 171, 7, 10)))
           + "".join(elipse(x, y, rx, 4, "#b9a794") for x, y, rx in ((713, 151, 7), (734, 143, 5), (752, 144, 5), (768, 151, 4)))
           + curva("M700 290 Q733 300 767 288", "#5f5145", 5, 'stroke-dasharray="10 8"'))
    caja = rect(180, 340, 720, 190, "#f2f3f1") + rect(170, 330, 740, 24, "#dfe2de") + rect(180, 500, 720, 30, "#cdd1cd") + rect(820, 400, 44, 16, GRIS) + rect(210, 530, 50, 16, TINTA) + rect(820, 530, 50, 16, TINTA)
    gotas = "".join(curva(f"M{x} 354 V{y}", hielo, 8) + punto(x, y + 5, 7, hielo) for x, y in ((330, 392), (470, 420), (610, 384), (742, 410)))
    return fondo + tapa + luzc + bloque + cuerpo + cara + velo + pie + caja + gotas + elipse(560, 562, 250, 15, hielo) + lampara(340, 120, 0) + lampara(740, 70, 0)


def dover():
    """El ser sobre el muro de piedra, en la luz de los faros."""
    r = random.Random(7)
    piel = "#d8a988"
    arboles = "".join(rect(x, 0, a, 440, "#151d28") for x, a in ((40, 34), (150, 22), (268, 40), (420, 24), (560, 34), (700, 22), (820, 42), (960, 28), (1040, 30)))
    ramas = "".join(curva(f"M{x} {y} q{s*50} -30 {s*95} -78", "#151d28", 9) for x, y, s in ((60, 190, 1), (165, 150, 1), (290, 170, -1), (430, 130, 1), (575, 160, -1), (712, 140, 1), (840, 180, -1), (975, 150, -1)))
    muro = "".join(f'<rect x="{x+r.randint(-8,8)}" y="{y}" width="{r.randint(62,84)}" height="38" rx="13" fill="{r.choice(("#77736b", "#8a857b", "#686560", "#959085"))}"/>' for f, y in enumerate((388, 424, 460)) for x in range(-40 + f % 2 * 38, 1100, 76))
    haces = poli([(1080, 470), (1080, 545), (0, 510), (0, 90)], AMBAR, 'opacity="0.24"')
    # Cuerpo pequeño a cuatro patas, miembros largos y finos, cabeza en forma de melón sin nariz ni boca.
    def miembro(d):
        return curva(d, piel, 15)
    ser_ = (miembro("M640 322 Q700 268 716 330 T738 392") + miembro("M628 326 Q668 300 672 344 T684 392") + miembro("M500 318 Q470 330 462 356 T438 390") + miembro("M514 326 Q522 352 510 370 T500 392")
            + "".join(curva(f"M{x} 391 l{d} 5", piel, 6) for x in (438, 500, 684, 738) for d in (-17, -9, 9))
            + f'<path d="M488 316 C500 282 560 280 610 290 C650 296 664 316 646 334 C610 350 520 350 488 316 Z" fill="{piel}"/>'
            + curva("M500 312 Q488 296 474 286", piel, 20)
            + f'<ellipse cx="436" cy="246" rx="82" ry="55" fill="{piel}" transform="rotate(-14 436 246)"/>'
            + luz(400, 254, 11, "#f07f1e") + luz(458, 242, 11, "#f07f1e"))
    camino = rect(0, 496, W, 104, "#20242a") + "".join(rect(x, 548, 70, 8, "#c9b26a") for x in range(20, 1080, 150))
    # Frente del auto, por la derecha; sin nadie a la vista.
    auto_ = f'<path d="M1080 408 C1010 410 968 436 948 482 L944 540 H1080 Z" fill="#40566b"/>' + rect(936, 520, 144, 18, CLARO, 'rx="8"') + luz(982, 486, 21, AMBAR) + punto(1050, 548, 32, "#0c1218")
    return estrellas(21) + arboles + ramas + rect(0, 380, W, 130, "#1a222b") + muro + haces + ser_ + camino + auto_


def loveland():
    """El animal escamoso entre la carretera y el río, en los faros."""
    piel, osc = "#5f7a45", "#3f5530"
    orilla = f'<path d="M0 352 C260 330 520 360 1080 336 V420 H0 Z" fill="#2c3a2e"/>'
    fondo = estrellas(22) + "".join(arbol(x, 318, h, "#141c26") for x, h in ((40, 150), (120, 190), (215, 140), (300, 175), (400, 150), (500, 195), (610, 150), (700, 180), (800, 145), (890, 190), (985, 155), (1060, 180)))
    rio = rect(0, 300, W, 70, MAR) + "".join(curva(f"M{x} {y} q18 -9 36 0", "#5d7c91", 4) for y, a in ((320, 0), (340, 55)) for x in range(20 + a, 1080, 118))
    camino = rect(0, 412, W, 188, "#2a2e34") + "".join(rect(x, 508, 90, 9, "#c9b26a") for x in range(30, 1080, 170))
    haz_ = poli([(330, 452), (330, 492), (1080, 556), (1080, 318)], AMBAR, 'opacity="0.26"')
    escamas = "".join(curva(f"M{x} {y} q8 9 16 0", osc, 3) for y, x0, x1 in ((392, 672, 800), (406, 654, 822), (420, 662, 818)) for x in range(x0, x1, 21))
    bicho = (curva("M660 424 L630 446 L640 470", osc, 20) + curva("M796 424 L826 444 L812 470", osc, 20)
             + f'<path d="M622 428 C616 396 664 372 726 372 C782 370 820 378 850 366 C872 346 916 342 944 360 C964 372 962 392 940 400 C908 410 872 410 846 424 C806 444 654 452 622 428 Z" fill="{piel}"/>'
             + "".join(poli([(x, y + 10), (x + 9, y - 11), (x + 18, y + 8)], osc) for x, y in ((668, 380), (692, 375), (716, 372), (740, 371), (764, 371), (788, 372), (812, 372)))
             + escamas + curva("M690 430 L664 454 L684 474", piel, 21) + curva("M828 420 L856 446 L846 474", piel, 21)
             + "".join(curva(f"M{x} 474 l{d} 7", piel, 7) for x in (684, 846) for d in (4, 16, 27))
             + punto(912, 366, 9, AMBAR) + punto(914, 366, 4, TINTA) + curva("M890 392 Q922 396 950 382", osc, 4)
             + curva("M956 386 L990 392 M990 392 L1008 384 M990 392 L1006 402", ROJO, 4))
    return fondo + rio + orilla + camino + haz_ + patrulla(190, 520, 300) + bicho


def delhi():
    """Gente dormida en las azoteas y la figura peluda que se denunciaba."""
    pelo = "#6a4a35"
    r = random.Random(5)
    lejos = "".join(rect(x, 330 - h, w, h + 40, "#2b3a4c") for x, w, h in ((0, 90, 60), (90, 120, 100), (210, 70, 50), (280, 130, 85), (410, 90, 120), (500, 120, 70), (620, 80, 105), (700, 140, 60), (840, 90, 115), (930, 150, 75)))
    ventanas = "".join(rect(r.randint(10, 1060), r.randint(275, 325), 9, 12, AMBAR, 'opacity="0.7"') for _ in range(13))
    tanque = rect(60, 268, 92, 74, "#1c2733", 'rx="8"') + rect(70, 340, 9, 40, "#1c2733") + rect(132, 340, 9, 40, "#1c2733")
    azotea = rect(0, 372, 700, 228, "#8a6a55") + rect(0, 362, 700, 18, "#a5806a") + rect(780, 442, 300, 158, "#75594a") + rect(780, 432, 300, 18, "#8f7060") + rect(700, 470, 80, 130, "#141b24")

    def cama(x, y, manta, w=230):
        return (rect(x, y, w, 12, "#4b3527") + "".join(rect(x + a, y, 10, 40, "#4b3527") for a in (4, w - 14))
                + elipse(x + 34, y - 10, 30, 12, PAPEL) + punto(x + 38, y - 24, 17, "#3a2a22")
                + f'<path d="M{x+56} {y} C{x+62} {y-38} {x+110} {y-40} {x+140} {y-30} C{x+175} {y-26} {x+205} {y-30} {x+w-4} {y} Z" fill="{manta}"/>')

    # Figura encorvada sobre el borde: brazos largos, sin rasgos inventados.
    mono = (pelaje([(868, 330), (876, 262), (916, 226), (962, 236), (986, 286), (984, 352), (960, 396), (890, 396)], pelo, 13, 3)
            + pelaje([(832, 236), (838, 196), (872, 178), (908, 190), (916, 232), (892, 258), (850, 258)], pelo, 9, 8)
            + pelaje([(872, 262), (908, 276), (868, 352), (850, 432), (824, 432), (838, 344)], pelo, 9, 6)
            + pelaje([(960, 270), (992, 290), (1010, 366), (1002, 432), (976, 432), (976, 366)], pelo, 9, 2)
            + pelaje([(888, 384), (926, 376), (930, 434), (872, 434)], pelo, 8, 5) + pelaje([(934, 380), (972, 384), (972, 434), (926, 434)], pelo, 8, 7)
            + punto(856, 214, 5, PAPEL) + punto(880, 213, 5, PAPEL))
    return estrellas(23) + lejos + ventanas + tanque + azotea + cama(60, 490, "#b4553f") + cama(330, 440, "#4f7f86") + cama(430, 540, "#c99a4a") + mono


CASOS_CRIPTO = {
    "georgia-bigfoot-2008": (CLARO, georgia, "Al derretirse el hielo asomó un pie de goma: era un disfraz", "As the ice melted, a rubber foot appeared: it was a costume"),
    "dover-demon-1977": (NOCHE, dover, "Un joven contó que vio este ser sobre un muro, unos seis segundos", "A teenager said he saw this creature on a wall for six seconds"),
    "loveland-frogman-1972": (NOCHE, loveland, "Dos policías vieron un animal con escamas; uno dijo que era una iguana", "Two officers saw a scaly animal; one later said it was an iguana"),
    "hombre-mono-delhi-2001": (NOCHE, delhi, "Cientos denunciaron a un ser como un mono; no se halló rastro", "Hundreds reported a monkey-like attacker; no trace was found"),
}
