from fot import *;from figura import *
from ut import fbm,halo as ha
import numpy as np,random;R=random.Random(4)
limpia();cam(1.45,50,.42,1200,820);luz((55,0,-35),.35,.14);s=suelo(70,420,((.10,3.),(.07,.5)),.34,(0,33,-.05));mancha(s,.18,.42,1.5)
def poste(x,y,ix=0,iy=0,H=2.1):o=caja((0,0,0),(.12,.12,H),.55,.9,.01);o.rotation_euler=(math.radians(iy),math.radians(ix),0);o.location=(x+math.sin(math.radians(ix))*H/2,y-math.sin(math.radians(iy))*H/2,H/2*math.cos(math.radians(ix))*math.cos(math.radians(iy)))
X=[-9,-6,-3.2,3.6,6.4,9.2];Yy=[6.2,9.5,13,17,21,25]
for x in X:
    for y in Yy:
        if (x,y)==(3.6,13):poste(x,y,44,8);continue
        if (x,y)==(-3.2,9.5):poste(x,y,-46,10);continue
        poste(x,y,R.uniform(-2,2),R.uniform(-2,2))
for y in Yy:
    for d in(0,.28):
        if y not in(6.2,9.5):tubo([(-14,y+d,2.05,.008,.008),(0,y+d,1.98,.008,.008),(14,y+d,2.05,.008,.008)],.15,n=6,sub=0)
for x in X:
    y=[13,17,21,25];tubo([(x,b,2.06,.008,.008) for b in y],.15,n=6,sub=0)
    for b in(13,17,21):                       # cepas de invierno, sin hojas
        a=x+.4;tubo([(a,b,0,.06,.06),(a+.1,b+.1,.9,.045,.045),(a-.05,b+.3,1.8,.04,.04),(a+.8,b+.9,2.05,.025,.025),(a+1.9,b+1.2,2.06,.012,.012)],.08,n=8,sub=1)
O=(-.5,10.6,1.12)                            # platillo de 5 x 2,5 m
torno([(0,1.38),(.35,1.33),(.72,1.18),(1.02,.93),(1.22,.62),(1.34,.38),(1.55,.27),(2.05,.08),(2.42,-.12),(2.5,-.20),(2.44,-.24),(1.9,-.20),(1.2,-.22),(0,-.22)],O,.66,False,.38)
for a in(-150,-90,-30,90):a=math.radians(a);torno([(0,.1),(.42,.08),(.47,-.10),(.43,-.34),(.30,-.55),(.14,-.65),(0,-.68)],(O[0]+1.12*math.cos(a),O[1]+1.12*math.sin(a),O[2]-.28),.46,False,.4)  # semiesferas de la panza, como en el croquis
def em(o,e):b=next(n for n in o.data.materials[0].node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=e
def sobre(a,z,r,d,g,e=0,giro=0):a=math.radians(a);o=caja((O[0]+r*math.sin(a),O[1]-r*math.cos(a),O[2]+z),d,g,.3,.01,(-34 if e else -16,giro,math.degrees(a)));em(o,e) if e else 0;return o
sobre(28,.66,1.12,(.56,.16,.66),1,2.2)       # escotilla lateral abierta
o=caja((O[0]+1.35*math.sin(math.radians(28))+.1,O[1]-1.95,O[2]-.42),(.66,1.6,.05),.5,.3,.01,(-34,0,28))
for i,a in enumerate((-46,-31,-16,-1)):        # cuatro signos en el casco, ilegibles
    z=.05;rr=2.02
    for k in range(3):sobre(a+R.uniform(-3.5,3.5),z+.13+R.uniform(-.05,.05),rr-.05,(R.choice((.05,.30)),.04,R.choice((.05,.24))),.03,0,R.uniform(-30,30))
b,r,Q=pon('male_elegantsuit01',None,'young_caucasian_male',None,{**BR,'upperarm01.L':(-28,26,0),'lowerarm01.L':(-104,0,14),'upperarm01.R':(-14,-26,0),'lowerarm01.R':(-20,0,0)},(1.55,5.5,0),-10,dict(age=.5,weight=.35,muscle=.4))
for q in Q+[b]:q.data.materials.clear();q.data.materials.append(mat(.30 if q is b else .86))
r.scale=(.74,)*3;bpy.context.view_layer.update();hd=r.matrix_world@r.pose.bones['head'].tail
torno([(0,.10),(.07,.09),(.12,.04),(.14,-.05),(.135,-.13),(.10,-.21),(.05,-.25),(0,-.26)],(hd.x,hd.y-.02,hd.z),.30,False,.7)      # cabeza oscura, sin ojos ni boca
for s in(-1,1):tubo([(hd.x+s*.11,hd.y,hd.z-.09,.02,.05),(hd.x+s*.19,hd.y+.01,hd.z+.03,.014,.04),(hd.x+s*.25,hd.y+.02,hd.z+.17,.004,.006)],.30,.7,12,1)      # orejas puntiagudas
w=r.matrix_world@r.pose.bones['spine05'].head;torno([(.150,-.03),(.158,-.02),(.158,.02),(.150,.03)],(w.x,w.y,w.z+.02),.05,True,.5)      # cinturon
for s in(-.045,0,.045):tubo([(hd.x+s,hd.y-.145,hd.z-.13,.012,.012),(hd.x+s,hd.y-.185,hd.z-.21,.002,.002)],.95,n=8,sub=0)
sh=r.matrix_world@r.pose.bones['upperarm01.L'].head;tubo([(sh.x+.02,sh.y-.34,sh.z+.02,.022,.03),(sh.x+.02,sh.y+.10,sh.z+.13,.03,.045),(sh.x+.02,sh.y+.45,sh.z+.22,.02,.02)],.05,.4,12,0)
def fo(loc,w,rr):l=bpy.data.lights.new('p','POINT');l.energy=w;l.shadow_soft_size=rr;q=bpy.data.objects.new('p',l);q.location=loc;bpy.context.scene.collection.objects.link(q);q.visible_glossy=False
fo((.5,2.6,2.2),110,.5);fo((O[0]+.8,O[1]-3.2,1.9),110,.6);fo((-1.5,6,4),150,1);fo((O[0],O[1],.55),120,.8)
h,w=820,1200;y,x=np.mgrid[0:h,0:w];H=.42*h;N=lambda k,e,sem:fbm(4,w,e,1,sem)[1]
A=.16+.14*np.clip(y/H,0,1)**2+.05*fbm(h,w,320,2.5,2);r=np.random.default_rng(5)
for _ in range(110):a,b=r.uniform(0,w),r.uniform(0,H-120);A+=r.uniform(.2,.6)*np.exp(-((x-a)**2+(y-b)**2)/r.uniform(.6,1.5))
for e,sem,al,ba,t in((420,3,120,20,.17),(260,7,70,6,.11)):    # montes que cierran la cuenca de Kofu
    q=H-ba-al*N(0,e,sem);k=np.clip((y-q[None])/2+.5,0,1);A=A*(1-k)+k*(t+.05*fbm(h,w,60,.6,sem))
for _ in range(46):a=r.uniform(0,w);A=ha(A,a,H-r.uniform(2,16),r.uniform(5,11),.7,.14)      # luces de la ciudad
g=np.exp(-(((x-560)/330)**2+((y-300)/160)**2));A=A+(1-A)*g*.22
junta('kofu',np.clip(A,0,1),None,36)
