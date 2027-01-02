"""Tanda 8 de Eberhart (Alemania, Escandinavia y Portugal, 2 ene 2027). escenas.py <escena> <carpeta con las fotos de Commons> <carpeta de salida>
Hace el montaje en grises; después, lapiz.py (HI=.9 en las nocturnas). Fotos base en fichas.json."""
import sys,os
G_=os.environ.get('GRAF') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,G_)
from objetos import *
from PIL import ImageDraw
q,C,S=sys.argv[1],sys.argv[2]+'/',sys.argv[3]+'/'
n=nd.gaussian_filter
def guarda(G,f):Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(S+f)
def ruido(h,w,ex,ey,k,oct=4):
    r=np.random.default_rng(k);N=np.zeros((h,w));a=1.
    for o in range(oct):g=n(r.standard_normal((h,w)),(max(.6,ey/2**o),max(.6,ex/2**o)));N+=a*g/g.std();a*=.55
    return N/N.std()
def caja(p,c,b,r=.02):d=np.abs(p-np.array(c))-np.array(b)+r;return np.linalg.norm(np.maximum(d,0),axis=-1)+np.minimum(d.max(-1),0)-r
def malla(G):return np.mgrid[:G.shape[0],:G.shape[1]]
def backsjon():   # el aparato con alas en delta, un instante antes de caer al lago
    G=base(C+'lom.jpg');Y,X=malla(G);G=np.clip(G*1.25+.06,0,1)
    def f(p):
        d=suma(caps(p,(-.72,0,0),(.62,0,0),.15),elip(p,(.36,.13,.13),(.72,0,0)),.05)
        y=np.abs(p[...,1]);a=np.maximum(np.maximum(np.abs(p[...,2])-.018,(-.9-p[...,0])),(p[...,0]-(.02-y*1.0)))
        return np.minimum(d,np.maximum(a,y-.55))*.7
    R=(rz(-33)@ry(-12)@rx(-58))
    T,A=pinta(f,520,1.1,R,L=(-.3,.9,-.5),amb=.34,dif=.5,bri=.5);cx,cy=1130,540
    for k in range(9,0,-1):pega(G,np.ones_like(T)*.93,n(A,7),cx-k*26,cy-k*18,fuerza=.10*(1-k/10))
    pega(G,T,A,cx,cy)
    w=np.exp(-(((X-cx-40)/150)**2+((Y-905)/14)**2));G-=.22*w*(Y>760)
    guarda(G[40:1160],'backsjon.png')
def matosinhos():   # el «sombrero de cardenal» sobre los árboles, visto desde el maizal
    G=base(C+'feli.jpg');H,W=G.shape;Y,X=malla(G);h=1440/720.
    sk=.13+.17*np.clip(Y/800,0,1)**2
    x=np.arange(W);r=ruido(1,W,90,1,4,2)[0]*16+ruido(1,W,14,1,5,3)[0]*9+np.abs(ruido(1,W,5,1,6,2)[0])*6
    f=690-60*np.exp(-((x-1500)/420.)**2)-35*np.exp(-((x-250)/300.)**2)-r
    a=n(np.clip(Y-f[None]+.5,0,1),.8);arb=.055+.03*np.clip(ruido(H,W,9,7,8,3),0,2);fo=sk*(1-a)+arb*a
    m=n(np.clip((Y-822)/10,0,1),1);mz=np.clip(G*.42-.02,0,1)*(.75+.35*np.clip((Y-820)/500,0,1));G=fo*(1-m)+mz*m
    e=np.random.default_rng(4);s=np.zeros((H,W));s[e.integers(0,430,90),e.integers(0,W,90)]=e.uniform(.3,1,90);G+=n(s,1.1)*4*(1-a)
    cx,cy=1040,470
    ala=lambda p:elip(p,(1.,.085,1.),(0,-.05,0));cop=lambda p:np.maximum(elip(p,(.52,.42,.52),(0,0,0)),-p[...,1])
    R=(rx(-9)).T@rz(5).T
    T,A=pinta(lambda p:np.minimum(ala(p),cop(p)),680,1.12,R,amb=.1,dif=.14,bri=.2,rebote=.25)
    Tc,Ac=pinta(lambda p:np.where(ala(p)<cop(p),9,cop(p)),680,1.12,R,amb=.8,dif=.15,bri=0)
    d=np.hypot((X-cx)/1.25,Y-cy+40);G+=(1-G)*.42*np.exp(-np.maximum(d-110,0)/120)
    pega(G,T,A,cx,cy)
    Tt=np.where(cop_mask(T.shape,R,cop,ala),.9,0);pega(G,np.ones_like(T)*.93,n(Tt/.9,2),cx,cy)
    lx,ly=cx+270,cy+42;d=np.hypot(X-lx,Y-ly);G+=(1-G)*.8*np.exp(-np.maximum(d-10,0)/26);G=np.where(d<11,1,G)
    c=np.exp(-((X-cx)/520.)**2)*np.exp(-np.clip(Y-822,0,None)/190)*(Y>815);G+=c*G*1.1
    c=np.exp(-((X-cx)/330.)**2)*np.clip(1-(Y-f[None])/70,0,1)*(Y>f[None]);G+=c*.16
    P=G_+'/figuras/' if os.path.exists(G_+'/figuras/t3.png') else C+'../figuras/'
    for g_,xx,al,t,gi in(('t3.png',520,500,.66,0),('t1.png',310,440,.66,0)):figura(G,P+g_,xx,1345,al,gi,t,0)
    guarda(G[130:1330],'matosinhos.png')
