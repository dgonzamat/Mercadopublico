"""Juba: calle de Hai-Amarat (VillaK, CC BY-SA 4.0) + vecinos; juba.py ama.jpg figs salida.png"""
import sys,numpy as np
from PIL import Image
from scipy import ndimage as N
K=3;a=Image.open(sys.argv[1]).convert('L');a=np.asarray(a.resize((960*K,624*K),3),float)/255;S=115     # cielo añadido arriba (px de la foto)
H,W=a.shape;cie=N.gaussian_filter1d(a[:25*K].mean(0),60);top=np.repeat(np.percentile(a[:60*K,:500*K],50)[None],S*K,0)[:,None]*np.ones((1,W))
# la copa del eucalipto sale cortada en la foto: se redondea
xx=np.arange(W)/K;r=np.random.default_rng(2);n=np.interp(xx,np.arange(0,970,7),r.normal(0,5,139));yc=np.where(abs(xx-665)<125,10+62*((xx-665)/118)**2+n,0);yy=np.arange(H)[:,None]/K
f=N.gaussian_filter(((yy<yc)&(xx>540)&(xx<790)).astype(float),1.5);a=a*(1-f)+top[0]*f
m=np.vstack([top,a]);H=m.shape[0];y,x=np.mgrid[0:H,0:W]/K
cielo=N.binary_opening(m>.60,iterations=3)&(y<S+250);cs=N.gaussian_filter(cielo.astype(float),1.2)
g=np.interp(y,[0,120,365],[.50,.60,.90]);m=m*(1-cs)+np.clip(g+(m-N.gaussian_filter(m,60))*.9,0,1)*cs
m=np.where(y>S+250,np.clip(m*1.02,0,1),m)
im=Image.fromarray((np.clip(m,0,1)*255).astype('uint8'))
for n,cx,pie,k in(('jub1',392,607,1.0),('jub0',455,612,1.9),('jub2',530,606,.8)):
    f=Image.open(f'{sys.argv[2]}/{n}.png').convert('RGBA');al=(pie-250)*.335*K/(1.75*409);f=f.resize((round(800*al),round(1100*al)),3);b=np.asarray(f,float)/255
    bb=f.getchannel('A').getbbox();px=round(cx*K-400*al);py=round((pie+S)*K-bb[3]);c=b[...,:3]@[.3,.59,.11]
    q=np.asarray(im,float)/255;h=bb[3];sh=np.zeros_like(q)      # sombra corta hacia la izquierda
    for r in range(0,90):
        xs=round(cx*K-r*.9);ys=(pie+S)*K-2-r//6;w=int(9*K*(1-r/150));sh[ys-3:ys+3,xs-w//2:xs+w//2]=.38
    q*=1-N.gaussian_filter(sh,7);im=Image.fromarray((np.clip(q,0,1)*255).astype('uint8'))
    im.paste(Image.fromarray((np.clip(c*k,0,1)*255).astype('uint8')),(px,py),f.getchannel('A'))
x0,x1,y0,y1=[v*K for v in(165,845,0,S+622)];im.crop((x0,y0,x1,y1)).save(sys.argv[3])
