"""Seres pequeños de cabeza grande y utilidades del grupo F."""
from figura import *
import numpy as np
def ser(alto=1.2,cabeza=1.35,piel=.5,ojo=.045,traje=None,pz=None,loc=(0,0,0),rz=0,flaco=.0,ojos=.01,brillo=.08,boca=True,emite=0,ojoz=0,dy=0):
    """traje: gris del cuerpo por debajo del cuello (None = piel). alto: estatura final."""
    b,r,P=humano((),None,dict(gender=.85,age=.35,weight=flaco,muscle=.15,height=.3,proportions=.4))
    W=b.matrix_world;Wi=W.inverted();e=r.matrix_world@r.pose.bones['eye.L'].head;zo,yo,xo=e.z,e.y,abs(e.x)
    ks=b.data.shape_keys.key_blocks if b.data.shape_keys else [b.data]
    def arr(k):a=np.empty(len(b.data.vertices)*3);k.data.foreach_get('co',a);return a.reshape(-1,3)
    CO=arr(ks[0]);B0=CO.copy()
    for k in list(ks)[1:]:CO+=k.value*(arr(k)-B0)
    C=CO@np.array(W.to_3x3()).T+np.array(W.translation)
    D=np.zeros_like(C);cab=np.clip((C[:,2]-(zo-.14))/.06,0,1)
    # nariz, labios y orejas casi borrados; mentón estrecho; cráneo ancho
    y0=yo-.012;fr=(C[:,1]<yo+.02)&(abs(C[:,0])<.05)&(C[:,2]<zo+.03)&(C[:,2]>zo-.115);D[fr,1]+=np.maximum(0,(y0-C[fr,1]))*.86
    t=np.clip((zo-C[:,2])/.11,0,1)*cab;D[:,0]-=C[:,0]*.42*t
    u=np.clip((C[:,2]-zo+.01)/.09,0,1);D[:,0]+=C[:,0]*.22*u;D[:,2]+=(C[:,2]-zo)*.25*u
    ore=(abs(C[:,0])>.066)&(C[:,2]>zo-.07)&(C[:,2]<zo+.05)&(C[:,1]>yo+.03);D[ore,0]-=np.sign(C[ore,0])*(abs(C[ore,0])-.066)*.95
    d=D@np.array(Wi.to_3x3()).T
    for k in ks:
        dat=k.data if hasattr(k,'data') else k.vertices;a=np.empty(len(b.data.vertices)*3);dat.foreach_get('co',a);dat.foreach_set('co',(a.reshape(-1,3)+d).ravel())
    b.data.materials.clear();b.data.materials.append(mat(piel,.45));b.data.materials.append(mat(traje if traje is not None else piel,.6))
    zc=zo-.155
    MA={x.index for x in b.vertex_groups if x.name.startswith(('finger','metacarpal','wrist'))};mano=np.array([any(q.group in MA and q.weight>.4 for q in v.groups) for v in b.data.vertices])
    if emite:
        q=next(n for n in b.data.materials[0].node_tree.nodes if n.type=='BSDF_PRINCIPLED');q.inputs['Emission Color'].default_value=(1,1,1,1);q.inputs['Emission Strength'].default_value=emite
    for f in b.data.polygons:
        i=f.vertices[0];f.material_index=0 if C[i,2]>zc or mano[i] else 1;f.use_smooth=True
    O=[]
    for s in(-1,1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=40,ring_count=24,location=(s*(xo*.90+.004),yo+.002+dy,zo-.008+ojoz));o=bpy.context.object;o.scale=(ojo*.70,.020,ojo*.50);o.rotation_euler=(math.radians(-8),math.radians(s*-24),math.radians(s*22));o.data.materials.append(mat(ojos,brillo));bpy.ops.object.shade_smooth();O.append(o)
    if not boca:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(0,yo-.004,zo-.068));o=bpy.context.object;o.scale=(.026,.014,.022);o.data.materials.append(b.data.materials[0]);bpy.ops.object.shade_smooth();O.append(o)
    hb=r.pose.bones['head'];bpy.context.view_layer.update();M0=(r.matrix_world@hb.matrix).inverted()
    if pz:pose(r,pz)
    hb.scale=(cabeza,)*3;bpy.context.view_layer.update()
    top=zo+.13*cabeza;k=alto/top;r.scale=(k,)*3;r.rotation_euler=(0,0,math.radians(rz));r.location=loc;bpy.context.view_layer.update()
    M1=r.matrix_world@hb.matrix
    for o in O:o.matrix_world=M1@M0@o.matrix_world
    G=b.vertex_groups.new(name='liso');pie=C[:,2]<.12
    for i in range(len(C)):
        if not mano[i] and not pie[i]:G.add([i],1 if C[i,2]>zc else .6,'REPLACE')
    m=b.modifiers.new('liso','SMOOTH');m.factor=.5;m.iterations=45;m.vertex_group='liso'
    bpy.context.view_layer.update();return b,r,O
