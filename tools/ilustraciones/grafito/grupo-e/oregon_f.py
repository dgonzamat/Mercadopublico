from be import *
limpia();luz((48,0,-50),2.4,.7)
import bpy
def ala(p,g=.7):
    vs=[Vector(v) for v in p];me=bpy.data.meshes.new('a');n=len(vs)//2;f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)];me.from_pydata(vs,[],f);o=bpy.data.objects.new('a',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(g,.4));return o
W=.72
def fus(xs):return [(x,0,z,r,r) for x,z,r in xs]
B=[tubo([(-27,0,.1,.15,.2),(-26.3,0,.05,1.0,1.0),(-24.5,0,0,2.0,2.0),(-22,0,0,2.6,2.6),(-18,0,0,2.7,2.7),(0,0,0,2.7,2.7),(12,0,0,2.7,2.7),(18,0,.5,2.2,2.2),(24,0,1.3,1.1,1.1),(28,0,1.8,.3,.35)],W,.35)]
for s in(-1,1):
    B.append(ala([(-7,s*2,-1.4),(4,s*2,-1.4),(12.5,s*25,1.2),(9.5,s*25,1.2),(-7,s*2,-.7),(4,s*2,-.9),(12.5,s*25,1.35),(9.5,s*25,1.35)]))
    B.append(ala([(20.5,s*1,1.6),(26,s*1,1.6),(29,s*9.5,2.3),(27,s*9.5,2.3),(20.5,s*1,1.95),(26,s*1,1.9),(29,s*9.5,2.42),(27,s*9.5,2.42)]))
    B.append(tubo([(-6.5,s*8.2,-2.6,1.35,1.35),(-5.5,s*8.2,-2.6,1.55,1.55),(-2,s*8.2,-2.5,1.4,1.4),(.4,s*8.2,-2.4,.8,.8)],.6,.35));B.append(tubo([(-6.62,s*8.2,-2.6,1.1,1.1),(-6.5,s*8.2,-2.6,1.1,1.1)],.05))
B.append(ala([(17,-.18,2),(26.5,-.12,2.2),(30,-.08,10.6),(26.3,-.08,10.6),(17,.18,2),(26.5,.12,2.2),(30,.08,10.6),(26.3,.08,10.6)]))
B.append(tubo([(-25.3,-1.0,.95,.12,.12),(-24.5,-1.35,1.05,.35,.30),(-23.8,-1.7,1.05,.2,.25)],.04))
for i in range(46):
    x=-20+i*.82;B.append(caja((x,-2.62,.55),(.28,.12,.42),.12,.3,.05))
e=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(e)
for o in B:o.parent=e
e.location=(0,120,9);e.rotation_euler=(math.radians(-10),math.radians(-2),math.radians(-16))
cam(0,30,3);rend('oregon',ms=32)
