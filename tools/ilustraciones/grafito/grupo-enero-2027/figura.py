"""Figura humana con anatomía, ropa y postura (MPFB y ropa CC0 de MakeHuman) -> PNG con transparencia. Uso: ver escenas."""
import bpy,sys,os,math,addon_utils
from mathutils import Vector,Euler,Matrix
AS=os.environ.get('ASSETS','/tmp/ref/mh/as')+'/'
bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
from bl_ext.user_default.mpfb.services.humanservice import HumanService as H
from bl_ext.user_default.mpfb.services.targetservice import TargetService as T
def limpia():
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
    for c in(bpy.data.meshes,bpy.data.materials,bpy.data.armatures,bpy.data.images):
        for o in list(c):
            if not o.users:c.remove(o)
def humano(ropa=(),pelo=None,macro=None,piel=None):
    m=T.get_default_macro_info_dict();m.update(dict(gender=1.,age=.6,muscle=.55,weight=.5,height=.5,proportions=.5));m.update(macro or{})
    b=H.create_human(macro_detail_dict=m);r=H.add_builtin_rig(b,'default')
    if piel:H.set_character_skin(AS+f'skins/{piel}/{piel}.mhmat',b,skin_type='MAKESKIN')
    P=[]
    for c in ropa:P.append(H.add_mhclo_asset(AS+f'clothes/{c}/{c}.mhclo',b,asset_type='Clothes'))
    if pelo:P.append(H.add_mhclo_asset(AS+f'hair/{pelo}/{pelo}.mhclo',b,asset_type='Hair'))
    return b,r,P
def pose(r,d):
    """d: hueso -> (rx,ry,rz) en grados, en ejes del MUNDO (x derecha, y atrás, z arriba; la figura mira a -y)."""
    bpy.context.view_layer.update()
    for h,(x,y,z) in d.items():
        p=r.pose.bones[h];M=r.matrix_world@p.matrix;c=M.translation.copy()
        R=Matrix.Translation(c)@Euler([math.radians(v) for v in(x,y,z)]).to_matrix().to_4x4()@Matrix.Translation(-c)
        p.matrix=r.matrix_world.inverted()@R@M;bpy.context.view_layer.update()
def luz(sol=(50,0,30),e=3,cielo=.6):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=.05;o=bpy.data.objects.new('s',l);o.rotation_euler=[math.radians(v) for v in sol];bpy.context.scene.collection.objects.link(o)
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True
    b=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');b.inputs[0].default_value=(1,1,1,1);b.inputs[1].default_value=cielo
def camara(ojo,mira,fov=30,orto=None):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);o.location=ojo;o.rotation_euler=(Vector(mira)-Vector(ojo)).to_track_quat('-Z','Y').to_euler();c.angle=math.radians(fov)
    if orto:c.type='ORTHO';c.ortho_scale=orto
    bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o
def saca(f,w,h,muestras=48,fondo=False):
    if os.environ.get('PRUEBA'):k=float(os.environ['PRUEBA']);w,h,muestras=int(w*k),int(h*k),int(10 if k<=.5 else 26);f=('p_' if k<=.5 else '')+f
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=muestras;s.cycles.use_denoising=True
    s.render.film_transparent=not fondo;s.render.resolution_x=w;s.render.resolution_y=h;s.view_settings.view_transform='Standard'
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.filepath=f;bpy.ops.render.render(write_still=True)
def mat(g,rug=.85):
    m=bpy.data.materials.new('g');m.use_nodes=True;b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=(g,g,g,1);b.inputs['Roughness'].default_value=rug;return m
def tinta(o,zonas):
    """zonas: [(z_min, gris)] de arriba abajo, en la postura de reposo; reemplaza la textura por tono liso."""
    o.data.materials.clear()
    for _,g in zonas:o.data.materials.append(mat(g))
    for f in o.data.polygons:
        z=(o.matrix_world@f.center).z
        f.material_index=next((i for i,(a,_) in enumerate(zonas) if z>=a),len(zonas)-1)
