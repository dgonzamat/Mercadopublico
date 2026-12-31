"""Una función por ficha: foto libre de base + objeto según el relato -> tono listo para pasar a grafito.

Uso:  BASES=<carpeta con las fotos de base> python3 escenas.py valensole   -> valensole.png
      python3 lapiz.py valensole.png valensole.jpg                           -> dibujo a grafito
Después, a WebP en gris de 960 px y menos de 130 KB: web/public/pursue/<id>-recreacion.webp.
Fotos de base (Wikimedia Commons, ancho 960; autor y licencia en `fallbackUrl` de cada ficha):
  val valensole-1965 · olo oloron-gaillac-1952 · tan tananarive-1954 · flo florence-stadium-1954
  lot rosa-lotti-cennina-1954 · liv robert-taylor-livingston-1979 (500 px)
"""
import sys,numpy as np
from objetos import *
import os
B=os.environ.get('BASES','bases')+'/'
rng=np.random.default_rng(4)
def cielo(G,um,tope,cierra=5):      # zona de cielo unida al borde superior, sin motas ni costuras
    lb,_=nd.label(nd.gaussian_filter(G,1.2)>um);m=lb==lb[2,G.shape[1]//2];m[tope:]=False;m=nd.binary_fill_holes(m);m=nd.binary_closing(np.pad(m,9,mode='edge'),iterations=cierra)[9:-9,9:-9] if cierra else m
    return nd.gaussian_filter(m.astype(float),1.2)
def valensole():
    G=base(B+'val.jpg');X,Y=1370,640
    def s(p):
        c=elip(p,(1,.62,.8),(0,.25,0));q=np.minimum(c,toro(p*np.array([1,1,1.25]),.985,.022,.22)*.8)
        q=np.minimum(q,caps(p,(0,-.35,0),(0,-.85,0),.05))
        for a in range(0,360,60):
            x,z=np.cos(np.radians(a+20)),np.sin(np.radians(a+20));q=np.minimum(q,caps(p,(.42*x,-.2,.36*z),(.8*x,-.85,.68*z),.018))
        return q
    col=lambda P:np.where((P[...,1]>.5)&(P[...,1]<.9),.62,1.)
    C,A=pinta(s,450,1.2,rx(-7),amb=.40,color=col);sombra(G,X,Y+180,200,27,.55)
    y=np.mgrid[0:G.shape[0],0:G.shape[1]][0];pega(G,C,A,X,Y,np.clip((Y+172-y+18*np.sin(np.arange(G.shape[1])/7.)[None]+rng.normal(0,14,G.shape[1])[None])/22,0,1));return G
def oloron():
    G=base(B+'olo.jpg');G[95:215,120:1600]=nd.gaussian_filter(G[215:335,120:1600],(30,60))[::-1]*0+np.linspace(G[60:90,120:1600].mean(),G[222:240,120:1150].mean(),120)[:,None]
    G=G[20:-14,14:-14];G=np.concatenate([np.tile(nd.gaussian_filter1d(G[14:40].mean(0),80),(330,1)),G]);G[300:372]=nd.gaussian_filter(G[300:372],(16,4))
    h,w=G.shape;y,x=np.mgrid[0:h,0:w]
    m=cielo(G,.70,760);G=G*(1-m)+(.70+.22*np.clip(y/690,0,1))*m
    from PIL import ImageDraw          # aguja de la torre, perdida bajo el texto de la postal
    k=Image.fromarray(G.astype('f'));d=ImageDraw.Draw(k);xt=1336;d.polygon([(xt,488),(xt-30,648),(xt-4,650)],fill=.62);d.polygon([(xt,488),(xt-4,650),(xt+30,648)],fill=.36);G=np.asarray(k,float).copy()
    r=np.random.default_rng(2);n=np.zeros((h,w))    # nube algodonosa
    for _ in range(46):
        a,b,c=r.normal(1250,230),r.normal(405,26),r.uniform(28,74);n=np.maximum(n,np.clip(1.2-np.hypot((x-a)/1.5,y-b)/c,0,1))
    n=nd.gaussian_filter(n,7);G=G+m*((1-G)*n*.95-.30*np.clip(nd.shift(n,(26,10))-n*.75,0,1))
    pl=np.zeros((h,w))                               # humo del extremo superior
    for i in range(70):
        t=i/70;pl=np.maximum(pl,np.clip(1.1-np.hypot(x-(1420+t*330+r.normal(0,14)),y-(128-t*60+r.normal(0,10+14*t)))/(14+44*t),0,1)*(1-.75*t))
    pl=nd.gaussian_filter(pl,5);G+=(1-G)*pl*.95;G-=.25*np.clip(nd.shift(pl,(14,4))-pl*.8,0,1)
    C,A=pinta(lambda p:caps(p,(-.86,0,0),(.86,0,0),.13),430,1.05,rz(-0)@np.eye(3)@rz(-0),amb=.42)
    C,A=pinta(lambda p:caps(p@rz(45),(-.84,0,0),(.84,0,0),.125),470,1.05,amb=.40);pega(G,C,A,1290,255)
    E,F=pinta(lambda p:np.minimum(elip(p,(.55,.55,.55)),toro(p*np.array([1,1.9,1]),1.,.10)*.5),64,1.2,rx(-20)@rz(8),amb=.26)
    E2,F2=pinta(lambda p:np.minimum(elip(p,(.55,.55,.55)),toro(p*np.array([1,1.9,1]),1.,.10)*.5),46,1.2,rx(-24)@rz(-10),amb=.28)
    for i in range(15):
        a=1010-i*62+r.normal(0,14);b=250+72*(-1)**i*r.uniform(.3,1)+r.normal(0,24)+i*5
        for q,(dx,dy) in enumerate(((0,0),(r.uniform(38,60),r.uniform(-34,34)))):pega(G,*((E,F) if i<8 else (E2,F2)),a+dx,b+dy)
    return G
def tananarive():
    G=base(B+'tan.jpg');tapa(G,752,232,874,362);G=np.concatenate([np.tile(nd.gaussian_filter1d(G[8:40].mean(0),80),(210,1)),G]);G[180:240]=nd.gaussian_filter(G[180:240],(14,5))
    h,w=G.shape;y,x=np.mgrid[0:h,0:w];m=cielo(G,.71,640,0);G=G*(1-m)+(.60+.26*np.clip(y/520,0,1))*m
    C,A=pinta(lambda p:elip(p,(1,.34,1)),250,1.15,rx(-14)@rz(6),amb=.62,dif=.3)
    G+=(1-G)*.55*np.exp(-(((x-420)/210)**2+((y-250)/110)**2));pega(G,C,A,420,250)
    C,A=pinta(lambda p:elip(p*np.array([1,1,1]),(1.0,.155,.155)),660,1.1,ry(12)@rz(-3),amb=.36,dif=.55);pega(G,C,A,960,225)
    r=np.random.default_rng(3)
    for i in range(16):
        t=r.uniform(0,1)**1.3;a,b=1262+t*300,240+r.normal(0,5+20*t);G+=(1.05-G)*np.clip(1.2-np.hypot((x-a)/(16*(1.2-t)),(y-b-.05*(x-a))/3.2),0,1)
    return np.clip(G,0,1)
def florencia():
    G=base(B+'flo.jpg');tapa(G,560,225,672,552);h,w=G.shape;y,x=np.mgrid[0:h,0:w];G=np.where(y<560,G**.72,G)
    f=lambda p:elip(p,(1,.27,.27))
    for cx,cy,n,a in((560,215,300,-9),(960,130,230,-6),(1270,265,190,-12)):
        C,A=pinta(lambda p,a=a:f(p@rz(-a)),n,1.1,amb=.36);pega(G,C,A,cx,cy)
    C,A=pinta(lambda p:elip(p,(.62,.86,.62)),190,1.05,rz(14),amb=.42);pega(G,C,A,1560,170)
    r=np.random.default_rng(8);m=np.zeros((h,w));from_=Image.new('L',(w,h),0)
    from PIL import ImageDraw
    d=ImageDraw.Draw(from_)
    for _ in range(80):        # filamentos que caen
        a,b=r.uniform(80,1840),r.uniform(330,560)+0;k=r.uniform(60,130);i_=r.uniform(-.35,.1);c_=r.uniform(-14,14);d.line([(a+i_*k*t+c_*np.sin(3.1*t),b+k*t) for t in np.linspace(0,1,14)],fill=int(r.uniform(110,220)),width=2)
    m=np.asarray(from_,float)/255;return np.clip(G*(1-m)+np.where(G>.45,1.,.92)*m,0,1)
def livingston():
    G=base(B+'liv.jpg');h,w=G.shape;X,Y=1250,round(h*.62);y,x=np.mgrid[0:h,0:w]
    def s(p):
        q=np.maximum(elip(p,(.82,.86,.82),(0,-.1,0)),-p[...,1]-.12);q=np.minimum(q,np.maximum(np.hypot(p[...,0],p[...,2])-1.1,abs(p[...,1]+.14)-.035))
        for a in range(0,360,45):q=np.minimum(q,caps(p,(1.03*np.cos(np.radians(a+12)),-.1,1.03*np.sin(np.radians(a+12))),(1.03*np.cos(np.radians(a+12)),.12,1.03*np.sin(np.radians(a+12))),.014))
        return q
    r=nd.gaussian_filter(np.random.default_rng(1).standard_normal((640,640)),7);r/=r.std()
    C,A=pinta(s,640,1.25,rx(-9),amb=.17,dif=.27,bri=.22);C=C+.03*r;tr=np.clip(1-.16*np.clip(r,0,1.4),0,1);sombra(G,X,Y+95,300,42,.6);pega(G,C,A*tr,X,Y)
    dirs=np.array([(a,b,c) for a in(-1,0,1) for b in(-1,0,1) for c in(-1,0,1) if (a,b,c)!=(0,0,0)],float);dirs/=np.linalg.norm(dirs,axis=1,keepdims=True)
    def mina(p):
        q=elip(p,(.62,.62,.62))
        for d in dirs:q=np.minimum(q,caps(p,d*.6,d*.98,.045))
        return q
    for cx,cy,n,a in((730,round(h*.86),190,20),(1010,round(h*.80),140,50)):
        C,A=pinta(mina,n,1.05,ry(a)@rx(12),amb=.2,dif=.4);sombra(G,cx+6,cy+n*.42,n*.42,n*.1,.5,8);pega(G,C,A,cx,cy)
    return G
def cennina():
    G=base(B+'lot.jpg');h,w=G.shape;X,Y=1010,round(h*.50);y,x=np.mgrid[0:h,0:w];G=np.where(G>0,G**1.15,G)
    def s(p):
        q=np.minimum(cono(p,0,.50,1.0,.045),cono(p,-1.0,.045,0,.50));q=np.minimum(q,toro(p,.50,.035));return q-.015
    def col(P):
        a=np.arctan2(P[...,0],-P[...,2]);door=(P[...,1]<-.10)&(P[...,1]>-.62)&(abs(P[...,0]-.02)<.17*(1+P[...,1]*.7)+.05)&(P[...,2]<0);oj=((abs(a-.75)<.22)|(abs(a+.75)<.22))&(abs(P[...,1])<.05)
        return np.where(door,.30,np.where(oj,.4,1.))
    C,A=pinta(s,760,1.1,rx(-6)@rz(3),amb=.36,dif=.5,bri=.45,color=col);sombra(G,X,Y+345,150,24,.6);pega(G,C,A,X,Y);return G
if __name__=='__main__':
    for n in sys.argv[1:]:Image.fromarray((np.clip(globals()[n](),0,1)*255).astype('uint8')).save(f'{n}.png')
