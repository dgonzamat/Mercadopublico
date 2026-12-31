import os
# recreación propia: castillo (foto libre) + disco lenticular calculado, con el signo en la panza
import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
b=Image.open(os.environ.get('BASES','bases')+'/castillo.jpg').convert('L');w=1920;b=b.resize((w,round(w*b.height/b.width)),Image.LANCZOS)
G=np.asarray(b,float)/255;h=G.shape[0];S=3
G=G.copy();ya,yb,xa,xb=918,1240,122,182   # quita el cartel actual del museo
t_=np.linspace(0,1,yb-ya)[:,None];fil=(1-t_)*G[ya-8:ya,xa:xb].mean(0)+t_*G[yb:yb+8,xa:xb].mean(0)
G[ya:yb,xa:xb]=fil+nd.gaussian_filter(np.random.default_rng(1).standard_normal(fil.shape),1)*.02
cx,cy,Rp=1190,235,235
n=int(Rp*1.15);yy,xx=np.mgrid[-n*S:n*S,-n*S:n*S]/(Rp*S);yy=-yy
# base del disco: eje (normal de la panza) inclinado hacia la cámara y ladeado
e=np.radians(33);r=np.radians(-13)
N=np.array([np.sin(r)*np.cos(e)*-1,-np.cos(r)*np.cos(e),-np.sin(e)])  # panza abajo y hacia la cámara (-z)
U=np.cross([0,0,1.],N);U/=np.linalg.norm(U);V=np.cross(N,U)
o=np.stack([xx,yy,np.full_like(xx,-5)],-1);d=np.array([0,0,1.])
def disco(A,B,off):   # elipsoide de radio A y semieje B a lo largo de N
    M=np.stack([U/A,V/A,N/B]);oo=(o-off*N)@M.T;dd=M@d
    aa=dd@dd;bb=oo@dd;cc=(oo**2).sum(-1)-1;q=bb*bb-aa*cc
    t=np.where(q>0,(-bb-np.sqrt(np.maximum(q,0)))/aa,1e9)
    p=o+t[...,None]*d;loc=(p-off*N)@M.T;nn=loc@M;nn/=np.linalg.norm(nn,axis=-1,keepdims=True)+1e-9
    return t,p,nn
t1,p1,n1=disco(1,.22,0);t2,p2,n2=disco(.46,.30,-.10)   # cuerpo y cúpula superior
t=np.minimum(t1,t2);m=t<1e8;nn=np.where((t1<=t2)[...,None],n1,n2);p=np.where((t1<=t2)[...,None],p1,p2)
L=np.array([-.55,.72,-.42]);L/=np.linalg.norm(L)
dif=np.clip(nn@L,0,1);am=.56+.16*nn[...,1];am+=.12*np.clip(-nn[...,1],0,1)   # rebote del suelo claro
H=L+np.array([0,0,-1.]);H/=np.linalg.norm(H);sp=np.clip(nn@H,0,1)**26
c=am+.30*dif+.28*sp
u=p@U;v=p@V;rad=np.hypot(u,v)
c-=.10*np.exp(-((rad-.80)/.012)**2)*(t1<=t2)      # junta del borde
# signo: dos paréntesis opuestos, barra horizontal y barra vertical
k=.30;X=u/k;Y=v/k;belly=(p@N>0)&(t1<=t2)
par=lambda s:(abs(X-s*(.52+.30*Y**2))<.12)&(abs(Y)<1)
sg=par(1)|par(-1)|((abs(Y)<.11)&(abs(X)<.62))|((abs(X)<.11)&(abs(Y)<.95))
c=np.where(sg&belly,.09,c)
sz=(2*n,2*n)
C=np.asarray(Image.fromarray(np.where(m,c,0).astype('f')).resize(sz,Image.BOX));A=np.asarray(Image.fromarray(m.astype('f')).resize(sz,Image.BOX))
FC=np.zeros_like(G);FA=np.zeros_like(G);y0=cy-n;ys=max(0,y0);x0=cx-n
FC[ys:cy+n,x0:x0+2*n]=C[ys-y0:];FA[ys:cy+n,x0:x0+2*n]=A[ys-y0:]
FC=nd.gaussian_filter(FC,1.3);FA=nd.gaussian_filter(FA,1.3)
I=G*(1-FA)+FC*FA
Image.fromarray((I.clip(0,1)*255).astype('uint8')).save('vald-comp.png')