def recorta(o,b,z0):
    """Quita la prenda por debajo de z0 y deja ver la pierna."""
    import bmesh
    m=bmesh.new();m.from_mesh(o.data);bmesh.ops.delete(m,geom=[v for v in m.verts if (o.matrix_world@v.co).z<z0],context='VERTS');m.to_mesh(o.data);m.free()
    for md in b.modifiers:
        if md.type=='MASK' and md.vertex_group and 'elete' in md.vertex_group:
            g=b.vertex_groups[md.vertex_group];g.remove([v.index for v in b.data.vertices if .14<(b.matrix_world@v.co).z<z0+.04])
BR={'upperarm01.L':(0,38,0),'upperarm01.R':(0,-38,0),'lowerarm01.L':(-14,0,0),'lowerarm01.R':(-14,0,0)}
SEN={'upperleg01.L':(-82,0,0),'upperleg01.R':(-82,0,0),'lowerleg01.L':(78,0,0),'lowerleg01.R':(78,0,0)}
def pelaje(b,largo=.07,n=9000,g=.05,hijos=12,grupo=None,rizo=.02):
    """Pelo de Cycles sobre la piel."""
    m=b.modifiers.new('pelo','PARTICLE_SYSTEM');p=m.particle_system.settings;p.type='HAIR';p.count=n;p.hair_length=largo;p.child_type='INTERPOLATED'
    p.rendered_child_count=hijos;p.child_percent=1;p.roughness_1=.02;p.roughness_2=.03;p.clump_factor=.35;p.root_radius=.35;p.tip_radius=.05;p.radius_scale=.01
    p.use_modifier_stack=False;p.normal_factor=.012;p.object_align_factor=(0,-.0,-.03);p.effector_weights.gravity=0
    if grupo:m.particle_system.vertex_group_density=grupo
    k=bpy.data.materials.new('pelo');k.use_nodes=True;nt=k.node_tree;q=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED');q.inputs['Base Color'].default_value=(g,g,g,1);q.inputs['Roughness'].default_value=.5
    b.data.materials.append(k);p.material=len(b.data.materials);return p
def caja(c,d,g,rug=.7,bisel=0,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=[math.radians(v) for v in rot]);o=bpy.context.object;o.scale=d;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(mat(g,rug))
    if bisel:m=o.modifiers.new('b','BEVEL');m.width=bisel;m.segments=4
    return o
def metal(g,rug=.08):
    m=mat(g,rug);next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Metallic'].default_value=1;return m
def ruido(o,f,esc,tipo='CLOUDS'):
    t=bpy.data.textures.new('r',tipo);t.noise_scale=esc;m=o.modifiers.new('d','DISPLACE');m.texture=t;m.strength=f;m.mid_level=.5;return m
def tablas(o,ancho=.12,largo=1.6,g=.35,sep=.012,rug=.4):
    """Suelo de tablas."""
    m=mat(g,rug);nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');t=nt.nodes.new('ShaderNodeTexBrick');c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],t.inputs['Vector'])
    t.inputs['Color1'].default_value=(g,)*3+(1,);t.inputs['Color2'].default_value=(g*.65,)*3+(1,);t.inputs['Mortar'].default_value=(.02,.02,.02,1);t.inputs['Scale'].default_value=1;t.inputs['Mortar Size'].default_value=sep/2;t.inputs['Brick Width'].default_value=largo;t.inputs['Row Height'].default_value=ancho
    nt.links.new(t.outputs['Color'],b.inputs['Base Color']);o.data.materials.clear();o.data.materials.append(m)
