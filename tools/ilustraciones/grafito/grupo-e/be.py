import sys;sys.path.insert(0,'/tmp/ref/bl')
from figura import *
from pan import *
from pan import sombra as piso
import numpy as np
def rend(n,w=1200,h=820,ms=40):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=ms;s.cycles.use_denoising=True;s.render.film_transparent=True;s.render.resolution_x=w;s.render.resolution_y=h;s.view_settings.view_transform='Standard'
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.filepath=f'/tmp/ref/e/{n}-o.png';bpy.ops.render.render(write_still=True)
def emi(o,f):
    m=o.data.materials[0];b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=f;return o
def bola(c,r,g=.5,esc=(1,1,1),rug=.5,e=0):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=c,segments=48,ring_count=32);o=bpy.context.object;o.scale=esc;bpy.ops.object.shade_smooth();o.data.materials.append(mat(g,rug));return emi(o,e) if e else o
def foco(c,a,W=300,ang=40,bl=.5):
    l=bpy.data.lights.new('f','SPOT');l.energy=W;l.spot_size=math.radians(ang);l.spot_blend=bl;q=bpy.data.objects.new('f',l);q.location=c;q.rotation_euler=(Vector(a)-Vector(c)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(q);return q
def punto(c,W,r=.3):
    l=bpy.data.lights.new('p','POINT');l.energy=W;l.shadow_soft_size=r;q=bpy.data.objects.new('p',l);q.location=c;bpy.context.scene.collection.objects.link(q);return q
def cab(r,h='head'):
    bpy.context.view_layer.update();return r.matrix_world@r.pose.bones[h].tail
def mano(r,g=30,eje=0,lados='LR',sg=1):
    """Dedos recogidos: giro local de las falanges."""
    from mathutils import Euler
    for s in lados:
        for d in range(2,6):
            for k in(1,2,3):
                h=r.pose.bones.get(f'finger{d}-{k}.{s}')
                if h:
                    a=[0,0,0];a[eje]=math.radians(g*sg);h.rotation_mode='QUATERNION';h.rotation_quaternion=h.rotation_quaternion@Euler(a).to_quaternion()
    bpy.context.view_layer.update()
_pon=pon
def pon(*a,dedos=32,**k):
    b,r,P=_pon(*a,**k);mano(r,dedos);return b,r,P
def camara(r,g=.08):
    """Cámara de fotos entre las dos manos."""
    bpy.context.view_layer.update();a=[r.matrix_world@r.pose.bones['wrist.'+s].tail for s in 'LR'];c=(a[0]+a[1])/2;caja((c.x,c.y,c.z+.04),(.13,.05,.08),g,.4,.01);return c
