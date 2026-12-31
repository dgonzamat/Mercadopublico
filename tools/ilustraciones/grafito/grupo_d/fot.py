"""Escena 3D con sombra montada sobre una foto libre: la cámara copia el horizonte de la foto."""
import sys;sys.path.insert(0,'/tmp/ref/bl')
import bpy,os,math,numpy as np
from PIL import Image
from scipy import ndimage as nd
import figura as _f
E_={}
def lee(foto,w=1200,h=800,caja=(0,0,1,1),espejo=0):
    im=Image.open('/tmp/w/b/'+foto+'.jpg').convert('L');W,H=im.size;im=im.crop([round(v) for v in(caja[0]*W,caja[1]*H,caja[2]*W,caja[3]*H)])
    if espejo:im=im.transpose(Image.FLIP_LEFT_RIGHT)
    return np.asarray(im.resize((w,h),Image.LANCZOS),float)/255
def cam(z,fov,hor,w=1200,h=800):
    """hor: fila del horizonte (0 arriba, 1 abajo). La cámara está en (0,0,z) y mira a +y sin inclinarse."""
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);c.angle=math.radians(fov);c.clip_end=20000;c.shift_y=(hor-.5)*h/w;o.location=(0,0,z);o.rotation_euler=(math.radians(90),0,0);bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o
    E_.update(z=z,f=w/2/math.tan(math.radians(fov/2)),hor=hor,w=w,h=h)
def P(X,Y,Z):return E_['w']/2+E_['f']*X/Y,E_['hor']*E_['h']-E_['f']*(Z-E_['z'])/Y
def suelo_s(tam=300,z=0):
    bpy.ops.mesh.primitive_plane_add(size=tam,location=(0,tam/2,z));o=bpy.context.object;o.is_shadow_catcher=True;return o
def emite(o,e):
    b=next(n for n in o.data.materials[0].node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=e
def foco(loc,w,r=.3):
    l=bpy.data.lights.new('p','POINT');l.energy=w;l.shadow_soft_size=r;q=bpy.data.objects.new('p',l);q.location=loc;bpy.context.scene.collection.objects.link(q)
def halo(A,x,y,r,k=1.,nucleo=.25):
    """Luz con resplandor en (x,y) px."""
    Y,X=np.mgrid[0:A.shape[0],0:A.shape[1]];d=np.hypot(X-x,Y-y)/r;m=np.clip(np.exp(-(d*1.6)**1.1)*.8*k+np.clip((nucleo-d)*r/2+.5,0,1),0,1);return A+(1.02-A)*m
def junta(s,A,frente=None,muestras=32,som=.5):
    """Render transparente sobre el fondo A; frente(R,alfa)->R retoca al final."""
    c=bpy.context.scene;w,h=E_['w'],E_['h'];c.cycles.use_denoising=True;_f.saca(os.path.abspath(s+'-obj.png'),w,h,muestras,False)
    O=np.asarray(Image.open(s+'-obj.png').convert('RGBA'),float)/255;g=O[...,:3]@[.3,.59,.11];a=O[...,3];a=np.where((g<.004)&(a<.97),a*som,a);R=A*(1-a)+g*a
    if frente:R=frente(R,a)
    Image.fromarray((np.clip(R,0,1)*255).astype('uint8')).save(s+'.png')
OJO={'upperarm01.L':(-44,34,-16),'upperarm01.R':(-44,-34,16),'lowerarm01.L':(-78,0,-34),'lowerarm01.R':(-78,0,34)}   # las dos manos juntas delante de la cara