def mechones(b,g=.10,clump=.85,desorden=.05):
    """Pelaje en mechones con tono distinto en cada pelo: a grafito se lee como pelo y no como tela."""
    p=b.particle_systems[0].settings;p.clump_factor=clump;p.clump_shape=-.2;p.roughness_1=.03;p.roughness_1_size=.3;p.roughness_2=desorden;p.root_radius=.6;p.tip_radius=.1
    m=b.data.materials[p.material-1];nt=m.node_tree;q=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED');h=nt.nodes.new('ShaderNodeHairInfo');c=nt.nodes.new('ShaderNodeValToRGB');c.color_ramp.elements[0].color=(g*.2,)*3+(1,);c.color_ramp.elements[1].color=(min(1,g*2.6),)*3+(1,);nt.links.new(h.outputs['Random'],c.inputs[0]);nt.links.new(c.outputs[0],q.inputs['Base Color'])
def simio(largo=.08,n=14000,g=.11,piel=.22,macro=None):
    """Homínido peludo (Bigfoot y parecidos): cara, manos y pies sin pelo; arco de las cejas y hocico marcados."""
    b,r,P=humano((),None,{**dict(age=.6,weight=.8,muscle=.9,height=.75,proportions=.3),**(macro or{})});W=b.matrix_world;Wi=W.inverted()
    e=r.matrix_world@r.pose.bones['eye.L'].head;zo=e.z;yo=e.y
    ks=b.data.shape_keys.key_blocks if b.data.shape_keys else [b.data]
    import numpy as np
    def arr(k):a=np.empty(len(b.data.vertices)*3);k.data.foreach_get('co',a);return a.reshape(-1,3)
    CO=arr(ks[0]);B0=CO.copy()
    for k in list(ks)[1:]:CO+=k.value*(arr(k)-B0)      # las formas del cuerpo van en claves: v.co no es la posición final
    MA={x.index for x in b.vertex_groups if x.name.startswith(('finger','metacarpal','wrist'))};G=b.vertex_groups.new(name='cuerpo');LG=b.vertex_groups.new(name='largo');lib=set();dd={}
    for v in b.data.vertices:
        c=W@Vector(CO[v.index]);mano=any(q.group in MA and q.weight>.4 for q in v.groups)
        cara=c.y<yo+.060 and zo-.13<c.z<zo+.045 and abs(c.x)<.070;l=cara or c.z<.10 or mano
        G.add([v.index],0 if l or v.index>=13380 else 1,'REPLACE')
        if l:lib.add(v.index)
        LG.add([v.index],.30 if c.z>zo-.17 and c.y<yo+.10 else .55 if c.z>zo-.10 or c.z<.18 else 1,'REPLACE')
        if c.y<yo+.07 and abs(c.x)<.09:
            f=math.exp(-((c.z-zo-.026)/.014)**2)*.020*math.exp(-(c.x/.06)**4)+math.exp(-((c.z-zo+.078)/.034)**2)*.034*math.exp(-(c.x/.045)**2)-math.exp(-((c.z-zo+.040)/.014)**2)*.010*math.exp(-(c.x/.016)**2);dd[v.index]=(Wi.to_3x3()@Vector((0,-f,0)))
    for k in ks:
        dat=k.data if hasattr(k,'data') else k.vertices
        for i,d in dd.items():dat[i].co=dat[i].co+d
    b.data.materials.clear();b.data.materials.append(mat(g*.5));b.data.materials.append(mat(piel,.45))
    for f in b.data.polygons:f.material_index=1 if all(i in lib for i in f.vertices) else 0;f.use_smooth=True
    pelaje(b,largo,n,g,14,'cuerpo');b.particle_systems[0].vertex_group_length='largo';return b,r
