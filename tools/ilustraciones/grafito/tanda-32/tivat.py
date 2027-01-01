"""Tivat 1975: la luz sobre la bahía de Kotor, de noche, y el DC-9 en prácticas. tivat.py <carpeta con kot1.jpg y dc9.jpg>
Bases: «Sunset over the Bay of Kotor seen from Gornja Lastva 3» (CC BY 4.0) y «Inex Adria Douglas DC-9 Marmet-1» (CC BY-SA 3.0)."""
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as N
C=sys.argv[1]+'/';W,H=1200,800;rng=np.random.default_rng(7)
a=np.asarray(Image.open(C+'kot1.jpg').convert('L').resize((W,H),3),float)/255;Y,X=np.mgrid[:H,:W]
# silueta de los montes: de la foto; el cielo pasa a noche
linea=np.interp(np.arange(W),[0,45,150,330,480,640,800,870,950,1060,1200],[472,472,466,447,440,435,424,423,436,452,466])
cielo=Y<linea;agua=(~cielo)&(a>.33)&(Y>488)&(Y<612);agua=N.gaussian_filter(agua.astype(float),1.2)
base=.13+.12*(Y/470)**2+.04*(N.gaussian_filter(a,9)-.5)
r=np.where(cielo,base,0.02+.42*a);ramas=(a<.30)&cielo&(X<250);r=np.where(ramas,.06,r);r=r*(1-agua)+agua*(.17+.18*a)
est=np.zeros((H,W));n=170;est[rng.integers(0,400,n),rng.integers(0,W,n)]=rng.uniform(.3,1,n);r=np.clip(r+N.gaussian_filter(est,1)*5*cielo*(~ramas),0,1)
# luces de la ciudad
q=np.zeros((H,W));p=np.argwhere((a>.26)&(Y>575)&(Y<700)&(X>340)&(X<770)&(agua<.1));s=p[rng.choice(len(p),150)];q[s[:,0],s[:,1]]=rng.uniform(.4,1,150)
r=np.clip(r+N.gaussian_filter(q,1.5)*9+N.gaussian_filter(q,9)*25,0,1)
# la gran luz sobre el golfo y su reflejo
cx,cy=705,255;d=np.hypot(X-cx,Y-cy);L=np.clip(1.5*np.exp(-(d/34)**2)+.50*np.exp(-d/95),0,1);r=np.where(ramas,r,r+(1-r)*L*np.where(cielo,1,.25))
ref=np.exp(-((X-cx)/46)**2)*agua*(.35+.65*np.clip(.5+N.gaussian_filter(rng.standard_normal((H,W)),(1,12))*9,0,1));r=r+(1-r)*.85*ref
# el DC-9, recortado de la foto, sin letras
im=Image.open(C+'dc9.jpg').convert('L');m=Image.new('L',im.size)
ImageDraw.Draw(m).polygon([(24,256),(70,244),(138,240),(150,250),(252,334),(300,338),(820,340),(868,352),(902,372),(928,392),(934,404),(926,420),(880,431),(640,431),(520,428),(372,425),(330,404),(232,402),(222,388),(150,380),(118,362),(170,350),(122,278),(100,262),(70,262)],255)
g=np.asarray(im,float)/255;t=g.copy()
for x0,y0,x1,y1,k in((484,348,792,367,-0),(282,348,330,362,0),(278,371,350,387,0),(124,278,176,328,0),(190,322,214,336,0)):t[y0:y1,x0:x1]=np.linspace(g[y0-4:y0-1,x0:x1].mean(),g[y1+1:y1+3,x0:x1].mean(),y1-y0)[:,None]
t[398:431,455:625]=np.linspace(.42,.30,33)[:,None] # camión de servicio
w=330;h=round(im.height*w/im.width);T=Image.fromarray((np.clip(t*.55+.02,0,1)*255).astype('uint8')).resize((w,h),3).transpose(0).rotate(4,3);M=m.filter(ImageFilter.GaussianBlur(.8)).resize((w,h),3).transpose(0).rotate(4,3) # morro a la izquierda: la luz queda detrás, la tripulación no vio nada
x,y=250,205;R=Image.fromarray((np.clip(r,0,1)*255).astype('uint8'));R.paste(T,(x,y),M);r=np.asarray(R,float)/255
for fx,fy,k,e in((x+w-318,y+152,1,15),(x+w-172,y+146,.8,10)):
    d=np.hypot(X-fx,Y-fy);r=r+(1-r)*k*np.clip(1.3*np.exp(-(d/(e*.45))**2)+.4*np.exp(-d/(e*1.5)),0,1)
Image.fromarray((np.clip(r,0,1)*255).astype('uint8')).save(C+'c_tivat.png')
