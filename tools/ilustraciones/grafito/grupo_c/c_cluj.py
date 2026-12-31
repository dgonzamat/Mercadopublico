from clib import *;from pan import *
limpia();hdri('lilienstein',.60,.62);sombra()
torno([(0,1.35),(.9,1.27),(1.7,1.02),(2.4,.62),(3.1,.30),(3.6,.08),(3.68,0),(3.6,-.08),(3.0,-.30),(2.0,-.62),(1.0,-.80),(0,-.86)],(2.2,34,13.4),.40,True,.24).rotation_euler=(math.radians(24),math.radians(9),0)
b,r,P=pon('male_casualsuit05','short02',CAS,[(1.0,.72),(0,.18)],{**ARRIBA,**CAMINA,'head':(-14,0,0),'neck01':(-8,0,0)},(-.75,6.4,0),166,dict(age=.68));fotografo(r,166)
b,r,P=pon('female_casualsuit02','bob01','middleage_caucasian_female',[(1.0,.85),(0,.35)],{**ARRIBA},(1.1,6.9,0),192,dict(gender=0.,height=.42,age=.6),'shoes01');h=r.matrix_world@r.pose.bones['head'].head;alcanza(r,'R',h+Vector((.28,.42,.30)))
# mochila y leña del picnic
with nuevos() as n:
    caja((0,0,.24),(.36,.24,.46),.16,.9,.09);caja((0,-.14,.17),(.26,.10,.22),.22,.9,.05);caja((0,-.02,.46),(.34,.26,.06),.1,.9,.03)
grupo(n.o,(-2.05,6.5,0),(-8,0,22))
for k in range(9):a=random.uniform(-.5,.5);hilo((-2.75+random.uniform(-.1,.1),7.0+k*.03,.05+.03*(k%4)),(-1.95+random.uniform(-.1,.1),7.15+k*.03+a*.3,.06+.035*(k%4)),.026,.12)
cam(1.6,54,9);junta('/tmp/ref/c/cluj',1200,860,16,lambda A:A*.92)
