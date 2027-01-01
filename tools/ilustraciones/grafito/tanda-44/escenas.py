"""Tanda 44: perth, caselle, calama, santiago, bogota y pulkovo. escenas.py <escena> <carpeta con las fotos de Commons> <carpeta de salida>
Hace el montaje en grises; después, lapiz.py. Fotos base en fichas.json."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from objetos import *
from PIL import ImageDraw
q,C,S=sys.argv[1],sys.argv[2]+'/',sys.argv[3]+'/'
n=nd.gaussian_filter
def guarda(G,f):Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(S+f)
def luz(G,x,y,r,f=1.,halo=6):
    Y,X=np.mgrid[:G.shape[0],:G.shape[1]];d=np.hypot(X-x,Y-y);G[:]=np.maximum(G,np.clip((r-d)/2+1,0,1)*f);G+=(1-G)*.55*f*np.exp(-(d/(r*halo*.5))**1.1)
def poli(G,pts,v,bl=1.):
    i=Image.new('L',(G.shape[1],G.shape[0]),0);ImageDraw.Draw(i).polygon(pts,fill=255);a=n(np.asarray(i,float)/255,bl);G[:]=G*(1-a)+v*a
def avion(f,caja,umbral,ancho):   # recorte de un avión sobre fondo liso: (tono, alfa)
    im=Image.open(f).convert('L').crop(caja);im=im.resize((ancho,round(ancho*im.height/im.width)),3);g=np.asarray(im,float)/255;return g,umbral(g)
def disco(G,x,y,a,g,t,br=1.,gr=.10,am=.5):   # disco liso, sin cúpula
    t_,A=pinta(lambda p:elip(p,(1,gr,1)),a*2,1.1,rz(g)@rx(-t),amb=am,dif=.5,bri=1.);pega(G,t_*br,A,x,y)
def perth():
    Image.open(C+'Perth_airport_01_gnangarra.JPG').convert('L').crop((110,20,790,530)).save(S+'_p.png')
    G=base(S+'_p.png');H,W=G.shape;Y,X=np.mgrid[:H,:W]
    G=np.clip(G*1.25-.05,0,1);m=np.clip((1000-Y)/120,0,1);ci=(G>.55)&(Y<1000);G=G*(1-m)+m*np.where(Y<700,.42+.28*Y/700+.5*(G-n(G,30)),G*.86)   # azul de mediodía
    for x,y,a,g,t in((760,300,58,20,24),(905,215,52,-38,10),(1010,335,62,-10,34),(1170,250,52,48,16)):
        disco(G,x,y,a,g,t,1.,.07,.38);luz(G,x-a*.45,y-a*.1,5,1,8)
    guarda(G,'perth.png')
def santiago():
    G=base(C+'Santiago_en_invierno.jpg')[60:1320]
    x,y=1240,250;disco(G,x,y,62,0,14,1.15,.16,.6)
    poli(G,[(x-3,y+8),(x+3,y+8),(x+2,y+66),(x-2,y+66)],1,1.);luz(G,x-10,y-3,9,1,11)
    G-=.10*np.exp(-((np.mgrid[:G.shape[0],:G.shape[1]][1]-560)/260)**2-((np.mgrid[:G.shape[0],:G.shape[1]][0]-380)/110)**2);x,y=560,390;t,A=pinta(lambda p:suma(elip(p,(.62,.62,.62),(0,.25,0)),cono(p,-.9,.06,.1,.45),.2),64,1.1,amb=.6,dif=.4,bri=1.);pega(G,t,A,x,y);luz(G,x-6,y-9,7,1,10)
    guarda(G,'santiago.png')
def calama():
    Image.open(C+'Aerial_view_of_the_Andes_seen_from_the_vicinity_of_Calama,_Chile.png').convert('L').crop((0,172,960,540)).save(S+'_c.png')
    T=base(S+'_c.png');cielo=880;h=.13+.55*np.linspace(0,1,cielo)**2.2
    G=np.concatenate([np.tile(h[:,None],(1,1920)),np.clip((T-.45)*1.5+.30,0,1)*.6])[:1330]
    z=slice(cielo-14,cielo+10);G[z]=n(G[z],(4,0));H,W=G.shape
    # triángulo de tres tubos unidos por las puntas, centro oscuro
    v=[(1290,120),(1120,370),(1470,350)];i=Image.new('L',(W,H),0);d=ImageDraw.Draw(i);d.line(v+[v[0],v[1]],fill=255,width=20,joint='curve');e=n(np.asarray(i,float)/255,2)
    poli(G,v,.08,3);G[:]=G+(1-G)*np.clip(n(e,22)*1.9+n(e,70)*1.6,0,1)*.6;G[:]=G*(1-e)+e
    f=Image.open(C+'F-5Es_57th_FWW_in_flight_in_1981.JPEG').convert('L').crop((366,40,556,345)).resize((760,1220),3)
    g=np.asarray(f,float)/255;a=n((g>.11).astype(float),1.5);a=nd.binary_fill_holes(nd.binary_closing(a>.5,iterations=14));l,k=nd.label(a);a=l==np.argmax(np.bincount(l.ravel())[1:])+1
    F=np.zeros((1700,1700));A=F.copy();F[240:1460,470:1230]=np.clip(g*.62+.10,0,1);A[240:1460,470:1230]=n(a.astype(float),1.2)
    R=lambda q:np.asarray(Image.fromarray((q*255).astype('uint8')).rotate(-42,resample=3).resize((860,640),3),float)/255
    F,A=R(F),R(A)
    for dx in(-9,9):   # estela de los dos motores
        i=Image.new('L',(W,H),0);ImageDraw.Draw(i).line([(470+dx,990),(150+dx,1290)],fill=255,width=16);e=n(np.asarray(i,float)/255,8);G[:]=G+(1-G)*e*.0
    pega(G,F/np.maximum(A,.05),A,620,850);guarda(G,'calama.png')
def caselle():
    Image.open(C+'DC-9_Cockpit.jpg').convert('L').crop((0,0,960,470)).save(S+'_d.png')
    D=base(S+'_d.png');H,W=D.shape;Y,X=np.mgrid[:H,:W]
    m=nd.binary_opening(D>.93,iterations=5);l,k=nd.label(m);t=np.bincount(l.ravel());t[0]=0;m=np.isin(l,np.nonzero(t>9000)[0])&(Y<430);m=n(nd.binary_dilation(m,iterations=3).astype(float),1.6)
    K=base(C+'Aeroporto_di_Caselle_001.JPG')[330:800];P=np.zeros((H,W));P[:]=(.09+.16*np.clip(Y/420,0,1))
    rng=np.random.default_rng(4);e=np.zeros((H,W));e[rng.integers(0,260,160),rng.integers(0,W,160)]=rng.uniform(.3,1,160);P+=n(e,1.1)*5
    # montes de la foto de Caselle, de noche, y luces de la pista
    M=np.asarray(Image.fromarray((K[40:330]*255).astype('uint8')).resize((W,175),3),float)/255;c=np.cumsum(np.gradient(n(M,2),axis=0)*0,0)
    x=np.arange(W);f=150+14*np.sin(x/95.)+22*np.sin(x/260.+1)+9*np.sin(x/37.+2)-26*np.exp(-((x-620)/160)**2)-20*np.exp(-((x-1330)/190)**2)
    h=250;am=np.clip((Y-f[None])/2+.5,0,1)*(Y<h);mt=np.zeros((H,W));mt[75:250]=M;mt=.05+.30*np.clip((mt-.45)*2,0,1)*np.clip((h-Y)/90,0,1);P=P*(1-am)+mt*am
    P=np.where(Y>=h,.05,P);cx=960
    for k in range(9):
        z=(k+1)/9;y=h+6+44*z**1.8;
        for s_ in(-1,1):luz(P,cx+s_*(8+150*z**1.8),y,1.6+2.2*z,1,5)
    for a in rng.uniform(0,W,70):luz(P,a,h+rng.uniform(3,40),1.2,.8,3)
    luz(P,1060,100,9,1,16)
    for a,b in((1,0),(0,1)):P+=(1-P)*.8*np.exp(-np.abs((X-1060)*a+(Y-100)*b)/1.6)*np.exp(-np.abs((X-1060)*b+(Y-100)*a)/16)
    N=.42*np.clip(D,0,1)**1.3+.02;N=N*np.where(Y<330,.6,1);G=N*(1-m)+P*m;
    for a,b,c,d in((560,535,660,580),(1410,550,1500,595)):G[b:d,a:c]=.05
    guarda(G[:690,330:1590],'caselle.png')
def bogota():
    Image.open(C+'Nevado_del_Ruiz_from_the_air.jpg').convert('L').crop((395,190,960,540)).save(S+'_r.png')
    T=base(S+'_r.png');T=T[:900];h=560;W=1920;sk=.10+.10*np.linspace(0,1,h)**2;G=np.concatenate([np.tile(sk[:,None],(1,W)),.05+.42*T]);H=len(G);G[h-30:h+60]=n(G[h-30:h+60],(16,0))
    rng=np.random.default_rng(8);e=np.zeros((H,W));e[rng.integers(0,h-60,220),rng.integers(0,W,220)]=rng.uniform(.25,1,220);G+=n(e,1.1)*5
    im=Image.open(C+'Avianca_Boeing_727-21_HK-1803.jpg').convert('L');k=2
    v=[(15,372),(30,353),(60,336),(95,323),(150,315),(300,310),(570,305),(572,275),(600,268),(680,268),(772,199),(870,206),(945,203),(951,207),(905,221),(862,229),(792,328),(810,335),(810,352),(770,360),(760,368),(690,376),(640,388),(560,402),(450,407),(300,405),(140,401),(50,396),(20,384)]
    m=Image.new('L',(960*k,600*k),0);ImageDraw.Draw(m).polygon([(a*k,b*k) for a,b in v],fill=255)
    g=np.asarray(im.resize((960*k,600*k),3),float)/255;g[274*k:290*k,596*k:660*k]=.9
    g=.10+.50*g;ve=(np.asarray(im.resize((960*k,600*k),3),float)/255)
    pl=Image.new('L',(960*k,600*k),0);d=ImageDraw.Draw(pl)
    for a in range(164,592,11):
        if not(392<a<410 or 430<a<446):d.rectangle((a*k,348*k-(a-164)*.022*k,(a+5)*k,355*k-(a-164)*.022*k),fill=255)
    pl=np.asarray(pl,float)/255;g=g*(1-pl)+pl
    R=lambda q:np.asarray(Image.fromarray((np.clip(q,0,1)*255).astype('uint8')).rotate(-7,resample=3).resize((1150,719),3),float)/255
    A=R(n(np.asarray(m,float)/255,1.2));F=R(g);pega(G,F,A,1300,640)
    x0,y0=748,668   # faros de aterrizaje hacia delante
    Y,X=np.mgrid[:H,:W];ux=(x0-X);ay=(Y-y0)-.02*ux;G+=(1-G)*.55*(ux>0)*np.exp(-(ay/(6+.11*np.abs(ux)))**2)*np.exp(-np.abs(ux)/420);luz(G,x0,y0,6,1,8)
    luz(G,500,400,15,1,9);guarda(G[150:1400],'bogota.png')
def pulkovo():
    Image.open(C+'pan_1920.jpg').convert('L').crop((10,40,620,257)).save(S+'_s.png')
    T=base(S+'_s.png');W=1920;h=760;sk=.16+.50*np.linspace(0,1,h)**2.6;G=np.concatenate([np.tile(sk[:,None],(1,W)),np.zeros_like(T)]);H=len(G)
    Y,X=np.mgrid[:H,:W]
    Z=np.zeros((H,W));Z[h:]=T;cit=70   # la franja alta de la foto es cielo: se sustituye por el crepúsculo
    b=np.clip((Y-(h+cit))/6+.5,0,1);ed=np.clip((.66-n(Z,1))/.10,0,1)*(Y>h+4)*(Y<h+cit+8);ed=np.maximum(ed,b)
    c=.66;G[h:]=c;G=G*(1-ed)+np.clip(Z*.52-.03,.03,1)*ed
    guarda(Z[h:],'_z.png')
    rng=np.random.default_rng(3)
    for a in rng.uniform(0,W,60):luz(G,a,h+cit+rng.uniform(-22,14),1.5,.95,4)
    i=Image.new('L',(W,H),0);d=ImageDraw.Draw(i);cx=1130   # chimenea industrial en el horizonte
    d.polygon([(cx-9,h-95),(cx+9,h-95),(cx+15,h+cit+10),(cx-15,h+cit+10)],fill=255);e=n(np.asarray(i,float)/255,1);G=G*(1-e)+.14*e
    hu=np.exp(-((Y-(h-120)+ (X-cx)*.10)/(10+.10*np.abs(X-cx)))**2)*(X>cx-4)*np.exp(-np.abs(X-cx)/190);G+=(1-G)*.35*hu;luz(G,cx,h-90,2,.9,4)
    P=[(1130,235),(1085,300),(1175,300),(1040,366),(1130,372),(1220,366),(1000,432),(1262,432)]   # ocho luces en triángulo
    for x,y in P:luz(G,x,y,7,1,9)
    for x,y in((1420,350),(1475,395),(1535,372),(1600,425)):luz(G,x,y,3.6,1,8)
    guarda(G[60:],'pulkovo.png')
globals()[q]()