def tubo(sec,g=.2,rug=.8,n=28,sub=2):
    """Cuerpo orgánico: secciones [(x,y,z,radio_lateral,radio_alto)] a lo largo de una curva."""
    P=[Vector(s[:3]) for s in sec];vs=[];fs=[]
    for i,s in enumerate(sec):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();u=t.cross(Vector((0,0,1)))
        u=u.normalized() if u.length>.05 else Vector((0,1,0));w=u.cross(t)
        for k in range(n):a=2*math.pi*k/n;vs.append(P[i]+u*math.cos(a)*s[3]+w*math.sin(a)*s[4])
    for i in range(len(sec)-1):
        for k in range(n):fs.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    fs+= [tuple(range(n))[::-1],tuple(range((len(sec)-1)*n,len(sec)*n))]
    me=bpy.data.meshes.new('t');me.from_pydata(vs,[],fs);me.validate();o=bpy.data.objects.new('t',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(g,rug))
    for f in me.polygons:f.use_smooth=True
    m=o.modifiers.new('s','SUBSURF');m.levels=m.render_levels=sub;return o
def mancha(o,g1,g2,esc=3.):
    """Tono irregular entre dos grises."""
    m=o.data.materials[0];nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=esc;t.inputs['Detail'].default_value=8;c=nt.nodes.new('ShaderNodeValToRGB');k=nt.nodes.new('ShaderNodeTexCoord')
    c.color_ramp.elements[0].position=.38;c.color_ramp.elements[1].position=.62;c.color_ramp.elements[0].color=(g1,)*3+(1,);c.color_ramp.elements[1].color=(g2,)*3+(1,);nt.links.new(k.outputs['Object'],t.inputs['Vector']);nt.links.new(t.outputs[0],c.inputs[0]);nt.links.new(c.outputs[0],b.inputs['Base Color'])
def suelo(tam=40,n=300,capas=((.25,3.),(.05,.4)),g=.45,loc=(0,0,0),rug=.95):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=n,y_subdivisions=n,size=tam,location=loc);o=bpy.context.object
    for f,e in capas:ruido(o,f,e)
    o.data.materials.append(mat(g,rug));bpy.ops.object.shade_smooth();return o
def mar(tam=60,loc=(0,40,0),ola=.7,g=.10,sem=1):
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc);o=bpy.context.object;m=o.modifiers.new('o','OCEAN');m.geometry_mode='GENERATE';m.repeat_x=m.repeat_y=2;m.resolution=m.viewport_resolution=16;m.spatial_size=int(tam/2);m.wave_scale=ola;m.choppiness=1.2;m.wind_velocity=9;m.random_seed=sem;o.location=(loc[0]-tam/2,loc[1]-tam/2,loc[2]);o.data.materials.append(mat(g,.12));bpy.ops.object.shade_smooth();return o
def pon(ropa,pelo,piel,zonas,pz,loc,rz,macro=None,zapato='shoes03',hz=0):
    """Persona vestida y colocada en la escena; zonas = tinta de la ropa."""
    b,r,P=humano((ropa,zapato) if zapato else (ropa,),pelo,{**dict(age=.6),**(macro or{})},piel)
    if zonas:tinta(P[0],zonas)
    if zapato:tinta(P[1],[(0,.03)])
    pose(r,pz);r.rotation_euler=(0,0,math.radians(rz));r.location=(loc[0],loc[1],loc[2]+hz);bpy.context.view_layer.update();return b,r,P