def cop_mask(sh,R,cop,ala):   # parte visible de la copa luminosa
    w=sh[0];n_=w;y,x=np.mgrid[0:n_,0:n_];e=1.12;x=(x+.5)/n_*2*e-e;y=e-(y+.5)/n_*2*e;o=np.stack([x,y,np.full_like(x,-3*e)],-1)@R;d=np.array([0,0,1.])@R;t=np.zeros((n_,n_))
    for _ in range(60):
        p=o+t[...,None]*d;t+=np.minimum(np.minimum(ala(p),cop(p)),.5)*.9
    p=o+t[...,None]*d;return(cop(p)<.01)&(ala(p)>.004)
def gesten():   # la pirámide de base opaca y parte superior transparente, sobre el campo
    G=base(C+'ros.jpg');H,W=G.shape;Y,X=malla(G);G=np.clip(G*.80,0,1)*(.78+.0*X)
    cx,pie,al=690,960,520;w=al*.52;top=(cx,pie-al);yb=pie-al*.36
    d=np.hypot((X-cx)/1.1,(Y-pie+al*.45));G+=(1-G)*.30*np.exp(-np.maximum(d-190,0)/120)
    sombra(G,cx,pie+60,230,16,.5,22)
    def pl(pts,v,al_,bl=1.2):
        i=Image.new('L',(W,H),0);ImageDraw.Draw(i).polygon(pts,fill=255);a=n(np.asarray(i,float)/255,bl)*al_;G[:]=G*(1-a)+v*a
    s=(yb-top[1])/al;L=lambda y,k:(cx+k*w*(y-top[1])/al,y)
    ar=L(yb,.42);ab=(cx+.42*w,pie+20)   # arista delantera
    pl([top,L(yb,-1),(ar[0],yb+12),],.80,.42);pl([top,(ar[0],yb+12),L(yb,1)],.62,.42)
    P=G_+'/figuras/' if os.path.exists(G_+'/figuras/s1.png') else C+'../figuras/'
    for g_,xx,gi in(('s1.png',cx-62,1),('s2.png',cx+70,1)):figura(G,P+g_,xx,yb+78,235,gi,.34,0)
    pl([top,L(yb,-1),(ar[0],yb+12)],.92,.14);pl([top,(ar[0],yb+12),L(yb,1)],.8,.10)
    pl([L(yb,-1),(ar[0],yb+12),(ab[0],pie+22),L(pie,-1)],.50,1);pl([(ar[0],yb+12),L(yb,1),L(pie,1),(ab[0],pie+22)],.34,1)
    def li(p,q_,g,v):
        i=Image.new('L',(W,H),0);ImageDraw.Draw(i).line([p,q_],fill=255,width=g);a=n(np.asarray(i,float)/255,.9);G[:]=G*(1-a)+v*a
    li(top,(ar[0],yb+12),5,.95);li(top,L(yb,-1),5,.9);li(top,L(yb,1),5,.75);li(L(yb,-1),(ar[0],yb+12),6,.9);li((ar[0],yb+12),L(yb,1),6,.75)
    guarda(G[120:1240],'gesten.png')
