from clib import *
import numpy as np
limpia();cielo_grad(.10,.02,1.)
suelo(120,200,((.05,2.),(.01,.3)),.22,(0,45,-.03),.8);cerros(95,240,17,.05,4,-1)
def iglesia(loc,rz):
    with nuevos() as n:
        caja((0,5,4),(11,10,8),.5,.9);caja((0,-.1,4.4),(5.6,.6,8.8),.58,.9);malla([(-3,-.45,8.8),(3,-.45,8.8),(0,-.45,11),(-3,.3,8.8),(3,.3,8.8),(0,.3,11)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],.58,.9,False)
        for s in(-1,1):
            caja((s*4.6,.6,5.6),(3.0,3.0,11.2),.55,.9);caja((s*4.6,.6,11.3),(3.4,3.4,.3),.65,.9);torno([(0,3.0),(.7,2.7),(1.3,1.7),(1.45,.6),(1.45,0)],(s*4.6,.6,11.4),.45);caja((s*4.6,.6,15.0),(.07,.07,1.1),.1);caja((s*4.6,.6,15.2),(.5,.07,.07),.1)
            for z in(7.6,):caja((s*4.6,-.92,z),(1.1,.12,2.0),.02,.9,.2)
        o=caja((0,-.45,1.9),(2.0,.12,3.8),1,.9,.3);o.data.materials.clear();o.data.materials.append(emisor(1.3));bpy.ops.mesh.primitive_cylinder_add(radius=.85,depth=.12,location=(0,-.45,6.6),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mat(.03))
    grupo(n.o,loc,(0,0,rz))
iglesia((-7.0,38,0),12)
# anda del Señor Cautivo: imagen de pie con túnica y potencias, flores y cirios
ax,ay=1.5,12.5;caja((ax,ay,1.55),(2.0,2.9,.22),.35,.6,.04);caja((ax,ay,1.95),(1.4,1.9,.6),.6,.6,.1)
for x in(-.8,.8):caja((ax+x,ay,1.45),(.09,5.4,.09),.12,.8)
for k in range(46):a=random.uniform(0,6.28);r_=random.uniform(.75,1.0);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=random.uniform(.06,.12),location=(ax+.9*r_*math.cos(a),ay+1.3*r_*math.sin(a),random.uniform(1.72,2.3)));bpy.context.object.data.materials.append(mat(random.uniform(.12,.8)))
b,r,P=pon('male_elegantsuit01','long01',CAS,None,{'upperarm01.L':(-20,36,0),'lowerarm01.L':(-55,0,-48),'upperarm01.R':(-20,-36,0),'lowerarm01.R':(-55,0,48),'neck01':(8,0,0),'head':(10,0,0)},(ax,ay,2.25),0,dict(age=.55),None);P[0].hide_render=True
tubo([(ax,ay,2.24,.46,.40),(ax,ay,2.6,.40,.34),(ax,ay,3.1,.30,.24),(ax,ay,3.35,.25,.18),(ax,ay-.0,3.6,.27,.16),(ax,ay,3.74,.17,.11),(ax,ay,3.80,.08,.07)],.16,.6,28,2)
for s in(-1,1):tubo([(ax+s*.22,ay-.0,3.62,.09,.09),(ax+s*.34,ay-.06,3.35,.10,.10),(ax+s*.18,ay-.26,3.16,.11,.09),(ax+s*.03,ay-.32,3.14,.08,.07)],.16,.6,16,1)
for a in(-50,0,50):t=math.radians(a);o=tubo([(ax+.13*math.sin(t),ay,4.02+.12*math.cos(t),.03,.01),(ax+.34*math.sin(t),ay,4.02+.34*math.cos(t),.045,.01)],.9,.2,6,0)
for x,y in((-.85,-1.3),(.85,-1.3),(-.85,1.2),(.85,1.2)):
    caja((ax+x,ay+y,2.0),(.05,.05,.9),.9);luzbrillante((ax+x,ay+y,2.52),.055,30,(1,1,1.7),5)
ROPA=[('male_casualsuit05','short02',CAS,1.),('female_casualsuit02','long01','middleage_caucasian_female',0.),('male_casualsuit03','short04',CAS,1.),('female_casualsuit01','bob01','middleage_caucasian_female',0.),('male_worksuit01','short02',CAS,1.)]
Rr=random.Random(12)
VELA={**BR,'upperarm01.R':(-30,-26,0),'lowerarm01.R':(-72,0,20),'head':(-8,0,0)}
M=[(-2.9,11.0,176),(1.9,11.2,190),(-3.7,13.2,170),(2.7,13.4,196),(-1.2,9.6,180),(.35,9.9,184),(-4.5,10.0,165),(3.6,11.0,200),(-2.6,8.0,172),(1.5,8.2,186)]
for k,(x,y,rz) in enumerate(M):
    w,pe,pi,s=ROPA[k%5];b,r,P=pon(w,pe,pi,[(1.0,Rr.choice((.7,.3,.5,.85))),(0,Rr.choice((.1,.2,.3)))],{**VELA,'head':(-20 if k%3==0 else 0,0,0)},(x,y,0),rz,dict(gender=s,height=Rr.uniform(.35,.55)),'shoes01')
    if k%2==0 or k==9:h=mano(r);caja(h+Vector((0,.03,.10)),(.03,.03,.24),.95);luzbrillante(h+Vector((0,.03,.26)),.035,30,(1,1,1.8),16)
b,r,P=pon('male_casualsuit03','short02',CAS,[(1.0,.62),(0,.15)],{**CAMARA,'neck01':(-14,0,0),'head':(-14,0,0),'upperarm01.R':(-78,-12,0),'upperarm01.L':(-66,14,0)},(2.75,6.0,0),196,dict(age=.5))
m=mano(r,'R');caja(m+Vector((0,.0,.10)),(.13,.36,.16),.07,.3,.03,(28,0,16));tubo([(m.x+.05,m.y+.16,m.z+.18,.05,.05),(m.x+.08,m.y+.30,m.z+.25,.055,.055)],.05,.2,16,0)
foco((-6,-2,7),(0,11,1.2),3000,50,1.);foco((8,6,9),(-7,38,6),16000,50,2.);foco((-2,3,2),(ax,ay,3.2),160,30,.4);punto((0,8,4.6),240,1.)
camara((.3,-1.0,1.7),(-.1,12,4.3),54);fin('chulu',1200,900,14)
