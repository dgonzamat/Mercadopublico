from clib import *
limpia();cielo_grad(.13,.03,1.)
suelo(120,160,((.03,3.),(.01,.3)),.16,(0,45,-.03),.7)
def bloque(x,y,X,Y,pis,rz,sem):
    R=random.Random(sem);H=pis*2.8
    with nuevos() as n:
        caja((0,0,H/2),(X,Y,H),.34,.9)
        nx=int(X/3.2)
        for p in range(pis):
            caja((0,-Y/2-.02,p*2.8+.35),(X,.12,.22),.5,.9)
            for k in range(nx):
                xx=-X/2+(k+.5)*X/nx;lit=R.random()<.07;o=caja((xx,-Y/2-.03,p*2.8+1.7),(1.7,.10,1.35),.03,.1)
                if lit:o.data.materials.clear();o.data.materials.append(emisor(1.6))
                if k%2:caja((xx,-Y/2-.6,p*2.8+.85),(2.3,1.1,.95),.46,.9)
    grupo(n.o,(x,y,0),(0,0,rz))
bloque(-15,40,34,11,7,6,1);bloque(21,46,26,11,10,-8,2);bloque(3,70,30,11,5,0,3)
for k in range(7):caja((-7+3.0*k,17.6,.0),(.10,5,.02),.75)
auto((-6.2,18,0),180,.30,'sedan',1975);auto((8.6,18.4,0),180,.22,'sedan',1972)
def farola(x,y):tubo([(x,y,0,.08,.08),(x,y,6,.05,.05),(x+.5,y,6.6,.045,.045),(x+1.3,y,6.7,.04,.04)],.3,.5,8,1);luzbrillante((x+1.4,y,6.62),.16,20,(1.7,1,.5),500)
farola(-9.5,21);farola(10.2,24)
auto((.6,11.6,0),62,.62,'familiar',1970)
bpy.context.view_layer.update()
niebla((.6,11.6,1.15),3.15,1.,1.1,1.,1.9)
R=random.Random(4)
for k in range(13):
    a=R.uniform(0,6.28);e=R.uniform(-.15,1.2);r=3.15;luzbrillante((.6+r*math.cos(a)*math.cos(e),11.6-abs(r*math.sin(a)*math.cos(e)),1.15+r*math.sin(e)),R.uniform(.07,.13),18)
punto((.6,7.9,2.2),420,1.4)
b,r,P=pon('male_casualsuit05','afro01','young_african_male',[(1.0,.75),(0,.22)],{**CORRE},(-2.3,5.9,0),148,dict(age=.45,african=1.,caucasian=0.,asian=0.))
pon('male_casualsuit03','short04',CAS,[(1.0,.6),(0,.5)],{**ARRIBA,'head':(0,0,0),'neck01':(0,0,0),'upperarm01.R':(-60,-20,0),'lowerarm01.R':(-20,0,0)},(3.1,6.0,0),205,dict(age=.45))
foco((-1,-2,5),(.4,7,1),1500,60,1.)
camara((.4,-1.6,1.75),(.35,12,2.35),50);fin('cergy',1200,840,16)
