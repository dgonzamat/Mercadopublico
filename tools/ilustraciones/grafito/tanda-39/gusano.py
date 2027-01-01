import sys;sys.path.insert(0,'/tmp/w/s')
from cab import *
import random
limpia();R=random.Random(2)
n=150;P=[]
for i in range(n):
    t=i/(n-1);x=-.62+1.22*t;y=.13*math.sin(5.6*t+.4)+.07*math.sin(10*t);P.append(Vector((x,y,0)))
def rad(t):return .036*min(1,(t*14)**.5+.25)*min(1,((1-t)*7)**.6+.12)
sec=[]
V=[];F=[];K=28
for i in range(n*4):
    u=i/(n*4-1)*(n-1);j=min(int(u),n-2);p=P[j].lerp(P[j+1],u-j);d=(P[j+1]-P[j]).normalized();s=Vector((-d.y,d.x,0));r=rad(u/(n-1))*(1-.16*abs(math.cos(math.pi*u*.62))**10)
    for k in range(K):a=2*math.pi*k/K;V.append(p+s*r*1.15*math.cos(a)+Vector((0,0,.036+r*.95*math.sin(a))))
    if i:
        for k in range(K):b=(i-1)*K;F.append((b+k,b+(k+1)%K,b+K+(k+1)%K,b+K+k))
me=bpy.data.meshes.new('g');me.from_pydata([tuple(v) for v in V],[],F);o=bpy.data.objects.new('g',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.16,.2))
for q in me.polygons:q.use_smooth=True
# branquias en pluma, a los dos lados
c=bpy.data.curves.new('b','CURVE');c.dimensions='3D';c.bevel_depth=.0020;ob=bpy.data.objects.new('b',c);bpy.context.scene.collection.objects.link(ob);c.materials.append(mat(.9,.5))
def hilo(a,b,m):
    s=c.splines.new('POLY');s.points.add(2)
    for q,v in zip(s.points,(a,m,b)):q.co=(*v,1)
for i in range(7,n-6,2):
    d=(P[i+1]-P[i]).normalized();s=Vector((-d.y,d.x,0));r=rad(i/(n-1))
    for l in(-1,1):
        a=P[i]+s*l*r*1.05+Vector((0,0,.044));L=.058*R.uniform(.8,1.2)
        for g in(-.9,-.45,0,.45,.9):
            e=a+s*l*L*(1-.25*abs(g))+d*L*g*.7+Vector((0,0,.016*R.uniform(.3,1.3)));hilo(a,e,(a+e)/2+Vector((0,0,.012)))
# cabeza: cinco antenas cortas
for g in(-.8,-.4,0,.4,.8):
    a=P[-1]+Vector((-.01,0,.045));e=a+Vector((.05,.045*g,.02));hilo(a,e,(a+e)/2+Vector((0,0,.01)));
sombra(6,0,(0,0));luz((38,0,-40),2.6,.25);foco((-.4,-1.1,.9),9,.1)
cm=bpy.data.cameras.new('c');k=bpy.data.objects.new('c',cm);cm.angle=math.radians(36);k.location=(.05,-1.75,.72);k.rotation_euler=(Vector((0,0,.0))-k.location).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(k);bpy.context.scene.camera=k
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=20;s.cycles.use_denoising=True;s.render.film_transparent=True;s.render.resolution_x=1500;s.render.resolution_y=800;s.view_settings.view_transform='Standard';s.render.image_settings.color_mode='RGBA';s.render.filepath='/tmp/w/s/gusano-obj.png';bpy.ops.render.render(write_still=True)
