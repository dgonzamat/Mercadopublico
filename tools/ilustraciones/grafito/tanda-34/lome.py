from base import *
limpia();atrapa(40)
# cocotero inclinado; el hombre lo abraza con el brazo derecho y sujeta a la mujer con el izquierdo
T=[(-2.55,7.6,-.1,.21,.21),(-2.52,7.6,.25,.16,.16),(-2.42,7.62,1.2,.135,.135),(-2.2,7.66,2.4,.125,.125),(-1.85,7.7,3.6,.12,.12),(-1.4,7.75,4.8,.115,.115),(-.9,7.8,6.0,.11,.11)]
o=tubo(T,.30,.95);ruido(o,.03,.08)
for i in range(70):
    z=.3+i*.075;k=next(j for j in range(len(T)-1) if T[j+1][2]>=z);a,b=T[k],T[k+1];u=(z-a[2])/(b[2]-a[2]);p=[a[j]+(b[j]-a[j])*u for j in range(4)]
    bpy.ops.mesh.primitive_torus_add(major_radius=p[3]*1.0,minor_radius=.012,location=p[:3],major_segments=28,minor_segments=6);bpy.context.object.data.materials.append(mat(.14))
b,r,P=pon('male_casualsuit05','short02',CAS,[(1.0,.80),(0,.45)],{**BR,'spine03':(4,0,0),'upperleg01.L':(-10,8,0),'upperleg01.R':(12,-6,0)},(-2.02,7.25,-.02),172,None,None)
b2,r2,P2=pon('female_elegantsuit01','bob01','middleage_african_female',[(0,.78)],{**BR,'spine03':(6,0,0),'head':(10,0,0)},(-1.50,7.18,-.02),200,dict(gender=0.),None)
# visto de espaldas: la derecha del hombre queda a la derecha de la imagen; el tronco va a ese lado
e=Vector((0,0,0))
alcanza(r,'L',(-2.62,7.72,1.42),(-1,-.6,-.4),30);alcanza(r,'R',(-1.36,7.02,1.22),(1,-.9,-.8),15)
punto((-6.7,16,3.6),900,.6);luz((48,0,-20),.9,.25);cam(1.9,60,.53,1200,795);saca(O+'lome-gente.png',1200,795,56)
