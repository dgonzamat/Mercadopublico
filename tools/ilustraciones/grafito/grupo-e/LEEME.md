# Grafitos del grupo E

Cada recreación sale de tres capas: un fondo (foto libre de Commons o panorama CC0 de Poly Haven), un render con transparencia de Blender (`<ficha>_f.py`, con las ayudas de `be.py`) y recortes de fotos libres de aviones o autos. `j1.py` y `j2.py` las juntan con las funciones de `ce.py`, y `lz.py` pasa el tono a grafito.

- `python3 quarouble_f.py` → render; `python3 j1.py quarouble` → tono; `python3 lz.py quarouble.png quarouble.jpg` → grafito; `python3 publica.py <repo> <carpeta con fichas.json>` → WebP y ficha.
- Las rutas apuntan a `/tmp/ref/`: `bl/` es la biblioteca compartida (`figura.py`, `pan.py`), `cg/` guarda las fotos de base y sus recortes con `rembg` (`-r.png`).
- `limpio()` borra rótulos y matrículas de los recortes; hay que comprobarlo mirando el resultado.
