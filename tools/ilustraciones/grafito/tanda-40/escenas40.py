"""Tanda 40: figura en render + foto libre del lugar. Uso: python3 escenas40.py <carpeta fotos> <carpeta figuras> <salida> [nombre…]
Después, lapiz.py (SOMBRA=.12 en las de noche) y publica.py. Fotos de base: las de fallbackUrl en cada ficha."""
import sys,os,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
B,F,O=sys.argv[1:4];W=1600
g=nd.gaussian_filter
def foto(n,caja=None):
    a=Image.open(f'{B}/{n}.jpg').convert('L')
    if caja:a=a.crop(caja)
    return np.asarray(a.resize((W,round(W*a.height/a.width)),3),float)/255
def fig(G,n,x,pie,alto,t=1.,o=0.,esp=False):
    a=Image.open(f'{F}/{n}.png').convert('RGBA');al=np.asarray(a.getchannel('A'));a=a.crop(Image.fromarray((al>200).astype('uint8')*255).getbbox())
    if esp:a=a.transpose(0)
    a=a.resize((round(a.width*alto/a.height),alto),3);c=np.asarray(a,float)/255;l=np.clip(c[...,:3].mean(2)*t+o,0,1);A=c[...,3]*(c[...,3]>.75)
    y0=pie-alto;y1=min(G.shape[0],pie);h=y1-y0;G[y0:y1,x:x+a.width]=G[y0:y1,x:x+a.width]*(1-A[:h])+l[:h]*A[:h]
