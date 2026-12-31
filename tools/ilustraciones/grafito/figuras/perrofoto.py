"""Pega el perro de una foto de Muybridge (1887, dominio público) en el render: perrofoto.py render foto salida"""
import sys,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as N
a=Image.open(sys.argv[2]).convert('L');g=np.asarray(a.filter(ImageFilter.GaussianBlur(2)),float)
m=N.binary_opening(g>125,iterations=3);l,n=N.label(m);s=N.sum(m,l,range(1,n+1));m=l==(1+int(np.argmax(s)));m=N.binary_fill_holes(N.binary_closing(m,iterations=4))
ys,xs=np.where(m);b=(xs.min()-6,ys.min()-6,xs.max()+6,ys.max()+6);print(a.size,b,s.max())
M=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5)).crop(b);D=np.asarray(a.crop(b),float)/255
D=float(sys.argv[7])+float(sys.argv[8])*np.clip((D-.45)/.5,0,1)**1.6 # pelaje oscuro
W=int(sys.argv[4]);X=int(sys.argv[5]);Y=int(sys.argv[6]);H=W*M.size[1]//M.size[0]
D=Image.fromarray((D*255).astype('uint8')).resize((W,H),3);M=M.resize((W,H),3)
R=Image.open(sys.argv[1]).convert('RGB');R=R.resize((1200,860),3) if R.size[0]!=1200 else R
r=np.asarray(R,float);sh=Image.new('L',R.size,0);sh.paste(M.resize((W,H//4)),(X-14,Y+H-H//8+14));k=np.asarray(sh.filter(ImageFilter.GaussianBlur(5)),float)/255*.55
R=Image.fromarray((r*(1-k[...,None])).astype('uint8'));R.paste(D.convert('RGB'),(X,Y),M);R.save(sys.argv[3])
