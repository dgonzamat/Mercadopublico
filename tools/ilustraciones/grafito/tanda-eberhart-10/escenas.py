"""Tanda 10 de Eberhart: epsom, wonthaggi, darling, haiti, groendal, silverton y rosmead. escenas.py <escena> <carpeta con las fotos de Commons> <carpeta de salida>
Hace el montaje en grises; después, lapiz.py (HI=1 en las nocturnas). Fotos base en fichas.json; copias en /mnt/project-files/diseno/grafito-tanda-eberhart-10. FIGURAS = carpeta de figuras."""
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
def linea(G,P,an,t,bl=1.):
    i=Image.new('L',(G.shape[1],G.shape[0]));ImageDraw.Draw(i).line([tuple(p) for p in P],fill=255,width=an,joint='curve');m=n(np.asarray(i,float)/255,bl);G[:]=G*(1-m)+t*m
def rosmead():
    G=recorte('ten3.jpg',0,20,960,640);H,W=G.shape;Y,X=np.mgrid[:H,:W]
    G=G*.62+.02;r=np.random.default_rng(5)   # noche, con el resplandor de la luz vertical
    # cinco agujeros: dos en cada extremo y uno en el centro
    for cx,cy,rx_,ry_ in((470,330,120,34),(1130,300,110,30),(900,520,120,46),(420,760,210,80),(1290,900,290,120)):
        an=np.arctan2((Y-cy)/ry_,(X-cx)/rx_);R=np.hypot((X-cx)/rx_,(Y-cy)/ry_)
        b=1+sum(r.uniform(.03,.08)*np.sin(k*an+r.uniform(0,6.3)) for k in(1,2,3))+.34*ruido(H,W,15,int(cx)+9)+.20*ruido(H,W,5,int(cx)+4);m=n((R<b).astype(float),1.)
        f=.50+.30*ruido(H,W,6,int(cx))+.22*ruido(H,W,2,int(cy));bo=np.clip((R-b+.34-.10*np.clip((Y-cy)/ry_,-1,1))/.1,0,1)*np.clip(.35-(Y-cy)/ry_,0,1);G=G*(1-m)+np.clip(f*(1-.9*bo),0,1)*m   # ceniza; el borde de asfalto hace sombra
        for _ in range(16):   # trozos de asfalto
            a=r.uniform(0,6.3);d=r.uniform(1.15,1.9);x,y=cx+rx_*d*np.cos(a),cy+ry_*d*np.sin(a);t=ry_*r.uniform(.05,.16)
            P=[(x+t*1.7*np.cos(u)*r.uniform(.7,1.2),y+t*np.sin(u)*r.uniform(.7,1.2)) for u in np.linspace(0,6.3,7)];k=poli(H,W,[(u+t*.4,v+t*.5) for u,v in P],2);G*=1-.6*k;k=poli(H,W,P);G=G*(1-k)+.13*k
    # cielo de noche sobre los árboles y luz larga y vertical
    for x,y0,y1,w in((1330,0,200,13),):
        v=np.exp(-((X-x)/w)**2)*np.clip((y1-Y)/40,0,1);G[:]=np.where(Y<250,G*(.45+.55*np.clip((Y-120)/130,0,1)),G);h=np.exp(-((X-x)/130)**2)*np.clip((y1+60-Y)/160,0,1);G+=(1-G)*(.95*v+.38*h)
    G+=(1-G)*.16*np.exp(-(((X-1250)/620)**2+((Y-420)/330)**2))
    figura(G,FIG+'sol1.png',735,1010,560,0,.55,.6)
    guarda(G,'rosmead.png')
