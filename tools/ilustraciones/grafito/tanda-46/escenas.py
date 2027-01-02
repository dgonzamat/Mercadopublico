"""Tanda 46: Brasil y Rusia. escenas.py <escena> <carpeta con las fotos de Commons> <carpeta de salida>
Hace el montaje en grises; después, lapiz.py. Fotos base en fichas.json."""
import sys,os
sys.path.insert(0,os.environ.get('GRAF',os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from objetos import *
from PIL import ImageDraw
q,C,S=sys.argv[1],sys.argv[2]+'/',sys.argv[3]+'/'
n=nd.gaussian_filter
def guarda(G,f):Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(S+f)
def luz(G,x,y,r,f=1.,halo=6):
    Y,X=np.mgrid[:G.shape[0],:G.shape[1]];d=np.hypot(X-x,Y-y);G[:]=np.maximum(G,np.clip((r-d)/2+1,0,1)*f);G+=(1-G)*.55*f*np.exp(-(d/(r*halo*.5))**1.1)
def poli(G,pts,v,bl=1.):
    i=Image.new('L',(G.shape[1],G.shape[0]),0);ImageDraw.Draw(i).polygon(pts,fill=255);a=n(np.asarray(i,float)/255,bl);G[:]=G*(1-a)+v*a
def estrellas(G,hasta,k,N=150):
    r=np.random.default_rng(k);e=np.zeros(G.shape);e[r.integers(0,hasta,N),r.integers(0,G.shape[1],N)]=r.uniform(.3,1,N);G+=n(e,1.1)*5*(G<.4)
def roosevelt():
    G=base(C+'fdr.jpg')[150:1432];H,W=G.shape;Y,X=np.mgrid[:H,:W]
    cielo=np.clip((560-Y)/60,0,1);claro=(G>.62)|(Y<330)
    N=.07+G*.42
    N=np.where(claro&(Y<690),.16+.36*np.clip(Y/640,0,1)**2.2,np.where(Y<640,.03+G*.18,N))   # noche despejada
    G=n(N,.6);estrellas(G,420,2,130)
    # luces de fondeo del buque y reflejos
    r=np.random.default_rng(5)
    for x in np.linspace(300,1560,17):
        y=655+r.uniform(-12,8);luz(G,x,y,2.4,.9,6)
        G[700:940,int(x)-5:int(x)+6]+=.16*np.exp(-np.linspace(0,3,240))[:,None]*(.5+.5*np.sin(np.arange(700,940)/5.+x))[:,None]
    luz(G,832,365,3,1,7)
    for cy in(120,330):   # dos objetos, uno sobre otro, con dos filas de luces
        cx=1385;t,A=pinta(lambda p:elip(p,(1,.34,1)),330,1.1,rx(-9),amb=.2,dif=.16,bri=.15);Yh=np.hypot((X-cx)/1.,(Y-cy)*1.8);G+=(1-G)*.33*np.exp(-np.maximum(Yh-130,0)/60);pega(G,t,A,cx,cy)
        for dy,a,f0 in((-11,138,0),(17,138,.5)):
            for k in range(13):
                u=-1+2*(k+f0+.25)/13
                if abs(u)<1:luz(G,cx+a*np.sin(u*1.45),cy+dy+13*np.cos(u*1.45),4.2,1,5)
    luz(G,1385,226,15,1,9)
    guarda(G,'roosevelt.png')
def murmansk():
    G=base(C+'murm.jpg')[60:];H,W=G.shape
    fila=np.linspace(.16,.5,900)[:,None]*np.ones((1,W));T=np.clip((G-.1)*.55,0,1)
    b=G.shape[0];m=np.clip((np.arange(H)-75)/60,0,1)[:,None]
    T=T*m+.5*(1-m);G=np.concatenate([fila,T]);z=slice(880,920);G[z]=n(G[z],(8,0));estrellas(G,380,3,60)
    r=np.random.default_rng(4)
    for _ in range(90):luz(G,r.uniform(80,1860),900+r.uniform(150,235),1.5,.9,5)
    t,A=pinta(lambda p:suma(elip(p,(.82,.82,.82),(0,.15,0)),cono(p,-1.05,.05,-.35,.5),.25),250,1.15,L=(.9,-.1,-.5),amb=.5,dif=.45,bri=.3);pega(G,np.clip(t,0,1),A,1210,360)
    Y,X=np.mgrid[:G.shape[0],:G.shape[1]];d=np.hypot(X-1210,Y-345);G+=(1-G)*.32*np.exp(-np.maximum(d-95,0)/90)*(1-0)
    guarda(G,'murmansk.png')
F=os.path.join(os.environ.get('FIGS','/mnt/project-files/diseno/grafito-tanda-1/codigo/figuras'),'')
def ruido(h,w,ex,ey,k,oct=4):   # textura de ruido: ex, ey = tamaño del grano en px
    r=np.random.default_rng(k);N=np.zeros((h,w));a=1.
    for o in range(oct):
        g=n(r.standard_normal((h,w)),(max(.6,ey/2**o),max(.6,ex/2**o)));N+=a*g/g.std();a*=.55
    return N/N.std()
def suelo(G,y0,tono,con,k,ex=60):   # terreno en perspectiva: el grano crece hacia abajo, sin costuras
    H,W=G.shape;h=H-y0;T=[0,.12,.35,1];N=[ruido(h,W,ex*(.15+t),3+10*t,k+7*a,3) for a,t in enumerate(T)];v=np.linspace(0,1,h)
    p=[np.interp(v,T,np.eye(4)[a])[:,None] for a in range(4)];G[y0:]=tono+con*sum(a*b for a,b in zip(p,N))/np.sqrt(sum(a*a for a in p))
def hierba(G,y0,tono,con,k):   # pasto: briznas verticales que crecen hacia abajo
    H,W=G.shape;h=H-y0;v=np.linspace(0,1,h);T=[0,.3,1];r=np.random.default_rng(k);N=[]
    for ex,ey in((.8,1.2),(1.1,4),(1.9,10)):g=n(r.standard_normal((h,W)),(ey,ex));N.append(g/g.std())
    p=[np.interp(v,T,np.eye(3)[a])[:,None] for a in range(3)];g=ruido(h,W,160,22,k+1,3);G[y0:]=tono+con*sum(a*b for a,b in zip(p,N))+.035*g
def perfil(G,f,tono,bl=1.2):
    Y=np.arange(G.shape[0])[:,None];a=n(np.clip(Y-f[None]+.5,0,1),bl);G[:]=G*(1-a)+tono*a
def nubes(G,y0,y1,k,f=.5):
    H,W=G.shape;Y=np.arange(H)[:,None];c=np.clip(ruido(H,W,150,26,k,5)*.5+.1,0,1)*np.exp(-((Y-(y0+y1)/2)/((y1-y0)/2))**4);G+=(1-G)*c*f
def paraiba():   # el DC-3 y, por debajo, quince cascos de ala ancha en formación
    H,W=1280,1920;Y,X=np.mgrid[:H,:W];G=np.zeros((H,W));G[:]=.5+.05*ruido(H,W,15,8,3,3)+.05*ruido(H,W,120,45,4,2);x=np.arange(W);hz=250
    for yy,am,gr in((1010,60,11),):f=yy+am*np.sin(x/230.+yy)+am*.4*np.sin(x/71.);a=np.exp(-((Y-f[None])/gr)**4);G[:]=G*(1-a*.8)+.9*a*.8
    G=np.where(Y<hz,.62+.25*(Y/hz),G+.22*np.exp(-(Y-hz)/170.));G[hz-10:hz+14]=n(G[hz-10:hz+14],(5,0))
    for k,(y0,y1,f) in enumerate(((20,150,.5),(300,420,.5),(980,1270,.85))):nubes(G,y0,y1,20+k,f)
    im=Image.open(C+'dc3.jpg').convert('L');a=Image.new('L',im.size,0)
    ImageDraw.Draw(a).polygon([(70,92),(84,92),(190,175),(242,238),(300,246),(345,250),(480,262),(545,265),(545,248),(560,247),(600,266),(618,262),(680,188),(708,192),(710,202),(684,300),(700,312),(776,358),(777,371),(700,352),(640,328),(620,338),(520,362),(470,384),(468,396),(600,455),(780,538),(930,607),(925,614),(700,548),(560,497),(440,443),(405,432),(345,446),(305,435),(296,412),(304,388),(296,369),(210,365),(160,346),(133,322),(132,305),(140,290),(182,268),(176,262),(120,180)],fill=255)
    g=np.asarray(im,float)/255;g[298:324,330:545]=.66;g[304:322,552:580]=.66;g[246:266,628:694]=.42;L=g.copy();L[290:350,165:560]=n(g[290:350,165:560],(1,16));L[240:292,612:700]=n(g[240:292,612:700],(2,14));g=np.where((g<.28)&(L>.4),g,L)
    R=lambda q:np.asarray(Image.fromarray((np.clip(q,0,1)*255).astype('uint8')).resize((1000,700),3),float)/255
    pega(G,np.clip(R(g)*1.05,0,1),n(R(np.asarray(a,float)/255),.8),560,330)
    def casco(p):return np.minimum(elip(p,(1,.075,1)),elip(p,(.58,.42,.58),(0,.02,0)))
    def uno(x,y,d,g):
        t,A=pinta(casco,d,1.1,rz(g)@rx(-30),amb=.36,dif=.55,bri=1.,L=(-.55,.75,-.3));sombra(G,x,y,d*.56,d*.3,.3,d*.06);pega(G,np.clip(t,0,1),A,x,y)
    c=[(-1,-.1),(-.72,-.62),(-.3,-.95),(.2,-1),(.66,-.72),(.98,-.2),(1,.3),(.7,.74),(.24,1),(-.26,.98),(-.7,.62),(-.55,.1),(.52,.1),(.05,-.5)]
    for u,v in sorted(c,key=lambda p:p[1]):uno(1215+440*u,875+235*v,96+int(16*v),-9)
    uno(1215,890,215,-9);guarda(G,'paraiba.png')
def noche_mar(H,W,hz,k,mar=.2):
    Y=np.arange(H)[:,None];G=.12+.30*np.clip(Y/hz,0,1)**2.5*np.ones((1,W));M=G.copy();suelo(M,hz,mar,.045,k,120);return np.where(Y>=hz,M,G)
def naviero():
    H,W=1280,1920;G=noche_mar(H,W,430,4,.24);Y,X=np.mgrid[:H,:W];estrellas(G,330,7,110)
    # silueta de carguero tipo Liberty: casco recto, castillo central, palos y grúas
    for pts in([(150,470),(195,560),(1300,560),(1345,452),(1180,466),(1150,486),(330,486),(300,462)],[(640,490),(640,395),(850,395),(850,490)],[(675,396),(675,350),(820,350),(820,396)],[(725,352),(728,272),(778,272),(780,352)]):poli(G,pts,.05,1)
    for x,a in((430,255),(560,300),(980,255),(1120,300)):
        poli(G,[(x-4,490),(x-3,a),(x+3,a),(x+4,490)],.05,.8)
        for d in(-95,95):poli(G,[(x,470),(x+d,a+50),(x+d+4,a+52),(x+5,474)],.07,.8)
    r=np.random.default_rng(3)
    for x in(665,705,745,790,830):luz(G,x,425,3.4,.95,5);G[575:690,x-6:x+7]+=.15*np.exp(-np.linspace(0,3,115))[:,None]
    luz(G,430,262,3,1,6);luz(G,1120,308,3,1,6)
    # el cuerpo luminoso, al costado, a ras de agua
    cx,cy=1060,850;d=np.hypot((X-cx)/520,(Y-cy)/92);G+=(1-G)*.85*np.exp(-np.maximum(d-.75,0)*2.3)*(Y>560)
    t,A=pinta(lambda p:elip(p,(1,.115,.13)),980,1.05,rz(-1.5)@rx(-10),amb=.62,dif=.5,bri=.5)
    pega(G,np.clip(t,0,1),A,cx,cy);o=np.clip((ruido(H,W,70,5,9,3)-.7)*.9,0,1)*np.exp(-((Y-cy-58)/26)**2)*(abs(X-cx)<500);G-=.35*o
    guarda(G,'naviero.png')
def paracuru():
    H,W=1280,1920;G=noche_mar(H,W,900,5,.2);Y,X=np.mgrid[:H,:W];estrellas(G,640,9,170);suelo(G,985,.3,.04,6,60)
    x=np.arange(W)
    def casa(x0,y0,w,h,t,v=.9):
        poli(G,[(x0,y0),(x0,y0-h),(x0+w,y0-h),(x0+w,y0)],t,1);poli(G,[(x0-14,y0-h+4),(x0+w*.5,y0-h-h*.42),(x0+w+14,y0-h+4)],.1,1)
        poli(G,[(x0+w*.42,y0),(x0+w*.42,y0-h*.55),(x0+w*.58,y0-h*.55),(x0+w*.58,y0)],.08,1);luz(G,x0+w*.22,y0-h*.45,5,v,4)
    for a in((60,1000,190,100,.42),(270,1005,150,92,.36),(1290,1005,180,98,.4),(1500,1000,160,90,.35),(1690,1008,200,104,.42)):casa(*a)
    # iglesia de pueblo: nave, frontón y torre
    poli(G,[(640,1010),(640,770),(765,672),(890,770),(890,1010)],.55,1);poli(G,[(890,1010),(890,610),(1000,610),(1000,1010)],.48,1);poli(G,[(878,612),(945,490),(1012,612)],.4,1)
    poli(G,[(942,492),(942,440),(948,440),(948,492)],.6,.7);poli(G,[(926,462),(926,456),(964,456),(964,462)],.6,.7);poli(G,[(735,1010),(735,880),(765,850),(795,880),(795,1010)],.1,1)
    for a in(690,765,840):poli(G,[(a-12,810),(a-12,770),(a+12,770),(a+12,810)],.15,1)
    poli(G,[(922,700),(922,655),(968,655),(968,700)],.1,1)
    # el objeto, oscuro e inclinado, con la luz arriba
    cx,cy=1290,360;d=np.hypot(X-cx,Y-cy+110);G+=(1-G)*.5*np.exp(-d/190)
    t,A=pinta(lambda p:elip(p,(1,.36,1)),440,1.1,rz(-17)@rx(12),amb=.17,dif=.3,bri=.5,L=(-.2,.95,-.3));pega(G,t,A,cx,cy);luz(G,cx+22,cy-82,17,1,7)
    for f,xx,al,g in(('t0.png',1100,250,1),('t1.png',560,225,0),('j1.png',1215,225,0),('t3.png',470,250,0),('t2.png',1420,235,0)):gente(G,F+f,xx,1195+al*.1,al,g,.85)
    guarda(G,'paracuru.png')
def anchieta():
    H,W=1280,1920;Y,X=np.mgrid[:H,:W];G=.16+.34*np.clip(Y/760,0,1)**2*np.ones((1,W));estrellas(G,330,4,110);x=np.arange(W)
    perfil(G,430+70*np.sin(x/310.+.6)+34*np.sin(x/120.)+8*np.sin(x/37.),.27,2)
    f=560+.16*(x-900)*(x>900)*-1+46*np.sin(x/210.+2)+6*ruido(1,W,7,1,3,2)[0];perfil(G,f,.13,1.4)
    m=(Y>f[None]);G+=m*.03*ruido(H,W,12,10,5,3)
    # calzada en curva
    poli(G,[(0,1280),(0,1120),(700,860),(1010,800),(1130,806),(1120,850),(1300,1280)],.36,2);poli(G,[(560,1280),(900,905),(1050,815),(1056,815),(925,905),(620,1280)],.75,1)
    for i in range(9):z=(i/8)**1.7;xx,yy=1140+230*z,800+400*z;h=14+70*z;poli(G,[(xx,yy),(xx,yy-h),(xx+5+10*z,yy-h),(xx+5+10*z,yy)],.7,1)
    # autos detenidos, vistos por detrás
    def auto(cx,cy,w):
        h=w*.62;poli(G,[(cx-w*.5,cy),(cx-w*.5,cy-h*.5),(cx-w*.36,cy-h*.56),(cx-w*.27,cy-h),(cx+w*.27,cy-h),(cx+w*.36,cy-h*.56),(cx+w*.5,cy-h*.5),(cx+w*.5,cy)],.1,1.2)
        poli(G,[(cx-w*.25,cy-h*.6),(cx-w*.2,cy-h*.9),(cx+w*.2,cy-h*.9),(cx+w*.25,cy-h*.6)],.3,1)
        for s_ in(-1,1):luz(G,cx+s_*w*.4,cy-h*.36,max(2,w*.028),1,5)
        sombra(G,cx,cy+3,w*.55,w*.05,.5,5)
    for a in((960,842,62),(880,872,84),(770,925,118),(610,1010,170)):auto(*a)
    # objeto luminoso sobre la ladera, junto al árbol
    cx,cy=1420,455;d=np.hypot((X-cx)/1.5,Y-cy);G+=(1-G)*.8*np.exp(-np.maximum(d-35,0)/85)
    t,A=pinta(lambda p:elip(p,(1,.42,1)),190,1.1,rx(-8),amb=.85,dif=.3);pega(G,np.clip(t*1.1,0,1),A,cx,cy)
    arbol(G,1620,570,210,2)
    for f_,xx,pie,al in(('t2.png',790,1100,310),('t3.png',1180,1150,350),('t0.png',1000,1215,400)):gente(G,F+f_,xx,pie,al,f_=='t0.png',.9)
    guarda(G,'anchieta.png')
def arbol(G,x,pie,alto,k,tono=.07):   # copa irregular hecha de muchas hojas
    poli(G,[(x-alto*.03,pie),(x-alto*.015,pie-alto*.6),(x+alto*.015,pie-alto*.6),(x+alto*.03,pie)],tono,1);i=Image.new('L',(G.shape[1],G.shape[0]),0);d=ImageDraw.Draw(i);r=np.random.default_rng(k)
    for _ in range(900):
        a,b=r.uniform(0,6.28),r.uniform(0,1)**.6;u,v=x+alto*.36*b*np.cos(a)*(1+.18*np.sin(3*a+k)),pie-alto*.72+alto*.27*b*np.sin(a);e=r.uniform(2,7);d.ellipse((u-e,v-e*.7,u+e,v+e*.7),fill=255)
    m=n(np.asarray(i,float)/255,.9);G[:]=G*(1-m)+tono*m
def saosebastiao():
    H,W=1280,1920;G=noche_mar(H,W,560,8,.25);Y,X=np.mgrid[:H,:W];estrellas(G,400,11,150);x=np.arange(W)
    perfil(G,np.where(Y[:,:1]*0+x[None]>=0,0,0)[0]+455+70*np.cos((x-900)/330.)*-1+26*np.sin(x/130.)+5*np.sin(x/31.),.13,1.5);b=noche_mar(H,W,560,8,.25);G=np.where(Y>=560,b,G)
    f=840+30*np.sin(x/500.+1)+5*np.sin(x/60.);a=ruido(H,W,40,8,12,3)*.022+.5-.12*(Y-840)/440;m=n(np.clip(Y-f[None]+.5,0,1),2);G=G*(1-m)+a*m
    e=np.exp(-((Y-f[None])/5)**2);G+=(.85-G)*e*.8
    cx,cy=1180,700;d=np.hypot((X-cx)/1.7,(Y-cy));G+=(1-G)*.42*np.exp(-np.maximum(d-130,0)/120)
    sombra(G,cx,cy+165,330,34,.55,14)
    t,A=pinta(lambda p:np.minimum(suma(elip(p,(1,.17,1)),elip(p,(.6,.46,.6),(0,.08,0)),.12),np.minimum(caps(p,(-.45,-.1,-.2),(-.5,-.42,-.25),.05),np.minimum(caps(p,(.45,-.1,-.2),(.5,-.42,-.25),.05),caps(p,(0,-.1,-.5),(0,-.46,-.55),.05)))),760,1.1,rx(-6),amb=.3,dif=.3,bri=.2);pega(G,np.clip(t,0,1),A,cx,cy)
    for k in(-2,-1,1,2):luz(G,cx+k*84,cy-50+5*k*k,9,1,4)
    poli(G,[(cx-34,cy+48),(cx-30,cy-62),(cx+30,cy-62),(cx+34,cy+48)],1,2);poli(G,[(cx-4,cy+45),(cx+4,cy+45),(cx+14,cy+185),(cx+6,cy+185)],.15,1)
    rubio(G,F+'c1.png',965,1010,400,0);rubio(G,F+'v0.png',1390,1015,408,1)
    figura(G,F+'t3.png',560,1215,470,0,.42)
    guarda(G,'saosebastiao.png')
def gente(G,f,x,pie,alto,giro,tono):   # aclara pelo y zapatos para que la silueta no se pierda de noche
    a=np.asarray(Image.open(f).convert('RGBA'),float).copy();a[...,:3]=105+a[...,:3]*.5;t=f'{S}_g{x}.png';Image.fromarray(a.clip(0,255).astype('uint8')).save(t);figura(G,t,x,pie,alto,giro,tono)
def rubio(G,f,x,pie,alto,giro):   # traje claro de una pieza y pelo rubio, largo hasta el cuello
    im=Image.open(f).convert('RGBA');im=im.crop(im.getchannel('A').getbbox());a=np.asarray(im,float).copy();h,w=a.shape[:2];al=a[...,3]>128
    c=int(h*.15);xs=np.nonzero(al[int(h*.05)])[0];m=(xs[0]+xs[-1])/2;r_=(xs[-1]-xs[0])/2;l=a[:c,:,:3].mean(-1);p=al[:c]&(l<105)
    a[:c][p,:3]=205+(l[p]*.4)[:,None];Y,X=np.mgrid[:h,:w]
    q_=(((X-m)/(r_*1.3))**2+((Y-h*.085)/(h*.075))**2<1)&~al;v=200+22*np.sin(X/1.6);a[q_]=np.stack([v,v,v,v*0+255],-1)[q_]
    t=f'{S}_r{x}.png';Image.fromarray(a.clip(0,255).astype('uint8')).save(t);figura(G,t,x,pie,alto,giro,.9)
def konantsevo():
    H,W=1280,1920;Y,X=np.mgrid[:H,:W];G=.72+.2*np.clip(Y/600,0,1)*np.ones((1,W));nubes(G,60,420,5,.5);x=np.arange(W)
    perfil(G,575+10*np.sin(x/240.)+7*ruido(1,W,9,1,3,3)[0],.42,1.2)   # monte al fondo
    i=Image.new('L',(W,H),0);d=ImageDraw.Draw(i)   # dos líneas de alta tensión que se cruzan
    def torre(a,y,h):
        for s_ in(-1,1):d.line([(a+s_*h*.11,y),(a+s_*h*.025,y-h*.72),(a,y-h)],fill=255,width=max(2,int(h*.012)))
        for t_ in(.0,.18,.34,.48,.6):
            w0,w1=h*.11*(1-t_*1.07),h*.11*(1-(t_+.15)*1.07);d.line([(a-w0,y-h*t_),(a+w1,y-h*(t_+.15))],fill=255,width=2);d.line([(a+w0,y-h*t_),(a-w1,y-h*(t_+.15))],fill=255,width=2)
        for u,v in((.72,.2),(.84,.15)):d.line([(a-h*v,y-h*u),(a+h*v,y-h*u)],fill=255,width=max(2,int(h*.012)))
        return[(a-h*.2,y-h*.72),(a+h*.2,y-h*.72),(a-h*.15,y-h*.84),(a+h*.15,y-h*.84)]
    def cable(p,q_):
        t=np.linspace(0,1,40);d.line([(p[0]+(q_[0]-p[0])*u,p[1]+(q_[1]-p[1])*u+abs(q_[0]-p[0])*.09*4*u*(1-u)*.5) for u in t],fill=190,width=2)
    A1,A2,A3=torre(250,640,470),torre(760,612,300),torre(1560,620,360)
    for a,b in zip(A1,A2):cable(a,b)
    for a,b in zip(A2,A3):cable(a,b)
    for a in A1:cable((-200,a[1]-60),a)
    for a in A3:cable(a,(2150,a[1]-70))
    m=n(np.asarray(i,float)/255,.7);m[Y>640]*=.0;G=G*(1-m)+.25*m
    S0=G.copy();hierba(S0,600,.60,.075,6);S0-=.10*np.clip((Y-900)/380,0,1);m=np.clip((Y-600)/8,0,1);G=G*(1-m)+S0*m
    def mata(xx,yy,r_,k):
        r=np.random.default_rng(k);j=Image.new('L',(W,H),0);dd=ImageDraw.Draw(j)
        for _ in range(500):a,b=r.uniform(0,3.14),r.uniform(0,1)**.5;u,v=xx+r_*1.5*b*np.cos(a),yy-r_*b*np.sin(a);dd.ellipse((u-5,v-4,u+5,v+4),fill=255)
        q_=n(np.asarray(j,float)/255,1);G[:]=G*(1-q_)+.24*q_
    for a in((1180,800,70,1),(1720,815,80,2),(1030,790,45,3)):mata(*a)
    # bola de cuatro metros abierta en dos mitades
    sombra(G,1440,905,230,26,.5,10)
    for s_,cx in((-1,1335),(1,1565)):
        t,A=pinta(lambda p:np.maximum(np.maximum(elip(p,(1,1,1)),-elip(p,(.9,.9,.9))),s_*p[...,0]),330,1.1,ry(s_*38)@rz(s_*9),amb=.62,dif=.35,bri=.4);pega(G,np.clip(t*1.05,0,1),A,cx,775)
    d_=np.hypot(X-1450,Y-775);G+=(1-G)*.35*np.exp(-np.maximum(d_-170,0)/70)*(Y<900)
    # la figura: negra, sin cabeza, torso corto y plano, brazos casi hasta el suelo, disco en el pecho
    def ser(p):
        c=suma(elip(p,(.165,.25,.085),(0,.42,0)),caps(p,(-.17,.60,0),(.17,.60,0),.06),.07)
        for s_ in(-1,1):
            c=suma(c,caps(p,(s_*.07,.24,0),(s_*.10,-.93,-.06*s_),.052),.05);c=suma(c,caps(p,(s_*.22,.60,0),(s_*.27,.02,-.03),.042),.04);c=np.minimum(c,caps(p,(s_*.27,.02,-.03),(s_*.26,-.66,-.08),.036))
        return c
    sombra(G,985,1118,120,18,.55,8);t,A=pinta(ser,640,1.05,ry(-14),amb=.13,dif=.2,bri=.3);pega(G,t,A,985,850);luz(G,985,705,17,1,4)
    guarda(G,'konantsevo.png')
def moscu():
    H,W=1280,1920;Y,X=np.mgrid[:H,:W];G=.17+.33*np.clip(Y/820,0,1)**1.6*np.ones((1,W));estrellas(G,380,6,70)
    # media luna enorme, abierta hacia abajo, con borde difuso
    cx,cy=1000,520;R_=np.hypot((X-cx)/1.25,Y-cy);r2=np.hypot((X-cx)/1.25,(Y-cy-95));k=n(((R_<330)&(r2>300)&(Y<700)).astype(float),12);G+=(1-G)*k*.95;G+=(1-G)*n(k,70)*.6
    G+=(1-G)*.16*np.exp(-np.hypot((X-cx)/1.5,(Y-cy-60))/210)
    def bloque(x0,y0,w,h,col,fil,t,k):
        poli(G,[(x0,y0),(x0,y0-h),(x0+w,y0-h),(x0+w,y0)],t,1);r=np.random.default_rng(k);poli(G,[(x0-4,y0-h+5),(x0-4,y0-h-5),(x0+w+4,y0-h-5),(x0+w+4,y0-h+5)],t*.6,.8)
        for a in range(col):
            for b in range(fil):
                u,v=x0+w*(a+.5)/col,y0-h*(b+.55)/fil;e,g=w/col*.24,h/fil*.27;p=[(u-e,v+g),(u-e,v-g),(u+e,v-g),(u+e,v+g)];on=r.random()<.2
                poli(G,p,.96 if on else .09,.7)
                if a%3==1:poli(G,[(u-e*1.7,v+g*1.7),(u-e*1.7,v+g*.5),(u+e*1.7,v+g*.5),(u+e*1.7,v+g*1.7)],t*1.25,.7)
    perfil(G,850+6*np.sin(np.arange(W)/90.),.15,2)
    for a in((-20,905,360,150,12,4,.24,1),(1480,905,480,165,15,4,.24,2),(560,880,300,105,11,4,.27,3),(1000,884,360,112,13,4,.26,4)):bloque(*a)
    S0=G.copy();hierba(S0,900,.22,.03,7);m=np.clip((Y-900)/6,0,1);G=G*(1-m)+S0*m
    for a in((330,1000,300,1),(1700,1010,330,2),(480,960,190,3),(1420,965,200,4)):arbol(G,*a,tono=.06)
    for xx,g_,f_ in((880,0,'t2.png'),(1010,0,'t1.png'),(1110,1,'t3.png')):gente(G,F+f_,xx,1190,300,g_,.85)
    guarda(G,'moscu.png')
def cheliabinsk():
    H,W=1280,1920;Y,X=np.mgrid[:H,:W];hz=700;G=.42+.45*np.clip(Y/hz,0,1)**1.3*np.ones((1,W))
    S0=np.zeros((H,W));suelo(S0,hz,.72,.05,9,150);S0+=.16*np.exp(-(Y-hz)/60.)*(Y>=hz);m=np.clip((Y-hz)/30,0,1);G=G*(1-m)+S0*m
    c=np.clip(ruido(H,W,60,9,17,4)-.8,0,1)*np.clip((Y-hz-20)/120,0,1);G-=.25*c   # bosques en la nieve
    # el objeto, lejos y algo más abajo
    t,A=pinta(lambda p:caps(p,(-.86,0,0),(.86,0,0),.125),230,1.05,amb=.2,dif=.25,bri=.5);pega(G,t,A,1480,690)
    # L-29 visto desde atrás y arriba: ala recta, cabina larga, cola en T
    def ala(p,y,z0,lx,c0,c1,e):
        u=np.clip(abs(p[...,0])/lx,0,1);ch=c0+(c1-c0)*u;qz=(p[...,2]-z0)/ch;k=np.maximum(abs(p[...,0])-lx,0);return np.maximum(np.sqrt((qz*ch)**2+((p[...,1]-y)*ch/e)**2)-ch,k)*.18
    def l29(p):
        f=suma(elip(p,(.105,.115,.62),(0,0,.12)),elip(p,(.07,.075,.5),(0,.01,-.42)),.1);f=suma(f,elip(p,(.062,.085,.27),(0,.095,.22)),.03)
        f=np.minimum(f,ala(p,-.045,.08,.94,.19,.10,.018));f=np.minimum(f,ala(p,.36,-.80,.32,.09,.055,.008))
        q=p-np.array([0,.2,-.74]);f=np.minimum(f,np.maximum(np.maximum(abs(q[...,0])-.014,abs(q[...,1])-.17),abs(q[...,2]+q[...,1]*.35)-.11)*.8)
        for s_ in(-1,1):f=suma(f,elip(p,(.05,.05,.2),(s_*.115,-.01,.14)),.03)
        return f
    col=lambda P:np.where((P[...,1]>.105)&(P[...,2]>.02)&(P[...,2]<.43)&(abs(P[...,0])<.08),.42,1.)*np.where(abs(P[...,2]-.22)<.008,1.3,1.)
    t,A=pinta(l29,1250,1.08,rz(7)@rx(-20)@ry(-62),L=(-.3,.85,-.3),amb=.30,dif=.5,bri=.5,color=col);pega(G,np.clip(t,0,1),A,690,420)
    guarda(G,'cheliabinsk.png')
if __name__=='__main__':globals()[q]()
