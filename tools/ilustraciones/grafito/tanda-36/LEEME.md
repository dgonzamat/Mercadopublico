# Recreaciones de la tanda de Europa (1 ene 2027)

Siete fichas: Seman, Andorra, Logoisk, Gornji Lajići, Luxemburgo, Karbinci y Xemxija.

1. `figuras.py` y `escenas.py` (Blender, con `../figura.py`; se importa como `t36_f`) dan las personas, el tejado, el patio y la aldea en PNG transparente.
2. `comp.py <escena>` monta todo sobre la foto libre del lugar; las fotos y sus licencias están en `fichas.json`. Las rutas son las del contenedor (`/tmp/t36`).
3. `SOMBRA=.25 python3 ../lapiz.py entrada.png salida.jpg` y `../publica.py <repo> <carpeta>`.

La figura de Karbinci se comparó con el video de Mentor Saiti, y la fila de fragmentos de Luxemburgo, con los dibujos de Sauval (*Ciel et Terre*, 1986); ninguno se reproduce.
