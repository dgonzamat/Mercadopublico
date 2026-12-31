"""Añadidos del grupo B: animales reales recortados de una foto libre y tumbados o de pie en la escena 3D."""
import sys;sys.path.insert(0,'/tmp/w')
from figura import *
import numpy as np
from PIL import Image
from scipy import ndimage as nd
def gris(png,claro=1.,espejo=0,contr=1.):
    im=Image.open(png).convert('RGBA')
    if espejo:im=im.transpose(Image.FLIP_LEFT_RIGHT)
    im.thumbnail((900,900));a=np.asarray(im,float)/255;g=a[...,:3]@[.3,.59,.11];m=a[...,3]>.5;p=g[m].mean();g=np.clip((p+(g-p)*contr)*claro,0,1);return g,a[...,3]
def textura(g,n):
    h,w=g.shape;I=bpy.data.images.new(n,w,h);px=np.ones((h,w,4),np.float32);px[...,:3]=(g[::-1]**2.2)[...,None];I.colorspace_settings.name='Non-Color';I.pixels.foreach_set(px.ravel());I.pack()
    m=mat(.5,.9);nt=m.node_tree;b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED');t=nt.nodes.new('ShaderNodeTexImage');t.image=I;t.extension='EXTEND';nt.links.new(t.outputs['Color'],b.inputs['Base Color']);b.inputs['Specular IOR Level'].default_value=.1;return m
def relieve(png,largo,grosor,loc,rz=0,claro=1.,espejo=0,contr=1.,dx=.008,depie=0,incl=0):
    """Recorte -> cuerpo con volumen (grosor según la distancia al borde). Tumbado en el suelo, o de pie si depie=1."""
    g,al=gris(png,claro,espejo,contr);W0=al.shape[1];g=np.pad(g,14,mode='edge');al=np.pad(al,14);h,w=al.shape;e=largo/W0;lb,_=nd.label(np.pad(al,0)>.5);k=np.bincount(lb.ravel());k[0]=0;M=(lb==k.argmax());g=np.where(M,g,0)
    idx=nd.distance_transform_edt(~nd.binary_erosion(M,iterations=3),return_distances=False,return_indices=True);g=g[idx[0],idx[1]]     # sin halo del fondo
    d=nd.distance_transform_edt(nd.binary_erosion(M,iterations=1))*e;D=d.max();z=grosor*np.sqrt(np.clip(1-(1-np.clip(d/D,0,1))**2,0,1))*.9+grosor*.1*(d>0);z=nd.gaussian_filter(z,2.5)
    s=max(1,int(round(dx/e)));fuera=nd.distance_transform_edt(~M)*e;z=np.where(M,z,-fuera*1.2 if not depie else 0);M=fuera<dx*2.6
    ys=np.arange(0,h,s);xs=np.arange(0,w,s);id_=-np.ones((len(ys),len(xs)),int);vs=[];uv=[]
    for i,y in enumerate(ys):
        for j,x in enumerate(xs):
            if M[y,x]:id_[i,j]=len(vs);vs.append(((x-w/2)*e,(h/2-y)*e,z[y,x]));uv.append(((x+.5)/w,1-(y+.5)/h))
    vs=[(a,b,c) for a,b,c in vs]
    fs=[]
    for i in range(len(ys)-1):
        for j in range(len(xs)-1):
            q=[id_[i,j],id_[i+1,j],id_[i+1,j+1],id_[i,j+1]];q=[a for a in q if a>=0]
            if len(q)>2:fs.append(q)
    n=len(vs)
    me=bpy.data.meshes.new('r');me.from_pydata(vs,[],fs);l=me.uv_layers.new();v=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',v);l.data.foreach_set('uv',np.array(uv)[v].ravel())
    for f in me.polygons:f.use_smooth=True
    o=bpy.data.objects.new('r',me);bpy.context.scene.collection.objects.link(o);me.materials.append(textura(g,png[-20:]+str(len(bpy.data.images))))
    if depie:o.rotation_euler=(math.radians(90+incl),0,math.radians(rz));o.location=(loc[0],loc[1],loc[2]+h*e/2)
    else:o.rotation_euler=(math.radians(incl),0,math.radians(rz));o.location=loc
    return o
def fondo(png,foto,salida,horiz,alto,x0=0,x1=1,y0=0,y1=1,claro=1.,desen=0,cielo=None):
    """Render transparente sobre una foto: la franja (x0..x1,y0..y1) de la foto ocupa el ancho y termina en la fila horiz."""
    R=Image.open(png).convert('RGBA');w,h=R.size;F=Image.open(foto).convert('L');F=F.crop((int(x0*F.width),int(y0*F.height),int(x1*F.width),int(y1*F.height)));F=F.resize((w,alto),Image.LANCZOS);f=np.clip(np.asarray(F,float)/255*claro,0,1)
    if desen:f=nd.gaussian_filter(f,desen)
    G=np.ones((h,w))*(cielo if cielo is not None else np.median(f[:8]));t=horiz-alto;a,b=max(0,t),min(h,horiz);G[a:b]=f[a-t:b-t]
    if t>0:G[:t]=nd.gaussian_filter1d(f[:6].mean(0),60);G[t-25:t+25]=nd.gaussian_filter(G[t-25:t+25],(8,3))
    if horiz<h:G[horiz:]=f[-1].mean()
    r=np.asarray(R,float)/255;A=r[...,3];G=G*(1-A)+(r[...,:3]@[.3,.59,.11])*A;Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(salida);return G
