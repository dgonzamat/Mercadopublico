"""León y eclipse: figuras de render sobre foto libre real. sobrefoto.py leon|eclipse"""
import sys,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as N
from numpy import interp
B='fotos/' # fotos de Commons: ov4g, tl8g;W,H=1200,860
def pon(r,im,h,x,y,g=1.,som=None):
    a=Image.open(im).convert('RGBA');a=a.crop(a.getbbox());a=a.resize((round(a.width*h/a.height),h),3);c=np.asarray(a,float)/255;l=c[...,:3].mean(2)*g
    L=Image.fromarray((np.clip(l,0,1)*255).astype('uint8'));r.paste(L,(x,y),a.getchannel('A'));return a.size
def leon():
    s=np.asarray(Image.open(B+'ov4g.jpg').convert('L').filter(ImageFilter.GaussianBlur(.8)),float)
    # la persona de la foto original se borra: se tapa con matorral de la misma foto
    m=np.zeros(s.shape);m[235:505,12:150]=1;m=N.gaussian_filter(m,7);d=np.roll(s,-130,1);d=d.copy();q=s.copy();q[:]=d;s=s*(1-m)+q*m
    s=np.asarray(Image.fromarray(s.astype('uint8')).resize((W,1137),3),float)[262:262+H]/255
    s=np.clip(s,0,1);y=np.linspace(0,1,H)[:,None];hz=0
    s=np.clip((s-.03)*1.15,0,1);cielo=N.gaussian_filter((s>.5).astype(float),2)*(y<.06);s=s*(1-cielo*.55)
    s=.05+.80*s
    r=Image.fromarray((np.clip(s,0,1)*255).astype('uint8'))
    r.save('leonb.png');pon(r,'leonf.png',900,75,95,.8);r.convert('RGB').save('leonq.png')
def eclipse():
    a=Image.open(B+'tl8g.jpg').convert('RGB');t=a.crop((398,126,464,157)).filter(ImageFilter.GaussianBlur(5));a.paste(t,(398,126)) # sin letreros
    c=np.asarray(a,float)/255;l=c.mean(2);sky=(c[...,2]>c[...,0]-.02)&(l>.42);lab,n=N.label(sky);sky=lab==lab[5,5]
    yy=np.arange(c.shape[0])[:,None];sky=N.binary_opening(sky|((yy<8)),iterations=1);sky=N.binary_fill_holes(sky)
    k=W/960;off=250;sky=sky*np.clip((352-yy)/60,0,1);S=Image.fromarray((sky*255).astype('uint8')).resize((W,796),3);C=Image.fromarray((l*255).astype('uint8')).resize((W,796),3)
    S2=np.ones((H,W));C2=np.zeros((H,W));S2[off:]=np.asarray(S,float)[:H-off]/255;C2[off:]=np.asarray(C,float)[:H-off]/255
    Y,X=np.mgrid[:H,:W];cx,cy,R=820,170,40;rr=np.hypot(X-cx,Y-cy);t=np.arctan2(Y-cy,X-cx)
    g=.17+.30*np.clip((Y-330)/260,0,1)**1.5  # penumbra: claro sólo en el horizonte
    cor=np.exp(-np.clip(rr-R,0,None)/(20+26*np.abs(np.cos(t+.4))**3))*(1+.18*np.sin(t*11+1)*np.sin(t*5));g=np.clip(g+.95*cor,0,1);g=np.where(rr<R,.02,g)
    ox,oy=560,215;q=((X-ox)/24)**2+((Y-oy)/19)**2;g=np.clip(g+.25*np.exp(-np.hypot(X-ox,Y-oy)/26),0,1);g=np.where((q<1)&(Y<oy+3),1,g);g=np.where((((X-ox)/25)**2+((Y-oy-4)/6)**2)<1,.03,g)
    f=S2*g+(1-S2)*(.03+.50*C2**1.25)
    r=Image.fromarray((np.clip(f,0,1)*255).astype('uint8'));pon(r,'eclipsef.png',820,110,430,.5);r.convert('RGB').save('eclipseq.png')
for n in sys.argv[1:]:globals()[n]()
