import sys
from PIL import Image,ImageFilter
import numpy as np
def pega(foto,png,sal,crop=None,pre=None,niebla=None,k=1.,som=1.):
    r=Image.open(png).convert('RGBA');W,H=r.size;f=Image.open(foto).convert('L')
    if pre is not None:f=Image.fromarray((np.clip(pre(np.asarray(f,float)/255),0,1)*255).astype('uint8'))
    if crop:w,h=f.size;f=f.crop([int(v*(w if i%2==0 else h)) for i,v in enumerate(crop)])
    f=np.asarray(f.resize((W,H),Image.LANCZOS),float)/255
    a=np.asarray(r,float)/255;g=a[...,:3]@[.3,.59,.11];al=a[...,3]
    R=f*(1-al)+g*k*al
    if niebla is not None:R=niebla(R,al)
    Image.fromarray((np.clip(R,0,1)*255).astype('uint8')).save(sal)
