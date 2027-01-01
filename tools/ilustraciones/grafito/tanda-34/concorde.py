from base import *
from base import _cab
limpia()
# tecnico de espaldas, con una camara de 35 mm a la altura del ojo, junto a la ventanilla
P0={**BR,'neck01':(4,0,0),'head':(6,0,0),'spine03':(6,0,0)}
b,r,P=pon('male_casualsuit05','short04',CAS,[(0,.62)],P0,(.47,1.75,0),207)
d=Vector((-.454,.891,0));c=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2+d*.135+Vector((0,0,-.01));G=(0,0,27)
caja(c,(.150,.055,.095),.10,.4,.008,G);caja(c+Vector((0,0,.058)),(.05,.05,.03),.5,.3,.008,G)
t=torno([(.0,.0),(.033,.0),(.035,.07),(.031,.075),(0,.07)],c,.06,False,.3);t.rotation_euler=(math.radians(-90),0,math.radians(27))
l=Vector((.891,.454,0))
alcanza(r,'R',c+l*.115+Vector((0,0,-.05))-d*.03,(.7,-.1,-1),38);alcanza(r,'L',c-l*.115+Vector((0,0,-.05))-d*.03,(-.7,-.1,-1),38)
punto((1.5,-.4,2.5),22,.4);punto((-.9,1.7,1.8),5,.15);luz((60,0,0),.0,.10);cam(1.62,50,.52,1200,800);saca(O+'concorde.png',1200,800,64)
