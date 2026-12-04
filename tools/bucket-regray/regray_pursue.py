"""Recomprime en sitio los assets pesados de web/public/pursue (fase 1 del plan
de almacenamiento, 4 dic 2026, decisión del dueño).

Por qué existe: el sitio publicado ocupaba el 83 % del gigabyte de GitHub Pages
(E38) y crecía unos 50 MB por semana. Dos grupos pesaban sin necesidad:
- fotos de contexto (role «contexto») de hasta 3840 px: se llevan a 2000 px de
  lado mayor, JPEG q82. Las de role «prueba» o «documento» no se tocan: son el
  registro y alguien puede querer ampliarlas.
- PDF de documentos en blanco y negro guardados como JPEG en color: se pasan a
  gris con el mismo `regray` del bucket (115 ppp, 150 si el escaneo es de 600)
  solo si menos de 5 de cada 10.000 píxeles tienen color fuerte (max−min > 80).
  Una saturación media no basta: el círculo rojo que marca el objeto en
  dow-uap-pr20 y las tachaduras rojas de las MISREP ocupan poca superficie,
  pasaron ese filtro y se perdían en gris (4 dic 2026).

Cada PDF solo se reemplaza si conserva páginas y capa de texto carácter a
carácter y ahorra al menos un 10 %. Los originales siguen en la historia de git.

Uso, desde la raíz del repo:
    python3 tools/bucket-regray/regray_pursue.py --dry-run
    python3 tools/bucket-regray/regray_pursue.py
"""
import glob, io, json, os, shutil, sys, tempfile
import pymupdf
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from regray_bucket import regray, text_of  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "web")
PUB = os.path.join(ROOT, "public", "pursue")
DRY = "--dry-run" in sys.argv
MIN_BYTES = 800_000
PHOTO_MAX, PHOTO_Q = 2000, 82
HOT_DIFF, HOT_MAX = 80, 5 / 10_000


def roles_by_file():
    roles = {}

    def walk(o):
        if isinstance(o, dict):
            s = o.get("src") or o.get("url") or ""
            if isinstance(s, str) and "/pursue/" in s:
                roles.setdefault(os.path.basename(s), set()).add(o.get("role", "?"))
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    for f in glob.glob(os.path.join(ROOT, "data", "cases", "*.json")) + [
        os.path.join(ROOT, "data", "researchers.json")
    ]:
        walk(json.load(open(f)))
    return roles


def color_share(path):
    """Fracción de píxeles con color fuerte en las imágenes RGB; None si no hay
    ninguna imagen RGB (ya es gris o no tiene imágenes)."""
    doc = pymupdf.open(path)
    hot = tot = 0
    for page in doc:
        for im in page.get_images(full=True):
            pm = pymupdf.Pixmap(doc, im[0])
            if pm.n - pm.alpha < 3:
                continue
            s, c = pm.samples, pm.n
            for i in range(0, len(s) - c, c * 7):
                tot += 1
                if max(s[i:i + 3]) - min(s[i:i + 3]) > HOT_DIFF:
                    hot += 1
    return hot / tot if tot else None


def main():
    roles = roles_by_file()
    before = after = 0
    for f in sorted(os.listdir(PUB)):
        p = os.path.join(PUB, f)
        a = os.path.getsize(p)
        if a < MIN_BYTES:
            continue
        r = roles.get(f, set())
        low = f.lower()
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "out" + os.path.splitext(f)[1])
            if low.endswith((".jpg", ".jpeg")) and r == {"contexto"}:
                im = Image.open(p)
                if max(im.size) <= PHOTO_MAX:
                    continue
                im = im.convert("RGB")
                im.thumbnail((PHOTO_MAX, PHOTO_MAX), Image.LANCZOS)
                im.save(out, "JPEG", quality=PHOTO_Q, optimize=True)
                ok = os.path.getsize(out) < a * 0.9
            elif low.endswith(".pdf"):
                share = color_share(p)
                if share is None or share >= HOT_MAX:
                    continue
                regray(p, out, False)
                ok = (pymupdf.open(p).page_count == pymupdf.open(out).page_count
                      and text_of(p) == text_of(out)
                      and os.path.getsize(out) < a * 0.9)
            else:
                continue
            b = os.path.getsize(out)
            before += a
            after += b if ok else a
            if ok and not DRY:
                shutil.copyfile(out, p)
            print(f"{a/1e6:6.1f} → {b/1e6:6.1f} MB  {'ok' if ok else 'SIN CAMBIO':10} {f}", flush=True)
    print(f"\nTotal: {before/1e6:.1f} → {after/1e6:.1f} MB ({'simulación' if DRY else 'escrito'})")


if __name__ == "__main__":
    main()