def darling():
    G=recorte('d1.jpg',0,0,960,600);H,W=G.shape;Y,X=np.mgrid[:H,:W]
    # cielo alto y más oscuro para que se lea la burbuja
    ci=n(((Y<330)&(G>.72)).astype(float),3);A=np.concatenate([np.tile(n(G[4:20].mean(0),40),(420,1)),G]);H+=420;Y,X=np.mgrid[:H,:W]
    G=A;s=np.clip(1-Y/760,0,1);L_,_=nd.label((G>.66)&(Y<1180));cie=n((L_==L_[3,900]).astype(float),1.5);G=G*(1-cie)+(.80-.34*s+.03*ruido(H,W,90,2))*cie
    tapa(G,800,1340,1190,1500);G[1340:1500,800:1190]*=.55
    cx,cy,R0=1010,300,205;R=np.hypot(X-cx,(Y-cy)*1.0);d=n((R<R0).astype(float),1.3);u=R/R0
    br=.10*u**3+.42*np.exp(-((u-.985)/.016)**2);G+=d*br*(1-G)*1.3
    for a in np.linspace(-1,1,9):   # gajos de plástico
        xx=cx+a*R0*np.sqrt(np.clip(1-((Y-cy)/R0)**2,0,1));G-=d*.07*np.exp(-((X-xx)/2.6)**2)
    mancha(G,cx-75,cy-85,46,24,.85,-42);mancha(G,cx+92,cy+98,60,12,.35,-45)
    t=np.exp(-((u-1.0)/.012)**2);G-=.28*t*(Y>cy)
    linea(G,[(cx-12,cy+R0),(cx-5,cy+R0+34),(cx+6,cy+R0+34),(cx+12,cy+R0)],3,.35)
    # gente en la calle: mira hacia arriba
    for g,x,pie,al,gi,to in(('mira',300,1590,520,0,.5),('sol3',560,1600,600,0,.8),('v0',905,1585,470,0,.0),('senala',1090,1600,590,1,.85),('j5',880,1590,420,0,.75),('sol1',1480,1592,560,0,.9),('j0',1690,1575,400,0,.8)):
        if to:figura(G,FIG+g+'.png',x,pie,al,gi,to,.8)
    guarda(G,'darling.png')
def wonthaggi():
    G=recorte('w1.jpg',0,0,960,718);H,W=G.shape;Y,X=np.mgrid[:H,:W];G=np.clip(G,0,1)
    ho=672;cie=np.clip((ho-Y)/8,0,1);G=G*(1-cie)+(.16+.42*np.clip(Y/ho,0,1)**2.6+.03*ruido(H,W,70,3))*cie;G=np.where(Y>ho,G*.48,G)
    # pasto oscuro en primer término, en lugar de la arena
    b=860+.05*(X-900)+22*np.sin(X/170.)+30*ruido(H,W,26,8)[700][None];m=n(np.clip((Y-b)/18,0,1),2);G=G*(1-m)+(.13+.10*ruido(H,W,5,4)+.07*np.clip((Y-900)/500,0,1))*m
    x,y=1290,285
    mancha(G,x,y,420,330,.40);mancha(G,x,y,150,150,.45);R=np.hypot(X-x,Y-y);d=n((R<74).astype(float),2);G=G*(1-d)+(1-.16*(R/74)**2)*d
    for a,l,w in((205,150,15),(190,110,10),(222,105,11)):   # llamarada al arrancar
        u=(X-x)*np.cos(np.radians(a))-(Y-y)*np.sin(np.radians(a));v=(X-x)*np.sin(np.radians(a))+(Y-y)*np.cos(np.radians(a));G+=(1-G)*.9*np.exp(-(v/(w*(1.2-np.clip((u-60)/l,0,1))))**2)*np.clip((60+l-u)/l,0,1)*(u>50)
    re=np.exp(-((X-x)/90)**2)*(Y>ho)*(Y<b)*(.5+.5*np.sin(Y/3.3));G+=(1-G)*.5*re
    # columpio del parque
    for P in([(250,690),(150,1210)],[(250,690),(345,1215)],[(800,660),(705,1225)],[(800,660),(900,1215)],[(235,688),(815,658)]):linea(G,P,13,.05)
    for x0,x1 in((395,372),(470,447),(600,612),(675,687)):y0=690-(x0-250)*.0545;linea(G,[(x0,y0),(x1,1040)],4,.10)
    for x0,x1 in((365,455),(605,695)):linea(G,[(x0,1042),(x1,1042)],12,.06)
    for g,a,pie,al,gi in(('j5',1040,1350,470,0),('j3',1290,1365,430,0),('j2',1560,1350,500,1),('v0',830,1352,0,0)):
        if al:figura(G,FIG+g+'.png',a,pie,al,gi,.55,0)
    guarda(G,'wonthaggi.png')
