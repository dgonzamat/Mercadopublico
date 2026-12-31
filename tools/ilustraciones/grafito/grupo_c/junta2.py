"""rehace(n,fondo,delante): recompone fondo + (algo detrás de los objetos) + objetos de una escena de pan.junta."""
import numpy as np
from PIL import Image
C='/tmp/ref/c/'
def rehace(n,detras=None,delante=None,som=.5,sal=None):
    A=np.load(C+n+'-fondo.npy');O=np.asarray(Image.open(C+n+'-obj.png').convert('RGBA'),float)/255;g=O[...,:3]@[.3,.59,.11];a=O[...,3]
    if detras:A=detras(A)
    a=np.where((g<.004)&(a<.97),a*som,a);R=A*(1-a)+g*a
    if delante:R=delante(R)
    Image.fromarray((np.clip(R,0,1)*255).astype('uint8')).save(C+(sal or n)+'.png')
