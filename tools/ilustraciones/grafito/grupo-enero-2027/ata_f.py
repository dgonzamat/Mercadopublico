import sys;sys.path.insert(0,'/tmp/ref/bl')
from foto import *
limpia();random.seed(2);atrapa(200,0)
b,r,P=pon('male_casualsuit05','short02',CAS,[(1.0,.30),(0,.16)],CUCLI,(-.55,5.0,0),60,hz=-.45)
# hoyo con borde de tierra removida
for i in range(420):
    a=random.random()*6.283;d=random.gauss(.52,.10);s=random.random()**2*.07+.015
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=s,location=(.45+d*1.25*math.cos(a),4.75+d*.8*math.sin(a),s*.3));o=bpy.context.object;o.scale=(1.2,1,.7);o.data.materials.append(mat(random.uniform(.12,.4),.95))
bpy.ops.mesh.primitive_cylinder_add(radius=.45,depth=.012,location=(.45,4.75,.006));o=bpy.context.object;o.scale=(1.2,.75,1);o.data.materials.append(mat(.01))
# atado de tela cerrado, sin nada a la vista
t=tubo([(.08,4.30,.05,.02,.02),(.13,4.30,.06,.05,.05),(.20,4.30,.065,.062,.06),(.30,4.31,.06,.06,.055),(.36,4.31,.05,.03,.03),(.40,4.32,.07,.045,.05),(.44,4.33,.08,.02,.03)],.8);ruido(t,.04,.05);ruido(t,.015,.02)
# pala apoyada en la tierra
tubo([(1.15,5.2,.03,.018,.018),(1.42,5.4,1.2,.018,.018)],.35,n=8,sub=1)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.15,location=(1.13,5.18,.08));o=bpy.context.object;o.scale=(.75,.16,1.15);o.rotation_euler=(0,.2,.4);o.data.materials.append(mat(.12,.4))
e=bpy.data.objects.new('todo',None);bpy.context.scene.collection.objects.link(e)
for o in list(bpy.context.scene.objects):
    if o is not e and o.parent is None and not o.is_shadow_catcher:o.parent=e
e.location=(-1.0,4.4,0)
luz((52,0,-70),2.6,.25);cam(1.55,.655,.72,56,1200,711);saca('ata.png',1200,711,56,False)
