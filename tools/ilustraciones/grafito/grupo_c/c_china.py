from clib import *
import numpy as np
limpia();cielo_grad(.10,.025,1.)
suelo(120,160,((.08,3.),(.02,.4)),.16,(0,40,-.05),.9)
cerros(120,300,30,.07,6,-1);cerros(70,220,11,.05,13,-1)
def casa_sichuan(loc,rz,X=8.5,luzv=1):       # muros claros con entramado oscuro y techo de tejas de aleros anchos
    with nuevos() as n:
        Y,Z=5.2,3.0;caja((0,0,Z/2),(X,Y,Z),.62,.9)
        for x in np.linspace(-X/2,X/2,5):caja((x,-Y/2-.03,Z/2),(.16,.08,Z),.05,.8)
        for z in(1.0,2.1,Z-.1):caja((0,-Y/2-.03,z),(X,.07,.12),.05,.8)
        a=1.0;h=1.75;e=X/2+a
        for s in(-1,1):malla([(-e,s*(Y/2+a),Z-.25),(e,s*(Y/2+a),Z-.25),(e,0,Z+h),(-e,0,Z+h)],[(0,1,2,3)],.10,.8)
        for x in np.arange(-e,e+.01,.30):tubo([(x,-(Y/2+a)-.03,Z-.22,.055,.05),(x,-.0,Z+h+.03,.055,.05)],.19,.8,6,0)
        tubo([(-e-.15,0,Z+h+.28,.10,.10),(-e+.6,0,Z+h+.10,.11,.11),(e-.6,0,Z+h+.10,.11,.11),(e+.15,0,Z+h+.28,.10,.10)],.13,.8,8,1)
        malla([(-X/2,-Y/2,Z-.1),(-X/2,Y/2,Z-.1),(-X/2,0,Z+h-.1),(X/2,-Y/2,Z-.1),(X/2,Y/2,Z-.1),(X/2,0,Z+h-.1)],[(0,1,2),(3,5,4)],.6,.9,False)
        caja((-.2,-Y/2-.05,1.0),(1.1,.08,2.0),.06,.7)
        for x in(-2.7,2.4):
            o=caja((x,-Y/2-.05,1.55),(1.15,.08,.95),1,.5);o.data.materials.clear();o.data.materials.append(emisor(1.1) if luzv else mat(.05))
            for q in(-.28,0,.28):caja((x+q,-Y/2-.10,1.55),(.04,.04,.95),.05)
    grupo(n.o,loc,(0,0,rz))
casa_sichuan((-7.4,17,0),24);casa_sichuan((8.0,19,0),-28,8,1);casa_sichuan((1.5,33,.2),5,9,1);casa_sichuan((-13,33,.6),20,8,0)
R=[('male_casualsuit03','short02',ASI,[(1.0,.75),(0,.15)],{**SEN_},-1.55,8.0,176,1.,.5),('male_casualsuit05','short04',ASI,[(1.0,.35),(0,.25)],{**ARRIBA},-.45,8.7,186,1.,.65),('female_casualsuit02','ponytail01','middleage_asian_female',[(1.0,.65),(0,.12)],{**ARRIBA,'upperarm01.R':(0,-30,20)},.55,8.1,178,0.,.5),('male_worksuit01','short02',ASI,[(0,.5)],{**ARRIBA,'upperarm01.R':(0,34,72)},1.75,8.6,192,1.,.5)]
for w,pe,pi,z,P,x,y,rz,s,a in R:pon(w,pe,pi,z,P,(x,y,0),rz,dict(gender=s,age=a,asian=1.,caucasian=0.,african=0.,height=.45),'shoes01')
foco((-3,-1,6),(0,9,1),1100,46,1.);foco((0,-6,16),(0,19,2),5200,60,2.)
camara((.1,-1.4,1.7),(0,12,6.0),62);fin('china',1200,900,14)
