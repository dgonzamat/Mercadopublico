"""Dos puntos claros (gotas de globo) sacados con goma sobre el dibujo: goma.py g.jpg salida.jpg 'x,y,r;x,y,r'"""
import sys,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
a=np.asarray(Image.open(sys.argv[1]).convert('L'),float);H,W=a.shape;m=Image.new('L',(W*4,H*4));d=ImageDraw.Draw(m);h=np.zeros((H,W))
for p in sys.argv[3].split(';'):
    x,y,r=[float(v)*4 for v in p.split(',')];d.ellipse((x-r,y-r,x+r,y+r),fill=255);d.polygon([(x-.93*r,y+.35*r),(x+.93*r,y+.35*r),(x+.22*r,y+1.75*r),(x-.22*r,y+1.75*r)],fill=255);h[int(y/4),int(x/4)]=1
m=N.gaussian_filter(np.asarray(m.resize((W,H),Image.LANCZOS),float)/255,.5);h=N.gaussian_filter(h,26);h/=h.max()
a=a*(1-.12*h);a=a*(1-m)+248*m;Image.fromarray(a.clip(0,255).astype('uint8')).save(sys.argv[2],quality=92)
