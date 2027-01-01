import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
R='/tmp/t34/grafito7/'
def foto(n,w=1200):
    i=Image.open(R+'bases/'+n+'.jpg').convert('L');return np.asarray(i.resize((w,round(w*i.height/i.width)),Image.LANCZOS),float)/255
def capa(n,an=None):
    i=Image.open(R+'capas/'+n+'.png').convert('RGBA')
    if an:i=i.resize((an,round(an*i.height/i.width)),Image.LANCZOS)
    a=np.asarray(i,float)/255;return a[...,:3]@[.3,.59,.11],a[...,3]
def pon(A,g,a,x=0,y=0):
    """Pega la capa con su esquina en (x,y), con recorte."""
    H,W=A.shape;h,w=g.shape;x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h);s=(slice(y0-y,y1-y),slice(x0-x,x1-x));t=(slice(y0,y1),slice(x0,x1));A=A.copy();A[t]=A[t]*(1-a[s])+g[s]*a[s];return A
def malla(A):return np.mgrid[0:A.shape[0],0:A.shape[1]].astype(float)
def ruido(H,W,s,k=1,oct=4):
    o=np.zeros((H,W));r=np.random.default_rng(k)
    for j in range(oct):
        q=max(2,s/2**j);n=nd.zoom(r.standard_normal((int(H/q)+4,int(W/q)+4)),q,order=3)[:H,:W];o+=n/2**j
    return o/1.3
def luz(A,x,y,r,k=1.):
    """Resplandor difuso."""
    Y,X=malla(A);d=np.hypot(X-x,Y-y)/r;m=np.clip(k*np.exp(-d**1.2),0,1);return A+(1-A)*m
def estrellas(A,n,mask,k=3,f=1.):
    r=np.random.default_rng(k);H,W=A.shape;S=np.zeros_like(A)
    S[(r.random(n)*H).astype(int),(r.random(n)*W).astype(int)]=r.random(n)**2+.25
    return np.clip(A+nd.gaussian_filter(S,1.0)*6*f*mask,0,1)
def guarda(A,n):Image.fromarray((np.clip(A,0,1)*255).astype('uint8')).save(R+'capas/c_'+n+'.png')
