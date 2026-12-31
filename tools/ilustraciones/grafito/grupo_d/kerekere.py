import sys;sys.path.insert(0,'/tmp/ref/bl')
from figura import *
import random;R=random.Random(2)
limpia()
# fragmento de 5,7 x 4,4 x 2,5 cm (1 cm = 1 unidad): eje y seis aletas en T de láminas apiladas, fundidas por el calor
L=5.7;N=46;dz=L/N
def perfil(k):          # sección: media corona con seis aletas en T
    P=[];n=6
    pts=[]
    for i in range(n):
        a=math.radians(8+i*(164/(n-1)));w=.13;W=.27;r0,r1,r2=1.18,1.92,2.22
        def q(r,t):return (r*math.cos(a)-t*math.sin(a),r*math.sin(a)+t*math.cos(a))
        pts+= [q(r0,-w),q(r1,-w),q(r1,-W),q(r2,-W*.92),q(r2,W*.92),q(r1,W),q(r1,w),q(r0,w)]
    ar=[(.45*math.cos(math.radians(t)),.45*math.sin(math.radians(t))) for t in range(172,7,-12)]
    return pts+[(-1.18,-.05),(-.5,-.05)]+ar+[(.5,-.05),(1.18,-.05)]
import bmesh
B=perfil(0)
from mathutils import noise
for k in range(N):
    m=bmesh.new();vs=[];z0=-L/2+k*dz;t=k/N
    for z in(z0,z0+dz*.80):
        A=[]
        for x,y in B:
            r=math.hypot(x,y);f=noise.noise(Vector((x*1.1,y*1.1,z*.7)));g=noise.noise(Vector((x*3,y*3,z*2+5)))
            fin=max(0,z/(L/2)-.70)*1.5;c=1-(max(0,r-1.0)*(.22*max(0,f+.35)+.55*fin*max(0,.45+f)))+.03*g+R.uniform(-.006,.006)
            A.append(m.verts.new((x*c,y*c,z)))
        vs.append(A)
    n=len(B);m.faces.new(vs[0][::-1]);m.faces.new(vs[1])
    for i in range(n):m.faces.new((vs[0][i],vs[0][(i+1)%n],vs[1][(i+1)%n],vs[1][i]))
    bmesh.ops.recalc_face_normals(m,faces=m.faces);me=bpy.data.meshes.new('l');m.to_mesh(me);m.free();o=bpy.data.objects.new('l',me);bpy.context.scene.collection.objects.link(o)
    me.materials.append(mat(R.uniform(.16,.30),.45));b=o.modifiers.new('b','BEVEL');b.width=.012;b.segments=2
    o.rotation_euler=(math.radians(90),0,math.radians(38));o.location=(0,0,.12)
# goterones de metal fundido sobre las aletas
M=(Matrix.Translation((0,0,.12))@Euler((math.radians(90),0,math.radians(38))).to_matrix().to_4x4())
for i in range(46):
    a=math.radians(8+R.randrange(6)*(164/5)+R.uniform(-5,5));r=R.uniform(1.35,1.85);z=R.choice((-1,1))*L/2*R.uniform(.3,.86)
    p=M@Vector((r*math.cos(a)*.95,r*math.sin(a)*.95,z));bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=R.uniform(.05,.15),location=p);o=bpy.context.object;o.scale=(R.uniform(.7,1.5),R.uniform(.7,1.5),R.uniform(.5,1));ruido(o,.12,.18);o.data.materials.append(mat(R.uniform(.12,.3),.35));bpy.ops.object.shade_smooth()
s=caja((0,0,-.1),(60,60,.2),.62,.95)
# regla sin cifras, con marcas de centímetro y milímetro, y una pinza de laboratorio
g=bpy.data.objects.new('r',None);bpy.context.scene.collection.objects.link(g);O=[caja((0,0,.06),(15,1.7,.12),.86,.5,.02)]
for i in range(141):
    x=-7+i*.1;l=.62 if i%10==0 else .42 if i%5==0 else .26;O.append(caja((x,.85-l/2,.125),(.022 if i%10 else .035,l,.01),.02))
for o in O:o.parent=g
g.location=(-.2,-3.6,0);g.rotation_euler=(0,0,math.radians(-7))
for s_ in(-1,1):tubo([(6.6,3.6,.35,.10,.10),(5.2,1.9+s_*.28,.35,.14,.07),(3.9,.55+s_*.14,.28,.09,.05),(3.3,.0+s_*.03,.22,.04,.03)],.42,.2,12,2)
luz((50,0,-52),3.0,.42);camara((1.6,-13.5,8.6),(.35,-.75,.65),33);saca('kerekere.png',1200,820,56,True)
