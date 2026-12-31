"""Objetos en volumen (campos de distancia) para montar sobre una foto libre del lugar."""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
def rx(a):c,s=np.cos(np.radians(a)),np.sin(np.radians(a));return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def rz(a):c,s=np.cos(np.radians(a)),np.sin(np.radians(a));return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def ry(a):c,s=np.cos(np.radians(a)),np.sin(np.radians(a));return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def elip(p,r,c=(0,0,0)):
    q=(p-np.array(c))/np.array(r);k=np.linalg.norm(q,axis=-1);g=np.linalg.norm(q/np.array(r),axis=-1);return k*(k-1)/(g+1e-6)
def caps(p,a,b,r):
    a,b=np.array(a,float),np.array(b,float);h=np.clip(((p-a)@(b-a))/((b-a)@(b-a)),0,1);return np.linalg.norm(p-a-h[...,None]*(b-a),axis=-1)-r
def cono(p,y0,r0,y1,r1):   # tronco de cono vertical
    t=np.clip((p[...,1]-y0)/(y1-y0),0,1);r=r0+(r1-r0)*t;d=np.hypot(p[...,0],p[...,2])-r
    k=np.cos(np.arctan2(abs(r1-r0),abs(y1-y0)));return np.maximum(d*k,np.maximum(p[...,1]-max(y0,y1),min(y0,y1)-p[...,1]))
def toro(p,R,r,y=0):return np.hypot(np.hypot(p[...,0],p[...,2])-R,p[...,1]-y)-r
def pinta(sdf,ancho,ext=1.25,rot=np.eye(3),L=(-.5,.75,-.45),amb=.42,dif=.45,bri=.3,rebote=.1,color=None):
    """Devuelve (tono, alfa) de ancho x ancho px; el objeto cabe en [-ext,ext]."""
    n=min(ancho*2,900);y,x=np.mgrid[0:n,0:n];x=(x+.5)/n*2*ext-ext;y=ext-(y+.5)/n*2*ext
    o=np.stack([x,y,np.full_like(x,-3*ext)],-1)@rot;d=np.array([0,0,1.])@rot;t=np.zeros((n,n));vivo=np.ones((n,n),bool)
    for _ in range(70):
        s=sdf(o[vivo]+t[vivo][:,None]*d);t[vivo]+=s*.9;m=np.zeros_like(vivo);m[vivo]=(np.abs(s)>.0015)&(t[vivo]<6*ext);vivo=m
        if not vivo.any():break
    P=o+t[...,None]*d;hit=(t<6*ext)&~vivo;e=.004
    N=np.stack([sdf(P+e*np.eye(3)[i])-sdf(P-e*np.eye(3)[i]) for i in range(3)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9;V=N@rot.T
    l=np.array(L);l=l/np.linalg.norm(l);h=l+np.array([0,0,-1.]);h/=np.linalg.norm(h)
    c=amb+.12*V[...,1]+rebote*np.clip(-V[...,1],0,1)+dif*np.clip(V@l,0,1)+bri*np.clip(V@h,0,1)**24
    if color:c=c*color(P)
    a=hit.astype('f');f=lambda z:np.asarray(Image.fromarray(z.astype('f')).resize((ancho,ancho),Image.BOX));A=f(a);return f(c*a)/(A+1e-6)*(A>0),A
def pega(G,C,A,cx,cy,mascara=None,fuerza=1):
    h,w=G.shape;n,m=A.shape;x0,y0=int(cx-m/2),int(cy-n/2);a,b,c,d=max(0,y0),min(h,y0+n),max(0,x0),min(w,x0+m)
    if a>=b or c>=d:return
    al=A[a-y0:b-y0,c-x0:d-x0]*fuerza
    if mascara is not None:al=al*mascara[a:b,c:d]
    G[a:b,c:d]=G[a:b,c:d]*(1-al)+C[a-y0:b-y0,c-x0:d-x0]*al
def sombra(G,cx,cy,rx_,ry_,f=.5,bl=14):
    y,x=np.mgrid[0:G.shape[0],0:G.shape[1]];m=(((x-cx)/rx_)**2+((y-cy)/ry_)**2<1).astype(float);G*=1-f*nd.gaussian_filter(m,bl)
def base(f,w=1920,cielo=0):
    im=Image.open(f).convert('L');G=np.asarray(im.resize((w,round(w*im.height/im.width)),Image.LANCZOS),float).copy()/255
    if cielo:
        fila=nd.gaussian_filter1d(G[6:30].mean(0),60);G=np.concatenate([np.tile(fila,(cielo,1)),G]);z=G[cielo-30:cielo+30];z[:]=nd.gaussian_filter(z,(9,3))
    return G
def tapa(G,x0,y0,x1,y1):   # rellena con degradado entre los bordes izquierdo y derecho
    a,b=G[y0:y1,x0-14:x0-4].mean(1),G[y0:y1,x1+4:x1+14].mean(1);t=np.linspace(0,1,x1-x0);G[y0:y1,x0:x1]=nd.gaussian_filter1d(a,6)[:,None]*(1-t)+nd.gaussian_filter1d(b,6)[:,None]*t
def suma(a,b,k=.06):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)   # unión suave
def figura(G,png,x,pie,alto,giro=0,tono=1.,suelo=1,mascara=None):
    """Pega una figura humana de Blender (figuras/*.png) con los pies en (x,pie) y `alto` px de cuerpo entero."""
    im=Image.open(png).convert('RGBA');im=im.crop(im.getchannel('A').getbbox())
    if giro:im=im.transpose(Image.FLIP_LEFT_RIGHT)
    im=im.resize((max(2,round(im.width*alto/im.height)),round(alto)),Image.LANCZOS);a=np.asarray(im,float)/255
    if suelo:sombra(G,x+alto*.10,pie-2,alto*.26,alto*.035,.55*suelo,max(2,alto*.02))
    pega(G,np.clip((a[...,:3]@[.3,.59,.11])*tono,0,1),a[...,3],x,pie-alto/2,mascara)
