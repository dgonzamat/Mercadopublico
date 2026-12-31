from junta2 import *;from comp import brillo;from scipy import ndimage as nd
def f(A):
    h,w=A.shape;y,x=np.mgrid[0:h,0:w];G=A*np.clip(.30+.55*np.clip(y/430,0,1)**2,0,1)
    X,Y=820,235;ux,uy=-.80,-.60       # cola corta hacia arriba-izquierda (cae hacia el horizonte)
    dx,dy=x-X,y-Y;t=dx*ux+dy*uy;p=np.abs(-dx*uy+dy*ux);c=(t>0)*np.exp(-(p/(30*(1-np.clip(t/230,0,1))+1))**2)*np.clip(1-t/230,0,1)**.7
    G=G+(1-G)*.92*nd.gaussian_filter(c,2);return brillo(G,X,Y,34,1.,2.3)
rehace('cando',f)
