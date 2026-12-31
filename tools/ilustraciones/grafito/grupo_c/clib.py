"""Piezas propias del grupo C sobre figura.py: aviones, bus, luces, halos y utilidades."""
import sys;sys.path.insert(0,'/tmp/ref/bl')
from figura import *
import random,numpy as np
def malla(vs,fs,g=.5,rug=.5,liso=True,sub=0):
    import bmesh
    me=bpy.data.meshes.new('m');me.from_pydata([tuple(v) for v in vs],[],fs);me.validate();o=bpy.data.objects.new('m',me);bpy.context.scene.collection.objects.link(o)
    q=bmesh.new();q.from_mesh(me);bmesh.ops.remove_doubles(q,verts=q.verts,dist=1e-5);bmesh.ops.recalc_face_normals(q,faces=q.faces);q.to_mesh(me);q.free()
    me.materials.append(g if not isinstance(g,(int,float)) else mat(g,rug))
    for f in me.polygons:f.use_smooth=liso
    if sub:m=o.modifiers.new('s','SUBSURF');m.levels=m.render_levels=sub
    return o
def ala(a,b,ca,cb,e=.12,g=.8,vertical=False,n=20):
    """Superficie alar entre la raíz a y la punta b (borde de ataque), cuerdas ca y cb hacia +y."""
    vs=[];S=[(a,ca),(tuple(a[i]+.96*(b[i]-a[i]) for i in range(3)),ca+.96*(cb-ca)),(b,cb*.7)]
    for k,(p,c) in enumerate(S):
        q=e*(.35 if k==2 else 1)
        for i in range(n):
            t=2*math.pi*i/n;u=(1-math.cos(t))/2;h=math.copysign(1,math.sin(t))*5*q*c*(.2969*math.sqrt(u)-.126*u-.3516*u*u+.2843*u**3-.1015*u**4)
            vs.append((p[0]+(h if vertical else 0),p[1]+u*c+(0 if k<2 else cb*.12),p[2]+(0 if vertical else h)))
    fs=[(r*n+i,r*n+(i+1)%n,(r+1)*n+(i+1)%n,(r+1)*n+i) for r in range(2) for i in range(n)]+[tuple(range(2*n,3*n))]
    return malla(vs,fs,g,.35)
def grupo(objs,loc=(0,0,0),rot=(0,0,0),esc=1):
    r=bpy.data.objects.new('g',None);bpy.context.scene.collection.objects.link(r)
    for o in objs:
        if o.parent is None:o.parent=r
    r.location=loc;r.rotation_euler=[math.radians(v) for v in rot];r.scale=(esc,)*3;bpy.context.view_layer.update();return r
class nuevos:
    """with nuevos() as n: ... ; n.o = objetos creados"""
    def __enter__(s):s.a=set(bpy.data.objects);return s
    def __exit__(s,*_):s.o=[o for o in bpy.data.objects if o not in s.a]
def emisor(e=6,g=1.):
    m=mat(g);b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=e;return m