def essen():   # el cilindro inclinado 45 grados, visto desde la cabina del Halifax sobre la ciudad en llamas
    H,W=1280,1920;G=np.zeros((H,W));Y,X=malla(G);hz=560
    G=.10+.22*np.clip(Y/hz,0,1)**2.2
    im=Image.open(C+'brest.jpg').convert('L');t=np.asarray(im,float)/255;t=t[780:,:];h,w=t.shape   # suelo en perspectiva, sin los dos aviones
    z=np.clip((Y-hz)/(H-hz),.02,1);v=(1-(1/z-1)/5.5)*h;u=w/2+(X-W/2)/z*.55
    u=np.abs((u/w)%2-1)*w;v=np.abs(((v/h)%2)-1)*h
    T=nd.map_coordinates(t,[np.clip(h-1-v,0,h-1),np.clip(u,0,w-1)],order=1);f=np.clip((Y-hz)/90,0,1);T=(T*.34+.05)*f+.27*(1-f);m=n((Y>hz)*1.,2);G=G*(1-m)+T*m
    r=np.random.default_rng(7);L=np.zeros((H,W))
    for _ in range(150):   # incendios
        zz=r.uniform(.05,.62);x=W*.46+r.normal(0,300)*(.5+zz);y=hz+zz*(H-hz);s_=1.5+9*zz*r.uniform(.4,1);L+=np.exp(-(((X-x)/(s_*1.8))**2+((Y-y)/s_)**2))
    gl=np.exp(-(((X-W*.46)/560)**2+((Y-hz-150)/130)**2));N=ruido(H,W,120,45,3,5);G+=(1-G)*.42*gl*np.clip(.7+.3*N,0,1);G+=(1-G)*np.clip(L,0,1)
    hu=np.clip(N*.45+.1,0,1)*np.exp(-(((X-W*.5)/720)**2+((Y-hz+40)/110)**2));G+=(1-G)*.30*hu
    for _ in range(13):   # explosiones del fuego antiaéreo
        x,y,a=r.uniform(120,W-120),r.uniform(90,hz-30),r.uniform(16,40)
        if abs(x-800)<330 and y<520:continue
        c=np.exp(-(((X-x)**2+(Y-y)**2)/a**2))*np.clip(.9+.5*ruido(H,W,13,12,int(x),3),0,1.5);G=G*(1-.75*np.clip(c,0,1))+.5*.75*np.clip(c,0,1)
    for x in(1210,1265,1330,1180):   # bengalas de marcación
        y=hz-170+(x%7)*22;d=np.hypot(X-x,Y-y);G+=(1-G)*(np.exp(-(d/7)**2)+.45*np.exp(-d/30))
    cil=lambda p:np.maximum(np.hypot(p[...,1],p[...,2])-.155,np.abs(p[...,0])-1.)
    R=(rz(45)@rx(14));T,A=pinta(cil,640,1.12,R,L=(-.45,.8,-.5),amb=.37,dif=.42,bri=.2);cx,cy=790,350
    e=1.12;yy,xx=np.mgrid[0:640,0:640];xx=(xx+.5)/640*2*e-e;yy=e-(yy+.5)/640*2*e;k=np.cos(np.pi/4);a_=xx*k+yy*k;b_=-xx*k+yy*k
    for j in range(11):
        o=-.86+j*.172;q_=n((((a_-o)/.036)**2+((b_+.01)/.046)**2<1)*1.,1);T=T*(1-q_)+.10*q_
    pega(G,T,A,cx,cy)
    M=Image.new('L',(W,H),0);D=ImageDraw.Draw(M)   # montantes y tablero de la cabina
    D.polygon([(0,1130),(520,1085),(960,1072),(1400,1085),(W,1130),(W,H),(0,H)],fill=255)
    for p,g in(([(250,0),(330,1110)],46),([(1440,0),(1560,1110)],46),([(0,70),(W,40)],26)):D.line(p,fill=255,width=g)
    m=n(np.asarray(M,float)/255,1);G=G*(1-m)+(.13+.05*np.clip((1180-Y)/100,0,1))*m
    guarda(G[20:1160],'essen.png')
globals()[q]()
