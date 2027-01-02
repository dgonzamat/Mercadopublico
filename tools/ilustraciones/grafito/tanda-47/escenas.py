"""Tanda 47: barbados, lapaz, qarun, chortiatis y maiquetia. escenas.py <escena> <carpeta con las fotos de Commons> <carpeta de salida>
Hace el montaje en grises; después, lapiz.py (HI=1 en barbados, .8 en chortiatis, .72 en qarun y maiquetia). Fotos base en fichas.json (rad2, ill5, cab1, cho2, mai1; f86a = F-86F.jpg); copias en /mnt/project-files/diseno/grafito-tanda-47. FIGURAS = carpeta de figuras."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from objetos import *
from PIL import ImageDraw
q,C,S=sys.argv[1],sys.argv[2]+'/',sys.argv[3]+'/'
FIG=os.environ.get('FIGURAS','figuras')+'/'
n=nd.gaussian_filter
def guarda(G,f):Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(S+f)
def recorte(f,x0,y0,x1,y1,w=1920):
    a=Image.open(C+f).convert('L').crop((x0,y0,x1,y1));return np.asarray(a.resize((w,round(w*a.height/a.width)),Image.LANCZOS),float).copy()/255
def poli(H,W,P,bl=1.2):
    i=Image.new('L',(W,H));ImageDraw.Draw(i).polygon([tuple(p) for p in P],fill=255);return n(np.asarray(i,float)/255,bl)
def mancha(G,x,y,sx,sy,f,a=0.):
    Y,X=np.mgrid[:G.shape[0],:G.shape[1]];c,s=np.cos(np.radians(a)),np.sin(np.radians(a));u=(X-x)*c+(Y-y)*s;v=-(X-x)*s+(Y-y)*c;G+=(1-np.clip(G,0,1))*f*np.exp(-((u/sx)**2+(v/sy)**2))
def ruido(H,W,e,s):
    r=np.random.default_rng(s);a=sum(n(r.standard_normal((H,W)),k)*k*p for k,p in((e,1),(e/2,.6),(e/4,.35)));return a/np.abs(a).max()
def barbados():
    k=1920/580;G=recorte('rad2.jpg',0,172,580,558);H,W=G.shape
    f=lambda x,y:((x)*k,(y-172)*k)
    cx,cy=f(282,378);ex=np.array([138,20.])*k;ey=np.array([-18,-172.])*k   # este y norte sobre la pantalla inclinada
    Y,X=np.mgrid[:H,:W];M=np.linalg.inv(np.stack([ex,ey],1));E=M[0,0]*(X-cx)+M[0,1]*(Y-cy);N=M[1,0]*(X-cx)+M[1,1]*(Y-cy);R=np.hypot(E,N)
    d=n((R<1.06).astype(float),3);P=np.full((H,W),.05)
    for r in np.arange(1,6)/5:P+=.50*np.exp(-((R-r)/.0075)**2)
    az=(np.degrees(np.arctan2(E,N))-118)%360;P+=.30*np.exp(-((360-az)/42))*(R<1)
    esc=35.;p=lambda m,o:(cx+ex[0]*m/esc+ey[0]*o/esc,cy+ex[1]*m/esc+ey[1]*o/esc)
    la0,lo0=13.075,-59.49;CO=[(13.335,-59.62),(13.30,-59.65),(13.25,-59.645),(13.18,-59.64),(13.10,-59.63),(13.075,-59.61),(13.06,-59.575),(13.045,-59.53),(13.06,-59.49),(13.08,-59.45),(13.13,-59.425),(13.17,-59.435),(13.20,-59.49),(13.23,-59.535),(13.28,-59.565),(13.325,-59.595)]
    i=Image.new('L',(W,H));ImageDraw.Draw(i).line([p((b-lo0)*67.3,(a-la0)*69) for a,b in CO+CO[:2]],fill=255,width=9,joint='curve');P+=.75*n(np.asarray(i,float)/255,1.5)
    for m,o in((13,-17),(15.5,-16),(14,-19.5),(19,-13),(21,-15),(22,-11.5),(9,-23),(11.5,-25),(8,-26.5),(24,-19),(26,-17)):   # cuatro grupos con estela de hasta cinco millas
        u=np.array([m,o])/np.hypot(m,o)
        for t in np.linspace(0,5,30):x,y=p(m+u[0]*t,o+u[1]*t);mancha(P,x,y,5+t*.5,5+t*.5,.20*(1-t/6.2))
        x,y=p(m,o);mancha(P,x,y,13,10,1.,8)
    G=G*(1-d)+P*d;b_=(396+.14*(Y/k))*k;m=n(np.clip((X-b_)/(6*k)+.5,0,1),6);G=G*(1-m*(1-d))+(.07+.05*np.exp(-((X-b_-60)/50)**2)+.03*ruido(H,W,60,1))*m*(1-d);guarda(G,'barbados.png')
def lapaz():
    G=recorte('ill5.jpg',0,0,640,384);H,W=G.shape;G=np.clip(G*1.5+.06,0,1)**.8;Y,X=np.mgrid[:H,:W]
    def s(p):
        c=suma(elip(p,(1,.34,1)),cono(p,-.95,.03,0,.62),.12);c=suma(c,elip(p,(.20,.34,.20),(0,.34,0)),.10);return c
    def col(P):
        a=np.degrees(np.arctan2(P[...,2],P[...,0]))%36;return np.where((abs(P[...,1]-.05)<.075)&(abs(a-18)<8),.25,1.)
    X0,Y0=640,215;g=np.exp(-(((X-X0)/330)**2+((Y-Y0)/210)**2));G+=(1-G)*.75*g
    t,A=pinta(s,360,1.15,rx(-10)@rz(8),amb=.38,dif=.5,color=col);pega(G,t,A,X0,Y0)
    PL=[(180,285),(185,270),(205,262),(262,260),(285,250),(303,245),(318,185),(330,140),(392,152),(402,230),(406,270),(420,278),(520,295),(596,304),(618,300),(624,252),(634,247),(646,252),(650,280),(735,234),(750,240),(690,300),(668,325),(655,338),(752,387),(745,391),(655,348),(640,366),(560,380),(460,386),(703,576),(703,583),(690,588),(655,586),(610,562),(330,370),(250,350),(195,327),(182,308)]
    a=np.asarray(Image.open(C+'f86a.jpg').convert('L'),float).copy()/255
    for x0,y0,x1,y1 in((336,178,378,252),(510,328,654,374),(622,272,690,318)):   # sin las marcas estadounidenses
        b=a[y0:y1,x0:x1];a[y0:y1,x0:x1]=np.where(True,np.median(b)*.25+.75*n(np.maximum(b,np.median(b)*.95),7),b)
    for (x,y) in((560,500),):
        yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];m=n((((xx-x)**2/42**2+(yy-y)**2/38**2)<1).astype(float),3);a=a*(1-m)+.66*m
    m=poli(*a.shape,PL,.8);k=1.0;a=a[130:595,170:760];m=m[130:595,170:760]
    a,m=[np.asarray(Image.fromarray(z.astype('f')).resize((round(590*k),round(465*k)),Image.LANCZOS)) for z in(a,m)];pega(G,a,m,1400,520);guarda(G,'lapaz.png')
def qarun():
    x0,y0=100,95;k=1920/600;G=recorte('cab1.jpg',x0,y0,700,455);H,W=G.shape;G=np.clip(G,0,1)**.9*.55;Y,X=np.mgrid[:H,:W]
    V=[[(152,211),(390,208),(388,270),(340,271),(200,279),(166,296)],[(417,208),(645,211),(629,292),(600,277),(480,270),(417,269)],[(0,210),(128,210),(142,300),(45,368),(0,330)],[(662,211),(768,211),(768,250),(735,346),(655,303)],[(62,135),(114,135),(114,164),(62,160)],[(166,150),(232,150),(228,166),(166,166)],[(575,152),(634,152),(634,170),(580,166)],[(676,144),(728,144),(728,168),(678,168)]]
    m=np.zeros((H,W))
    for p in V:m=np.maximum(m,poli(H,W,[((x-x0)*k,(y-y0)*k) for x,y in p],2))
    F=np.clip(.10+.10*(Y-300)/400,.07,.22);r=np.random.default_rng(4)
    for _ in range(70):mancha(F,r.uniform(0,W),r.uniform(330,600),2.2,2.2,r.uniform(.3,.9))
    f=lambda x,y:((x-x0)*k,(y-y0)*k);an=np.degrees(np.arctan2(40,-395))
    for x,y,t in((283,249,1.7),(312,234,1.6),(350,240,.95),(372,229,.9),(440,236,.95),(478,224,.8),(520,232,.85),(566,221,.8)):
        a,b=f(x,y)
        for j in range(26):mancha(F,a+j*6.*t,b-j*.9*t,10*t*(1-j/34),4.2*t*(1-j/34),.42*(1-j/27))
        mancha(F,a,b,34*t,28*t,.22);mancha(F,a,b,12*t,10*t,1.)
    G+=.10*np.exp(-((Y-620)/120)**2)*(1-m)*np.clip(G*4,0,1);G=G*(1-m)+F*m;guarda(G,'qarun.png')
def chortiatis():
    G=recorte('cho2.jpg',0,60,960,600);H,W=G.shape;Y,X=np.mgrid[:H,:W];G=np.clip(G*np.where(Y<330,.75,1.25)+.30*np.exp(-((Y-760)/150)**2),0,1);r=np.random.default_rng(7)
    z=G[690:900];zy,zx=np.mgrid[:210,:W]
    for _ in range(150):
        a,b=r.uniform(0,W),r.uniform(10,200);i,j=int(b),int(a);z[max(0,i-3):i+4,max(0,j-3):j+4]+=r.uniform(.25,.8)*np.exp(-((zy[:7,:7]-3)**2+(zx[:7,:7]-3)**2)/3.)[:z[max(0,i-3):i+4,max(0,j-3):j+4].shape[0],:z[max(0,i-3):i+4,max(0,j-3):j+4].shape[1]]
    for x,y,t in((430,290,1.35),(740,215,1.),(1040,270,1.6),(1330,200,1.05),(1560,310,1.25)):   # peras o «paracaídas hechos de llamas»
        mancha(G,x,y,120*t,110*t,.30)
        u=(X-x)/t;v=(Y-y)/t;an=np.where(v>0,46*np.sqrt(np.clip(1-(v/48)**2,0,1)),46*np.clip(1+v/92,0,1)**1.15)
        on=5*np.sin(v/8+x)+3*np.sin(v/4.3);A=n(np.clip((an-np.abs(u-on*(v<0)*np.clip(-v/60,0,1)))/5+.5,0,1)*((v>-92)&(v<48)),1.5)
        T=1.0-.34*np.clip(np.abs(u)/46,0,1)**2-.28*np.clip((v+20)/70,0,1)*(.6+.4*np.sin(u/6));G=G*(1-A)+T*A
    t=np.clip((Y-(930+25*np.sin(X/190.)+10*ruido(H,W,30,2)))/12,0,1);G=G*(1-t)+(.12+.05*ruido(H,W,7,3))*t
    for g,x,pie,al,gi in(('t3',330,1190,500,0),('t1',520,1180,455,0),('t2',860,1200,495,0),('t0',1260,1195,505,0),('t3',1450,1185,480,1)):figura(G,FIG+g+'.png',x,pie,al,gi,.62,0)
    guarda(G,'chortiatis.png')
def maiquetia():
    G=recorte('mai1.jpg',0,330,960,905);H,W=G.shape;Y,X=np.mgrid[:H,:W];D=G
    c=(Y<700)&(D>.50)&(D<.80);s=n(c.astype(float),2);G=np.where(D>.8,.50,D*.52)   # de día a noche
    ed=poli(H,W,[(770,640),(770,440),(780,360),(960,360),(1010,440),(1200,475),(1210,470),(1425,470),(1425,505),(1505,510),(1420,600),(1490,740),(770,740)],2);av=poli(H,W,[(1415,610),(1480,560),(1600,530),(1920,540),(1920,770),(1760,780),(1560,770),(1425,640)],2);ed=ed*n(((D>.80)|(D<.45)).astype(float),1.2);ed=np.clip(ed*1.5,0,1);el=np.clip(n((D<.42).astype(float),1.5)*1.4,0,1)*(Y<700);ci=(Y<665)*(1-np.maximum(ed,av))
    ci=n(ci,2)*(1-el);ce=.10+.10*np.clip(Y/665,0,1);G=G*(1-ci)+ce*ci;G=np.where(Y>745,G*.8,G)
    mo=poli(H,W,[(1500,540),(1620,470),(1760,430),(1920,405),(1920,560),(1500,600)],3)*(1-av)*(1-ed);G=G*(1-mo)+.07*mo
    for x0,y0,x1,y1 in((795,397,942,436),(1035,505,1170,595),(1020,650,1200,720),(850,575,870,605),(1365,545,1425,570)):
        b=D[y0:y1,x0:x1];G[y0:y1,x0:x1]=.35+.65*np.clip(1.25-b,0,1)*(b<.9)
    mancha(G,870,418,110,40,.25);mancha(G,1120,690,300,70,.35);mancha(G,1120,800,420,60,.22)
    r=np.random.default_rng(3)
    for _ in range(45):mancha(G[:420],r.uniform(900,W),r.uniform(0,400),2,2,r.uniform(.3,.8))
    cx,cy,R0=330,600,345;R=np.hypot(X-cx,Y-cy)   # pantalla de radar en primer término
    b=n((R<R0+75).astype(float),1.5);ca=.16+.14*np.clip(-(X-cx+Y-cy)/(R+1),-1,1)*np.exp(-((R-R0-50)/22)**2);G=G*(1-b)+ca*b
    so=np.exp(-np.clip(R-R0-75,0,None)/40)*(R>R0+75);G*=1-.5*so
    for a in range(0,360,10):
        u,v=np.cos(np.radians(a)),np.sin(np.radians(a));mancha(G,cx+u*(R0+22),cy+v*(R0+22),10 if a%30==0 else 6,2.5,.8,a)
    P=np.full((H,W),.05)
    for q_ in(.25,.5,.75,1):P+=.34*np.exp(-((R/R0-q_)/.006)**2)
    az=(np.degrees(np.arctan2(X-cx,cy-Y))+38)%360;P+=.30*np.exp(-(360-az)/40)
    co=np.interp(X,[-20,100,180,260,330,420,540,700],[590,605,590,612,600,622,606,625]);co=co+14*ruido(H,W,14,11)[600][None];P+=.55*np.exp(-((Y-co)/4.5)**2);P+=.16*np.clip(ruido(H,W,10,5)*3,0,1)*((Y>co+15)&(Y<co+120))   # costa y cerros al sur
    for s_ in(0,62):   # dos ecos: cuatro vueltas de antena, hacia el noroeste
        for j,(x,y) in enumerate(((500,750),(410,660),(320,570),(230,480))):mancha(P,x+s_,y-s_*.55,19,10,(.25,.42,.65,1.)[j],45)
    d=n((R<R0).astype(float),1.5);G=G*(1-d)+P*d;guarda(G,'maiquetia.png')
globals()[q]()
