import sys;sys.path.insert(0,'/tmp/ref/bl')
from objetos import *
a=Image.open('b/r2.jpg').convert('L');W=1920;k=W/820;a=a.crop((0,0,820,a.height));a=a.resize((W,round(a.height*k)),3);G=np.asarray(a,float)/255;H=G.shape[0]
G=np.clip((G-.05)*1.15,0,1);Y,X=np.mgrid[:H,:W].astype(float)
g=Image.open('/tmp/w/s/gusano-obj.png').convert('RGBA').resize((1260,672),3);g=np.asarray(g,float)/255;lum=g[...,:3]@[.3,.59,.11];al=g[...,3];al=np.where((lum<.01)&(al<.97),al*.8,al)
x0,y0=40,H-672+40;yb=min(H,y0+672);h=yb-y0;G[y0:yb,x0:x0+1260]=G[y0:yb,x0:x0+1260]*(1-al[:h])+lum[:h]*al[:h]
b=np.exp(-(((X-700)/800)**2+((Y-H*.76)/(H*.50))**2)**1.3);G=G*(.13+1.0*b)   # haz de linterna en la noche
Image.fromarray((G.clip(0,1)*255).astype('uint8')).save('lucia.png')
