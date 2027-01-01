"""Foto de referencia -> dibujo a grafito: tono por capas y trazos que siguen la estructura de la imagen."""
import numpy as np,sys
from PIL import Image,ImageDraw
from scipy import ndimage as nd
src,out=sys.argv[1:3]; im=Image.open(src).convert('L')
w=1920;h=round(w*im.height/im.width);w0=np.asarray(im.resize((w,h),Image.LANCZOS),float)/255
if len(sys.argv)>3: # borra camión y autos: rellena con la franja vecina
    for x0,y0,x1,y1,dx in eval(sys.argv[3]): w0[y0:y1,x0:x1]=w0[y0:y1,x0+dx:x1+dx]
rng=np.random.default_rng(3)
import os;lo,hi=np.percentile(w0,(1,98));hi=float(os.environ.get('HI',hi));lo=float(os.environ.get('LO',lo));   # HI fijo en las noches: no se aclaran
L=np.clip((w0-lo)/(hi-lo),0,1)
base=nd.gaussian_filter(L,1.2);loc=nd.gaussian_filter(L,28);L=np.clip(base+.38*(base-loc),0,1)
import os;so=float(os.environ.get('SOMBRA',.0))   # aclara sombras y conserva el detalle dentro de ellas
if so:
    B=nd.gaussian_filter(L,22);dt=L-B;L=np.clip(B+so*(1-B)**2+dt*(1+2.2*so*4*(1-B)**2),0,1)
T=np.clip(1-L,0,1)**1.25
yy,xx=np.mgrid[0:h,0:w].astype(float)
def ruido(s,k):r=np.random.default_rng(k).standard_normal((h//s+3,w//s+3));return nd.zoom(r,s,order=3)[:h,:w]
rr=np.sqrt(((xx-w*.5)/(w*.56))**2+((yy-h*.55)/(h*.6))**2)+.03*ruido(110,1);fade=np.clip((1.05-rr)/.38,0,1);T*=fade
g=nd.gaussian_filter(L,1.6);gx,gy=nd.sobel(g,1),nd.sobel(g,0);S=lambda a:nd.gaussian_filter(a,5)
a,b,c=S(gx*gx),S(gy*gy),S(gx*gy);th=.5*np.arctan2(2*c,a-b)+np.pi/2;coh=np.sqrt((a-b)**2+4*c*c)/(a+b+1e-4)*np.clip((a+b)*60,0,1)
t0=np.deg2rad(-48);d=np.angle(np.exp(2j*(th-t0)))/2;ang=t0+d*np.clip(coh*1.5,0,1)
D=np.zeros((h,w))
def tr(N,lar,al,um,rot,an,k):
    global D
    r=np.random.default_rng(k);x=r.uniform(0,w-1,N);y=r.uniform(0,h-1,N);t=T[y.astype(int),x.astype(int)];ok=t>um+r.uniform(0,.6,N);x,y,t=x[ok],y[ok],t[ok];n=len(x)
    P=[(x,y)];v=np.ones(n,bool);vida=r.uniform(.4,1,n)*lar;fin=np.zeros(n,int);cu=r.normal(0,.01,n);q=0
    for s in range(int(lar/4)):
        q=q+cu;A=ang[y.astype(int),x.astype(int)]+rot+q;X=np.clip(x+4*np.cos(A),0,w-1);Y=np.clip(y+4*np.sin(A),0,h-1)
        v=v&(abs(T[Y.astype(int),X.astype(int)]-t)<.16)&(s*4<vida);x=np.where(v,X,x);y=np.where(v,Y,y);fin+=v;P.append((x,y))
    PX=np.stack([p[0] for p in P],1);PY=np.stack([p[1] for p in P],1);G=r.integers(0,8,n)
    for b in range(8):
        i_=Image.new('L',(w,h));dr=ImageDraw.Draw(i_)
        for j in np.nonzero((G==b)&(fin>1))[0]:dr.line(list(zip(PX[j,:fin[j]+1],PY[j,:fin[j]+1])),fill=230,width=an)
        D+=(1-D)*al*r.uniform(.6,1)*np.asarray(i_)/255
tr(60000,70,.2,.06,0,2,1);tr(60000,46,.24,.2,.4,1,2);tr(60000,36,.3,.38,-.35,2,3);tr(50000,24,.34,.55,.2,1,4)
det=nd.gaussian_filter(L,1)-nd.gaussian_filter(L,3.2);lin=np.clip(-det*5.5-.06,0,.9)*np.clip(fade*1.6,0,1)
D=1-(1-np.clip(.5*nd.gaussian_filter(T,1.3)+.75*D*np.clip(.3+T*1.1,0,1),0,1))*(1-.85*lin)
gr=nd.gaussian_filter(rng.standard_normal((h,w)),.9);gr/=gr.std();D=np.clip(D*(1+.15*gr),0,.94)
pa=np.array([.957,.95,.93]);ti=np.array([.12,.12,.135]);I=pa*(1-D[...,None])+ti*D[...,None]
Image.fromarray((np.clip(I,0,1)*255).astype(np.uint8)).resize((1200,round(1200*h/w)),Image.LANCZOS).save(out,quality=90)
