from clib import *;from pan import *
import numpy as np
limpia();hdri('secluded_beach',.56,.75);sombra()
# pez remo de 5,27 m llevado en brazos; se hunde un poco entre una persona y la siguiente
A,B=Vector((-2.45,5.9,.98)),Vector((2.65,7.25,.98));d=(B-A).normalized();pts=[]
def eje(t):return A.lerp(B,t)+Vector((0,0,.025*math.sin(t*22)))
al=lambda t:.025+.135*min(1,t/.10)**.6*(1-max(0,t-.45)/.55)**.55
o=tubo([(*eje(t),.045 if t>.02 else .03,al(t)) for t in np.linspace(0,1,40)],1,.2,24,1);o.data.materials.clear();o.data.materials.append(metal(.85,.26))
with nuevos() as n:
    for t in np.linspace(.03,.985,110):      # aleta dorsal y cresta
        p=eje(t)+Vector((0,0,al(t)*.93));L=.05 if t>.09 else .5*(1-t/.12)+.1;q=p+Vector((0,0,L))+d*(L*.9 if t<.09 else .03);tubo([(*p,.007,.007),(*q,.003,.003)],.12,n=5,sub=0)
p=eje(.035);
for s in(-1,1):bpy.ops.mesh.primitive_uv_sphere_add(radius=.042,location=p+Vector((.05*s*d.y,-.05*s*d.x,.03)));bpy.context.object.data.materials.append(mat(.01,.05))
ROPA=[('male_casualsuit05','short01',CAS,1),('female_casualsuit02','bob01','middleage_caucasian_female',0),('male_casualsuit03','short04',CAS,1),('female_casualsuit01','ponytail01','young_caucasian_female',0),('male_casualsuit05','short02',CAS,1),('male_casualsuit03','short02',CAS,1),('female_casualsuit02','ponytail01','young_caucasian_female',0)]
Rr=random.Random(6);nrm=Vector((-d.y,d.x,0));g0=math.degrees(math.atan2(d.y,d.x))
def lleva(t,lado,k):
    w,pe,pi,s=ROPA[k%7];p=eje(t)+nrm*lado*.40;rz=g0+(0 if lado>0 else 180)
    P={**BR,'upperleg01.L':(-14*(1 if k%2 else -1),5,0),'upperleg01.R':(12*(1 if k%2 else -1),-5,0),'lowerleg01.R':(8,0,0),'neck01':(8,0,0),'head':(8,Rr.uniform(-22,22),0),'spine05':(6,0,0)}
    b,r,_=pon(w,pe,pi,[(1.0,Rr.choice((.75,.5,.9,.3))),(0,Rr.choice((.12,.3,.2)))],P,(p.x,p.y,0),rz,dict(gender=float(s),age=Rr.uniform(.42,.6),height=Rr.uniform(.42,.6)),'shoes01')
    for l,q in(('L',1),('R',-1)):alcanza(r,l,eje(t)+Vector((math.cos(math.radians(rz)),math.sin(math.radians(rz)),0))*q*.20+nrm*lado*.09-Vector((0,0,al(t)*.75)))
k=0
for t in np.linspace(.13,.95,7):lleva(t,1,k);k+=1            # fila de atrás, de frente
for t in np.linspace(.70,.98,2):lleva(t,-1,k);k+=1           # adelante, de espaldas
b,r,P=pon('female_casualsuit01','ponytail01','young_caucasian_female',[(1.0,.12),(0,.10)],{**MIRA,'head':(4,-24,0)},(-2.72,5.62,0),104,dict(gender=0.,age=.5,height=.45),'shoes01')
for l,q in(('L',.10),('R',-.10)):alcanza(r,l,eje(.02)+nrm*q-Vector((0,0,.06)))
cam(1.7,52,-3);junta('/tmp/ref/c/remo',1300,820,14,lambda A:A*.95)