def haiti():
    G=recorte('h1.jpg',0,20,960,640);H,W=G.shape;Y,X=np.mgrid[:H,:W];D=G.copy()
    V=(n((D>.86).astype(float),2.5)>.5)&(Y>230)&(Y<640);v=n(V.astype(float),2)*(Y<620);G=np.clip(G*.72,0,1)
    F=.07+.10*np.clip((Y-260)/330,0,1);r=np.random.default_rng(2)
    for _ in range(60):mancha(F[:520],r.uniform(0,W),r.uniform(220,500),1.8,1.8,r.uniform(.3,.9))
    nu=poli(H,W,[(0,560),(200,530),(420,545),(640,520),(900,548),(1200,525),(1500,540),(1920,520),(1920,640),(0,640)],12);F=F*(1-nu)+.20*nu
    x,y=720,352   # cuerpo difuso de frente, con cinco luces en fila
    mancha(F,x,y,235,80,.50);mancha(F,x,y,150,46,.35)
    for i in range(5):mancha(F,x-104+52*i,y+2,13,10,1.)
    G=G*(1-v)+F*v
    gl=np.exp(-(((X-x)/520)**2+((Y-600)/240)**2));G+=(1-G)*.10*gl*(1-v);guarda(G,'haiti.png')
def silverton():
    a=recorte('b3.jpg',250,412,960,645);h,W=a.shape;su=560;r=np.random.default_rng(3)
    G=np.concatenate([np.full((su,W),.1),a*.50]);H=su+h;Y,X=np.mgrid[:H,:W]
    cie=n((((a>.60)&(np.arange(h)[:,None]<95)).astype(float)),2);m=np.concatenate([np.ones((su,W)),cie]);G=G*(1-m)+(.09+.10*np.clip(Y/su,0,1)**2)*m
    for _ in range(90):mancha(G[:su],r.uniform(0,W),r.uniform(0,su-40),1.9,1.9,r.uniform(.3,.9))
    fx,fy=760,905
    G+=(1-G)*.55*np.exp(-(((X-fx)/560)**2+((Y-fy)/120)**2))*(Y>su+70);mancha(G,fx,fy-180,330,330,.34)
    mancha(G,fx,fy,170,24,.9)
    for i in range(46):   # asfalto en llamas
        x=fx+r.normal(0,85);al=r.uniform(50,165)*(1-abs(x-fx)/260);an=r.uniform(9,19)
        if al<15:continue
        t=np.clip((fy+8-Y)/al,0,1);o=x+12*np.sin(Y/17+i)*t;G+=(1-G)*.8*np.exp(-((X-o)/(an*(1.05-t)))**2)*((Y<fy+8)&(Y>fy-al))*(1-t)**.5
    def s(p):   # trompo
        c=suma(elip(p,(1,.30,1),(0,.06,0)),cono(p,-.62,.10,0,.66),.14);return suma(c,elip(p,(.34,.24,.34),(0,.30,0)),.12)
    cx,cy=760,430;t,A=pinta(s,620,1.15,rx(9)@rz(6),L=(-.2,-.9,-.5),amb=.20,dif=.42,bri=.30);pega(G,np.clip(t,0,1),A,cx,cy)
    for dx in(-58,54):   # dos aberturas con fuego
        x0,y0=cx+dx,cy+92;al=170;t=np.clip((Y-y0)/al,0,1);o=x0+10*np.sin(Y/15+dx)*t;G+=(1-G)*.95*np.exp(-((X-o)/(19*(1-.8*t)))**2)*((Y>=y0-6)&(Y<y0+al))*(1-t)**.6
    for g,x,al,gi,to in(('sol1',1330,560,0,.38),('sol3',1610,580,1,.38)):figura(G,FIG+g+'.png',x,H-18,al,gi,to,0)
    guarda(G,'silverton.png')
