"""Compone las cinco escenas de la tanda 38 sobre fotos libres (o cielo propio) antes de pasar a grafito."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
R='/tmp/t38/rec/';rng=np.random.default_rng(7);W=1200
def foto(f):
    a=np.asarray(Image.open(R+f).convert('L'),float)/255;return nd.zoom(a,W/a.shape[1],order=3).clip(0,1)
def capa(f,h):
    a=np.asarray(Image.open(f).convert('RGBA').resize((W,h),Image.LANCZOS),float)/255;return a[...,:3]@[.3,.59,.11],a[...,3]
def S(a,f):Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(f)
p=sys.argv[1] if len(sys.argv)>1 else ''
def mar(f,foto_,hz,sal,k=1):
    """Mar del render con el cielo y la costa de la foto sobre su horizonte (hz = fila del horizonte en la foto)."""
    h=800;g,al=capa(p+f,h);top=int(np.argmax(al[:,W//2]>.5))+4;F=foto(foto_)*k;c=g.copy()
    sky=F[max(0,hz-top):hz]
    if len(sky)<top:sky=nd.zoom(F[:hz],(top/hz,1),order=1)[:top]
    m=np.zeros((h,W));m[:top]=1;c=np.where(m>0,0,g*al);c[:top]=sky[:top]*(1-al[:top]*0);sil=(np.arange(h)[:,None]<top)&(al>.5)&(np.arange(h)[:,None]<top-8);c=np.where(sil,g,c);S(c,sal)
mar('bv.png','solomon.jpg',int(327*1.25),'c_bv.png')
# Segond: se quita la palmera de la esquina copiando cielo vecino
F=foto('segond.jpg');h0=F.shape[0];hz=int(287/540*h0)
G=F.copy();cielo=np.median(F[:int(hz*.9),:500],axis=1);G[:int(hz*.9)]=cielo[:,None]+.01*nd.gaussian_filter(rng.standard_normal((int(hz*.9),W)),6)
t=int(hz*.86);G[t:hz]=F[t:hz];x1=int(W*.865);n=W-x1;G[t:hz,x1:]=F[t:hz,x1-n:x1][:,::-1];Image.fromarray((G*255).astype('uint8')).save(R+'segond2.png')
mar('sg.png','segond2.png',hz,'c_sg.png')
# Funafuti: la foto de la playa pasa a noche; el resplandor sube desde el horizonte
F=foto('funa2.jpg');h=F.shape[0];y,x=np.mgrid[0:h,0:W];hz=int(h*.645);cx=330
d=np.hypot((x-cx)/1.35,(y-hz));gl=np.exp(-(d/330)**1.3);nuc=np.exp(-(d/95)**2)
tex=nd.gaussian_filter(F,1);nub=(tex-nd.gaussian_filter(tex,40))
sky=.10+.70*gl+.35*nuc+nub*(.35+1.3*gl)
ang=np.arctan2(hz-y,(x-cx)/1.35);ray=nd.gaussian_filter1d(rng.standard_normal(720),9);ray/=ray.std();sky+=.035*gl*ray[((ang%np.pi)/np.pi*719).astype(int)]
land=F*(.16+.62*gl*np.where(y>hz,.95,1));sea=nd.gaussian_filter(((y>hz)&(nd.gaussian_filter(F,5)<.60)&(x<W*.62)&(x<W*.62-(y-hz)*2.1)).astype(float),7);land=land*(1-sea)+sea*(.10+F*.40+.50*gl*np.exp(-((x-cx)/260)**2))
# máscara de cielo: por encima del horizonte y sin palmeras
pal=nd.gaussian_filter((((x>620)&(F<.20))|(x>1080)&(y>h*.28)).astype(float),1.2);M=(y<hz-6)*(1-np.clip(pal*1.3,0,1));c=sky*M+np.minimum(land,.9)*(1-M)
g,al=capa(p+'fu.png',h);c=c*(1-al)+np.clip(g*.38+.02,0,1)*al
# pájaros espantados
from PIL import ImageDraw
k=Image.new('L',(W*2,h*2));D=ImageDraw.Draw(k)
for i in range(17):
    a=rng.uniform(430,700);b=rng.uniform(150,400);s=rng.uniform(9,19);r=rng.uniform(-.4,.4);q=rng.uniform(.25,.8)
    for sg in(-1,1):
        P=[(a,b),(a+sg*s*.5,b-s*q+sg*r*s*.3),(a+sg*s,b-s*q*.55+sg*r*s*.6)];D.line([(2*u,2*v) for u,v in P],255,5,joint='curve')
    D.ellipse([2*a-6,2*b-4,2*a+6,2*b+7],255)
k=np.asarray(k.resize((W,h)),float)/255;c=c*(1-k)+.05*k;S(c[:int(h*.935)],'c_fu.png')
# Mondulkiri: cielo nocturno y cinco aparatos con luz roja y blanca
h=820;y,x=np.mgrid[0:h,0:W]
try:
    g,al=capa(p+'mo.png',h);n=sum(nd.gaussian_filter(rng.standard_normal((h,W)),(s*.5,s*1.4))*s*k for s,k in((90,1),(40,.5),(18,.25)));n/=n.std()
    sky=.30+.16*(y/h)+.035*n;st=np.zeros((h,W))
    for i in range(70):st[int(rng.random()*300),int(rng.random()*W)]=rng.random()
    sky+=nd.gaussian_filter(st,.9)*2.0
    for a,b,s in((430,150,1),(590,95,.9),(730,175,1.05),(880,120,.85),(700,265,.8)):
        for dx,e in((-7,1.1),(8,.75)):r=np.hypot(x-a-dx*s,y-b-dx*.25);sky+=e*np.exp(-(r/(4.2*s))**2)+.16*np.exp(-(r/(20*s))**2)
    yy=y/h;c=sky*(1-al)+np.where(yy>.68,g*.95,g)*al;S(c,'c_mo.png')
except FileNotFoundError:print('sin mo')
