from be import *
limpia();luz((48,0,-40),1.7,.8);piso(200)
# esfera cromada con línea corta desde la base
import os
hdri('rural_evening_road',.54,1.0) if os.path.exists('/nada') else None
o=bola((-.75,13,5.6),.62,.9,(1,1,1),.08);o.data.materials.clear();o.data.materials.append(metal(.9,.07));tubo([(-.75,13,5.01,.012,.012),(-.72,13,4.5,.010,.010)],.05,n=8,sub=0)
MIR={**BR,'neck01':(-8,0,0),'head':(-16,0,0),'upperleg01.L':(-7,6,0),'upperleg01.R':(7,-6,0)}
# hombre de camiseta negra con la caña apoyada en el suelo, y agente de uniforme verde oscuro
A={**MIR,'upperarm01.R':(-30,-26,0),'lowerarm01.R':(-62,0,-8)}
r=pon('male_casualsuit04','short02','young_caucasian_male',[(1.0,.05),(0,.28)],A,(-1.45,6.6,0),150,dict(age=.55,weight=.6))[1]
bpy.context.view_layer.update();h=r.matrix_world@r.pose.bones['wrist.R'].tail
tubo([(h.x+.03,h.y+.05,0.02,.018,.018),(h.x,h.y,h.z,.016,.016),(h.x-.10,h.y-.10,3.05,.004,.004)],.06,n=10);tubo([(h.x-.03,h.y-.1,h.z-.30,.045,.045),(h.x+.05,h.y-.1,h.z-.30,.045,.045)],.55)
D={**MIR,'upperarm01.L':(12,30,0),'lowerarm01.L':(-40,85,0)}
P=pon('male_worksuit01','short01','middleage_caucasian_male',[(0,.13)],D,(-.35,7.1,0),162,dict(age=.62,weight=.6))[2]
# remolque con torre de celosía y cilindro blanco
X,Y=2.75,12.5
caja((X,Y,.62),(3.0,1.5,.16),.25,.5);caja((X+.8,Y,1.05),(1.1,1.2,.7),.7,.4,.05)
for q in(-.5,.5):
    for e in(-.8,.8):
        bpy.ops.mesh.primitive_cylinder_add(radius=.34,depth=.2,location=(X+q,Y+e,.34),rotation=(math.pi/2,0,0),vertices=32);bpy.context.object.data.materials.append(mat(.05))
tubo([(X-1.5,Y,.6,.05,.05),(X-2.5,Y,.5,.05,.05)],.2,n=8,sub=0)
T=X-.55;B0=.28;Hh=5.0
for a in(-1,1):
    for b in(-1,1):tubo([(T+a*B0,Y+b*B0,.7,.03,.03),(T+a*B0*.6,Y+b*B0*.6,.7+Hh,.03,.03)],.3,n=8,sub=0)
N=12
for i in range(N):
    z0=.7+Hh*i/N;z1=.7+Hh*(i+1)/N;w0=B0*(1-.4*i/N);w1=B0*(1-.4*(i+1)/N);g=1 if i%2 else -1
    for b in(-1,1):
        tubo([(T-g*w0,Y+b*w0,z0,.016,.016),(T+g*w1,Y+b*w1,z1,.016,.016)],.3,n=6,sub=0);tubo([(T+b*w0,Y-g*w0,z0,.016,.016),(T+b*w1,Y+g*w1,z1,.016,.016)],.3,n=6,sub=0);tubo([(T-w1,Y+b*w1,z1,.016,.016),(T+w1,Y+b*w1,z1,.016,.016)],.3,n=6,sub=0)
bpy.ops.mesh.primitive_cylinder_add(radius=.42,depth=1.0,location=(T,Y,6.2),vertices=48);bpy.context.object.data.materials.append(mat(.85,.4));bola((T,Y,6.7),.42,.85,(1,1,.35),.4)
cam(1.6,52,6);rend('port',ms=30)
