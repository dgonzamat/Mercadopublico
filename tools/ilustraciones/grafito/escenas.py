"""Una función por ficha: foto libre de base + objeto según el relato -> tono listo para pasar a grafito.

Uso:  BASES=<carpeta con las fotos de base> python3 escenas.py valensole   -> valensole.png
      python3 lapiz.py valensole.png valensole.jpg                           -> dibujo a grafito
Después, a WebP en gris de 960 px y menos de 130 KB: web/public/pursue/<id>-recreacion.webp.
Fotos de base (Wikimedia Commons, ancho 960; autor y licencia en `fallbackUrl` de cada ficha):
  val valensole-1965 · olo oloron-gaillac-1952 · tan tananarive-1954 · flo florence-stadium-1954
  car emilcin-1978 (carro, 960 px; el claro es el de emilcin.py) · lot rosa-lotti-cennina-1954 · liv robert-taylor-livingston-1979 (500 px)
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
    def col(P):                                      # cúpula transparente con un ocupante dentro
        o=((P[...,0]/.085)**2+((P[...,1]-.665)/.085)**2<1)|((P[...,0]/.16)**2+((P[...,1]-.50)/.13)**2<1);return np.where((P[...,1]>.47)&(P[...,1]<.9),np.where(o&(P[...,2]<0),.46,.80),1.)
    C,A=pinta(s,450,1.2,rx(-7),amb=.40,color=col);sombra(G,X,Y+180,200,27,.55)
    y=np.mgrid[0:G.shape[0],0:G.shape[1]][0];pega(G,C,A,X,Y,np.clip((Y+172-y+18*np.sin(np.arange(G.shape[1])/7.)[None]+rng.normal(0,14,G.shape[1])[None])/22,0,1))
    C,A=pinta(lambda p:persona(p,gordo=1.35),150,.6,ry(-38),amb=.22,dif=.42);sombra(G,1085,835,40,9,.5,6)
    pega(G,C,A,1085,770,np.clip((822-y+rng.normal(0,8,G.shape[1])[None])/14,0,1));return G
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
    h,w=G.shape;y,x=np.mgrid[0:h,0:w];m=cielo(G,.71,640,0)
    LX,LY=880,395                                   # anochecer con la ciudad sin luz; ilumina solo el objeto
    luz=np.exp(-(((x-LX+.55*(y-760))/330)**2+((y-820)/330)**2))
    c=G**1.25*(.34+.95*luz);G=c*(1-m)+(.30+.20*np.clip(y/560,0,1)+.62*np.exp(-(((x-LX)/330)**2+((y-LY)/190)**2)))*m
    C,A=pinta(lambda p:elip(p,(1,.155,.155)),640,1.1,ry(48)@rz(0),amb=.40,dif=.5);pega(G,C,A,430,318)
    r=np.random.default_rng(3)
    for i in range(20):
        t=r.uniform(0,1)**1.3;a,b=205-t*175,296-t*18+r.normal(0,3+9*t);G+=(1-G)*np.clip(1.25-np.hypot((x-a)/(13*(1.2-t)),(y-b-.1*(x-a))/3),0,1)
    C,A=pinta(lambda p:elip(p,(1,.36,1)),400,1.15,rx(-16)@rz(4),amb=.80,dif=.2,bri=.1,color=lambda P:np.where(np.hypot(P[...,0],P[...,2])>.93,.40,np.where(abs(np.hypot(P[...,0],P[...,2])-.62)<.018,.7,1.)));pega(G,C,A,LX,LY)
    for a,b,n,g,br in((250,1330,120,-30,1),(330,1345,122,40,0),(420,1312,112,10,1),(545,1375,128,-60,0),(130,1290,108,20,0),(700,1398,132,-25,1)):
        C,A=pinta(lambda p:persona(p,mira=45,brazo=br),n,.6,ry(g+180),amb=.16,dif=.3);pega(G,C,A,a,b)
    return np.clip(G,0,1)
def florencia():
    from PIL import ImageDraw
    G=base(B+'flo.jpg');tapa(G,560,225,672,552);h,w=G.shape;y,x=np.mgrid[0:h,0:w];G=np.where(y<560,G**.72,G);r=np.random.default_rng(8)
    k=Image.fromarray((G*255).clip(0,255).astype('uint8'));d=ImageDraw.Draw(k)       # público en las gradas
    for _ in range(6500):
        a=r.uniform(330,1915);t=(a-330)/1585;b=r.uniform(726-60*t-14,742+6*t) if r.random()<.55 else r.uniform(640-24*t,700-16*t);q=r.uniform(2.2,3.8)*(0.8+.5*t)
        d.ellipse([a-q,b-q,a+q,b+q],fill=int(r.uniform(120,190)));d.ellipse([a-q*1.5,b+q,a+q*1.5,b+3.4*q],fill=int(r.uniform(25,95)))
    G=np.asarray(k,float)/255
    f=lambda p:elip(p,(1,.27,.27))
    for cx,cy,n,a in((520,235,430,-8),(1010,120,300,-5),(1330,300,250,-11)):
        C,A=pinta(lambda p,a=a:f(p@rz(-a)),n,1.1,amb=.30);pega(G,C,A,cx,cy)
    C,A=pinta(lambda p:elip(p,(.62,.86,.62)),260,1.05,rz(14),amb=.40);pega(G,C,A,1640,190)
    H=728                                            # altura de los ojos de quien mira
    cam=lambda P:np.where(P[...,1]>.36,np.where(P[...,1]>.385,.3,.95),np.where(P[...,1]>.0,.42,np.where(P[...,1]>-.13,1.5,np.where(P[...,1]>-.27,.85,.5))))
    cla=lambda P:np.where(P[...,1]>.36,np.where(P[...,1]>.385,.3,.95),np.where(P[...,1]>.0,1.7,np.where(P[...,1]>-.13,.5,np.where(P[...,1]>-.27,.85,.9))))
    for a,pie,g,br,c in((300,905,-25,1,cam),(470,880,30,0,cla),(760,955,15,1,cla),(930,900,-60,0,cam),(1180,1010,-20,1,cam),(1330,915,50,0,cla),(1560,960,-35,0,cam),(1720,900,20,1,cla)):
        n=(pie-H)*1.12;C,A=pinta(lambda p:persona(p,mira=48,brazo=br),int(n*1.2),.6,ry(g+(180 if a%4 else 0)),amb=.34,dif=.42,bri=.05,color=c);sombra(G,a+n*.16,pie,n*.24,n*.035,.5,4);pega(G,C,A,a,pie-n*.5)
    C,A=pinta(lambda p:elip(p,(1,1,1)),30,1.05,amb=.6);sombra(G,1040,1016,18,4,.5,3);pega(G,C,A,1036,1004)
    k=Image.new('L',(w,h),0);d=ImageDraw.Draw(k)      # «cabello de ángel»
    for _ in range(150):
        a,b=r.uniform(60,1880),r.uniform(290,860);l=r.uniform(35,120);i_=r.uniform(-.5,.25);c_=r.uniform(-12,12);d.line([(a+i_*l*t+c_*np.sin(3.1*t),b+l*t) for t in np.linspace(0,1,14)],fill=int(r.uniform(90,190)),width=2)
    m=np.asarray(k,float)/255;return np.clip(G*(1-m)+m,0,1)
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
    X,Y=1090,540
    C,A=pinta(s,600,1.1,rx(-6)@rz(3),amb=.36,dif=.5,bri=.45,color=col);sombra(G,X,Y+272,125,20,.6);pega(G,C,A,X,Y)
    traje=lambda P:np.where(P[...,1]>.325,.72,np.where(abs(P[...,1]+.0)<.022,.45,1.))
    for a,pie,n,g,br in((800,905,300,-128,0),(610,960,325,-215,.45)):   # dos seres de un metro, de espaldas, con traje y casco
        C,A=pinta(lambda p:persona(p,casco=1,gordo=1.28,brazo=br),n,.6,ry(g),amb=.28,dif=.42,bri=.18,color=traje);A=np.clip(A*1.02,0,1);sombra(G,a+8,pie,60,11,.55,7);pega(G,C,A,a,pie-n*.41)
    return G
def emilcin():
    """Primero emilcin.py (deja emilcin-comp.png, que va en BASES). Carro (foto libre) ante el claro de Emilcin, con el objeto; el conductor y los dos seres son figuras propias."""
    from PIL import ImageDraw
    G=base(B+'car.jpg');E=np.asarray(Image.open(B+'emilcin-comp.png').convert('L'),float)/255;h,w=G.shape;y,x=np.mgrid[0:h,0:w]
    q=lambda X_,Y_:((170+X_/2.5)*2,(270+Y_/2.5)*2)
    def mas(pts):k=Image.new('L',(w,h),0);ImageDraw.Draw(k).polygon([q(*t) for t in pts],fill=255);return nd.gaussian_filter(np.asarray(k,float)/255,1.2)
    cab=mas([(1138,350),(1138,235),(1165,214),(1210,206),(1290,226),(1310,200),(1400,190),(1440,186),(1478,176),(1474,200),(1500,185),(1508,164),(1528,182),(1552,182),(1560,164),(1572,180),(1566,250),(1552,300),(1556,376),(1500,420),(1300,420)])
    hom=mas([(972,338),(960,318),(985,280),(985,200),(1000,170),(998,110),(1030,95),(1068,108),(1080,145),(1130,165),(1160,215),(1160,342)])
    f=np.zeros_like(G);dy=170;f[:h-dy]=np.r_[E,np.repeat(E[-1:],max(0,h),0)][dy:h];lin=np.clip((735-y)/40,0,1)
    d_=460;rel=np.roll(G,190,1);G=G*(1-hom)+rel*hom;G=G*(1-lin*(1-cab))+f*lin*(1-cab)
    cu=lambda P:np.where(P[...,1]>.43,.35,np.where(P[...,1]>.34,1.25,np.where(P[...,1]>-.02,.62,.4)))
    def wol(p):return np.minimum(persona(p,sentado=1,gordo=1.25),np.minimum(elip(p,(.068,.035,.072),(0,.455,0)),elip(p,(.05,.012,.05),(0,.437,-.055))))
    sx,sy=q(1062,328)
    for dx,n,k,c,g in((-330,300,lambda p:persona(p,sentado=1,gordo=.92),lambda P:np.where(P[...,1]>.345,.72,.95),-140),(-185,306,lambda p:persona(p,sentado=1,gordo=.92),lambda P:np.where(P[...,1]>.345,.72,.95),-160),(0,372,wol,cu,-150)):
        C,A=pinta(k,int(n*1.2),.6,ry(g),amb=.30,dif=.42,bri=.12,color=c);ba=sy+(10 if dx else 0)-dx*.045;pega(G,C,A,sx+dx,ba-n*.03-n*.06,np.clip((ba+4-y)/5,0,1))
    return G[150:1320]
if __name__=='__main__':
    for n in sys.argv[1:]:Image.fromarray((np.clip(globals()[n](),0,1)*255).astype('uint8')).save(f'{n}.png')
