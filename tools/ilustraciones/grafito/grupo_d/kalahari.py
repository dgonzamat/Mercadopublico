from ut import *
from objetos import pinta,elip,cono,rx,rz,toro
W,H=1200,820;A=lee('kal',W,H);y,x=np.mgrid[0:H,0:W];A=.30+.62*A
M=np.asarray(Image.open('/tmp/w/b/mir.jpg').convert('L').resize((1500,999),Image.LANCZOS),float)/255
bg=nd.gaussian_filter(M[:30].mean(0),60)[None];yy,xx=np.mgrid[0:999,0:1500]
m=(abs(nd.gaussian_filter(M,1)-M[60:120].mean())>.045)&(yy<800)&(yy>200);m=nd.binary_closing(m,iterations=9);m=nd.binary_fill_holes(m);lb,n=nd.label(m);m=lb==1+np.argmax(nd.sum(m,lb,range(1,n+1)));m=nd.binary_opening(m,iterations=2)
ys,xs=np.nonzero(m);c=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));Mc,mm=M[c],nd.gaussian_filter(m[c].astype(float),1.5)
D=nd.gaussian_filter(Mc,14);z=(slice(int(.60*Mc.shape[0]),int(.76*Mc.shape[0])),slice(int(.76*Mc.shape[1]),int(.86*Mc.shape[1])));Mc=Mc.copy();Mc[z]=D[z]
som=lambda a,cx,cy,w,g:pon_(a,np.zeros_like(Mc),nd.gaussian_filter(mm,8)*.35,cx,cy,w,0,g)
A=som(A,1010,735,150,-6);A=som(A,700,770,95,-6)
# disco alcanzado, con humo; el rayo sale del caza guía
def f(p):return np.minimum(elip(p,(1,.40,1)),toro(p*np.array([1,1.6,1]),.98,.03))
def col(P):an=np.arctan2(P[...,0],-P[...,2]);return np.where((abs(P[...,1]-.13)<.055)&(abs(((an*9/np.pi)%1)-.5)<.17),.12,1.)      # portillas junto al borde, como en el croquis
C,K=pinta(f,380,1.12,rx(-20)@rz(-13),amb=.26,dif=.46,bri=.5,color=col)
X,Y=255,560
r=np.random.default_rng(4);hu=np.zeros((H,W))
for i in range(90):
    t=i/90;hu=np.maximum(hu,np.clip(1.15-np.hypot(x-(X+70+t*560+r.normal(0,10+20*t)),y-(Y-40-t*255+r.normal(0,8+26*t)))/(20+62*t),0,1)*(1-.8*t))
hu=nd.gaussian_filter(hu,6)*(.55+.9*fbm(H,W,90,1,5));A=A*(1-np.clip(hu*1.25,0,.9))+.12*np.clip(hu,0,.8)
A=pon_(A,C,K,X,Y,380)
for w,cx,cy,g in((690,800,300,11),(330,1035,560-420,10)):A=pon_(A,Mc,mm,cx,cy,w,0,g,lambda c:np.clip((c-.12)*1.12,0,1))
a,b=(492,398),(X+42,Y-52);dx,dy=b[0]-a[0],b[1]-a[1];L=np.hypot(dx,dy);u=((x-a[0])*dx+(y-a[1])*dy)/L;n=abs(-(x-a[0])*dy+(y-a[1])*dx)/L;k=(u>0)&(u<L)
A=A+(1-A)*np.exp(-(n/7)**2)*k*.7;A=np.where(k&(n<1.6),1.02,A);A=halo(A,*b,46,.9,.10);guarda(A,'kalahari')
