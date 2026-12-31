from clib import *
import sys
# autos sueltos para montar sobre foto: 'atras' = visto por detrás en la autopista; 'gales' = Hillman blanco de los 70 con enfermera
limpia()
if sys.argv[-1]=='atras':
    auto((0,0,0),180,.40,'familiar',1995)
    for s in(-1,1):luzbrillante((s*.66,-2.32,.72),.085,10,(1.5,.5,.8))
    for x in(-.35,.35):caja((x,-2.36,.74),(.02,.02,.02),.1)
    caja((0,-2.36,.62),(.52,.03,.12),.9);luz((50,0,-20),.5,.12);camara((-.4,-9,1.75),(0,0,.75),24);saca('/tmp/ref/c/auto_atras.png',700,500,28,False)
else:
    auto((0,0,0),166,.42,'sedan',1968,0);luz((55,0,30),.9,.16);camara((0,-11,2.6),(0,0,.7),26);saca('/tmp/ref/c/auto_gales.png',800,500,28,False)
