import numpy as np,sys
sys.path.insert(0,'.')
from PIL import Image
from scipy import ndimage as nd
b=Image.open('b/mk.jpg').convert('L');w=1920;b=b.resize((w,round(w*b.height/b.width)),3).crop((0,0,w,1330))
G=np.asarray(b,float)/255;h=G.shape[0]
# quita mástil y farolas modernas: interpolación horizontal
def quita(G,pts,an):
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        for y in range(max(0,min(y0,y1)),min(h,max(y0,y1))):
            x=int(x0+(x1-x0)*(y-y0)/(y1-y0+1e-6));a,c=max(0,x-an),min(w-1,x+an);t=np.linspace(0,1,c-a)
            G[y,a:c]=(1-t)*G[y,max(0,a-6):a+1].mean()+t*G[y,c:c+6].mean()
    return G
G=quita(G,[(276,140),(96,1330)],13)
G[136:172,262:470]=nd.gaussian_filter(G,20)[136:172,262:470]
# disco gris con cúpula, a la izquierda de la torre
S=3;cx,cy,R=245,330,165;n=int(R*1.3)
yy,xx=np.mgrid[-n*S:n*S,-n*S:n*S]/(R*S);yy=-yy;e=np.radians(14);r=np.radians(7)
N=np.array([np.sin(r)*np.cos(e),-np.cos(r)*np.cos(e),-np.sin(e)]);U=np.cross([0,0,1.],N);U/=np.linalg.norm(U);V=np.cross(N,U)
o=np.stack([xx,yy,np.full_like(xx,-5)],-1);d=np.array([0,0,1.])
def el(A,B,off):
    M=np.stack([U/A,V/A,N/B]);oo=(o-off*N)@M.T;dd=M@d;aa=dd@dd;bb=oo@dd;cc=(oo**2).sum(-1)-1;q=bb*bb-aa*cc
    t=np.where(q>0,(-bb-np.sqrt(np.maximum(q,0)))/aa,1e9);p=o+t[...,None]*d;nn=((p-off*N)@M.T)@M;nn/=np.linalg.norm(nn,axis=-1,keepdims=True)+1e-9;return t,nn
t1,n1=el(1,.17,0);t2,n2=el(.42,.36,-.08);m=np.minimum(t1,t2)<1e8;nn=np.where((t1<=t2)[...,None],n1,n2)
L=np.array([.5,.8,-.35]);L/=np.linalg.norm(L);c=.28+.45*np.clip(nn@L,0,1)+.1*nn[...,1]
H=L+np.array([0,0,-1.]);H/=np.linalg.norm(H);c+=.35*np.clip(nn@H,0,1)**30
C=np.asarray(Image.fromarray((np.where(m,c,0)).astype('f')).resize((2*n,2*n),Image.BOX));A=np.asarray(Image.fromarray(m.astype('f')).resize((2*n,2*n),Image.BOX))
F=np.zeros((h,w));Q=F.copy();y0,x0=cy-n,cx-n;s=max(0,x0);F[y0:y0+2*n,s:x0+2*n]=C[:,s-x0:];Q[y0:y0+2*n,s:x0+2*n]=A[:,s-x0:]
F=nd.gaussian_filter(F,2);Q=nd.gaussian_filter(Q,2);I=G*.93
Y,X=np.mgrid[:h,:w];
I=I*(1-Q)+F;lz=np.exp(-(((X-cx+8)/42.)**2+((Y-cy-44)/24.)**2));I=I+(1-I)*lz
Image.fromarray((I.clip(0,1)*255).astype('uint8')).save('mauren.png')
