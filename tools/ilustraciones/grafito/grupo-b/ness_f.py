from gen import *;import random
limpia();Q=float(sys.argv[1]);R=random.Random(1)
s=suelo(16,300,((.12,1.6),(.05,.25)),.33,(0,-5.2,-.12));mancha(s,.2,.42,3)
for _ in range(520):
    x,y=R.uniform(-5,5),R.uniform(-3,2.2);q=R.uniform(.03,.11);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=q,location=(x,y,-.05));o=bpy.context.object;o.scale=(1.2,1,.55);ruido(o,q*.5,q);o.data.materials.append(mat(R.uniform(.18,.5)))
# agente: uniforme oscuro, gorra de plato, libreta
A=(.55,1.0,-.06);b,r,P=persona('male_elegantsuit01','short02','middleage_caucasian_male',[(0,.035)],{**BR,'upperarm01.L':(-6,36,0),'lowerarm01.L':(-58,0,-38),'upperarm01.R':(-4,-36,0),'lowerarm01.R':(-58,0,38),'neck01':(8,0,0),'head':(10,0,0)},A,-52,dict(weight=.6,height=.62))
g=gorra(r,.03);h=en(r,'head',0);t=en(r,'head');g.location=(t.x,t.y,t.z-.055);g.rotation_euler=(math.radians(6),0,math.radians(-52))
m=(en(r,'wrist.L')+en(r,'wrist.R'))/2;d=Vector((math.sin(math.radians(-52)),-math.cos(math.radians(-52)),0));l=caja((0,0,0),(.13,.10,.012),.85,.9,.002);l.location=m+d*.09+Vector((0,0,.035));l.rotation_euler=(math.radians(28),0,math.radians(-52))
# Kent: abrigo claro, sombrero, señala el lago
b,k,P=persona('male_elegantsuit01','short02','middleage_caucasian_male',[(0,.30)],{**BR,'upperarm01.R':(-12,-6,0),'upperarm01.L':(-14,-40,0),'lowerarm01.L':(-8,-6,0),'neck01':(2,0,0)},(-.62,1.15,-.06),58,dict(age=.45),'shoes03','fedora01',.12)
luz((58,0,-40),2.4,.7);camara((0,-3.6,1.45),(0,1.2,.92),44);w,h=fin('ness',Q,.67)
fondo('/tmp/w/r_ness.png','/tmp/w/b/forta13.jpg','/tmp/w/g_ness.png',int(h*.80),int(h*.90),0,1,0,1,.95)