CAMINA={'upperleg01.L':(-24,3,0),'lowerleg01.L':(12,0,0),'upperleg01.R':(16,-3,0),'lowerleg01.R':(24,0,0),'upperarm01.L':(18,40,0),'upperarm01.R':(-20,-40,0),'lowerarm01.L':(-16,0,0),'lowerarm01.R':(-26,0,0)}
CUCLI={'upperleg01.L':(-112,0,-12),'upperleg01.R':(-70,0,10),'lowerleg01.L':(118,0,0),'lowerleg01.R':(135,0,0),'foot.R':(-30,0,0),'spine05':(18,0,0),'spine03':(12,0,0),'neck01':(6,0,0),'upperarm01.L':(-40,40,0),'upperarm01.R':(-46,-38,0),'lowerarm01.L':(-20,0,0),'lowerarm01.R':(-16,0,0)}
MIRA={**BR,'upperleg01.L':(-5,7,0),'upperleg01.R':(4,-6,0),'spine05':(5,0,0),'neck01':(10,0,0),'head':(14,0,0)}
CADERA={'upperarm01.L':(12,30,0),'lowerarm01.L':(-40,85,0),'upperarm01.R':(12,-30,0),'lowerarm01.R':(-40,-85,0),'upperleg01.L':(-5,5,0),'upperleg01.R':(4,-6,0),'neck01':(8,0,0),'head':(12,0,0)}
CAS='middleage_caucasian_male';ASI='middleage_asian_male'
def vidrio(g=.03):return mat(g,.05)
def auto(loc=(0,0,0),rz=0,g=.35,tipo='sedan',epoca=1970,faros=0):
    """Auto de ~4,6 m: frente hacia -y. tipo: sedan, familiar, camioneta. epoca <1960 redondea la carrocería."""
    L,W=4.6,1.75;r=.10 if epoca>=1975 else .16 if epoca>=1960 else .26;raiz=bpy.data.objects.new('auto',None);bpy.context.scene.collection.objects.link(raiz);O=[]
    def perfil(P,w,gg,b,rug=.25,afina=0):      # perfil lateral (y,z) extruido en x
        n=len(P);vs=[(s*(w-afina*max(0,z-.9)),y,z) for s in(-1,1) for y,z in P];fs=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
        me=bpy.data.meshes.new('p');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(gg,rug));m=o.modifiers.new('b','BEVEL');m.width=b;m.segments=4;m.limit_method='ANGLE';O.append(o)
        import bmesh;q=bmesh.new();q.from_mesh(me);bmesh.ops.recalc_face_normals(q,faces=q.faces);q.to_mesh(me);q.free();return o
    perfil([(-L/2,.38),(-L/2,.72),(-L/2+.12,.84),(-.95,.93),(.95,.95),(L/2-.08,.88),(L/2,.72),(L/2,.38)],W/2,g,r*.7)
    T={'sedan':[(-1.02,.90),(-.42,1.40),(.78,1.42),(1.42,.92)],'familiar':[(-1.02,.90),(-.42,1.42),(1.95,1.42),(2.2,.92)],'camioneta':[(-1.02,.90),(-.45,1.50),(.35,1.52),(.50,.92)]}[tipo]
    perfil(T,W/2-.10,.03,.05,.05,.20);z1=T[1][1]
    perfil([(T[1][0]-.04,z1-.03),(T[1][0]+.05,z1+.035),(T[2][0]-.05,z1+.035),(T[2][0]+.04,z1-.03)],W/2-.17,g,.03)
    for s in(-1,1):
        for a,b in((T[0],T[1]),(T[2],T[3]),((.22,.92),(.22,1.42))):
            x0,x1=s*(W/2-.105),s*(W/2-.205);O.append(tubo([(x0,a[0],a[1],.035,.035),(x1,b[0],b[1],.035,.035)] if a[1]<b[1] else [(x1,a[0],a[1],.035,.035),(x0,b[0],b[1],.035,.035)],g,.3,8,0))
        for y in(-1.42,1.38):
            for R,an,gg in((.33,.21,.02),(.19,.225,.6)):bpy.ops.mesh.primitive_cylinder_add(radius=R,depth=an,vertices=40,location=(s*(W/2-.09),y,.33),rotation=(0,math.pi/2,0));o=bpy.context.object;o.data.materials.append(mat(gg,.5));m=o.modifiers.new('b','BEVEL');m.width=.03;m.segments=3;O.append(o)
            bpy.ops.mesh.primitive_cylinder_add(radius=.40,depth=.05,vertices=40,location=(s*(W/2-.018),y,.36),rotation=(0,math.pi/2,0));o=bpy.context.object;o.data.materials.append(mat(.01));O.append(o)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.10,location=(s*.62,-L/2+.03,.66));o=bpy.context.object;o.scale=(1,.4,1);m=mat(.9,.1);O.append(o);o.data.materials.append(m)
        if faros:
            b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=12
            l=bpy.data.lights.new('f','SPOT');l.energy=faros;l.spot_size=math.radians(46);l.spot_blend=.6;q=bpy.data.objects.new('f',l);q.location=(s*.62,-L/2-.12,.66);q.rotation_euler=(math.radians(-86),0,0);q.rotation_euler=Vector((0,-1,-.05)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(q);O.append(q)
        O.append(caja((s*.66,L/2-.01,.70),(.26,.05,.14),.15,.2,.02))
    O.append(caja((0,-L/2-.03,.47),(W-.04,.12,.12),.7,.2,.04));O.append(caja((0,L/2+.03,.47),(W-.04,.12,.12),.7,.2,.04));O.append(caja((0,-L/2+.0,.66),(.86,.05,.15),.08,.3,.02))
    for s in(-1,1):
        for y in(-.98,.24,1.02):O.append(caja((s*(W/2+.002),y,.66),(.012,.022,.50),.02,.6))
        for y in(.05,.88):O.append(caja((s*(W/2+.015),y,.83),(.03,.16,.03),.85,.2,.01))
        O.append(caja((s*(W/2+.10),-.62,1.0),(.20,.09,.13),g,.3,.03));O.append(caja((s*(W/2+.006),0,.56),(.02,3.9,.03),.05,.4))
    O.append(caja((0,-L/2-.10,.50),(.36,.02,.11),.95,.4,.005))
    for o in O:o.parent=raiz
    raiz.location=loc;raiz.rotation_euler=(0,0,math.radians(rz));bpy.context.view_layer.update();return raiz
def arbol(loc,H=8,tipo='pino',sem=0,g=.07):
    import random;R=random.Random(sem);x,y,z0=loc
    if tipo=='pino':
        tubo([(x,y,z0,.02*H,.02*H),(x,y,z0+H*.5,.012*H,.012*H),(x,y,z0+H,.02,.02)],.05,n=8,sub=1)
        for i in range(26):
            z=z0+H*(.10+.88*i/26);r=(1-i/26)*H*.20+.10
            for k in range(9):a=R.random()*6.28;tubo([(x,y,z,.05,.03),(x+r*.6*math.cos(a),y+r*.6*math.sin(a),z-r*.16,.22*r+.05,.045),(x+r*math.cos(a),y+r*math.sin(a),z-r*.42,.03,.02)],R.uniform(g*.5,g*1.3),n=6,sub=0)
    else:                                                     # copa ancha: 'copa'; sin hojas: 'seco'
        def rama(p,d,l,r,n):
            q=p+d*l;tubo([(*p,r,r),(*((p+q)/2+Vector((R.uniform(-.06,.06)*l,R.uniform(-.06,.06)*l,0))),r*.85,r*.85),(*q,r*.65,r*.65)],.08,n=8,sub=0)
            if n==0:
                if tipo=='copa':
                    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=H*R.uniform(.10,.15),location=q);o=bpy.context.object;ruido(o,H*.10,H*.035);ruido(o,H*.05,H*.012);o.data.materials.append(mat(R.uniform(g*.8,g*1.8),1))
                return
            for _ in range(3):rama(q,(d+Vector((R.uniform(-.8,.8),R.uniform(-.8,.8),R.uniform(-.1,.5)))).normalized(),l*R.uniform(.6,.8),r*.62,n-1)
        rama(Vector((x,y,z0-.1)),Vector((0,0,1)),H*.32,H*.022,3)