def dona(R,g,loc=(0,0,0),rug=.5,r=.05,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=96,minor_segments=16,location=loc,rotation=[math.radians(v) for v in rot]);o=bpy.context.object;o.data.materials.append(mat(g,rug));bpy.ops.object.shade_smooth();return o
def malla(vs,fs,g=.5,rug=.5,sub=0,bisel=0):
    me=bpy.data.meshes.new('m');me.from_pydata(vs,[],fs);me.validate();o=bpy.data.objects.new('m',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(g,rug))
    import bmesh;q=bmesh.new();q.from_mesh(me);bmesh.ops.recalc_face_normals(q,faces=q.faces);q.to_mesh(me);q.free()
    if bisel:m=o.modifiers.new('b','BEVEL');m.width=bisel;m.segments=2
    if sub:m=o.modifiers.new('s','SUBSURF');m.levels=m.render_levels=sub;[setattr(f,'use_smooth',True) for f in me.polygons]
    return o
def foco(loc,mira,e,ang=30,suave=.5,radio=.05):
    l=bpy.data.lights.new('f','SPOT');l.energy=e;l.spot_size=math.radians(ang);l.spot_blend=suave;l.shadow_soft_size=radio;q=bpy.data.objects.new('f',l);q.location=loc;q.rotation_euler=(Vector(mira)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(q);return q
def punto(loc,e,r=.1):
    l=bpy.data.lights.new('p','POINT');l.energy=e;l.shadow_soft_size=r;q=bpy.data.objects.new('p',l);q.location=loc;bpy.context.scene.collection.objects.link(q);return q
def emis(o,e):
    b=next(n for n in o.data.materials[0].node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=e;return o
def atrapa(tam=80,z=0):
    """Suelo invisible que solo recoge sombras (para pegar sobre una foto)."""
    bpy.ops.mesh.primitive_plane_add(size=tam,location=(0,0,z));o=bpy.context.object;o.is_shadow_catcher=True;return o

def emp(x):
    return x
def tronco(a,b,r,g=.3):
    o=tubo([(*a,r,r),(*b,r,r)],g,.8,16,0);return o
def pliegue(x0,x1,y0,y1,f,g=.6,n=90):
    """Manta: superficie z=f(x,y)."""
    vs=[];fs=[]
    for j in range(n+1):
        for i in range(n+1):x=x0+(x1-x0)*i/n;y=y0+(y1-y0)*j/n;vs.append((x,y,f(x,y)))
    for j in range(n):
        for i in range(n):a=j*(n+1)+i;fs.append((a,a+1,a+n+2,a+n+1))
    o=malla(vs,fs,g,.95);[setattr(q,'use_smooth',True) for q in o.data.polygons];return o
def puno(r,l,g=62):
    """Cierra la mano: prueba ejes y se queda con el que acerca las puntas a la palma."""
    bpy.context.view_layer.update();w=r.pose.bones['wrist.'+l]
    B=[r.pose.bones[f'finger{i}-{j}.{l}'] for i in range(2,6) for j in(1,2,3)];tip=r.pose.bones['finger3-3.'+l];best=None
    for ax in(0,2):
        for s in(-1,1):
            for p in B:p.rotation_mode='XYZ';e=[0,0,0];e[ax]=math.radians(s*g);p.rotation_euler=e
            bpy.context.view_layer.update();d=(tip.tail-w.head).length
            if best is None or d<best[0]:best=(d,ax,s)
    for p in B:e=[0,0,0];e[best[1]]=math.radians(best[2]*g);p.rotation_euler=e
    bpy.context.view_layer.update();return r.matrix_world@r.pose.bones[f'finger3-1.{l}'].head
