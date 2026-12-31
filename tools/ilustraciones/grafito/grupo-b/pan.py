"""Fondo real: panorama CC0 de Poly Haven + escena 3D iluminada por él.
En Blender: from pan import *; hdri('nombre',c,luz); sombra(); modelo('street_rat',loc,rz,esc); cam(ojo_z,fov,cabeceo); junta('sal',W,H)
c = columna (0 a 1) del panorama que queda al centro del cuadro. La cámara va en (0,0,ojo_z) y mira a +y; ojo_z≈1.6 calza con el suelo de la foto."""
import os,json,urllib.request,math
D='/tmp/w/';UA={'User-Agent':'image-reference/1.0'}
def _b(u,f):
    if not os.path.exists(f):
        os.makedirs(os.path.dirname(f),exist_ok=True);b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=300).read();open(f+'.tmp','wb').write(b);os.rename(f+'.tmp',f)
    return f
def panorama(n):return _b(f'https://dl.polyhaven.org/file/ph-assets/HDRIs/extra/Tonemapped%20JPG/{n}.jpg',f'{D}hdr/{n}.jpg')
def hdr(n):return _b(f'https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/1k/{n}_1k.hdr',f'{D}hdr/{n}.hdr')
def gltf(n,res='1k'):
    j=_b(f'https://api.polyhaven.com/files/{n}',f'{D}mod/{n}/{n}.json');g=json.load(open(j))['gltf'][res]['gltf'];d=f'{D}mod/{n}/{res}/'
    for k,v in g['include'].items():_b(v['url'],d+k)
    return _b(g['url'],d+n+'.gltf')
def recorte(n,c,fov,w,h,cab=0,rol=0):
    """Vista en perspectiva del panorama (fov horizontal, cabeceo hacia arriba, en grados)."""
    import numpy as np;from PIL import Image;from scipy import ndimage as nd
    Image.MAX_IMAGE_PIXELS=None;im=Image.open(panorama(n)).convert('L')
    if im.width>8192:im=im.resize((8192,4096),Image.LANCZOS)
    A=np.asarray(im,float)/255
    f=w/2/math.tan(math.radians(fov/2));x,y=np.meshgrid(np.arange(w)-w/2+.5,h/2-np.arange(h)-.5);r=math.radians(rol);x,y=x*math.cos(r)-y*math.sin(r),x*math.sin(r)+y*math.cos(r)
    p=math.radians(cab);Y=f*math.cos(p)-y*math.sin(p);Z=f*math.sin(p)+y*math.cos(p);az=np.arctan2(x,Y);el=np.arctan2(Z,np.hypot(x,Y))
    H,W=A.shape;return nd.map_coordinates(A,[(.5-el/math.pi)*H-.5,((c+az/2/math.pi)%1)*W-.5],order=1,mode='grid-wrap')
try:
    import bpy;from mathutils import Vector,Euler,Matrix
except ImportError:bpy=None
E_={}
def hdri(n,c=.5,luz=1.):
    E_.update(n=n,c=c);w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;b=next(x for x in t.nodes if x.type=='BACKGROUND');b.inputs[1].default_value=luz
    e=t.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(hdr(n));m=t.nodes.new('ShaderNodeMapping');k=t.nodes.new('ShaderNodeTexCoord');m.inputs['Rotation'].default_value=(0,0,math.pi/2-2*math.pi*(c-.5))
    t.links.new(k.outputs['Generated'],m.inputs[0]);t.links.new(m.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],b.inputs[0])
def sombra(tam=120,z=0,loc=(0,40)):
    bpy.ops.mesh.primitive_plane_add(size=tam,location=(*loc,z));o=bpy.context.object;o.is_shadow_catcher=True;m=bpy.data.materials.new('s');m.use_nodes=True;o.data.materials.append(m);return o
def modelo(n,loc=(0,0,0),rz=0,esc=1,rx=0,ry=0,solo=None,res='1k'):
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=gltf(n,res));N=[o for o in bpy.data.objects if o not in a];r=bpy.data.objects.new(n,None);bpy.context.scene.collection.objects.link(r)
    for o in N:
        if solo and o.type=='MESH' and not any(s in o.name for s in solo):bpy.data.objects.remove(o);continue
        if not o.parent:o.parent=r
    r.location=loc;r.rotation_euler=[math.radians(v) for v in(rx,ry,rz)];r.scale=(esc,)*3;bpy.context.view_layer.update();return r
def cam(z=1.6,fov=50,cab=0,xy=(0,0)):
    E_.update(fov=fov,cab=cab);c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);c.angle=math.radians(fov);c.clip_end=5000;o.location=(*xy,z);o.rotation_euler=(math.radians(90+cab),0,0);bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o
def junta(s_,w=1200,h=820,muestras=48,fondo=None,som=.5):
    """Render transparente + fondo -> s_.png. fondo(A)->A retoca el fondo (gris 0-1)."""
    import numpy as np;from PIL import Image
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=muestras;s.cycles.use_denoising=True;s.render.film_transparent=True;s.render.resolution_x=w;s.render.resolution_y=h;s.view_settings.view_transform='Standard'
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.filepath=os.path.abspath(s_+'-obj.png');bpy.ops.render.render(write_still=True)
    A=recorte(E_['n'],E_['c'],E_['fov'],w,h,E_['cab']);np.save(s_+'-fondo.npy',A)
    if fondo:A=fondo(A)
    O=np.asarray(Image.open(s_+'-obj.png').convert('RGBA'),float)/255;g=O[...,:3]@[.3,.59,.11];O[...,3]=np.where((g<.004)&(O[...,3]<.97),O[...,3]*som,O[...,3]);R=A*(1-O[...,3])+g*O[...,3]
    Image.fromarray((np.clip(R,0,1)*255).astype('uint8')).save(s_+'.png')
