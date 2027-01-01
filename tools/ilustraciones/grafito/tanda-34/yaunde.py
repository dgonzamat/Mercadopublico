from base import *
limpia();atrapa()
# testigos de espaldas, a unos 14 m, mirando hacia arriba; ropa de noche de 1954
F='middleage_caucasian_female'
for x,y,rz,ro,pe,pi,z,g in((1.6,13.2,178,'male_elegantsuit01','short02',CAS,None,1),(2.55,13.9,170,'female_elegantsuit01','bob01',F,None,0),(3.5,13.4,186,'male_elegantsuit01','short04',CAS,None,1),(4.35,14.1,182,'female_elegantsuit01','bob02',F,None,0),(.35,14.6,172,'male_elegantsuit01','short01',CAS,None,1)):
    b,r,P=pon(ro,pe,pi,z,ALZA,(x,y,0),rz,dict(gender=float(g),age=.68),'shoes03' if g else 'shoes01')
    if g:tinta(P[0],[(1.0,.62),(0,.10)])
    else:tinta(P[0],[(0,.75)])
luz((38,0,-25),1.5,.28);cam(1.72,50,735/900,1200,900);saca(O+'yaunde-gente.png',1200,900,48)
limpia()
a=torno([(0,.20),(.30,.19),(.62,.13),(.88,.055),(1.0,0),(.90,-.05),(.6,-.085),(0,-.10)],(0,0,0),.92,False,.5)
c=torno([(0,1),(.10,1),(.125,.97),(.125,-.97),(.10,-1),(0,-1)],(.10,0,-1.20),.92,False,.5);c.rotation_euler=(0,math.radians(-5),0)
luz((60,0,-50),2.0,.42);camara((0,-30,-9.5),(0,0,-.95),30,3.0);saca(O+'yaunde-objeto.png',900,900,64)
