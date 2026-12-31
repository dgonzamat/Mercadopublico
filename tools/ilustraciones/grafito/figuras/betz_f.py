import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from figura import *
limpia()
s=caja((0,0,-.02),(9,9,.04),.3);tablas(s,.11,1.5,.34)
caja((0,2.6,1.4),(9,.1,2.9),.55,.9);caja((0,2.53,.08),(9,.06,.16),.75,.4,.01)
# esfera de acero de 20 cm en primer plano
bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=64,radius=.1016,location=(-.52,-.35,.1016));bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(metal(.72,.05))
# sofá
for c,d in(((.55,1.75,.24),(2.1,.85,.30)),((.55,2.18,.55),(2.1,.24,.75)),((-.58,1.75,.38),(.24,.9,.62)),((1.68,1.75,.38),(.24,.9,.62))):caja(c,d,.24,.95,.07)
for x in(.05,1.05):caja((x,1.68,.44),(.96,.8,.16),.30,.95,.07)
# ventana y cuadro
caja((-1.75,2.54,1.6),(1.1,.04,1.2),.95,.3);caja((-1.75,2.51,1.6),(.05,.05,1.2),.6);caja((-1.75,2.51,1.6),(1.1,.05,.05),.6)
b,r,P=humano(('male_casualsuit03','shoes03'),'short04',dict(age=.5,weight=.45),'young_caucasian_male')
tinta(P[0],[(.98,.42),(0,.09)]);tinta(P[1],[(0,.03)])
pose(r,{**SEN,'spine05':(6,0,0),'spine03':(10,0,0),'neck01':(14,0,0),'head':(12,0,-14),'upperarm01.L':(-14,34,0),'lowerarm01.L':(-62,0,8),'upperarm01.R':(-6,-30,0),'lowerarm01.R':(-52,0,58)})
bpy.context.view_layer.update();q=(r.matrix_world@r.pose.bones['spine05'].head).z
r.location=(.42,1.62,.60-q)
bpy.context.view_layer.update();mL=r.matrix_world@r.pose.bones['wrist.L'].tail;mR=r.matrix_world@r.pose.bones['wrist.R'].tail;print('MANOS',mL,mR)
# guitarra: caja (dos óvalos), mástil y clavijero, entre las dos manos
import bmesh
from mathutils import noise
def guitarra(o,dir_,normal):
    dir_=dir_.normalized();normal=(normal-dir_*normal.dot(dir_)).normalized();lat=dir_.cross(normal)
    M=Matrix((lat,dir_,normal)).transposed().to_4x4();M.translation=o
    N=72;pts=[]
    for i in range(N):
        a=2*math.pi*i/N;y=math.cos(a)*.245;w=.185*(1-.20*math.cos(a))*abs(math.sin(a))**.62*(1-.24*math.exp(-((y-.03)/.07)**2));pts.append((math.copysign(w,math.sin(a)),y))
    m=bmesh.new();A=[m.verts.new((x,y,.045)) for x,y in pts];B=[m.verts.new((x,y,-.045)) for x,y in pts];m.faces.new(A);m.faces.new(B[::-1]);[m.faces.new((A[i],B[i],B[(i+1)%N],A[(i+1)%N])) for i in range(N)]
    bmesh.ops.recalc_face_normals(m,faces=m.faces);me=bpy.data.meshes.new('g');m.to_mesh(me);ob=bpy.data.objects.new('g',me);bpy.context.scene.collection.objects.link(ob);ob.matrix_world=M;me.materials.append(mat(.45,.25));me.materials.append(mat(.12,.3))
    for f in me.polygons:
        if abs(f.normal.z)<.5:f.material_index=1
    def pz(c,d,g):o_=caja((0,0,0),d,g,.4,.003);o_.matrix_world=M@Matrix.Translation(c)
    pz((0,.50,.05),(.05,.62,.022),.06);pz((0,.86,.045),(.07,.15,.02),.10);pz((0,-.10,.05),(.13,.03,.012),.05)
    bpy.ops.mesh.primitive_cylinder_add(radius=.045,depth=.004,vertices=48);bpy.context.object.data.materials.append(mat(.01));bpy.context.object.matrix_world=M@Matrix.Translation((0,.085,.0455))
    for i in range(6):pz(((i-2.5)*.0075,.33,.064),(.0012,.92,.0012),.9)
d=(mL-mR);guitarra(mR+d.normalized()*.06+Vector((0,.055,.02)),d,Vector((0,-1,.25)))
luz((58,0,-48),2.6,.40);camara((-.75,-2.30,.72),(.02,.6,.50),46);saca('betz.png',1200,860,64,True)
