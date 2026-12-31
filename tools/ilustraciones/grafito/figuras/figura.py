"""Figura humana con anatomía, ropa y postura (MPFB y ropa CC0 de MakeHuman) -> PNG con transparencia.
Preparación: pip install bpy; extensión MPFB 2 de extensions.blender.org en extensions/user_default/mpfb;
ASSETS=<makehuman_system_assets_cc0.zip descomprimido, de files.makehumancommunity.org>. Luego: python emilcin_f.py; python otras_f.py j s t
Los PNG van en FIGURAS=<carpeta>, que lee escenas.py."""
import bpy,sys,os,math,addon_utils
from mathutils import Vector,Euler,Matrix
AS=os.environ.get('ASSETS','assets')+'/'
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
