import sys;sys.path.insert(0,'/tmp/ref/bl')
from foto import *
limpia();random.seed(7)
atrapa(200,0)
L=[-2.05,-.72,.72,2.05]
def borde(a):
    r=1+.05*math.sin(2*a+.5)+.03*math.sin(5*a);d=(a-math.pi+math.pi)%(2*math.pi)-math.pi
    return r
def al(x,y,t,a):
    u=(-x/3.05+1)/2                       # 1 en el extremo alto
    z=(.30+1.05*max(0,u)**1.1)*max(0,1-t**3)**.6*(1+.14*noise.noise(Vector((x*.8,y*.8,1))))
    return z
o=masa(borde,al,3.05,2.75,.32,.62,3,46,240,.05);ruido(o,.05,.14)
g=o.vertex_groups.new(name='b');[g.add([v.index],1,'REPLACE') for v in o.data.vertices if v.co.z>.06];p=pelaje(o,.20,15000,.36,10,'b');mechones(o,.55,.7,.08)
for k,y in enumerate(L):
    l=tubo([(-1.7,y*.60,.95,.30,.22),(-2.25,y*.66,.98,.40,.30),(-2.75,y*.72,.80,.42,.34),(-3.05,y*.76,.48,.36,.32),(-3.2,y*.78,.18,.26,.22),(-3.25,y*.78,.04,.12,.08)],.5);ruido(l,.22,.5);ruido(l,.06,.14);mancha(l,.30,.62,2)
# Boote se acerca; su compañero se queda atrás
b,r,P=pon('male_casualsuit05','short02',CAS,[(1.0,.40),(0,.13)],MIRA,(-3.3,3.7,0),8);alcanza(r,'R',(-3.35,3.0,.95),(0,-1,-1),10);mira(r,(-3.2,1.2,.6))
b,r,P=pon('male_casualsuit01','short01',CAS,[(1.0,.18),(0,.3)],BR,(4.6,-1.7,0),-95)
e=bpy.data.objects.new('todo',None);bpy.context.scene.collection.objects.link(e)
for o in list(bpy.context.scene.objects):
    if o is not e and o.parent is None and not o.is_shadow_catcher:o.parent=e
e.location=(1.2,10.4,0);e.rotation_euler=(0,0,math.radians(50))
luz((48,0,-75),1.5,.22);cam(2.3,.47,.5,58,1200,740);saca('tasma.png',1200,740,56,False)
