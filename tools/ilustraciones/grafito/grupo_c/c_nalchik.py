from clib import *
limpia();cielo_grad(.17,.035,1.)
suelo(200,260,((.02,3.),(.006,.3)),.15,(0,70,-.03),.6);malla([(-6,-8,.02),(6,-8,.02),(6,170,.02),(-6,170,.02)],[(0,1,2,3)],.09,.45)
for y in range(4,120,7):caja((0,y,.03),(.18,2.6,.02),.7)
def bloque(x,y,X,Y,pis,rz,sem,g=.32):
    R=random.Random(sem);H=pis*2.8
    with nuevos() as n:
        caja((0,0,H/2),(X,Y,H),g,.9);nx=int(X/3.2)
        for p in range(pis):
            for k in range(nx):
                xx=-X/2+(k+.5)*X/nx;lit=R.random()<.30;o=caja((xx,-Y/2-.03,p*2.8+1.6),(1.6,.10,1.35),.03,.1)
                if lit:o.data.materials.clear();o.data.materials.append(emisor(1.3))
                if k%3==1:caja((xx,-Y/2-.55,p*2.8+.85),(2.4,1.0,.95),g*1.3,.9)
    grupo(n.o,(x,y,0),(0,0,rz))
for k,(y,s) in enumerate(((16,1),(44,2),(74,3))):bloque(-14,y+9,25,10,5,90,s);bloque(14.5,y+6,25,10,5,-90,s+7)
bloque(-4,118,40,10,5,0,20)
cerros(320,700,62,.05,9,-3)
for y in(20,38,60):
    for s in(-1,1):tubo([(s*6.6,y,0,.08,.08),(s*6.6,y,7,.05,.05),(s*5.4,y,7.6,.04,.04)],.3,n=8,sub=1);luzbrillante((s*5.2,y,7.5),.15,14,(1.6,1,.5),160)
# objeto alargado: 150 x 40 m, unas ocho ventanas que se achican hacia la cola, dos focos en la proa inclinada
with nuevos() as n:
    tubo([(-9.6,0,-.9,.10,.10),(-9.2,0,-.75,1.0,.7),(-8,0,-.35,1.7,1.25),(-5.5,0,.0,2.0,1.6),(-1,0,.1,2.0,1.6),(4,0,.15,1.6,1.3),(8,0,.2,1.05,.85),(10.4,0,.2,.55,.45),(11,0,.2,.1,.1)],.42,.35,48,2)
    x=-6.6
    for k in range(8):
        a=1.45-.13*k;r=2.0 if x<1 else 2.0-.105*(x-1)
        o=caja((x,-r*.985,.22),(a,.24,a*.72),1,.2,.05);o.data.materials.clear();o.data.materials.append(emisor(2.2));x+=a*1.55
    for q in(-.55,.55):luzbrillante((-9.3,q,-.9),.26,30)
n.o[0].data.materials.clear();n.o[0].data.materials.append(emisor(.30));punto((0,38,13),5000,2.)
grupo(n.o,(1.0,46,20.5),(0,-3,8),1.0)
b=Vector((-8.2,44.9,19.2));cono_luz(b,.25,(-15,38,.5),4.2,.30);cono_luz(b+Vector((.2,-.6,0)),.25,(-6.5,33,.1),4.2,.30)
niebla((13.6,47.8,21),(3.4,1.1,1.1),.55,1.,1.,1.8)
R=[('male_casualsuit03','short02',CAS,[(1.0,.4),(0,.12)],{**SEN_},-1.7,6.2,172,1.),('female_casualsuit02','bob01','middleage_caucasian_female',[(1.0,.7),(0,.22)],{**ARRIBA},-.6,7.0,184,0.),('male_worksuit01','short04',CAS,[(0,.35)],{**ARRIBA},1.4,6.4,190,1.),('male_casualsuit05','short02',CAS,[(1.0,.6),(0,.2)],{**ARRIBA,'upperarm01.R':(0,34,72)},2.6,8.4,196,1.)]
for w,pe,pi,z,P,x,y,rz,s in R:pon(w,pe,pi,z,P,(x,y,0),rz,dict(gender=s),'shoes01')
foco((-1,-3,6),(0,8,1),900,46,1.);foco((-10,8,2),(2,46,25),14000,34,2.)
camara((.3,-1.6,1.75),(.2,20,6.6),60);fin('nalchik',1200,860,12)
