import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from figura import *
limpia()
# disfraz peludo tendido de espaldas dentro del congelador, medio cubierto por el hielo; asoma un pie de goma
b,r=simio(.09,9000,.20,.42);mechones(b,.20)
pose(r,{'upperarm01.L':(4,48,0),'upperarm01.R':(-4,-48,0),'lowerarm01.L':(-22,30,0),'lowerarm01.R':(-46,-55,0),'upperleg01.L':(-8,4,0),'lowerleg01.L':(12,0,0),'upperleg01.R':(-30,0,0),'lowerleg01.R':(26,0,0),'spine03':(8,0,0),'neck01':(6,0,0),'head':(8,0,-36)})
r.rotation_euler=(math.radians(-90),0,math.radians(90));r.location=(.98,0,.42)      # acostado, cabeza a la izquierda
W,D,Hh=2.15,.86,.86;t=.07
for c,d in(((0,-D/2,Hh/2),(W,t,Hh)),((0,D/2,Hh/2),(W,t,Hh)),((-W/2,0,Hh/2),(t,D+t,Hh)),((W/2,0,Hh/2),(t,D+t,Hh)),((0,0,.05),(W,D,.1))):caja(c,d,.80,.35,.02)
caja((0,-D/2-.045,Hh-.03),(W+.12,.03,.06),.45,.4,.01);caja((0,D/2+.07+Hh*.42,Hh+.36),(W+.1,.09,Hh*.95),.82,.35,.03,(12,0,0))
hielo=bpy.data.materials.new('h');hielo.use_nodes=True;q=next(n for n in hielo.node_tree.nodes if n.type=='BSDF_PRINCIPLED');q.inputs['Base Color'].default_value=(.95,.95,.95,1);q.inputs['Roughness'].default_value=.12;q.inputs['Transmission Weight'].default_value=.93;q.inputs['IOR'].default_value=1.2
bpy.ops.mesh.primitive_grid_add(x_subdivisions=160,y_subdivisions=70,size=1,location=(0,0,.52));o=bpy.context.object;o.scale=(W-.08,D-.08,1);bpy.ops.object.transform_apply(scale=True);ruido(o,.10,.16);ruido(o,.03,.04);o.data.materials.append(hielo);bpy.ops.object.shade_smooth()
import random;random.seed(3)
for i in range(95):
    x=random.uniform(-1,1);y=random.choice((-1,1))*random.uniform(.16,.39);s=random.uniform(.03,.085)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=s,location=(x,y,.53),rotation=[random.uniform(0,3) for _ in range(3)]);bpy.context.object.data.materials.append(hielo)
s=caja((0,0,-.02),(9,9,.04),.30,.8);caja((0,2.1,1.5),(9,.1,3.4),.42,.9)
luz((14,10,0),3.4,.7);camara((-.75,-1.05,2.75),(-.10,-.02,.52),48);saca('georgia.png',1200,860,64,True)
