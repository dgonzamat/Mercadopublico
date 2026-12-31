from clib import *;from pan import *
import numpy as np;limpia();hdri('autumn_field',.12,.07);sombra()
# objeto a unos 40 m: cúpula baja sobre tres apoyos, con hilera de luces
with nuevos() as n:
    torno([(0,2.3),(.7,2.22),(1.4,1.9),(1.9,1.4),(2.2,1.05),(3.6,.72),(4.1,.42),(4.1,.30),(3.4,-.05),(1.6,-.3),(0,-.34)],(0,0,1.1),.42,False,.3)
    for k in range(16):a=2*math.pi*k/16;luzbrillante((3.95*math.cos(a),3.95*math.sin(a),1.47),.15,16)
    for k in range(7):a=math.radians(200+23*k);luzbrillante((1.92*math.cos(a),1.92*math.sin(a),2.55),.13,12)
    luzbrillante((0,0,3.5),.22,20)
    for a in(270,30,150):a=math.radians(a);caja((2.6*math.cos(a),2.6*math.sin(a),.4),(.75,.75,.95),.2,.7,.05)
grupo(n.o,(-2.0,30,0))
punto((-2,25.0,1.2),420,1.);
for x,y in((-8.6,27.5),(-6.2,24.5),(2.6,24.0),(5.4,27)):luzbrillante((x,y,.22),.13,40,(1,1,1.5),260)
def helicoptero():        # tipo Bell 206, frente hacia -x
    with nuevos() as n:
        tubo([(-3.0,0,-.25,.05,.05),(-2.7,0,-.2,.45,.38),(-2.0,0,.0,.72,.72),(-1.0,0,.15,.76,.9),(.3,0,.15,.72,.88),(1.2,0,.35,.45,.5),(2.2,0,.5,.22,.24),(6.0,0,.72,.10,.12)],.10,.3,28,2)
        tubo([(-1.5,0,1.0,.3,.2),(-.6,0,1.2,.4,.3),(.6,0,1.1,.35,.25),(1.4,0,.8,.1,.1)],.10,.3,20,1);tubo([(-.4,0,1.2,.07,.07),(-.4,0,1.85,.06,.06)],.2,n=8,sub=0)
        ala((6.0,0,.6),(6.6,0,1.9),.8,.5,.1,.12,True)
        for a in(18,198):t=math.radians(a);tubo([(-.4,0,1.85,.12,.03),(-.4+5*math.cos(t),5*math.sin(t),1.8,.13,.02)],.12,n=8,sub=0)
        for s in(-1,1):
            tubo([(-2.6,s*.95,-1.35,.04,.04),(-2.2,s*.95,-1.55,.05,.05),(1.3,s*.95,-1.55,.05,.05)],.15,n=8,sub=0)
            for x in(-1.5,.5):tubo([(x,s*.4,-.6,.04,.04),(x,s*.95,-1.55,.04,.04)],.15,n=8,sub=0)
            tubo([(-2.35,s*.40,.05,.02,.02),(-1.9,s*.60,.42,.35,.02),(-1.3,s*.70,.45,.35,.02)],.6,.1,12,1) if 0 else None
            caja((-1.35,s*.70,.42),(1.0,.10,.62),.55,.1,.05);caja((-.1,s*.72,.42),(.85,.10,.62),.55,.1,.05)
    return n.o
grupo(helicoptero(),(5.6,33,11.2),(0,-6,-16),1.15);luzbrillante((2.0,31.6,10.4),.16,30);cono_luz((2.0,31.6,10.3),.15,(-1.7,29.6,.05),3.6,.30)
foco((4,16,14),(5.6,33,11.5),2600,30,1.)
# vecina junto a la cerca de su casa
pon('female_casualsuit01','bob01','middleage_caucasian_female',[(1.0,.8),(0,.3)],{**MIRA,'head':(-4,0,0),'neck01':(0,0,0)},(1.12,4.2,0),172,dict(gender=0.,height=.42),'shoes01')
for x in(-3.6,-1.3,1.0,3.3):caja((x,5.3,.55),(.12,.12,1.15),.55,.9)
for z in(.42,.92):caja((0,5.24,z),(9.5,.05,.13),.55,.9)
foco((3.5,-1,3.4),(1.2,5,.9),420,60,.8)
cam(1.55,48,7);junta('/tmp/ref/c/carp',1200,820,16,lambda A:A*np.linspace(.10,.34,A.shape[0])[:,None]**1.0*1.1)
