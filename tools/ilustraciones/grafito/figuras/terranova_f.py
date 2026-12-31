import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from figura import *
import random;random.seed(2)
limpia()
s=suelo(60,420,((.5,7.),(.16,.8)),.33,(0,0,-.1));mancha(s,.18,.5,1.2);s.rotation_euler=(math.radians(-1.6),0,0)
for i in range(900):
    x=random.uniform(-9,9);y=random.uniform(-6.5,7);d=random.random()**2*.16+.03
    if abs(x)<2.9 and -2.6<y<2.8 and random.random()<.8:continue
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=d,location=(x,y,-.03-y*.028),rotation=(random.random()*3,0,random.random()*6));o=bpy.context.object;o.scale=(1.3,1,.62);o.data.materials.append(mat(random.uniform(.10,.55),.8));bpy.ops.object.shade_smooth()
mar(160,(0,92,-.42),.8,.12)
# masa de 5,6 x 5 m, sin cabeza ni cola, con siete lóbulos en un borde y fleco
N=160;import bmesh
from mathutils import noise
m=bmesh.new();R=34;filas=[]
def borde(a):
    r=2.6+.22*math.sin(2*a+.6)+.12*math.sin(3*a)
    lob=0
    if -2.6<a<-1.0:lob=.34*(.5+.5*math.cos((a+1.0)*7*2*math.pi/1.6))**3      # lóbulos hacia quien mira
    return r,lob
for j in range(R+1):
    t=j/R;f=[]
    for i in range(N):
        a=-math.pi+2*math.pi*i/N;b0,lob=borde(a);r=b0*t-lob*t**7;x,y=r*math.cos(a)*1.06,r*math.sin(a)*.95;z=.62*(1-t**2.6)**.7+(.22*noise.noise(Vector((x*.8+5,y*.8,1)))+.12*noise.noise(Vector((x*1.9,y*1.9,0))))*(1-t**6)+.05*noise.noise(Vector((x*4,y*4,3)))
        f.append(m.verts.new((x,y,z)))
    filas.append(f)
for j in range(R):
    for i in range(N):
        try:m.faces.new((filas[j][i],filas[j][(i+1)%N],filas[j+1][(i+1)%N],filas[j+1][i]))
        except ValueError:pass
bmesh.ops.remove_doubles(m,verts=m.verts,dist=.001);me=bpy.data.meshes.new('m');m.to_mesh(me);o=bpy.data.objects.new('m',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.8,.6))
for f in me.polygons:f.use_smooth=True
o.modifiers.new('s','SUBSURF').render_levels=1;ruido(o,.05,.09);mancha(o,.45,.88,1.6)
g=o.vertex_groups.new(name='b');[g.add([v.index],1,'REPLACE') for v in me.vertices if v.co.z<.16];p=pelaje(o,.20,5200,.55,6,'b')
V=[('male_casualsuit05','short02',[(1.0,.14),(0,.22)],CADERA,(-2.7,3.0),12),('male_casualsuit01','short01',[(1.0,.4),(0,.12)],MIRA,(-1.5,3.4),4),('male_casualsuit03','short04',[(1.0,.6),(0,.16)],MIRA,(1.2,3.3),-10)]
for ro,pe,zo,pz,(x,y),rz in V:pon(ro,pe,CAS,zo,pz,(x,y,-.06-y*.028),rz)
pon('male_casualsuit05','short01',CAS,[(1.0,.10),(0,.2)],CUCLI,(3.35,.5,0),-92,hz=-.45)
luz((52,8,40),2.2,.6);camara((-1.9,-7.4,2.7),(.1,.7,.45),44);saca('terranova.png',1200,820,56,True)
