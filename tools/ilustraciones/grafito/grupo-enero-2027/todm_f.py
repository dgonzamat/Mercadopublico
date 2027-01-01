import sys;sys.path.insert(0,'/tmp/ref/bl')
from figura import *
limpia();import random;random.seed(1)
c=caja((0,20,-.05),(7.4,90,.1),.10,.35);ruido(c,.01,.3)
for s in(-1,1):
    caja((s*5.0,20,.03),(2.4,90,.16),.25,.8);caja((s*3.75,20,.03),(.16,90,.18),.45,.7)
for y in range(-6,60,4):caja((0,y,.005),(.12,1.8,.01),.8,.6)
# viviendas a la derecha, arbustos a la izquierda
for y in(9,19,30,42):casa((11.2,y,0),-90,(8.5,6.5,4.6),.20,.06)
for y in range(-4,50,2):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=random.uniform(.9,1.5),location=(-7.6-random.random(),y,.6));o=bpy.context.object;ruido(o,.9,.35);ruido(o,.3,.1);o.data.materials.append(mat(.08,1))
bosque(-30,-10,4,50,40,(6,10),'copa');fondo(90,.006,0,70)
def farola(x,y,e):
    d=-1 if x>0 else 1
    tubo([(x,y,0,.08,.08),(x,y,5,.06,.06),(x+d*.4,y,5.9,.05,.05),(x+d*1.4,y,6.0,.04,.04)],.3,n=10,sub=1);luzbrillante((x+d*1.5,y,5.93),.12,40,(2.2,1,.5),e)
farola(4.1,6.5,260);farola(-4.1,17,260)
# objeto: 6 m de ancho, cúpula clara arriba, hilera de ventanas cuadradas oscuras, mitad inferior que gira, a 1,5 m del asfalto
Z=1.5;cx,cy=0,12
t=torno([(0,3.3),(.9,3.2),(1.7,2.9),(2.3,2.45),(2.55,2.1)],(cx,cy,Z),1);b=next(n for n in t.data.materials[0].node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=1.6
torno([(2.55,2.1),(2.75,1.9),(2.85,1.45),(3.0,1.25)],(cx,cy,Z),.55,True,.35);torno([(3.0,1.25),(3.0,1.1),(2.3,.55),(1.3,.12),(.8,0),(0,0)],(cx,cy,Z),.30,True,.3)
for k in range(28):
    a=2*math.pi*k/28;o=caja((cx+2.80*math.cos(a),cy+2.80*math.sin(a),Z+1.68),(.10,.36,.36),.01,.2,.01,(0,0,math.degrees(a)))
for k in range(18):
    a=2*math.pi*k/18+.1;tubo([(cx+2.6*math.cos(a),cy+2.6*math.sin(a),Z+.79,.02,.05),(cx+1.35*math.cos(a+.35),cy+1.35*math.sin(a+.35),Z+.12,.02,.04)],.75,n=6,sub=1)
l=bpy.data.lights.new('p','AREA');l.energy=420;l.size=4.5;l.shape='DISK';q=bpy.data.objects.new('p',l);q.location=(cx,cy,Z-.06);bpy.context.scene.collection.objects.link(q)
auto((-1.75,1.2,0),180,.62,'sedan',1975,500)
caja((-1.75,1.3,1.53),(1.0,.16,.12),.6,.3,.02)
luzbrillante((-1.75,1.3,1.66),.11,1.2)
noche(.05,.06);camara((-4.0,-5.6,2.35),(.1,10,1.75),50);saca('todm.png',1200,820,64,True)
