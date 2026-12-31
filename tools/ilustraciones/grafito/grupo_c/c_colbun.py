from clib import *
limpia()     # camarógrafo con cámara de hombro/trípode, periodista con micrófono y dos personas más, de espaldas
def camtv(loc,rz):
    with nuevos() as n:
        caja((0,0,0),(.16,.42,.22),.06,.4,.02);tubo([(0,.2,.0,.06,.06),(0,.46,.0,.075,.075)],.03,.3,20,0);caja((0,-.05,.16),(.04,.26,.05),.05,.4,.01);caja((.11,-.12,.07),(.08,.12,.06),.05,.4,.01);tubo([(-.05,.1,.17,.015,.015),(-.05,.42,.19,.018,.018)],.05,.4,8,0)
        for k in range(3):a=math.radians(90+120*k);hilo((0,0,-.12),(.42*math.cos(a),.42*math.sin(a),-1.42),.018,.08,0,2)
    return grupo(n.o,loc,(0,0,rz))
camtv((-.95,.42,1.42),-10)
pon('male_casualsuit05','short01',CAS,[(1.0,.12),(0,.2)],{**BR,'upperarm01.R':(0,-14,46),'lowerarm01.R':(0,0,34),'neck01':(6,0,0),'head':(4,0,0),'spine03':(6,0,0)},(-.50,.0,0),200)
pon('male_elegantsuit01','short02',CAS,[(0,.35)],SEN_,(.55,.1,0),175);pon('male_casualsuit03','short04',CAS,[(1.0,.5),(0,.12)],ARRIBA,(1.45,.5,0),190);pon('male_casualsuit05','short04',ASI,[(1.0,.3),(0,.08)],ARRIBA,(-1.9,.4,0),165)
luz((62,0,190),1.2,.28);camara((0,-7.5,1.8),(-.15,0,.9),29);saca('/tmp/ref/c/col_gente.png',1200,700,28,False)
