import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from figura import *
import numpy as np,random;random.seed(4)
limpia()
# nieve con huellas: relieve en una malla fina
n=900;tx,ty=5.0,9.0;xs=np.linspace(-tx/2,tx/2,int(n*1.0));ys=np.linspace(-1.2,ty-1.2,int(n*1.5));X,Y=np.meshgrid(xs,ys);rng=np.random.default_rng(1)
from scipy import ndimage as nd
def r(s):a=nd.gaussian_filter(rng.normal(size=X.shape),s);return a/a.std()
Z=.012*r(60)+.004*r(12)+.0012*r(1.5)
def huella(cx,cy,ang,izq,esc=1.):
    global Z
    c,s=np.cos(ang),np.sin(ang);u=((X-cx)*c+(Y-cy)*s)/esc;v=(-(X-cx)*s+(Y-cy)*c)/esc;u=u*(1 if izq else -1)     # v: hacia los dedos; 42 x 22 cm
    e=lambda a,b,ra,rb:np.sqrt(((u-a)/ra)**2+((v-b)/rb)**2)-1
    d=np.minimum(e(0,-.14,.055,.075),np.minimum(e(.012,-.02,.066,.13),e(.004,.085,.100,.075)))
    for a,b,ra,rb in((-.078,.182,.030,.036),(-.030,.196,.021,.030),(.012,.190,.019,.028),(.050,.176,.018,.026),(.084,.152,.017,.024)):d=np.minimum(d,e(a,b,ra,rb))
    d=nd.gaussian_filter(d,1.0);Z+= -.052*np.clip(.5-d*2.2,0,1)+.014*np.exp(-((d-.28)/.16)**2)
for i in range(9):huella(-.17 if i%2 else .20,-.10+i*.92,(.10 if i%2 else -.10)+.02*i,i%2==0)
vs=np.c_[X.ravel(),Y.ravel(),Z.ravel()];h,w=X.shape;I=np.arange(h*w).reshape(h,w);F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
me=bpy.data.meshes.new('n');me.from_pydata(vs.tolist(),[],F.tolist());o=bpy.data.objects.new('n',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.86,.6));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
suelo(70,200,((.10,5.),),.86,(0,30,-.045))
# taller de tablas y bosque de coníferas al fondo
t=caja((3.6,10.5,1.4),(4.4,4.5,2.9),.2);tablas(t,.22,2.9,.22);t.rotation_euler=(0,0,0)
for k in(-1,1):caja((3.6+k*1.25,10.5,3.35),(2.75,5.1,.12),.85,.8,0,(0,k*26,0))
def pino(x,y,H):
    tubo([(x,y,0,.13,.13),(x,y,H*.5,.09,.09),(x,y,H,.02,.02)],.05,n=8,sub=1)
    for i in range(26):
        z=H*(.10+.88*i/26);R=(1-i/26)*H*.20+.10
        for k in range(9):
            a=random.random()*6.28;ob=tubo([(x,y,z,.05,.03),(x+R*.6*math.cos(a),y+R*.6*math.sin(a),z-R*.16,.22*R+.05,.045),(x+R*math.cos(a),y+R*math.sin(a),z-R*.42,.03,.02)],random.uniform(.03,.09),n=6,sub=0)
for x,y,H in((-6,13,8),(-4.2,15,9.5),(-2.4,14,8),(-.9,16.5,10),(.7,15.5,9),(-7.8,16,10),(6.8,17,10),(8.8,15,9),(-3.2,18.5,11),(2.4,19,11),(4.6,18.5,11),(-5.4,19,11)):pino(x,y,H)
# el pie de quien fotografía junto a la huella
b,rr,P=pon('male_casualsuit03','short01','middleage_caucasian_female',[(0,.10)],{**BR,'upperleg01.L':(-4,3,0),'upperleg01.R':(6,-2,0)},(.60,.12,-.03),180,dict(gender=0.,height=.4),'shoes01')
luz((66,0,58),2.7,.30);camara((-.10,-1.0,1.25),(.10,.75,.0),66);saca('plains.png',1200,900,48,True)
