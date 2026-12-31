from fot import *;from figura import *
import random;R=random.Random(3)
limpia();F=lee('kuw',1200,820*0+800,(.05,0,.80,1));cam(1.7,50,.62,1200,800);luz((60,0,160),.10,.07)
s=suelo(260,520,((.35,9.),(.10,1.1)),.42,(0,131,-.16));mancha(s,.28,.5,.6)
O=(1.6,26,0)                                # cilindro con gran cúpula, posado
torno([(0,6.2),(0.415,6.176),(0.823,6.104),(1.217,5.986),(1.590,5.823),(1.937,5.619),(2.250,5.376),(2.526,5.099),(2.760,4.793),(2.946,4.462),(3.083,4.112),(3.168,3.750),(3.200,3.381),(3.75,3.3),(3.8,3.1),(3.8,.9),(3.6,.6),(0,.6)],O,.7,True,.25)
torno([(3.84,3.2),(3.95,3.1),(3.84,3.0)],O,.2);torno([(3.84,1.2),(3.95,1.1),(3.84,1.0)],O,.2)
for k in range(6):a=k*math.pi/3+.3;tubo([(O[0]+3*math.cos(a),O[1]+3*math.sin(a),.8,.14,.14),(O[0]+3.5*math.cos(a),O[1]+3.5*math.sin(a),-.1,.12,.12)],.2,n=8,sub=0);
for k in range(9):a=-math.pi/2+(k-4)*.33;o=caja((O[0]+3.8*math.cos(a),O[1]+3.8*math.sin(a),2.2),(.55,.10,.42),.9,.2,.05,(0,0,math.degrees(a)+90));emite(o,3)
luzbrillante((O[0],O[1],6.35),.22,20)
def casco(r):h=r.matrix_world@r.pose.bones['head'].tail;torno([(0,.07),(.09,.055),(.135,-.01),(.145,-.07),(.18,-.085),(.145,-.095)],(h.x,h.y+.0,h.z-.02),.8)
for x,y,rz,pz,g in((-2.6,8.2,168,{**MIRA},.45),(-1.75,8.9,186,{**BR,'upperarm01.R':(-78,-8,0),'lowerarm01.R':(-6,0,0),'upperleg01.L':(-6,7,0),'upperleg01.R':(4,-6,0)},.3),(-4.6,11.5,176,{**CADERA},.55)):
    b,r,Q=pon('male_worksuit01','short02',R.choice([ASI,CAS]),[(0,g)],pz,(x,y,-.05),rz);casco(r)
foco((O[0]-1,O[1]-7,4.5),700,1.5);foco((-3,3.5,3.4),30,.6);foco((O[0]-5.5,O[1]-2,2.5),160,1)
for o in bpy.data.objects:
    if o.type=='LIGHT':o.visible_glossy=False
y,x=np.mgrid[0:800,0:1200];H=int(.62*800);k=int(.885*800)                 # horizonte de la foto en el horizonte de la escena
B=np.full((800,1200),.2);n=H+6;B[:n]=nd.zoom(F[:k],(n/k,1),order=1)[:n]
f=B[:n];cie=nd.gaussian_filter(f,14);det=f-cie;yy=y[:n]
lum=.15+.20*np.clip(yy/H,0,1)**2;B[:n]=np.clip(lum+(cie-cie.mean())*.18+np.minimum(det,0)*.9+np.maximum(det,0)*.5,0,1)
xo,yo=P(O[0],O[1],3.2);g=np.exp(-(((x-xo)/330)**2+((y-yo)/210)**2));B+=.40*g*(y<n)
def fr(Q,a):
    p=P(O[0],O[1],6.35);Q=halo(Q,*p,70,1.,.12)
    for i in(170,330,905,1010,1090,1150):Q=halo(Q,i,H-14-(i%7)*3,16,.8,.12)
    return Q
junta('kuwait',B,fr)
