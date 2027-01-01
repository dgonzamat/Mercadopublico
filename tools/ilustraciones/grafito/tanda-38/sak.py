import sys;sys.path.insert(0,'/tmp/ref/bl')
from ser import *
import random
limpia()
# mesa de tablas
for i in range(-5,6):
    o=caja((0,i*.12+.02,-.02),(1.8,.117,.04),.4,.6,.002);o.location.x=random.uniform(-.1,.1);mm=o.data.materials[0];nt=mm.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');c=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(2.5,60,10);mp.inputs['Location'].default_value=(i*3,i*7,0);t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Detail'].default_value=6;r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7;g=random.uniform(.8,1.15);r.color_ramp.elements[0].color=(.10*g,)*3+(1,);r.color_ramp.elements[1].color=(.36*g,)*3+(1,)
    nt.links.new(c.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],t.inputs['Vector']);nt.links.new(t.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color'])
# sobre abierto con la solapa levantada
caja((.085,.035,.002),(.17,.11,.003),.93,.9,.001,(0,0,-14))
malla([(-.085,.055,.0),(.085,.055,.0),(0,.0,.0015)],[(0,1,2)],.80,.9);o=bpy.context.scene.objects[-1]
for q in bpy.data.objects:
    if q.type=='MESH' and len(q.data.vertices)==3:q.location=(.085,.035,.0045);q.rotation_euler=(0,0,math.radians(-14));q.data.materials[0]=mat(.72,.9)
def pelo(P,r=.00055):
    c=bpy.data.curves.new('p','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;s=c.splines.new('NURBS');s.points.add(len(P)-1)
    for p,v in zip(s.points,P):p.co=(*v,1)
    s.use_endpoint_u=True;s.order_u=4;o=bpy.data.objects.new('p',c);bpy.context.scene.collection.objects.link(o);c.materials.append(mat(.008,.4))
# paño claro: dos mitades del pelo de 15 cm
caja((-.10,-.055,.0012),(.21,.13,.0024),.80,.95,.0008,(0,0,6))
pelo([(-.185,-.085,.003),(-.165,-.060,.005),(-.145,-.058,.004),(-.122,-.068,.005),(-.108,-.062,.003)])
pelo([(-.098,-.056,.003),(-.080,-.044,.005),(-.060,-.046,.004),(-.040,-.030,.005),(-.022,-.032,.003)])
# tijeras
def tij(p,rz):
    e=bpy.data.objects.new('t',None);bpy.context.scene.collection.objects.link(e);O=[]
    for s in(-1,1):
        a=math.radians(13*s);R=Matrix.Rotation(a,3,'Z')
        V=[(-.006,-.01),(.006,-.01),(.0045,.05),(.0005,.088),(-.003,.05)];
        vs=[tuple(R@Vector((x*s,y,z+.0026*(s>0)))) for z in(.003,.0052) for x,y in V];n=5
        fs=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
        o=malla(vs,fs,.6,.2);o.data.materials[0]=metal(.55,.22);O.append(o)
        k=[tuple(R@Vector(v)) for v in((0,-.008,.005),(.003*s,-.03,.005),(.008*s,-.046,.005))];O.append(tubo([(*k[0],.005,.003),(*k[1],.004,.003),(*k[2],.005,.003)],.02,.3))
        c=R@Vector((.012*s,-.068,.005));d=dona(.019,.02,tuple(c),.3,.0042);d.scale=(1,1.35,1);d.rotation_euler=(0,0,a);O.append(d)
    bpy.ops.mesh.primitive_cylinder_add(radius=.004,depth=.006,location=(0,0,.008));bpy.context.object.data.materials.append(metal(.7,.2));O.append(bpy.context.object)
    for o in O:o.parent=e
    e.location=p;e.rotation_euler=(0,0,math.radians(rz))
tij((-.075,.075,.0),150)
luz((48,0,-50),3.0,.45);camara((-.035,-.42,.42),(-.035,.012,0),44);saca('sak.png',1200,800,64,True)