def cielo(G,um,tope):
    l,_=nd.label(g(G,1.2)>um);m=(l==l[3,G.shape[1]//2]);m[tope:]=0;return g(nd.binary_closing(np.pad(m,6,mode='edge'),iterations=3)[6:-6,6:-6].astype(float),1)
def rej(G):return np.mgrid[:G.shape[0],:G.shape[1]].astype(float)
def sale(G,n):Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(f'{O}/{n}.png')
def gaza():
    G=foto('gaza',(0,80,960,646));y,x=rej(G);k=W/960
    X0,Y0=int(336*k),int((484-80)*k);G[Y0-12:Y0+112,X0:X0+58]=G[Y0-12:Y0+112,X0-66:X0-8]   # la persona de la foto no aparece
    s=np.clip((G-.05)/.06,0,1);s=g(s,.8);H=(530-80)*k;s*=np.clip((H-y)/8+.5,0,1)
    px,py=400,380;r=np.hypot(x-px,y-py)
    n=.20+.14*np.clip(y/H,0,1)**2+.07*np.exp(-r/120)+.45*np.exp(-r/12);n=np.where(r<9,1,n)
    st=np.exp(-((x-px)/(4+.04*np.clip(y-py,0,90)))**2)*(y>py)*np.exp(-np.clip(y-py,0,None)/42);n=np.clip(n+.5*st,0,1)
    G=n*s+(1-s)*(.05+.10*np.clip((y-H)/200,0,1)+.22*np.exp(-r/420))
    fig(G,'f_video',1110,935,450,.55,.05);fig(G,'filma',1330,942,470,.50,.05,True);sale(G,'gaza')
def vaticano():
    G=foto('tusc',(0,0,530,330));G=G*.92;h0=G.shape[0];m=cielo(G,.42,h0);m=np.maximum(m,nd.binary_closing(m>.5,iterations=12)*(rej(G)[0]<90))
    c=np.tile(np.linspace(.30,.44,360)[:,None],(1,W));G=G*(1-m)+(.44+.26*(rej(G)[0]/h0))*m;G=np.concatenate([c,G]);y,x=rej(G)
    G[490:560,330:410]=G[490:560,230:310]
    D=np.zeros(G.shape);cx,cy=1010,250;rng=np.random.default_rng(5)
    for e in range(4):
        a=np.radians(e*90+12)
        for i in range(10):
            d=16+i*23;r=np.hypot(x-(cx+d*np.cos(a)+rng.normal(0,1.5)),y-(cy+.72*d*np.sin(a)+rng.normal(0,1.5)));D=np.maximum(D,np.clip(8.5-r,0,1))
    G=G*(1-D)+D
    im=Image.new('L',(W,G.shape[0]));d=ImageDraw.Draw(im)
    for _ in range(26):
        a,b=rng.uniform(640,1560),rng.uniform(330,820);q=rng.uniform(0,6);L=rng.uniform(40,80);d.line([(a+6*np.sin(q+t/3.),b+t*L/20) for t in range(21)],fill=200,width=2)
    t=np.asarray(im,float)/255;G=G*(1-t)+t
    H=G.shape[0];G=np.concatenate([G[:H-60],np.zeros((90,W))+.55]);G[H-60:H-44]=.80;G[H-44:]=g(rng.normal(.50,.10,(G.shape[0]-H+44,W)),1)   # pretil de la terraza
    fig(G,'profe',900,G.shape[0]+150,560,1.,.04);fig(G,'agri',1130,G.shape[0]+150,520,.9);fig(G,'oper2',1290,G.shape[0]+150,530,.85,0,True);sale(G,'vaticano')
def sukhumi():
    G=foto('base-sukhumi',(160,60,960,640));y,x=rej(G);m=cielo(G,.30,520) if 0 else None
    a=Image.open(f'{B}/base-sukhumi.jpg').convert('RGB').crop((160,60,960,640)).resize((W,G.shape[0]),3);c=np.asarray(a,float)/255;az=(c[...,2]>c[...,0]+.02)|(c.mean(2)>.62)
    l,_=nd.label(az&(y<600));m=(l==l[5,W-60]);m=nd.binary_closing(np.pad(m,8,mode='edge'),iterations=4)[8:-8,8:-8];m=g(nd.binary_fill_holes(m).astype(float),1.2)
    px,py=1180,300;r=np.hypot((x-px),(y-py)*1.25);t=np.arctan2(y-py,x-px)
    nu=g(np.random.default_rng(2).standard_normal(G.shape),(10,46));nu/=nu.std()
    b=np.exp(-(np.hypot((x-px)/1.5,y-py)/44)**2)*(1+.22*np.clip(nu,-2,2));ra=np.random.default_rng(8);ray=sum(np.exp(-(np.angle(np.exp(1j*(t-q)))/.075)**2)*np.exp(-r/L) for q,L in zip(ra.uniform(-3.1,3.1,13),ra.uniform(28,62,13)))*(r>30)
    n=.15+.13*np.clip(y/560,0,1)+.05*np.clip(nu,-1,2)*np.exp(-r/500)+.50*b+.55*ray+.16*np.exp(-r/170)
    N=.04+.42*G**1.2;mar=np.exp(-((x-px)/110)**2)*(y>540)*(y<640);N+=.25*mar
    G=n*m+N*(1-m);fig(G,'f_video',560,1190,640,.58,.02);sale(G,'sukhumi')
def tskhinvali():
    G=foto('base-tskhinvali',(0,0,960,592))
    im=Image.fromarray((G*255).astype('uint8'));G=np.asarray(im,float)/255;y,x=rej(G)
    H=G.shape[0];hz=int(585*W/960)
    a=Image.open(f'{B}/base-tskhinvali.jpg').convert('RGB').crop((0,0,960,592)).resize((W,H),3);c=np.asarray(a,float)/255;az=(c[...,2]>c[...,0]+.06)&(c.mean(2)>.42)|(c.mean(2)>.86)&(y<520);m=g((az&(y<560)).astype(float),1)
    px,py=800,250
    n=.10+.10*np.clip(y/560,0,1)+.30*np.exp(-np.hypot(x-px,(y-py)*1.5)/170)
    haz=np.zeros(G.shape)
    for s in(-1,1):
        dx=(x-px)*np.cos(.0)-s*(y-py)*.42;an=12+.10*np.clip(y-py,0,None);haz+=np.exp(-(dx/an)**4)*(y>py)*(1-.55*np.clip((y-py)/750,0,1))
    N=.03+.34*G**1.3
    N[885:,1020:1130]=N[885:,900:1010];m[885:,1020:1130]=0   # señal de tránsito
    K=n*m+N*(1-m);K=K+.34*np.clip(haz,0,1)
    return G,K,haz,m,px,py
def tskhinvali_():
    G,K,haz,m,px,py=tskhinvali();y,x=rej(K);H=K.shape[0]
    # el cuadro termina sobre los techos de los autos de hoy
    e=((x-px)/46)**2+((y-py)/24)**2;K=np.where(e<1,.98,np.clip(K+.3*np.exp(-np.clip(e-1,0,None)/2.5),0,1));fig(K,'f_g0',330,H+210,560,.55,.02);fig(K,'f_g3',560,H+215,545,.42,.02);sale(K,'tskhinvali')
def tiraspol():
    G=foto('tir');y,x=rej(G);H=G.shape[0];m=(G>.33)&(y<(365/540)*H);l,_=nd.label(g(G,1.2)>.36);m=(l==l[5,300])&(y<.62*H);m=g(nd.binary_fill_holes(m).astype(float),1.2)
    k=W/960
    px,py=760,190
    n=.13+.24*np.clip(y/(.45*H),0,1)**2;r=np.hypot(x-px,y-py);n=n+.10*(g(G,3)-.6)
    for i,R in enumerate((70,100)):n=n+(.12-.05*i)*np.exp(-((r-R)/13)**2)       # pulso: se agranda y se encoge
    n=n+.22*np.exp(-r/120);d=np.sqrt(np.clip(1-(r/46)**2,0,1));n=np.where(r<46,.70+.24*d,n)
    K=n*m+(.04+.50*G)*(1-m);K=np.concatenate([K,np.zeros((150,W))]);H=K.shape[0]
    K[H-190:]=.13;K[H-190:H-172]=.42
    for X in range(20,W,74):K[H-172:,X:X+10]=.30                                         # baranda del balcón
    fig(K,'f_camara',330,H+230,760,.52,.03);sale(K,'tiraspol')
N=sys.argv[4:] or ['gaza','vaticano','sukhumi','tskhinvali_','tiraspol']
for n in N:globals()[n]()
