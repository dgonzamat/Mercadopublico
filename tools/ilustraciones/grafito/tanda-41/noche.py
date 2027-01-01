"""Utilidades comunes: pasa una foto de día a noche y suma luces. Las usan las escenas de esta carpeta."""
import numpy as np
from PIL import Image
from scipy import ndimage as N
def abre(f,W,H,caja=None):
    i=Image.open(f).convert('L')
    if caja:i=i.crop(caja)
    return np.asarray(i.resize((W,H),3),float)/255
def rejilla(W,H):return np.mgrid[:H,:W].astype(float)
def suma(r,L):return r+(1-r)*np.clip(L,0,1)
def halo(X,Y,x,y,n,g,k=.5):d=np.hypot(X-x,Y-y);return 1.5*np.exp(-(d/n)**2)+k*np.exp(-d/g)
def estrellas(r,cielo,n,rng,hmax):
    H,W=r.shape;e=np.zeros((H,W));e[rng.integers(0,hmax,n),rng.integers(0,W,n)]=rng.uniform(.3,1,n);return suma(r,N.gaussian_filter(e,1)*5*cielo)
def trazo(W,H,xs,ys,ancho,pesos=None):
    """Línea suave que pasa por los puntos (curva densa) con grosor gaussiano."""
    c=np.zeros((H,W));w=np.ones(len(xs)) if pesos is None else pesos
    for x,y,p in zip(xs,ys,w):
        if 0<=x<W and 0<=y<H:c[int(y),int(x)]=max(c[int(y),int(x)],p)
    g=N.gaussian_filter(c,ancho);return g/(g.max()+1e-9)
def guarda(r,f):Image.fromarray((np.clip(r,0,1)*255).astype('uint8')).save(f)
