from clib import *;from pan import *
limpia();hdri('lilienstein',.60,.62);sombra()
torno([(0,2.15),(.9,2.08),(1.8,1.80),(2.5,1.28),(2.85,.60),(2.95,.0),(2.85,-.32),(2.6,-.42),(2.45,-.30),(1.5,-.05),(0,.05)],(2.2,34,13.4),.30,True,.34).rotation_euler=(math.radians(-20),math.radians(-10),0)
b,r,P=pon('male_casualsuit05','short02',CAS,[(1.0,.72),(0,.18)],{**ARRIBA,**CAMINA,'head':(-14,0,0),'neck01':(-8,0,0)},(-.75,6.4,0),166,dict(age=.68));fotografo(r,166)
b,r,P=pon('female_casualsuit02','bob01','middleage_caucasian_female',[(1.0,.85),(0,.35)],{**ARRIBA},(1.1,6.9,0),192,dict(gender=0.,height=.42,age=.6),'shoes01');h=r.matrix_world@r.pose.bones['head'].head;alcanza(r,'R',h+Vector((.28,.42,.30)))
# mochila y leña del picnic
with nuevos() as n:
    caja((0,0,.24),(.36,.24,.46),.16,.9,.09);caja((0,-.14,.17),(.26,.10,.22),.22,.9,.05);caja((0,-.02,.46),(.34,.26,.06),.1,.9,.03)
grupo(n.o,(-2.05,6.5,0),(-8,0,22))
for k in range(9):a=random.uniform(-.5,.5);hilo((-2.75+random.uniform(-.1,.1),7.0+k*.03,.05+.03*(k%4)),(-1.95+random.uniform(-.1,.1),7.15+k*.03+a*.3,.06+.035*(k%4)),.026,.12)
cam(1.6,54,9);junta('/tmp/ref/c/cluj',1200,860,16,lambda A:A*.92)