def bosque(x0,x1,y0,y1,n,H=(7,11),tipo='pino',sem=1,z=0,libre=None):
    """Árboles instanciados (4 modelos) en un rectángulo; libre(x,y)->True deja claro."""
    import random;R=random.Random(sem);S=bpy.context.scene.collection;M=[]
    for k in range(4):
        a=set(bpy.data.objects);arbol((0,0,0),9,tipo,sem*10+k);c=bpy.data.collections.new('a');
        for o in set(bpy.data.objects)-a:
            for u in list(o.users_collection):u.objects.unlink(o)
            c.objects.link(o)
        M.append(c)
    for _ in range(n):
        x,y=R.uniform(x0,x1),R.uniform(y0,y1)
        if libre and libre(x,y):continue
        e=bpy.data.objects.new('i',None);e.instance_type='COLLECTION';e.instance_collection=R.choice(M);s=R.uniform(*H)/9;e.scale=(s,s,s);e.location=(x,y,z);e.rotation_euler=(0,0,R.random()*6.28);S.objects.link(e)
def hierba(o,largo=.18,n=9000,g=.22,hijos=14):
    p=pelaje(o,largo,n,g,hijos);p.roughness_1=.08;p.roughness_2=.10;p.clump_factor=.1;p.normal_factor=.02;p.object_align_factor=(.004,0,.02);p.brownian_factor=.01;return p
