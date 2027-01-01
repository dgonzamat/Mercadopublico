import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as N
W,H=1600,1000;rng=np.random.default_rng(5)
# China: vista desde el aire sobre las montañas de Huailai, de noche
a=Image.open('h2.jpg').convert('L');hz=round(70*W/960)   # horizonte de la foto (px 70)
g=np.asarray(a.resize((W,round(657*W/960)),3),float)/255
top=520;L=np.zeros((H,W));yy,xx=np.mgrid[:H,:W].astype(float)
sky=.16+.16*np.clip(yy/top,0,1)**2
terr=g[hz:hz+H-top];terr=np.pad(terr,((0,max(0,H-top-len(terr))),(0,0)),mode='edge')
tt=(terr-terr.min())/np.ptp(terr);d=np.linspace(0,1,len(tt))[:,None]
loc=tt-N.gaussian_filter(tt,40);tv=.25+.95*loc+.06*(1-d)
L=sky.copy();L[top:]=np.clip(tv,0.02,.75)
ridge=top-18*np.exp(-((np.arange(W)-420)/170.)**2)-10*np.exp(-((np.arange(W)-900)/260.)**2)+3*N.gaussian_filter1d(rng.standard_normal(W),14)*3
m=(yy>=ridge)&(yy<top);L[m]=.2
# estrellas
st=np.zeros((H,W));st[rng.integers(0,top-40,150),rng.integers(0,W,150)]=rng.uniform(.3,1,150);L=L+N.gaussian_filter(st,1.3)*5*(yy<ridge)
# media esfera lechosa con hilo oscuro en espiral
cx,cy,R=980.,top+10.,395.;r=np.hypot(xx-cx,(yy-cy)*1.04)/R;dome=(yy<ridge)
def ru(z,k):q=np.random.default_rng(k).standard_normal((H//z+3,W//z+3));return N.zoom(q,z,order=3)[:H,:W]
r=r+.012*ru(90,1)+.006*ru(35,2);body=np.clip(.5+.42*np.sqrt(np.clip(1-r*r,0,1)),0,1);edge=1/(1+np.exp((r-1)*26))
body*=1-.42*np.exp(-np.clip(ridge-yy,0,999)/70.)          # el borde de abajo se pierde
th=np.arctan2(yy-cy,xx-cx)+.10*ru(120,3);f=(r*2.35+.03*ru(60,4))-th/(2*np.pi);w_=(.035+.025*np.clip(ru(70,5),-1,1.5));q=np.abs(f-np.round(f));sp=np.exp(-(q/w_)**2)*np.clip((r-.2)/.12,0,1)*np.clip((.97-r)/.1,0,1)*np.clip(.75+.3*ru(80,6),.15,1)
v=np.clip(body-.5*sp+.05*ru(60,7)+.03*ru(22,8),0,1)
halo=.28*np.exp(-np.clip(r-1,0,9)/.16)
L=np.where(dome,L*(1-edge)+v*edge+halo*(1-edge),L)
L[top:]+=(.34*np.exp(-((xx-cx)/430)**2)*np.exp(-(yy-top)/130))[top:]
im=Image.fromarray((np.clip(L,0,1)*255).astype('uint8'))
# dos cazas pequeños vistos desde atrás y arriba
def jet(x,y,s,rot):
    k=6;q=Image.new('L',(260*k,200*k),0);z=ImageDraw.Draw(q);sh=Image.new('L',q.size,0);zs=ImageDraw.Draw(sh);P=lambda p:[((130+u)*k,(100+w)*k) for u,w in p]
    z.polygon(P([(-9,-70),(9,-70),(12,-20),(95,42),(95,56),(13,30),(12,58),(44,78),(44,88),(10,80),(-10,80),(-44,88),(-44,78),(-12,58),(-13,30),(-95,56),(-95,42),(-12,-20)]),fill=255)
    zs.polygon(P([(0,-70),(9,-70),(12,-20),(95,42),(95,56),(13,30),(12,80),(0,80)]),fill=90);zs.ellipse([(124)*k,40*k,136*k,66*k],fill=150);zs.line(P([(0,30),(0,84)]),fill=200,width=3*k)
    q=q.rotate(rot,3).resize((round(260*s),round(200*s*.62)),3);sh=sh.rotate(rot,3).resize(q.size,3)
    c=np.full((q.height,q.width),58.)+np.asarray(sh,float)*.55
    im.paste(Image.fromarray(np.clip(c,0,255).astype('uint8')),(x,y),q)
im.save('china.png')
# Mongolia: tanque (foto NASA de Texas 1997) sobre la estepa
b=np.asarray(Image.open('m4.jpg').convert('L').crop((0,80,960,680)).resize((W,H),3),float)/255
t=Image.open('t.jpg').convert('L')
pol=[(68,150),(130,128),(168,118),(215,150),(270,178),(380,168),(520,170),(640,188),(700,180),(765,178),(805,205),(870,250),(925,330),(944,430),(945,500),(930,590),(880,650),(780,700),(640,712),(560,712),(510,730),(470,728),(425,690),(330,640),(200,570),(110,505),(72,430),(52,300),(52,210)]
M=Image.new('L',t.size,0);ImageDraw.Draw(M).polygon(pol,fill=255);M=M.filter(ImageFilter.GaussianBlur(2))
s=.86;tw,thh=round(960*s),round(779*s);t2=t.resize((tw,thh),3);M2=M.resize((tw,thh),3);X,Y=560,330
im2=Image.fromarray((b*255).astype('uint8'))
som=Image.new('L',(W,H),0);ImageDraw.Draw(som).polygon([(X+70,Y+430),(X+420,Y+640),(X+760,Y+610),(X+850,Y+520),(X+700,Y+560),(X+300,Y+520)],fill=255);som=som.filter(ImageFilter.GaussianBlur(20))
ar=np.asarray(im2,float)*(1-.9*np.asarray(som,float)/255);im2=Image.fromarray(ar.astype('uint8'))
im2.paste(t2,(X,Y),M2)
ar=np.asarray(im2,float);hier=np.asarray(Image.open('m4.jpg').convert('L').crop((0,560,960,715)).resize((W,258),3),float)
im2.save('mong.png')
