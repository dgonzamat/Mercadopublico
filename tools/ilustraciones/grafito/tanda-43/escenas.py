"""Tanda 43: petite (La Reunión, 1975), sarramea (Nueva Caledonia, 1957) y musarana (isla de Navidad, 1984). escenas.py <petite|sarramea|musarana> <carpeta con las fotos>
Bases (Wikimedia Commons): r5.jpg «Plateau terres Fines Îlet à Cordes 09» k1.jpg «Savane niaoulis nouvelle caledonie» y f6.jpg «Crocidura suaveolens (crop)»."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from objetos import *
q,C=sys.argv[1],sys.argv[2]+'/'
def guarda(G,f):Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(C+f)
def petite():
    G=base(C+'r5.jpg');H,W=G.shape;Y,X=np.mgrid[:H,:W]
    cielo=nd.gaussian_filter(G,(40,120));m=np.clip((430-Y)/60,0,1)*np.clip((X-240)/60,0,1);G=G*(1-m)+np.minimum(cielo+.06,1)*m   # fuera cables
    # sombrero ancho: ala y copa; escalerilla de tres peldaños que no toca el suelo
    R=rx(-5)
    def nave(p):
        ala=elip(p,(1.,.10,1.),(0,0,0));copa=elip(p,(.46,.46,.46),(0,.08,0));copa=np.maximum(copa,-p[...,1]+.0);c=suma(ala,copa,.16)
        c=suma(c,elip(p,(.60,.17,.60),(0,-.04,0)),.10)
        return np.maximum(c,-elip(p,(.085,.085,.2),(.02,.30,-.42)))   # una ventanilla redonda
    hu=lambda P:np.hypot(P[...,0]-.02,P[...,1]-.30)
    col=lambda P:np.where((hu(P)<.083)&(P[...,2]<-.2),.30,np.where((hu(P)<.11)&(P[...,2]<-.2),.72,1.))*(1+.05*np.sin(P[...,0]*9+P[...,1]*26))
    cx,cy=1060,800;t,A=pinta(nave,1000,1.25,R,amb=.22,dif=.50,bri=.75,rebote=.22,color=col)
    sombra(G,cx+10,1120,330,34,.6,20)
    esc=Image.new('L',(W,H),0);from PIL import ImageDraw as Dr;d=Dr.Draw(esc);x0,y0,x1,y1=cx-70,870,cx-215,1046
    for k in(0,52):d.line([(x0+k,y0),(x1+k,y1)],fill=255,width=9)
    for k in(.28,.60,.94):
        u,v=x0+(x1-x0)*k,y0+(y1-y0)*k;d.line([(u,v),(u+52,v)],fill=255,width=11)
    e=nd.gaussian_filter(np.asarray(esc,float)/255,1.2);G=G*(1-e)+.78*e
    pega(G,t,A,cx,cy)
    def ser(p,br,ag=0):   # cuerpo rechoncho de rodetes apretados; ag: inclinado hacia el suelo
        q=p.copy()
        if ag:
            u=np.clip(p[...,1]+.25,0,2);q=p.copy();q[...,0]=p[...,0]+ag*u*u*.9;q[...,1]=p[...,1]+.35*ag*u*u
        c=elip(q,(.30,.34,.27),(0,.06,0))
        for y,r in((.30,.27),(.16,.325),(.01,.35),(-.14,.345),(-.28,.30)):c=suma(c,elip(q,(r,.105,r*.9),(0,y,0)),.10)
        c=suma(c,elip(q,(.19,.20,.19),(0,.55,0)),.05)
        for s in(-1,1):
            for k in range(4):c=suma(c,elip(p,(.135-.008*k,.085,.13),(s*.155,-.40-.11*k,0)),.09)
            c=suma(c,elip(p,(.13,.06,.17),(s*.16,-.80,-.05)),.04);b=br[0 if s<0 else 1]
            for k in range(5):c=suma(c,elip(q,(.085,.075,.085),(s*(.33+.045*k*(1-abs(b)*.3)),.25-.10*k*(1-b*.6),-.09*k*abs(b))),.04)
            c=np.minimum(c,caps(q,(s*.08,.70,0),(s*.13,.90,0),.012));c=np.minimum(c,elip(q,(.024,.024,.024),(s*.13,.91,0)))
        return c
    for x,pie,al,br,ag,rot in((640,1190,262,(.1,.5),.42,rx(-3)@ry(20)),(865,1235,275,(.1,.2),0,rx(-3)@ry(-62)),(1345,1222,275,(.1,.1),0,rx(-3)@ry(4))):
        t,A=pinta(lambda p:ser(p,br,ag),round(al*2.3/1.75),1.15,rot,amb=.50,dif=.36,bri=.25,rebote=.1)
        sombra(G,x+8,pie-5,86,15,.62,7);pega(G,t,A,x,pie-al*.487)
    t,A=pinta(lambda p:elip(p,(.8,1,.5)),62,1.1,amb=.35,dif=.5,bri=.9);pega(G,t,A,905,1160)   # bolsa brillante del segundo
    guarda(G[60:1380],'c_petite.png')
def sarramea():
    G=base(C+'k1.jpg');H,W=G.shape;Y,X=np.mgrid[:H,:W];n=lambda z,s:nd.gaussian_filter(z,s)
    z=(n(G,1)>.70)&(Y<430);l,_=nd.label(z);z=l==l[20,900];z=nd.binary_dilation(z,iterations=3)
    cielo=n(z.astype(float),1.5)
    Q=np.clip(.5+(G-n(G,150))*1.5,0,1);N=.12+.42*np.clip(n(Q,1.2),0,1)**1.5;S=.24+.20*(Y/400)**2
    rng=np.random.default_rng(5);est=np.zeros((H,W));est[rng.integers(0,400,120),rng.integers(0,W,120)]=rng.uniform(.3,1,120);S=S+n(est,1.6)*9
    R=N*(1-cielo)+S*cielo
    cx,cy=1130,930;a=1180;ro=rx(-4)@ry(-30)
    def caja(p):   # caja larga de cantos redondeados: solo los ojos de buey son redondos
        k=np.stack([p[...,0]/1.05,p[...,1]/.175,p[...,2]/.20],-1)
        s=(np.abs(k)**5).sum(-1)**.2;return (s-1)*.16
    X0=np.linspace(-.8,.8,8)
    def col(P):
        d=np.min(np.hypot(P[...,0][...,None]-X0,P[...,1][...,None]-.03),-1);return np.where((d<.058)&(P[...,2]<-.05),.22,np.where((d<.078)&(P[...,2]<-.05),.80,1.))
    t,A=pinta(caja,a,1.25,ro,amb=.84,dif=.16,bri=.1,color=col)
    F=np.zeros((H,W));pega(F,np.ones_like(A),A,cx,cy)
    halo=np.clip(n(F,40)*.5+n(F,150)*2.2,0,1)*(1-.5*cielo)
    R=R+(np.clip(.30+.85*Q,0,1)-R)*halo   # la luz descubre hierba y troncos
    piso=np.exp(-((X-cx)/760)**2-((Y-(cy+165))/62)**2);R=R+(.97-R)*.8*piso   # el camino, blanco de luz
    pega(R,t,A,cx,cy);B=n(F,6);R=np.maximum(R,np.clip(B*1.2-.1,0,1)*.9*(1-F))
    mata=np.clip((n((Q<.40).astype(float),3.5)-.55)/.2,0,1)*np.clip((Y-1120)/60,0,1)   # matas delante, a contraluz
    R=R*(1-mata)+.10*mata;guarda(R,'c_sarramea.png')
def musarana():
    G=base(C+'f6.jpg');G=nd.gaussian_filter(G,1.1)   # el animal se dibuja tal cual, sobre la piedra de la foto
    guarda(np.clip(G,0,1)**1.15,'c_musarana.png')
globals()[q]()