def luzbrillante(loc,r=.3,e=30,escala=(1,1,1),lampara=0):
    """Objeto luminoso; lampara>0 ilumina además la escena (vatios)."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=48,ring_count=32);o=bpy.context.object;o.scale=escala;bpy.ops.object.shade_smooth();m=mat(1);b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=e;o.data.materials.append(m)
    if lampara:l=bpy.data.lights.new('p','POINT');l.energy=lampara;l.shadow_soft_size=r;q=bpy.data.objects.new('p',l);q.location=loc;bpy.context.scene.collection.objects.link(q);o.visible_shadow=False
    return o
def torno(perfil_,loc=(0,0,0),g=.6,metalico=False,rug=.25,n=96):
    """Objeto de revolución (platillos, esferas, cúpulas): perfil_ = [(radio,z)] de arriba abajo."""
    vs=[];fs=[]
    for r,z in perfil_:
        for k in range(n):a=2*math.pi*k/n;vs.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(len(perfil_)-1):
        for k in range(n):fs.append((i*n+k,(i+1)*n+k,(i+1)*n+(k+1)%n,i*n+(k+1)%n))
    me=bpy.data.meshes.new('v');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('v',me);bpy.context.scene.collection.objects.link(o);me.materials.append(metal(g,rug) if metalico else mat(g,rug));o.location=loc
    import bmesh;q=bmesh.new();q.from_mesh(me);bmesh.ops.remove_doubles(q,verts=q.verts,dist=1e-4);bmesh.ops.recalc_face_normals(q,faces=q.faces);q.to_mesh(me);q.free();bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.shade_smooth_by_angle(angle=.6);o.select_set(False);return o
def casa(loc=(0,0,0),rz=0,d=(8,6,2.9),g=.7,techo=.15,luzv=0):
    """Casa a dos aguas con puerta y ventanas en la cara -y."""
    X,Y,Z=d;O=[caja((0,0,Z/2),(X,Y,Z),g,.9)];me=bpy.data.meshes.new('t');a=.5;h=Y*.30
    vs=[(s*(X/2+a),t*(Y/2+a),Z-.12) for s in(-1,1) for t in(-1,1)]+[(s*(X/2+a),0,Z+h) for s in(-1,1)];me.from_pydata(vs,[],[(0,2,5,4),(1,4,5,3),(0,4,1),(2,3,5),(0,1,3,2)]);t=bpy.data.objects.new('t',me);bpy.context.scene.collection.objects.link(t);me.materials.append(mat(techo,.9));m=t.modifiers.new('s','SOLIDIFY');m.thickness=.1;O.append(t)
    O.append(caja((0,-Y/2-.02,1.02),(.95,.08,2.04),.10,.5))
    for x in(-X*.32,X*.32):
        O.append(caja((x,-Y/2-.02,1.55),(1.3,.10,1.15),.85,.5));o=caja((x,-Y/2-.05,1.55),(1.12,.10,.97),.03,.05);O.append(o);O.append(caja((x,-Y/2-.09,1.55),(.05,.06,.97),.8));O.append(caja((x,-Y/2-.09,1.55),(1.12,.06,.05),.8))
        if luzv:b=next(n for n in o.data.materials[0].node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=luzv
    e=bpy.data.objects.new('casa',None);bpy.context.scene.collection.objects.link(e)
    for o in O:o.parent=e
    e.location=loc;e.rotation_euler=(0,0,math.radians(rz));return e
def noche(luna=.25,cielo=.05,dir_=(50,0,40)):luz(dir_,luna,cielo)

def _gira(r,h,q):
    p=r.pose.bones[h];M=r.matrix_world@p.matrix;c=M.translation.copy();p.matrix=r.matrix_world.inverted()@(Matrix.Translation(c)@q.to_matrix().to_4x4()@Matrix.Translation(-c))@M;bpy.context.view_layer.update()
def _cab(r,h,cola=False):p=r.pose.bones[h];return r.matrix_world@(p.tail if cola else p.head)
def alcanza(r,S,T,polo=(0,0,-1),puno=0):
    """Lleva la muñeca S ('L'/'R') al punto T del mundo, con el codo hacia polo; puno = grados de cierre de cada falange. Llamar tras colocar la figura."""
    T=Vector(T);a,b,c=(_cab(r,h+S) for h in('upperarm01.','lowerarm01.','wrist.'));l1,l2=(b-a).length,(c-b).length;u=T-a;d=min(u.length,(l1+l2)*.995);u.normalize()
    k=(l1*l1-l2*l2+d*d)/(2*d);h=math.sqrt(max(0,l1*l1-k*k));w=Vector(polo);w=(w-u*w.dot(u)).normalized();E=a+u*k+w*h
    _gira(r,'upperarm01.'+S,(b-a).rotation_difference(E-a));b,c=_cab(r,'lowerarm01.'+S),_cab(r,'wrist.'+S);_gira(r,'lowerarm01.'+S,(c-b).rotation_difference(a+u*d-b))
    if puno:cierra(r,S,puno)
def cierra(r,S,g=55):
    """Cierra los cuatro dedos hacia la palma."""
    n=_cab(r,'finger2-1.'+S)-_cab(r,'finger5-1.'+S);w=_cab(r,'wrist.'+S);f=_cab(r,'finger3-1.'+S);t=_cab(r,'finger1-3.'+S,True)
    ax=n.normalized();d=(f-w).normalized();pal=ax.cross(d);
    if pal.dot(t-f)<0:pal=-pal
    sg=1 if ax.cross(d).dot(pal)>0 else -1
    for i in range(2,6):
        for j in range(1,4):_gira(r,f'finger{i}-{j}.{S}',Matrix.Rotation(math.radians(g*sg),3,ax).to_quaternion())
def mira(r,T,k=1.):
    """Gira la cabeza hacia T."""
    c=_cab(r,'head');e=(_cab(r,'eye.L',True)+_cab(r,'eye.R',True))/2-(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;q=e.rotation_difference(Vector(T)-c)
    from mathutils import Quaternion
    _gira(r,'neck01',Quaternion().slerp(q,.4*k));e=(_cab(r,'eye.L',True)+_cab(r,'eye.R',True))/2-(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;_gira(r,'head',Quaternion().slerp(e.rotation_difference(Vector(T)-c),.75*k))
def fondo(y=80,g=.004,z=0,h=60,w=400):
    """Plano oscuro tras un bosque: evita claros blancos entre los troncos."""
    return caja((0,y,z+h/2),(w,.1,h),g,1)
