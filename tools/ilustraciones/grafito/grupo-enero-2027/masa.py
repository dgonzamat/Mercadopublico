from figura import *
from mathutils import noise
import random,bmesh
def masa(borde,alto,esx=1,esy=1,g1=.45,g2=.88,sem=1,R=40,N=200,arr=.05):
    """Cuerpo sin forma: borde(a)->radio; alto(x,y,t)->altura."""
    m=bmesh.new();filas=[]
    for j in range(R+1):
        t=j/R;f=[]
        for i in range(N):
            a=-math.pi+2*math.pi*i/N;r=borde(a)*t;x,y=r*math.cos(a)*esx,r*math.sin(a)*esy
            f.append(m.verts.new((x,y,alto(x,y,t,a)+arr*noise.noise(Vector((x*4,y*4,sem))))))
        filas.append(f)
    for j in range(R):
        for i in range(N):
            try:m.faces.new((filas[j][i],filas[j][(i+1)%N],filas[j+1][(i+1)%N],filas[j+1][i]))
            except ValueError:pass
    bmesh.ops.remove_doubles(m,verts=m.verts,dist=.001);me=bpy.data.meshes.new('m');m.to_mesh(me);m.free();o=bpy.data.objects.new('m',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.8,.6))
    for f in me.polygons:f.use_smooth=True
    o.modifiers.new('s','SUBSURF').render_levels=1;mancha(o,g1,g2,1.1);return o
