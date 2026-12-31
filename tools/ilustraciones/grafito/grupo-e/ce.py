"""Composición: panorama o foto libre + render transparente + recortes -> tono listo para lapiz.py"""
import sys;sys.path.insert(0,'/tmp/ref/bl')
import numpy as np;from PIL import Image,ImageDraw;from scipy import ndimage as nd
from pan import recorte
CG='/tmp/ref/cg/'
def G_(im):return np.asarray(im.convert('L'),float)/255
def foto(f,w=1200,h=820,cx=.5,cy=.5,z=1.):
    im=Image.open(CG+f).convert('L');s=max(w/im.width,h/im.height)*z;im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);x=int((im.width-w)*cx);y=int((im.height-h)*cy);return G_(im.crop((x,y,x+w,y+h))).copy()
def mcielo(G,um,tope,sua=1.2,cierra=3):
    lb,_=nd.label(nd.gaussian_filter(G,1.2)>um);t=set(lb[2])-{0};m=np.isin(lb,list(t));m[tope:]=False;m=nd.binary_closing(np.pad(m,9,mode='edge'),iterations=cierra)[9:-9,9:-9] if cierra else m
    m=nd.binary_fill_holes(m);return nd.gaussian_filter(m.astype(float),sua)
def noche(G,m,hz,arriba=.20,abajo=.46,suelo=.55,nubes=.25,estrellas=0,sem=1,gam=1.):
    """Cielo oscuro (más claro hacia el horizonte hz) y suelo rebajado."""
    h,w=G.shape;y=np.mgrid[0:h,0:w][0];b=G-nd.gaussian_filter(G,60);C=arriba+(abajo-arriba)*np.clip(y/hz,0,1)**1.6+nubes*b
    if estrellas:
        r=np.random.default_rng(sem);S=np.zeros((h,w))
        for a,c,s in zip(r.integers(0,w,estrellas),r.integers(0,int(hz*.9),estrellas),r.uniform(.3,1.,estrellas)):S[c,a]+=s**2*7
        C=C+np.clip(nd.gaussian_filter(S,.9),0,.8)
    return np.clip(G**gam*suelo*(1-m)+C*m,0,1)
def halo(G,x,y,rx,ry,f=.8,m=None):
    h,w=G.shape;Y,X=np.mgrid[0:h,0:w];g=f*np.exp(-(((X-x)/rx)**2+((Y-y)/ry)**2)/2);g=g if m is None else g*m;G+=(1-G)*np.clip(g,0,1);return G
def pega(G,im,x,y,ancho,tono=1.,gam=1.,espejo=0,rot=0,borra=(),pinta=(),som=None,min_a=.35,sua=0):
    """Pega un recorte (PNG con transparencia) centrado en (x,y). borra/pinta: polígonos en px del recorte original."""
    a=Image.open(im).convert('RGBA') if isinstance(im,str) else im
    A=np.asarray(a,float).copy()/255;L=A[...,:3]@[.3,.59,.11];al=A[...,3]
    for p in borra:
        k=Image.new('L',a.size,0);ImageDraw.Draw(k).polygon(p,fill=255);al=al*(1-G_(k))
    for p,s in pinta:
        k=Image.new('L',a.size,0);ImageDraw.Draw(k).polygon(p,fill=255);k=nd.gaussian_filter(G_(k),1.);L=L*(1-k)+s*k
    al=np.clip((al-min_a)/(1-min_a),0,1);r=lambda z,q=Image.LANCZOS:Image.fromarray(z.astype('f'))
    n=(ancho,round(ancho*a.height/a.width));Lz=r(L*al).resize(n,3);Az=r(al).resize(n,3)
    if espejo:Lz=Lz.transpose(0);Az=Az.transpose(0)
    if rot:Lz=Lz.rotate(rot,3,expand=True);Az=Az.rotate(rot,3,expand=True)
    Az=np.clip(np.asarray(Az),0,1);C=np.clip(np.asarray(Lz)/(Az+1e-6),0,1)**gam*tono;hh,ww=Az.shape;x0,y0=int(x-ww/2),int(y-hh/2);h,w=G.shape
    s0,s1,t0,t1=max(0,y0),min(h,y0+hh),max(0,x0),min(w,x0+ww);z=Az[s0-y0:s1-y0,t0-x0:t1-x0];G[s0:s1,t0:t1]=G[s0:s1,t0:t1]*(1-z)+C[s0-y0:s1-y0,t0-x0:t1-x0]*z;return G
def capa(G,f,som=.5,tono=1.):
    """Render transparente de Blender (con receptor de sombra) sobre el fondo."""
    O=np.asarray(Image.open(f).convert('RGBA').resize(G.shape[::-1],3),float)/255;g=O[...,:3]@[.3,.59,.11];a=O[...,3];a=np.where((g<.004)&(a<.97),a*som,a);G[:]=G*(1-a)+np.clip(g*tono,0,1)*a;return G
def sombra(G,x,y,rx,ry,f=.6,bl=12):
    Y,X=np.mgrid[0:G.shape[0],0:G.shape[1]];m=((((X-x)/rx)**2+((Y-y)/ry)**2)<1).astype(float);G*=1-f*nd.gaussian_filter(m,bl);return G
def fin(G,n):
    Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(f'/tmp/ref/e/{n}.png')