def niebla(loc,r,densidad=.5,brillo=1.,g=1.,borde=2.):
    """Esfera traslúcida (más opaca al centro): niebla, halo o resplandor."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=loc,segments=64,ring_count=40);o=bpy.context.object;o.scale=r if isinstance(r,tuple) else (r,)*3;bpy.ops.object.shade_smooth()
    m=bpy.data.materials.new('n');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();N=nt.nodes.new;out=N('ShaderNodeOutputMaterial');mx=N('ShaderNodeMixShader');tr=N('ShaderNodeBsdfTransparent');em=N('ShaderNodeEmission');lw=N('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5
    p=N('ShaderNodeMath');p.operation='SUBTRACT';p.inputs[0].default_value=1;q=N('ShaderNodeMath');q.operation='POWER';q.inputs[1].default_value=borde;u=N('ShaderNodeMath');u.operation='MULTIPLY';u.inputs[1].default_value=densidad;gm=N('ShaderNodeNewGeometry');bf=N('ShaderNodeMath');bf.operation='SUBTRACT';bf.inputs[0].default_value=1;z=N('ShaderNodeMath');z.operation='MULTIPLY'
    L=nt.links.new;L(lw.outputs['Facing'],p.inputs[1]);L(p.outputs[0],q.inputs[0]);L(q.outputs[0],u.inputs[0]);L(gm.outputs['Backfacing'],bf.inputs[1]);L(u.outputs[0],z.inputs[0]);L(bf.outputs[0],z.inputs[1]);L(z.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(em.outputs[0],mx.inputs[2]);L(mx.outputs[0],out.inputs[0]);em.inputs[0].default_value=(g,g,g,1);em.inputs[1].default_value=brillo
    o.data.materials.append(m);o.visible_shadow=False;o.visible_diffuse=False;return o
def cono_luz(a,ra,b,rb,densidad=.35,brillo=1.):
    """Haz de luz: tronco de cono traslúcido entre a (radio ra) y b (radio rb)."""
    A,B=Vector(a),Vector(b);d=(B-A);u=d.normalized().orthogonal().normalized();w=d.normalized().cross(u);n=64
    vs=[P+(u*math.cos(2*math.pi*i/n)+w*math.sin(2*math.pi*i/n))*r for P,r in((A,ra),(B,rb)) for i in range(n)];o=malla(vs,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
    s=niebla((0,0,-999),.01,densidad,brillo,1.,1.2);o.data.materials.clear();o.data.materials.append(s.data.materials[0]);o.visible_shadow=False;o.visible_diffuse=False;return o
def foco(loc,mira,w=500,ang=40,r=.2):
    l=bpy.data.lights.new('f','SPOT');l.energy=w;l.spot_size=math.radians(ang);l.spot_blend=.6;l.shadow_soft_size=r;q=bpy.data.objects.new('f',l);q.location=loc;q.rotation_euler=(Vector(mira)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(q);return q
def punto(loc,w=200,r=.3):
    l=bpy.data.lights.new('p','POINT');l.energy=w;l.shadow_soft_size=r;q=bpy.data.objects.new('p',l);q.location=loc;bpy.context.scene.collection.objects.link(q);return q
def cielo_grad(abajo=.5,arriba=.08,luz_=1.):
    """Cielo con degradado: claro en el horizonte, oscuro arriba."""
    w=bpy.context.scene.world or bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;nt=w.node_tree;b=next(n for n in nt.nodes if n.type=='BACKGROUND');t=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');c=nt.nodes.new('ShaderNodeValToRGB')
    c.color_ramp.elements[0].color=(abajo,)*3+(1,);c.color_ramp.elements[1].color=(arriba,)*3+(1,);c.color_ramp.elements[1].position=.45;nt.links.new(t.outputs['Generated'],s.inputs[0]);nt.links.new(s.outputs['Z'],c.inputs[0]);nt.links.new(c.outputs[0],b.inputs[0]);b.inputs[1].default_value=luz_
def cerros(y=120,ancho=260,alto=22,g=.12,sem=1,z=-1):
    R=np.random.default_rng(sem);n=220;xs=np.linspace(-ancho/2,ancho/2,n);h=sum(R.uniform(.4,1)/k*np.sin(xs/ancho*2*np.pi*k*R.uniform(.7,1.3)+R.uniform(0,6)) for k in(1,2,3,5,8,13,21,34));h=(h-h.min())/(h.max()-h.min())*alto*.75+alto*.25
    vs=[];m=10
    for j in range(m):
        t=j/(m-1)
        for x,a in zip(xs,h):vs.append((x,y-alto*1.6*(1-t)+(noise_(x*.07,t*3,sem))*4*(1-abs(2*t-1)),z+a*t**1.2+noise_(x*.2,t*6,sem+9)*alto*.05*t*(1-t)*4))
    return malla(vs,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(m-1) for i in range(n-1)],g,1)
def noise_(x,y,z):
    from mathutils import noise
    return noise.noise(Vector((x,y,z)))
def gorra(r,g=.08,visera=True):
    """Gorra de plato sobre la cabeza ya posada."""
    M=r.matrix_world@r.pose.bones['head'].matrix;t=r.matrix_world@r.pose.bones['head'].tail
    with nuevos() as n:
        torno([(0,.075),(.10,.075),(.135,.055),(.135,.045),(.098,.02),(.098,-.02)],(0,0,0),g)
        if visera:o=torno([(0,.004),(.10,0),(.145,-.02),(.145,-.026),(0,-.006)],(0,0,0),.02);[None for _ in ()];o.location=(0,-.03,-.012)
    q=grupo(n.o);R=(r.matrix_world.to_quaternion());q.rotation_mode='QUATERNION';q.rotation_quaternion=R;q.location=t+Vector((0,0,-.045))+R@Vector((0,.012,0));bpy.context.view_layer.update();return q
def hilo(a,b,r=.012,g=.05,cae=.0,n=16):
    A,B=Vector(a),Vector(b);return tubo([(*(A.lerp(B,i/n)-Vector((0,0,cae*4*(i/n)*(1-i/n)))),r,r) for i in range(n+1)],g,.6,8,0)
def mano(r,l='R'):return r.matrix_world@r.pose.bones[f'wrist.{l}'].tail
SEN_={'upperarm01.L':(0,-34,-72),'lowerarm01.L':(0,0,0),'upperarm01.R':(0,-38,0),'lowerarm01.R':(-12,0,0),'neck01':(-14,0,0),'head':(-18,0,0)}
ARRIBA={**BR,'neck01':(-14,0,0),'head':(-22,0,0),'upperleg01.L':(-4,6,0),'upperleg01.R':(3,-5,0)}
CAMARA={'upperarm01.L':(-52,14,0),'lowerarm01.L':(-92,0,-30),'upperarm01.R':(-52,-14,0),'lowerarm01.R':(-92,0,30),'neck01':(-4,0,0),'head':(-8,0,0),'upperleg01.L':(-5,6,0),'upperleg01.R':(4,-6,0)}
CORRE={'upperleg01.L':(-52,3,0),'lowerleg01.L':(48,0,0),'upperleg01.R':(26,-3,0),'lowerleg01.R':(62,0,0),'spine05':(10,0,0),'upperarm01.L':(38,36,0),'lowerarm01.L':(-85,0,0),'upperarm01.R':(-38,-36,0),'lowerarm01.R':(-85,0,0)}
def fin(n,w=1200,h=820,m=28):saca(f'/tmp/ref/c/{n}.png',w,h,m,True)
def alcanza(r,l,p,codo=None):
    """Lleva la muñeca l (L/R) al punto p del mundo con cinemática inversa; codo = hacia dónde apunta el codo."""
    t=bpy.data.objects.new('t',None);bpy.context.scene.collection.objects.link(t);t.location=p
    c=r.pose.bones[f'lowerarm02.{l}'].constraints.new('IK');c.target=t;c.chain_count=4;c.iterations=300
    if codo is not None:q=bpy.data.objects.new('q',None);bpy.context.scene.collection.objects.link(q);q.location=codo;c.pole_target=q;c.pole_angle=math.radians(-90 if l=='L' else -90)
    bpy.context.view_layer.update()
def fotografo(r,rz,telefono=False,sep=.075,lejos=.24):
    """Manos y cámara (o teléfono) delante de los ojos; rz = giro del cuerpo en grados (0 mira a -y)."""
    h=r.matrix_world@r.pose.bones['head'].head;t=r.matrix_world@r.pose.bones['head'].tail;a=math.radians(rz);d=Vector((math.sin(a),-math.cos(a),0));u=Vector((math.cos(a),math.sin(a),0));c=h.lerp(t,.55)+d*lejos
    for l,s in(('L',1),('R',-1)):alcanza(r,l,c+u*s*(sep+.05)-Vector((0,0,.09))-d*.05)
    if telefono:caja(c+d*.03,(.155,.012,.078),.03,.1,.01,(0,0,rz))
    else:
        caja(c,(.15,.065,.095),.05,.3,.015,(0,0,rz));o=caja(c+Vector((0,0,.055)),(.06,.05,.03),.55,.3,.01,(0,0,rz));tubo([(*(c+d*.03),.034,.034),(*(c+d*.095),.032,.032)],.05,.2,16,0)
    return c
