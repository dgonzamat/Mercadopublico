"""fuego(G,x,y,s): llamas y humo dibujados sobre un gris 0-1 (x,y = pie, s = alto en px)."""
import numpy as np
from scipy import ndimage as nd
def fuego(G,x0,y0,s,n=14,sem=1,humo=1.,halo=.28):
    h,w=G.shape;y,x=np.mgrid[0:h,0:w];r=np.random.default_rng(sem)
    if humo:
        t=np.clip((y0-y)/(s*5),0,1);c=x0+s*1.1*t**1.4+s*.16*np.sin(t*9+sem);a=np.clip(1-np.abs(x-c)/(s*(.25+1.3*t)),0,1)*(y<y0-s*.5)*np.clip(1-t,0,1);G=G+(1-G)*.38*humo*nd.gaussian_filter(a,s*.08)
    G=G+(1-G)*halo*np.exp(-(((x-x0)/(s*1.6))**2+((y-y0+s*.3)/(s*.95))**2))
    M=np.zeros_like(G)
    for i in range(n):
        u=r.uniform(-.55,.55)*s;H=s*r.uniform(.45,1.05)*(1-.8*abs(u)/s);t=(y0-y)/H;ok=(t>=0)&(t<1);b=.17*s*np.sqrt(np.clip(t+.05,0,1))*(1-np.clip(t,0,1))**.8*1.05
        M=np.maximum(M,ok*(np.abs(x-x0-u-s*.10*np.sin(t*5+i)*t)<b))
    M=nd.gaussian_filter(M.astype(float),1.);return G*(1-M)+M
