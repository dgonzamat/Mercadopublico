import sys;sys.path.insert(0,'/tmp/ref/bl')
from mar2 import *
limpia();mar2(18,10,.30,.05,-4,3,.14,6,1.0)
# cuerpo: arcos que salen del agua, 7 m, grueso como un tronco de cocotero
R=.19;ax=Vector((.62,.78,0)).normalized();O=Vector((.35,6.6,0))
def pt(s,z):p=O+ax*s;return (p.x+.10*math.sin(s*1.3),p.y,z)
S=[]
N=90
for i in range(N):
    s=.25+5.6*i/(N-1);ph=(s-.25)/5.6*3.0;z=.62*abs(math.sin(math.pi*ph))**.8*(1-.10*ph)-.16;r=R*(1-.35*max(0,ph-1.8)/1.2)
    S.append((*pt(s,z),r,r))
b=tubo(S,.055,.28,24,1);ruido(b,.03,.05);mancha(b,.03,.11,5)
# cuello y cabeza de 90 x 45 cm, hocico cuadrado, boca abierta, hacia la canoa
def hc(y,z,a,h,inc):   # y hacia adelante (−ax)
    return None
e=bpy.data.objects.new('cab',None);bpy.context.scene.collection.objects.link(e);P=[]
P.append(tubo([(0,1.15,-.60,.17,.17),(0,.85,-.14,.19,.18),(0,.55,.12,.20,.18),(0,.30,.20,.215,.17),(0,.10,.22,.225,.15)],.055,.3,24,2))
def mand(sup):
    k=1 if sup else -1;inc=.20 if sup else -.24
    sec=[]
    for t,w,h in((-.10,.20,.14),(.02,.235,.15),(.16,.235,.125),(.32,.195,.085),(.50,.175,.066),(.68,.175,.064),(.80,.185,.075),(.88,.165,.06),(.90,.12,.03)) if sup else ((-.10,.20,.10),(.05,.22,.09),(.28,.19,.065),(.50,.17,.055),(.72,.17,.05),(.86,.155,.045),(.89,.12,.025)):
        sec.append((0,-t*math.cos(inc)+.12,.20+k*.045+t*math.sin(inc),w,h))
    o=tubo(sec,.06 if sup else .07,.3,24,2);P.append(o);return inc,k
for sup in(True,False):
    inc,k=mand(sup)
    for s in(-1,1):     # encía clara
        P.append(tubo([(s*.15,-t*math.cos(inc)+.12,.20+k*.05+t*math.sin(inc)-k*.055,.022,.012) for t in(.12,.35,.6,.82)],.30,.3,8,1))


    for s in(-1,1):
        for q in range(9):
            t=.18+.08*q;y=-t*math.cos(inc)+.12;z=.20+k*.045+t*math.sin(inc)-k*.045;bpy.ops.mesh.primitive_cone_add(radius1=.011,radius2=.003,depth=.035,location=(s*.145,y,z-k*.025),rotation=(math.pi if sup else 0,0,0));o=bpy.context.object;o.data.materials.append(mat(.6,.3));P.append(o)
P.append(tubo([(0,.06,.19,.15,.05),(0,-.15,.16,.13,.03),(0,-.42,.075,.10,.018)],.20,.35,12,2))
for s in(-1,1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.055,location=(s*.125,.05,.352));o=bpy.context.object;o.data.materials.append(mat(.07,.3));bpy.ops.object.shade_smooth();P.append(o)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.014,location=(s*.172,.030,.372));o=bpy.context.object;o.data.materials.append(mat(.3,.05));bpy.ops.object.shade_smooth();P.append(o)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.014,location=(s*.07,-.70,.475));o=bpy.context.object;o.data.materials.append(mat(.01,.3));P.append(o)
for o in P:o.parent=e
e.location=(.12,5.75,.20);e.rotation_euler=(0,0,math.radians(-47));e.scale=(1.0,)*3
# proa de la canoa en primer plano, con el remo apoyado
def canoa():
    vs=[];fs=[];n=9;ys=[-.6,.6,1.6,2.5,3.1,3.45];w=[.30,.30,.27,.19,.09,.015];top=[.30,.30,.31,.36,.44,.52]
    for y,a,t in zip(ys,w,top):
        for i in range(n):
            u=-1+2*i/(n-1);vs.append((a*(abs(u)**.6)*(1 if u>0 else -1),y,-.12+(t+.12)*abs(u)**2.4))
    for j in range(len(ys)-1):
        for i in range(n-1):fs.append((j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i))
    o=malla(vs,fs,.30,.7,2);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.03;mancha(o,.16,.40,6);return o
c=canoa();c.location=(-.55,-.3,0);c.rotation_euler=(0,0,math.radians(-4))

# salpicaduras
import random;random.seed(4)
for i in range(150):
    a=random.random()*6.28;c0=random.choice([(.05,5.5),(.5,6.7),(1.6,8.1),(2.7,9.6)]);r=random.gauss(.35,.18);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=random.uniform(.004,.009),location=(c0[0]+r*math.cos(a),c0[1]+r*math.sin(a),random.expovariate(6)));bpy.context.object.data.materials.append(mat(.95,.3))
luz((52,0,-35),3.2,.9);camara((-.50,-.55,1.15),(.45,6.6,.55),40);saca('bv.png',1200,800,48,False)
