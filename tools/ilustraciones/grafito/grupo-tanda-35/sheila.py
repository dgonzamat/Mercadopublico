"""mar.png + cielo oscuro con estrellas y luces de la costa; recorta. sheila.py mar.png salida.png barco.png"""
import sys,numpy as np
from PIL import Image
from scipy import ndimage as N
a=np.asarray(Image.open(sys.argv[1]).convert('RGBA').resize((1920,1800),3),float)/255;I=a[...,0];A=a[...,3];H,W=I.shape;y,x=np.mgrid[0:H,0:W]/2
r=np.random.default_rng(4);c=.15+.10*np.clip((y-150)/460,0,1)**2+.05*np.exp(-((x-900)/170)**2-((y-610)/60)**2)
n=N.zoom(r.standard_normal((12,8)),(150,240),order=3)[:H,:W];c+=.012*n
s=np.zeros((H,W))
for _ in range(70):
    p=r.uniform(0,H*.62);q=r.uniform(0,W-1);s[int(p),int(q)]=r.uniform(2,9)
c+=N.gaussian_filter(s,1.3)
l=np.zeros((H,W))                      # luces lejanas de la costa, a ras del horizonte
for q,v in((188,26),(205,40),(214,18),(243,24),(880,14)):l[1217,q*2]=v
c+=N.gaussian_filter(l,1.5)
w=I.copy();w[1216:1224]=w[1224]                # agua; la línea del horizonte, limpia
R=np.where(y<609.5,c,w);b=np.asarray(Image.open(sys.argv[3]).convert('RGBA'),float)/255;R=np.where(y<609.5,R*(1-b[...,3])+b[...,0]*b[...,3],np.where(y<612,w*(1-b[...,3])+b[...,0]*b[...,3],R));x0,y0,x1,y1=[2*v for v in(168,130,906,846)]
Image.fromarray((np.clip(R[y0:y1,x0:x1],0,1)*255).astype('uint8')).save(sys.argv[2])
