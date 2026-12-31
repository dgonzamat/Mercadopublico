import sys;sys.path.insert(0,'/tmp/ref/bl')
from figura import *
import random;R=random.Random(4)
limpia()
K=10.   # 1 unidad = 10 cm
def jenglot(alto,x,y,rz,pz,melena,sem):
    b,r,P=humano((),None,dict(age=.85,weight=.0,muscle=.25,height=.5,proportions=.2));W=b.matrix_world
    e=r.matrix_world@r.pose.bones['eye.L'].head;zo,yo=e.z,e.y
    G=b.vertex_groups.new(name='cab');ks=b.data.shape_keys.key_blocks if b.data.shape_keys else [b.data]
    import numpy as np
    def arr(k):a=np.empty(len(b.data.vertices)*3);k.data.foreach_get('co',a);return a.reshape(-1,3)
    CO=arr(ks[0]);B0=CO.copy()
    for k in list(ks)[1:]:CO+=k.value*(arr(k)-B0)
    for v in b.data.vertices:
        c=W@Vector(CO[v.index]);G.add([v.index],1 if v.index<13380 and c.z>zo+.045 or (v.index<13380 and c.z>zo-.05 and c.y>yo+.10) else 0,'REPLACE')
    b.data.materials.clear();m=mat(.13,.75);b.data.materials.append(m);mancha(b,.05,.22,9)
    for f in b.data.polygons:f.material_index=0
    ruido(b,.012,.03)
    bpy.context.view_layer.update();pose(r,pz)
    s=alto/10/1.68;r.scale=(s,)*3;r.rotation_euler=(0,0,math.radians(rz));r.location=(x,y,.02)
    bpy.context.view_layer.update();h=r.matrix_world@r.pose.bones['head'].tail;hb=r.matrix_world@r.pose.bones['head'].head;q=math.radians(rz)
    fr=Vector((math.sin(q),-math.cos(q),0));la=Vector((math.cos(q),math.sin(q),0));al=alto/10
    # melena más larga que el cuerpo: mechones que caen por la espalda y los hombros hasta la base
    c=(h+hb)/2+Vector((0,0,.012*al))
    for i in range(430):
        a=R.uniform(.62,5.66);rr=.050*al*R.uniform(.9,1.05);d=fr*math.cos(a)+la*math.sin(a);z0=h.z-R.uniform(.004,.03)*al
        p0=Vector((c.x,c.y,h.z+.004*al))+d*rr*R.uniform(.05,.5);p1=Vector((c.x,c.y,z0-.03*al))+d*rr*1.12;f=R.uniform(.10,.21)*al
        fin=R.uniform(.02,.12)*al if R.random()<melena else R.uniform(.2,.6)*al;p2=Vector((c.x,c.y,c.z*.55))+d*(f*.8);p3=Vector((c.x,c.y,fin))+d*(f*R.uniform(1,1.35))+la*R.uniform(-.02,.02)*al
        tubo([(*p0,.0022*al,.0022*al),(*p1,.0032*al,.0022*al),(*((p1+p2)/2),.003*al,.0022*al),(*p2,.0026*al,.002*al),(*p3,.0009*al,.0009*al)],R.choice((.012,.02,.05)),.35,5,1)
    # colmillos y uñas largas
    bo=Vector((c.x,c.y,0))
    for s_ in(-1,1):
        w=fr*.066*al+la*s_*.011*al;z=hb.z-.012*al;tubo([(c.x+w.x,c.y+w.y,z,.0042*al,.0042*al),(c.x+w.x*1.12,c.y+w.y*1.12,z-.016*al,.003*al,.003*al),(c.x+w.x*1.14,c.y+w.y*1.14,z-.032*al,.0006*al,.0006*al)],.9,.3,8,1)
    for s_ in('L','R'):
        for k in(2,3,4,5):
            t=r.matrix_world@r.pose.bones[f'finger{k}-3.{s_}'].tail;dd=(t-r.matrix_world@r.pose.bones[f'finger{k}-3.{s_}'].head).normalized();u=t+dd*.045*al;tubo([(*t,.0035*al,.0035*al),(*(t+dd*.02*al+fr*.004*al),.0025*al,.0025*al),(*(u+fr*.010*al),.0006*al,.0006*al)],.6,.4,6,1)
AB={'upperarm01.L':(-22,24,0),'upperarm01.R':(-22,-24,0),'lowerarm01.L':(-52,0,-8),'lowerarm01.R':(-52,0,8),'upperleg01.L':(-14,4,0),'upperleg01.R':(-14,-4,0),'lowerleg01.L':(26,0,0),'lowerleg01.R':(26,0,0),'spine05':(8,0,0),'head':(8,0,0)}
jenglot(61.3,1.35,1.6,-8,AB,.9,1);jenglot(32.0,-1.55,.2,10,{**AB,'upperarm01.L':(-40,20,0),'head':(4,0,10)},.8,2);jenglot(16.8,-.1,-1.1,-4,AB,.95,3)
# vitrina: tres peanas con paño, cristales y luz desde arriba
caja((0,.6,-.6),(9.4,6.4,1.2),.30,.8,.05);caja((0,.6,.0),(8.6,5.6,.02),.60,.9)
for x,y,w in((1.35,1.6,2.1),(-1.55,.2,1.5),(-.1,-1.1,1.0)):caja((x,y,.0),(w,w,.05),.10,.5,.01)
for x in(-4.5,4.5):
    for y in(-2.4,3.6):caja((x,y,4.6),(.12,.12,9.2),.08,.4)
caja((0,3.7,4),(9.2,.05,9),.24,.9);caja((0,.6,8.4),(9.4,6.4,.3),.12,.6)
a=bpy.data.lights.new('a','AREA');a.energy=620;a.size=3;q=bpy.data.objects.new('a',a);q.location=(-2.2,-2.8,8.0);q.rotation_euler=(Vector((.3,.8,2.4))-Vector(q.location)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(q)
luz((38,0,-34),1.1,.42);camara((-.5,-15.2,4.3),(.0,.7,2.95),35);saca('jenglot.png',1200,980,56,True)
