from be import *
limpia();luz((60,0,20),.0,.10)
# interior de la caseta: pared de tablas, ventana con niebla, mesa con el gravímetro registrador
caja((0,6.2,1.5),(9,.1,3.4),.34);caja((-4.4,3,1.5),(.1,8,3.4),.30);caja((4.4,3,1.5),(.1,8,3.4),.26);caja((0,3,3.1),(9,8,.1),.4);caja((0,3,-.05),(9,8,.1),.22)
for i in range(24):caja((-4.3+i*.375,6.13,1.5),(.015,.03,3.3),.12)
v=caja((-2.55,6.12,1.75),(1.35,.06,1.15),1);emi(v,1.6)
for x in(-3.24,-2.55,-1.86):caja((x,6.05,1.75),(.06,.07,1.25),.55)
for z in(1.14,1.75,2.36):caja((-2.55,6.05,z),(1.45,.07,.06),.55)
q=foco((-2.55,5.9,1.8),(-1.2,2.4,.7),220,110);q.data.shadow_soft_size=.6
caja((1.0,4.7,.86),(4.4,1.35,.07),.42);[caja((x,y,.42),(.09,.09,.84),.3) for x in(-1.0,3.0) for y in(4.2,5.2)]
# armario de instrumentos con esferas, pilotos de alarma y papel continuo
caja((1.95,5.2,1.55),(2.3,.7,1.35),.30,.45,.03);caja((1.95,4.84,1.55),(2.16,.03,1.22),.20,.4,.01)
for x,z,R in((1.25,1.93,.15),(1.66,1.93,.15),(2.66,1.93,.15),(2.66,1.5,.15)):
    bpy.ops.mesh.primitive_cylinder_add(radius=R,depth=.05,location=(x,4.81,z),rotation=(math.pi/2,0,0),vertices=48);bpy.context.object.data.materials.append(mat(.85,.4));a=x*3;tubo([(x,4.77,z-.06,.006,.006),(x+.09*math.sin(a),4.77,z+.09,.006,.006)],.02,n=6,sub=0)
for x in(2.02,2.16,2.30):emi(bola((x,4.80,1.95),.036,1),14)
punto((2.16,4.55,1.95),14,.05)
for x in(1.1,1.25,1.4,1.55):bola((x,4.80,1.10),.035,.05)
# registrador: caja con ventana, rollo de papel que cuelga por delante de la mesa
caja((.05,4.65,1.22),(1.15,.62,.66),.16,.4,.03)
def papel(x0,x1,pts,g=.92):
    vs=[(x,y,z) for y,z in pts for x in(x0,x1)];fs=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pts)-1)];me=bpy.data.meshes.new('p');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(g,.9));return o
P=[(4.335,1.47),(4.330,1.0),(4.20,.93),(4.04,.90),(3.99,.86),(3.97,.6),(3.95,.25),(3.88,.06),(3.6,.02)]
papel(-.38,.48,P)
import numpy as np
d=[0];[d.append(d[-1]+math.dist(P[i],P[i+1])) for i in range(len(P)-1)];Lt=d[-1]
def en(s):
    i=max(k for k in range(len(d)-1) if d[k]<=s);t=(s-d[i])/(d[i+1]-d[i]);return P[i][0]+(P[i+1][0]-P[i][0])*t-.006,P[i][1]+(P[i+1][1]-P[i][1])*t+.004
for k in range(1,8):
    x=-.38+.86*k/8;y=[(x,*en(s),.0016,.0016) for s in np.linspace(.0,Lt-.01,24)];tubo(y,.55,n=5,sub=0)
rg=np.random.default_rng(2);T=[]
for s in np.linspace(.04,Lt-.02,420):
    amp=.32 if s<.42 else .10 if s<.62 else .012;T.append((.05+amp*math.sin(s*(150 if s<.42 else 120))*(.55+.45*rg.random())+.008*rg.standard_normal(),*en(s),.0055,.0055))
tubo(T,.02,n=5,sub=0)
tubo([(.55,4.31,1.40,.012,.012),(.05,4.30,1.41,.007,.007)],.6,n=8,sub=0)
l=foco((.0,3.3,2.7),(.05,4.4,1.0),130,50);l.data.shadow_soft_size=.15
# Smith y un compañero, de espaldas
I={**BR,'spine05':(16,0,0),'spine03':(8,0,0),'neck01':(8,0,0),'upperarm01.R':(-50,-12,0),'lowerarm01.R':(-14,0,0),'upperarm01.L':(-30,18,0),'lowerarm01.L':(-30,0,0)}
pon('male_elegantsuit01','short02',CAS,[(0,.10)],I,(-.95,3.45,0),146,dict(age=.62))
D={**CAMINA,'neck01':(0,0,-35),'head':(0,0,-30)}
pon('male_casualsuit03','short01',CAS,[(1.0,.62),(0,.12)],BR|{'neck01':(6,0,0),'upperarm01.L':(-60,10,0),'lowerarm01.L':(-90,0,30)},(1.55,3.3,0),190,dict(age=.55))
punto((0,1.0,2.6),40,.6)
cam(1.62,58,-3);rend('shirleys',ms=60)
