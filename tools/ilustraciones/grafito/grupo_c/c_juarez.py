from clib import *
import numpy as np
limpia();cielo_grad(.42,.10,1.)
cerros(230,620,52,.12,21,-2)                      # sierra de Franklin al fondo
suelo(200,200,((.6,16.),(.05,1.)),.24,(0,70,-3.2),.95)
Rr=random.Random(9)
def bloque(x,y,z,X,Y,H,rz,g):                     # casa de bloque con techo plano, varillas y tinaco
    with nuevos() as n:
        caja((0,0,H/2),(X,Y,H),g,.95);caja((0,0,H+.08),(X+.12,Y+.12,.16),g*.7,.95)
        for k in(-.27,.24):
            o=caja((k*X,-Y/2-.03,H*.55),(1.05,.09,.95),.03,.2)
            if Rr.random()<.5:o.data.materials.clear();o.data.materials.append(emisor(1.7))
        if Rr.random()<.6:torno([(0,1.2),(.35,1.15),(.5,1.0),(.5,0),(0,0)],(X*.28,Y*.15,H+.15),.07)
        for s in(-1,1):tubo([(s*X*.46,-Y*.44,H,.02,.02),(s*X*.46,-Y*.44,H+.8,.02,.02)],.05,n=5,sub=0)
    grupo(n.o,(x,y,z),(0,0,rz))
for f in range(5):
    y=22+f*11;z=-2.9+f*.95
    for k in range(7+f):bloque((k-(6+f)/2)*7.6+Rr.uniform(-1.5,1.5),y+Rr.uniform(-2.,2.),z,Rr.uniform(4.6,6.4),5,Rr.uniform(2.5,3.6)+(2.6 if Rr.random()<.18 else 0),Rr.uniform(-14,14),Rr.uniform(.30,.62))
P=[(-13,17,-2.5),(-2.5,27,-2.),(9,20,-2.3),(20,31,-1.5)]
for x,y,z in P:tubo([(x,y,z,.11,.11),(x,y,z+8.2,.08,.08)],.05,n=8,sub=0);caja((x,y,z+7.7),(1.9,.09,.11),.05)
for a,b in zip(P,P[1:]):
    for k in(-.8,0,.8):hilo((a[0]+k,a[1],a[2]+7.8),(b[0]+k,b[1],b[2]+7.8),.014,.03,.6,20)
# azotea en primer plano con dos gatos y la cámara de seguridad
caja((0,3.7,-.45),(9,.42,2.05),.5,.95);caja((0,3.7,.62),(9.1,.52,.10),.62,.95)
def gato(x,rz,cola,g):
    with nuevos() as n:
        tubo([(0,.02,.0,.10,.13),(0,.02,.06,.118,.14),(0,.0,.15,.105,.11),(0,-.03,.25,.082,.08),(0,-.05,.33,.055,.055)],g,.95,20,2)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.062,location=(0,-.07,.375));o=bpy.context.object;o.scale=(1,.95,.88);o.data.materials.append(mat(g,.95));bpy.ops.object.shade_smooth()
        for s in(-1,1):tubo([(s*.034,-.065,.40,.026,.014),(s*.040,-.065,.425,.019,.010),(s*.046,-.065,.455,.003,.003)],g,.9,8,0)
        tubo([(0,.12,.03,.024,.024),(cola*.12,.16,.02,.022,.022),(cola*.24,.14,-.06,.02,.02),(cola*.27,.14,-.20,.016,.016)],g,.95,10,2)
    for o in n.o:pass
    grupo(n.o,(x,3.66,.67),(0,0,rz),1.25)
gato(-1.0,200,1,.05);gato(-.50,158,-1,.13)
with nuevos() as n:
    tubo([(0,0,0,.022,.022),(0,0,.62,.022,.022)],.2,n=8,sub=0);caja((0,.10,.66),(.13,.36,.12),.88,.3,.03,(8,0,0));bpy.ops.mesh.primitive_cylinder_add(radius=.045,depth=.05,location=(0,.285,.69),rotation=(math.radians(98),0,0));bpy.context.object.data.materials.append(mat(.01,.05));caja((0,.12,.74),(.17,.44,.02),.8,.3)
grupo(n.o,(1.15,3.7,.67),(0,0,-24))
foco((0,0,3.4),(0,5,.7),150,60,.6);l=bpy.data.lights.new('s','SUN');l.energy=.9;q=bpy.data.objects.new('s',l);q.rotation_euler=(math.radians(68),0,math.radians(64));bpy.context.scene.collection.objects.link(q)
# figura alada con cresta, a contraluz
with nuevos() as n:
    N=[(0,-1.0,.1),(.55,-.72,.12),(1.6,-1.05,.42),(3.1,-.55,.62),(4.6,.62,.30),(3.2,.45,.40),(1.9,.55,.30),(.85,.75,.12),(.25,1.15,.05),(0,1.5,0)]
    vs=[];
    for s in(-1,1):vs+=[(s*x,y,z) for x,y,z in N]
    k=len(N);malla(vs+[(0,.2,.1)],[(i,i+1,2*k) for i in range(k-1)]+[(k+i,k+i+1,2*k) for i in range(k-1)],.03,.9,False)
    for s in(-1,1):tubo([(0,-.8,.12,.13,.10),(s*.6,-.76,.14,.10,.08),(s*1.6,-1.07,.44,.075,.06),(s*3.1,-.57,.64,.05,.04),(s*4.6,.6,.31,.01,.01)],.03,.9,10,1)
    tubo([(0,1.3,.0,.06,.05),(0,.6,.05,.20,.18),(0,-.3,.10,.26,.22),(0,-.9,.12,.17,.16),(0,-1.4,.18,.10,.11),(0,-1.75,.22,.14,.15),(0,-2.1,.18,.09,.09),(0,-2.9,.04,.02,.02)],.03,.9,16,2)
    tubo([(0,-1.8,.28,.03,.10),(0,-1.45,.52,.025,.09),(0,-1.05,.70,.01,.02)],.03,.9,10,1)
    for s in(-1,1):tubo([(s*.12,.9,.0,.05,.05),(s*.18,1.6,-.12,.03,.03),(s*.2,1.95,-.16,.03,.02)],.03,.9,8,1)
grupo(n.o,(1.6,26,10.6),(-52,24,-14),1.15)
camara((0,-.6,1.55),(0,12,3.05),54);fin('juarez',1200,860,14)
