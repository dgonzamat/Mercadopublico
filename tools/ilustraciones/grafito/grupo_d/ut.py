"""Utilidades de tono: nubes, rayos, luces y recortes."""
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
def lee(foto,w=1200,h=800,caja=(0,0,1,1),espejo=0):
    im=Image.open('/tmp/w/b/'+foto+'.jpg').convert('L');W,H=im.size;im=im.crop([round(v) for v in(caja[0]*W,caja[1]*H,caja[2]*W,caja[3]*H)])
    if espejo:im=im.transpose(Image.FLIP_LEFT_RIGHT)
    return np.asarray(im.resize((w,h),Image.LANCZOS),float)/255
def fbm(h,w,esc=300,ax=1.,sem=0,n=6):
    r=np.random.default_rng(sem);S=np.zeros((h,w));a=1.
    for i in range(n):
        s=max(2,esc/2**i);g=r.standard_normal((int(h/s*ax)+4,int(w/s)+4));z=nd.map_coordinates(g,np.meshgrid(np.arange(h)/s*ax+1,np.arange(w)/s+1,indexing='ij'),order=3);S+=a*z;a*=.55
    S-=S.min();return S/S.max()
def halo(A,x,y,r,k=1.,nucleo=.25):
    Y,X=np.mgrid[0:A.shape[0],0:A.shape[1]];d=np.hypot(X-x,Y-y)/r;m=np.clip(np.exp(-(d*1.6)**1.1)*.8*k+np.clip((nucleo-d)*r/2+.5,0,1),0,1);return A+(1.02-A)*m
def rayo(A,x0,y0,x1,y1,sem=0,g=4,ramas=5):
    r=np.random.default_rng(sem);im=Image.new('L',(A.shape[1],A.shape[0]),0);d=ImageDraw.Draw(im)
    def t(a,b,dsp,g,ram):
        P=[np.array(a,float),np.array(b,float)]
        while dsp>2:
            Q=[P[0]]
            for p,q in zip(P,P[1:]):n=np.array([-(q-p)[1],(q-p)[0]]);n/=np.linalg.norm(n)+1e-6;Q+=[(p+q)/2+n*r.normal(0,dsp),q]
            P=Q;dsp*=.52
        d.line([tuple(p) for p in P],fill=255,width=max(1,int(g)))
        for _ in range(ram):i=r.integers(len(P)//6,len(P)*3//4);v=np.array(b,float)-a;L=r.uniform(.15,.35);t(P[i],P[i]+v*L+np.array([r.normal(0,.28)*np.linalg.norm(v),0]),dsp0*.4,g*.5,0)
    dsp0=np.hypot(x1-x0,y1-y0)*.07;t((x0,y0),(x1,y1),dsp0,g,ramas);m=np.asarray(im,float)/255
    gl=nd.gaussian_filter(m,18)*3+nd.gaussian_filter(m,5)*1.6;return A+(1.02-A)*np.clip(gl*.5+nd.gaussian_filter(m,.8)*1.3,0,1)
def pol(h,w,P,bl=1.2):k=Image.new('L',(w,h),0);ImageDraw.Draw(k).polygon([tuple(p) for p in P],fill=255);return nd.gaussian_filter(np.asarray(k,float)/255,bl)
def pon_(A,C,M,cx,cy,w,espejo=0,giro=0,f=lambda c:c):
    """Pega el recorte C con máscara M, de w px de ancho, centrado en (cx,cy)."""
    e=w/C.shape[1];t=(w,max(1,round(C.shape[0]*e)));c,m=[Image.fromarray((np.clip(q,0,1)*255).astype('uint8')) for q in(C,M)]
    if espejo:c,m=[q.transpose(Image.FLIP_LEFT_RIGHT) for q in(c,m)]
    c,m=[np.asarray(q.resize(t,Image.LANCZOS).rotate(giro,Image.BICUBIC,expand=True),float)/255 for q in(c,m)]
    y0,x0=int(cy-c.shape[0]/2),int(cx-c.shape[1]/2);H,W=A.shape;a,b,p,q=max(0,y0),min(H,y0+c.shape[0]),max(0,x0),min(W,x0+c.shape[1]);k=m[a-y0:b-y0,p-x0:q-x0]
    A[a:b,p:q]=A[a:b,p:q]*(1-k)+f(c[a-y0:b-y0,p-x0:q-x0])*k;return A
def guarda(A,s):Image.fromarray((np.clip(A,0,1)*255).astype('uint8')).save(s+'.png')
