"""Montajes sobre foto libre: comp.py <nombre>... -> /tmp/ref/c/<n>.png"""
import sys,numpy as np,cv2
from PIL import ImageDraw
sys.path.insert(0,'/tmp/ref/bl')
from objetos import *
B='/tmp/ref/b/';C='/tmp/ref/c/'
def png(f):
    a=np.asarray(Image.open(C+f+'.png').convert('RGBA'),float)/255;return a[...,:3]@[.3,.59,.11],a[...,3]
def pon2(G,f,x,y,ancho,giro=0,rot=0,k=1.,op=1.,flip=False):
    g,a=png(f) if isinstance(f,str) else f
    ys,xs=np.nonzero(a>.02);g,a=g[ys.min():ys.max()+1,xs.min():xs.max()+1],a[ys.min():ys.max()+1,xs.min():xs.max()+1]
    if flip:g,a=g[:,::-1],a[:,::-1]
    gi=Image.fromarray((g*255).clip(0,255).astype('uint8'));ai=Image.fromarray((a*255).clip(0,255).astype('uint8'))
    if rot:gi=gi.rotate(rot,Image.BICUBIC,True,fillcolor=int(g[a>.5].mean()*255));ai=ai.rotate(rot,Image.BICUBIC,True)
    h=round(ancho*gi.height/gi.width);g=np.asarray(gi.resize((ancho,h),Image.LANCZOS),float)/255*k;a=np.asarray(ai.resize((ancho,h),Image.LANCZOS),float)/255*op
    x0,y0=round(x-ancho/2),round(y-h/2);X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(G.shape[1],x0+ancho),min(G.shape[0],y0+h)
    g,a=g[Y0-y0:Y1-y0,X0-x0:X1-x0],a[Y0-y0:Y1-y0,X0-x0:X1-x0];G[Y0:Y1,X0:X1]=G[Y0:Y1,X0:X1]*(1-a)+np.clip(g,0,1)*a
def lee(f,w=1600):
    im=Image.open(B+f+'.jpg').convert('L');return np.asarray(im.resize((w,round(w*im.height/im.width)),Image.LANCZOS),float)/255
def borra(G,mascara,r=9):
    return cv2.inpaint((G*255).astype('uint8'),(mascara*255).astype('uint8'),r,cv2.INPAINT_TELEA).astype(float)/255
def brillo(G,x,y,r,f=1.,exp=2.):
    h,w=G.shape;Y,X=np.mgrid[0:h,0:w];d=np.hypot(X-x,Y-y);k=f*(1/(1+(d/r)**exp));k=np.where(d<r*.55,1,k)*np.clip((r*14-d)/(r*8),0,1);return G+(1-G)*np.clip(k,0,1)
def poli(G,pts,s=1.5):
    k=Image.new('L',G.shape[::-1],0);ImageDraw.Draw(k).polygon([tuple(p) for p in pts],fill=255);return nd.gaussian_filter(np.asarray(k,float)/255,s)
def nubes(h,w,sem=1,esc=(160,60,24,10)):
    r=np.random.default_rng(sem);s=0
    for i,e in enumerate(esc):
        q=r.standard_normal((h//e+4,w//e+4));s=s+nd.zoom(q,e,order=3)[:h,:w]/(1.8**i)
    return (s-s.min())/(s.max()-s.min())
def guarda(G,n):Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(C+n+'.png')
