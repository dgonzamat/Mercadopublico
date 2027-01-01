"""Camara que copia el horizonte de la foto y salida PNG transparente."""
import sys,os;sys.path.insert(0,'/tmp/ref/bl')
from figura import *
from figura import _cab,_gira
O='';os.makedirs('/tmp/t34/grafito7/capas',exist_ok=True);os.chdir('/tmp/t34/grafito7/capas')
def cam(z,fov,hor,w=1200,h=800):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);c.angle=math.radians(fov);c.sensor_fit='HORIZONTAL';c.clip_end=9000;c.shift_y=(hor-.5)*h/w;o.location=(0,0,z);o.rotation_euler=(math.radians(90),0,0);bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o
def atrapa(tam=80):
    bpy.ops.mesh.primitive_plane_add(size=tam,location=(0,tam/2,0));o=bpy.context.object;o.is_shadow_catcher=True;return o
def punto(loc,w,r=.3):
    l=bpy.data.lights.new('p','POINT');l.energy=w;l.shadow_soft_size=r;q=bpy.data.objects.new('p',l);q.location=loc;bpy.context.scene.collection.objects.link(q)
ALZA={**BR,'neck01':(-14,0,0),'head':(-22,0,0),'spine03':(-5,0,0)}
AFR='middleage_african_male'
