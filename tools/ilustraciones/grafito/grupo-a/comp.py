import numpy as np,sys
sys.path.insert(0,'/tmp/ref/bl')
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
from objetos import sombra,base,tapa,elip,caps,pinta,pega,rx,ry,rz
W=1920;B='/tmp/ref/b/';O='/tmp/ref/out/'
R=np.random.default_rng(7)
def foto(n,x0=0,y0=0,x1=1,y1=1,w=W):
    im=Image.open(B+n+'.jpg').convert('L');a,b=im.size;im=im.crop((int(x0*a),int(y0*b),int(x1*a),int(y1*b)));return np.asarray(im.resize((w,round(w*im.height/im.width)),Image.LANCZOS),float).copy()/255
def corte(n,um=.5,sub='cut'):
    a=np.asarray(Image.open(f'/tmp/ref/{sub}/{n}.png').convert('RGBA'),float)/255;al=np.clip((a[...,3]-um+.25)/.5,0,1);lb,_=nd.label(al>.4);s=nd.sum(al,lb,range(1,_+1));k=nd.binary_dilation(lb==1+int(np.argmax(s)),iterations=3);al=al*k
    g=a[...,:3]@[.3,.59,.11];y,x=np.nonzero(al>.1);c=slice(y.min(),y.max()+1),slice(x.min(),x.max()+1);return g[c],al[c]
def escala(g,al,alto,flip=False,giro=0,est=1.):
    w=max(2,round(g.shape[1]*alto/g.shape[0]*est));f=lambda z:Image.fromarray(z.astype('f'))
    G,A=f(g*al),f(al)
    if flip:G,A=G.transpose(0),A.transpose(0)
    G,A=G.resize((w,round(alto)),3),A.resize((w,round(alto)),3)
    if giro:G,A=G.rotate(giro,3,True),A.rotate(giro,3,True)
    A=np.clip(np.asarray(A),0,1);return np.clip(np.asarray(G)/np.maximum(A,.02),0,1)*(A>0),A
def tono(g,al,lo,hi,gam=1.):
    v=g[al>.6];a,b=np.percentile(v,(2,98));return lo+(hi-lo)*np.clip((g-a)/(b-a),0,1.1)**gam
def pon_(G,g,al,x,pie,m=None,f=1):pega(G,g,al,x,pie-g.shape[0]/2,m,f)
def yx(G):return np.mgrid[0:G.shape[0],0:G.shape[1]].astype(float)
def nieb(sh,s,k):
    r=np.random.default_rng(k).standard_normal((sh[0]//s+4,sh[1]//s+4));n=nd.zoom(r,s,order=3)[:sh[0],:sh[1]];return n/n.std()
def guarda(G,n):
    Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(O+n+'.png')

def sombra2(G,al,X,P,k=.20,f=.6,bl=7,sk=.0,dy=0):
    """sombra proyectada: la propia silueta aplastada sobre el suelo, unida a los pies"""
    H,V=al.shape;h2=max(4,int(H*k));a=np.asarray(Image.fromarray(al.astype('f')).resize((V,h2),2));S=np.zeros_like(G)
    m=np.zeros((h2,V+int(abs(sk)*h2)+2))
    for r in range(h2):o=int(sk*(h2-r)) if sk>=0 else int(abs(sk)*r);m[r,o:o+V]=a[r]
    y0,x0=int(P-h2+dy),int(X-V/2);A,B,C,D=max(0,y0),min(G.shape[0],y0+h2),max(0,x0),min(G.shape[1],x0+m.shape[1]);S[A:B,C:D]=m[A-y0:B-y0,C-x0:D-x0];G*=1-f*nd.gaussian_filter(S,bl)