def epsom():
    a=recorte('e1.jpg',0,960,960,1330);h,W=a.shape;su=420;H=h+su;r=np.random.default_rng(6)
    D=np.concatenate([np.tile(n(a[2:20].mean(0),40),(su,1)),a]);Y,X=np.mgrid[:H,:W]
    cie=n((D>.56).astype(float),1.5)*(Y<su+390);G=D*.34;G=G*(1-cie)+(.13+.12*np.clip(Y/700,0,1))*cie
    for _ in range(110):mancha(G[:620],r.uniform(0,W),r.uniform(0,600),1.9,1.9,r.uniform(.25,.8)*1.)
    G=np.where((1-cie)>.5,np.minimum(G,D*.34+.02),G)
    cx,cy=560,470
    hz=np.exp(-(((X-cx)/470)**2+((Y-(cy+330))/330)**2));G+=(D*1.0)*(1-cie)*hz*.95;G+=(1-G)*.16*np.exp(-(((X-cx)/620)**2+((Y-cy)/300)**2))
    def s(p):
        c=suma(elip(p,(1,.17,1),(0,0,0)),elip(p,(.42,.22,.42),(0,.12,0)),.1);return c
    t,A=pinta(s,900,1.1,rx(-9),L=(0,-.9,-.3),amb=.22,dif=.35,bri=.1);pega(G,t,A,cx,cy)
    for f,(k,dy) in enumerate(((10,40),(9,58),(8,75),(7,90),(6,103))):   # focos en hileras de 10, 9, 8, 7 y 6
        w=300*(1-.13*f)
        for i in range(k):mancha(G,cx-w+2*w*i/(k-1),cy+dy-14+10*np.cos((i/(k-1)-.5)*3),11-f*.6,7.5,1.)
    for dx in(-210,0,215):   # tres patas
        linea(G,[(cx+dx*.8,cy+95),(cx+dx*1.08,cy+230)],12,.10)
    for dx,w in((-180,120),(0,150),(190,120)):G+=(1-G)*.20*np.exp(-((X-cx-dx*(1+(Y-cy)/500))/(w*(.4+(Y-cy)/420+1e-3)))**2)*np.clip((Y-cy-110)/60,0,1)*np.clip((cy+430-Y)/260,0,1)
    for g,x,al,gi in(('t3',1380,470,1),('senala',1570,500,1),('sol1',1740,480,0)):mancha(G,x,H-240,80,210,.10);figura(G,FIG+g+'.png',x,H-12,al,gi,.55,0)
    guarda(G,'epsom.png')
def groendal():
    G=recorte('g2.jpg',0,0,640,400);H,W=G.shape;Y,X=np.mgrid[:H,:W];G=np.clip(G*.95+.05,0,1)
    x,y=905,790;mancha(G,x,y,60,40,.6);mancha(G,x,y,20,13,1.)   # brillo entre los árboles
    P=[(1270,830),(1365,710),(1450,600),(1530,500),(1600,410),(1660,335)]   # cerca cuesta arriba
    al=[92,80,68,58,48,40]
    for (a,b),t in zip(P,al):linea(G,[(a,b),(a,b-t)],max(4,int(t/11)),.06)
    for f in(.35,.62,.9):linea(G,[(a,b-t*f) for (a,b),t in zip(P,al)],3,.10)
    for x,pie,t,m_ in((1215,760,150,1),(1310,655,128,0),(1390,560,110,0)):
        so=np.exp(-(((X-x)/(t*.5))**2+((Y-pie+t*.5)/(t*.75))**2));G*=1-.45*so   # ladera en sombra detrás
        an=np.interp(Y,[pie-t*.84,pie-t*.76,pie-t*.42,pie],[t*.05,t*.15,t*.12,t*.10]);to=(np.abs(X-x)<an)*(Y>pie-t*.84)*(Y<pie);cu=np.hypot((X-x)/(t*.075),(Y-(pie-t*.90))/(t*.10))<1;A=n((to|cu).astype(float),.8)
        T=.98-.45*np.clip((X-x)/(t*.13),0,1)-.35*(np.abs(X-x)<2)*(Y>pie-t*.42);G=G*(1-A)+T*A   # figura sin brazos, erguida
        ca=n((np.hypot((X-x)/(t*.042),(Y-(pie-t*.885))/(t*.055))<1).astype(float),.8);G=G*(1-ca)+.42*ca
        if m_:k=poli(H,W,[(x-62,pie-62),(x-24,pie-62),(x-24,pie-28),(x-62,pie-28)],.8);G=G*(1-k)+.92*k
        ma=n((np.hypot((X-x)/(t*.42),(Y-pie-4)/(t*.20))<1+.5*ruido(H,W,7,int(x))).astype(float),1.5);G=G*(1-ma)+(.30+.45*ruido(H,W,4,3))*ma   # el matorral tapa los pies
    for g,x,a,gi in(('j1',470,540,1),('j5',720,570,0),('j0',270,480,0),('j3',930,450,0)):figura(G,FIG+g+'.png',x,H+60,a,gi,.75,0)
    guarda(G,'groendal.png')
if __name__=='__main__':globals()[q]()
