"""Tanda 48 (Canadá y Reino Unido). escenas.py <escena> <carpeta con las fotos de Commons> <carpeta de salida>
Montaje en grises; después, lapiz.py (HI en fichas.json) y publica.py. Fotos base en fichas.json; copias en /mnt/project-files/diseno/grafito-tanda-48."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from objetos import *
from PIL import ImageDraw
q,C,S=sys.argv[1],sys.argv[2]+'/',sys.argv[3]+'/'
n=nd.gaussian_filter
def guarda(G,f):Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(S+f)
def recorte(f,x0,y0,x1,y1,w=1920,esp=0):
    a=Image.open(C+f).convert('L').crop((x0,y0,x1,y1))
    if esp:a=a.transpose(Image.FLIP_LEFT_RIGHT)
    return np.asarray(a.resize((w,round(w*a.height/a.width)),Image.LANCZOS),float).copy()/255
def poli(H,W,P,bl=1.2):
    i=Image.new('L',(W,H));ImageDraw.Draw(i).polygon([tuple(p) for p in P],fill=255);return n(np.asarray(i,float)/255,bl)
def mancha(G,x,y,sx,sy,f,a=0.):
    Y,X=np.mgrid[:G.shape[0],:G.shape[1]];c,s=np.cos(np.radians(a)),np.sin(np.radians(a));u=(X-x)*c+(Y-y)*s;v=-(X-x)*s+(Y-y)*c;G+=(1-np.clip(G,0,1))*f*np.exp(-((u/sx)**2+(v/sy)**2))
def ruido(H,W,e,s):
    r=np.random.default_rng(s);a=sum(n(r.standard_normal((H,W)),k)*k*p for k,p in((e,1),(e/2,.6),(e/4,.35)));return a/np.abs(a).max()
def luz(G,x,y,t,rayos=0):
    mancha(G,x,y,70*t,60*t,.30);mancha(G,x,y,26*t,22*t,.6);mancha(G,x,y,11*t,11*t,1.)
    for a in range(rayos):mancha(G,x,y,95*t,2.6*t,.55,180*a/rayos+12)
def sabre():
    PL=[(180,285),(185,270),(205,262),(262,260),(285,250),(303,245),(318,185),(330,140),(392,152),(402,230),(406,270),(420,278),(520,295),(596,304),(618,300),(624,252),(634,247),(646,252),(650,280),(735,234),(750,240),(690,300),(668,325),(655,338),(752,387),(745,391),(655,348),(640,366),(560,380),(460,386),(703,576),(703,583),(690,588),(655,586),(610,562),(330,370),(250,350),(195,327),(182,308)]
    a=np.asarray(Image.open(C+'f86a.jpg').convert('L'),float).copy()/255
    for x0,y0,x1,y1 in((336,178,378,252),(510,328,654,374),(622,272,690,318)):
        b=a[y0:y1,x0:x1];a[y0:y1,x0:x1]=np.median(b)*.25+.75*n(np.maximum(b,np.median(b)*.95),7)
    yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];m=n((((xx-560)**2/42**2+(yy-500)**2/38**2)<1).astype(float),3);a=a*(1-m)+.66*m
    m=poli(*a.shape,PL,.8);return a[130:595,170:760],m[130:595,170:760]
def goose():
    G=recorte('wing.jpg',0,60,960,660,esp=1);H,W=G.shape;Y,X=np.mgrid[:H,:W]
    al=n((G>.40).astype(float),2);f=lambda x,y:((960-x)*2,(y-60)*2)
    ala=poli(H,W,[f(*p) for p in((0,325),(300,330),(600,326),(780,315),(925,268),(912,335),(800,400),(790,415),(745,410),(745,492),(660,480),(645,550),(480,500),(440,640),(250,560),(160,570),(0,640))],2)
    ci=.10+.14*np.exp(-((Y-150)/60)**2)*(1+0*X);nu=np.clip((Y-190)/200,0,1)*(.10+.16*np.clip(ruido(H,W,45,3)+.25,0,1));F=ci*(Y<1e9)+nu
    r=np.random.default_rng(5)
    for _ in range(60):mancha(F[:140],r.uniform(0,W),r.uniform(0,135),2,2,r.uniform(.3,.8))
    G=F*(1-ala)+np.clip(G*.62,0,.62)*ala
    luz(G,430,1010,1.1,4);luz(G,500,1018,.35);guarda(G,'goose.png')
def macleod():
    G=recorte('cb.jpg',20,470,880,1030);H,W=G.shape;Y,X=np.mgrid[:H,:W];G=np.clip(G*.80,0,1)
    G*=1-.45*np.exp(-(((X-980)/420)**2+((Y-820)/260)**2))
    x,y=560,860;mancha(G,x,y,210,70,.45);u=((X-x)/105)**2+((Y-y)/30)**2;m=n((u<1).astype(float),2);G=G*(1-m)+m;G*=1-.30*n(((u>1)&(u<1.5)).astype(float),3)
    a,m=sabre();k=.80;a,m=[np.asarray(Image.fromarray(z.astype('f')).resize((round(590*k),round(465*k)),Image.LANCZOS)) for z in(a,m)];pega(G,np.clip(a*.92,0,1),m,1560,230);guarda(G,'macleod.png')
def thunder():
    k=1920/560;x0,y0=120,195;G=recorte('cab1.jpg',x0,y0,x0+560,y0+350);H,W=G.shape;Y,X=np.mgrid[:H,:W]
    cx,cy,hw,hh=960,690,400,330   # pantalla del radar meteorológico, agrandada
    for v in ([(152,211),(390,208),(388,270),(340,271),(200,279),(166,296)],[(408,208),(645,211),(629,292),(600,277),(480,270),(408,269)],[(0,210),(128,210),(142,300),(45,368),(0,330)],[(662,211),(768,211),(768,250),(735,346),(655,303)]):m=poli(H,W,[((x-x0)*k,(y-y0)*k) for x,y in v],3);G=G*(1-m)+1.1*m   # bruma tras los vidrios
    G=n(G,1.2)*.72;ma=poli(H,W,[(cx-hw-70,cy-hh-60),(cx+hw+70,cy-hh-60),(cx+hw+70,cy+hh+110),(cx-hw-70,cy+hh+110)],3);G*=1-.55*n(ma,40)
    G=G*(1-ma)+(.34+.10*(cy-Y)/hh+.02*ruido(H,W,4,1))*ma
    for bx in(cx-330,cx-110,cx+110,cx+330):
        R=np.hypot(X-bx,Y-(cy+hh+62));b=n((R<30).astype(float),1.5);G=G*(1-b)+(.62-.006*(Y-cy-hh-62))*b
    p=poli(H,W,[(cx-hw,cy-hh),(cx+hw,cy-hh),(cx+hw,cy+hh),(cx-hw,cy+hh)],3);P=np.full((H,W),.05);ox,oy=cx,cy+hh-30
    R=np.hypot(X-ox,Y-oy);A=np.degrees(np.arctan2(X-ox,oy-Y));v=(np.abs(A)<62)
    for i in(1,2,3):P+=.42*np.exp(-((R-i*190)/3.2)**2)*v
    for a in(-60,-30,0,30,60):P+=.30*np.exp(-((A-a)*np.pi/180*R/2.4)**2)*(R<590)*(R>20)
    x,y=ox+470*np.sin(np.radians(15)),oy-470*np.cos(np.radians(15));z=.5+.5*ruido(H,W,6,8)
    for s in(-1,1):P+=.42*np.clip(1.25-(((X-x-s*72)/78)**2+((Y-y+s*14+10)/26)**2),0,1)**.4*(.7+.5*z)
    c=np.clip(1.2-(((X-x)/44)**2+((Y-y)/36)**2),0,1)**.3;P=P*(1-c)+1.*c
    G=G*(1-p)+P*p;guarda(G,'thunder.png')
def girdle():
    G=recorte('croy.jpg',70,110,905,670);H,W=G.shape;Y,X=np.mgrid[:H,:W];k=1920/835;f=lambda x,y:((x-70)*k,(y-110)*k)
    for x0,y0,x1,y1 in((375,432,440,455),(600,418,662,452)):
        a,b=f(x0,y0);c,d=f(x1,y1);a,b,c,d=map(int,(a,b,c,d));z=G[b:d,a:c];G[b:d,a:c]=n(np.full_like(z,np.median(z)),1)
    hz=f(0,470)[1];G=n(G,.8);cas=n((G<.24).astype(float),2)*(Y<hz+30)*(Y>300);G=np.where(Y<hz,.30+.42*G,.10+.62*G)*(1-.75*np.clip(cas*1.3,0,1))
    for x,y,t in((445,265,.35),(690,222,.35),(560,415,.22),(585,415,.22),(625,425,.2)):luz(G,*f(x,y),t)
    x,y=f(235,505);luz(G,x,y,1.5,3)
    for j in range(16):mancha(G,x+12*np.sin(j*2.1),y+80+j*17,(60+j*5)*(.6+.4*np.cos(j*1.7)),4,.34*(1-j/18))
    guarda(G,'girdle.png')
def silpho():
    G=recorte('silp.jpg',380,370,940,720);H,W=G.shape;Y,X=np.mgrid[:H,:W]
    def s(p):
        c=elip(p,(1,.22,1));c=suma(c,elip(p,(.60,.34,.60),(0,.10,0)),.10);return suma(c,cono(p,-.34,.50,-.1,.66),.06)
    x,y=1010,690;t,A=pinta(s,660,1.12,rx(-20)@rz(-11),amb=.10,dif=.46,bri=.55);t=np.clip(t*(1+.5*n(np.random.default_rng(2).standard_normal(t.shape),9)*3),0,1)
    bor=y+120+22*np.sin(X/37.)+60*ruido(H,W,7,4);ma=1-n((Y>bor).astype(float),1.2)   # la hierba tapa el borde de abajo
    sombra(G,x+20,y+100,350,60,.55,24);pega(G,t,A,x,y,ma)
    lz=np.exp(-(((X-x+20)/640)**2+((Y-y+10)/380)**2));G=G*(.13+1.05*lz);guarda(G,'silpho.png')
def leic():
    G=recorte('terr.jpg',0,0,960,660);H,W=G.shape;Y,X=np.mgrid[:H,:W]
    L=[(0,208),(141,258),(141,147),(258,147),(258,257),(369,315),(366,218),(465,218),(465,315),(532,354),(532,272),(615,272),(615,350),(658,381),(658,337),(732,337),(732,400),(815,452),(960,452),(960,660),(0,660)]
    ca=poli(H,W,[(a*2,b*2) for a,b in L],2);ca=np.maximum(ca,n((G<.42).astype(float),1.2)*(Y<900))
    ci=.20+.22*np.clip(Y/H,0,1)+.05*ruido(H,W,70,2);ca=np.clip(ca,0,1);r=np.random.default_rng(1)
    for _ in range(40):mancha(ci,r.uniform(0,W),r.uniform(0,500),2,2,r.uniform(.3,.8))
    P=[(1180,330),(1710,300),(1500,560)];c=np.mean(P,0);p=poli(H,W,[tuple(c+(np.array(v)-c)*1.28) for v in P],5);ci=ci*(1-.80*p)
    G=ci*(1-ca)+G*.55*ca
    for a,b,w,h in((152,490,60,85),(268,485,52,75),(440,560,36,70)):mancha(G,a*2+w,b*2+h,w*.55,h*.6,.55)
    for v in P:luz(G,*v,1.05)
    guarda(G,'leic.png')
def rosca(G,x,y,t,rot,amb=.34,dif=.45):
    c,A=pinta(lambda p:toro(p@rx(90),.70,.29),t,1.05,rot,amb=amb,dif=dif,bri=.35);pega(G,c,A,x,y)
def ontario():
    H,W=1200,1920;Y,X=np.mgrid[:H,:W];hz=900
    F=.50+.36*np.clip(Y/hz,0,1)+.07*ruido(H,W,90,2);ag=.30+.16*np.clip((Y-hz)/300,0,1)+.10*ruido(H,W,7,3)*np.clip((Y-hz)/90,.15,1);G=n(np.where(Y<hz,F,ag),1.5)
    G=G*(1-.45*np.exp(-((Y-hz+5)/9)**2)*np.clip(.5+1.6*ruido(H,W,120,8)[600][None],0,1))
    c,m=dash8();c,m=[np.asarray(Image.fromarray(z[:,::-1].astype('f')).rotate(-6,Image.BICUBIC).resize((1120,1120),Image.LANCZOS)) for z in(c,m)];pega(G,np.clip(c*.95,0,1),np.clip(m,0,1),800,700)
    rosca(G,1400,300,400,rx(8)@ry(28),.26,.45);guarda(G,'ontario.png')
def dash8():
    D=recorte('dash.jpg',0,0,960,640,w=1380);h,w=D.shape;k=1380/960;Y,X=np.mgrid[:h,:w]
    cie=np.median(D[:120]);al=n((np.abs(D-cie)>.055).astype(float),1.6);al=np.clip(al*2-.3,0,1)   # cielo liso de la foto
    for cx,cy,r in((395,215,62),(165,260,40),(190,375,40)):al*=1-n(((X/k-cx)**2+(Y/k-cy)**2<r*r)&(D>cie-.16)&(Y/k<250),1.)*(cx!=395)
    al=np.maximum(al,poli(h,w,[(a*k,b*k) for a,b in((170,256),(260,262),(360,275),(395,302),(480,318),(560,312),(618,318),(630,352),(600,392),(500,396),(400,386),(250,362),(158,346))],2))
    L=[(0,352),(30,352),(60,342),(150,358),(250,372),(400,395),(500,405),(560,404),(640,390),(760,366),(830,345),(960,345)]
    al*=1-poli(h,w,[(a*k,b*k) for a,b in L+[(960,640),(0,640)]],1)
    fu=poli(h,w,[(a*k,b*k) for a,b in((170,256),(260,262),(360,275),(395,302),(480,318),(560,312),(618,318),(630,352),(600,392),(500,396),(400,386),(250,362),(158,346))],3)   # fuselaje sin letras ni pata del tren
    z=n(nd.grey_dilation(D,(31,45)),12);z=z*np.clip(1.08-.45*np.clip((Y/k-300-.11*(X/k-250))/75,0,1),0,1);D=D*(1-fu)+np.clip(z,0,.95)*fu
    for j in range(22):mancha_=(175+j*18.5,283+j*2.0);a_=((X/k-mancha_[0])/4.)**4+((Y/k-mancha_[1])/5.5)**4<1;D=np.where(a_&(np.abs(X/k-405)>40),.22,D)
    co=poli(h,w,[(a*k,b*k) for a,b in((748,262),(768,158),(842,185),(815,335),(760,330))],3);z=n(D,26);D=D*(1-co)+np.clip(z*.9+.12,0,.8)*co   # deriva sin emblema
    c=np.zeros((1380,1380));m=c.copy();o=(1380-h)//2;m[o:o+h]=al;c[o:o+h]=D;return c,m
def columbia():
    c,m=dash8()
    H,W=1200,1920;Y,X=np.mgrid[:H,:W];G=.13+.16*np.clip(Y/H,0,1)**1.5+.05*np.clip(ruido(H,W,80,4)*(Y/H)*2,-1,1);r=np.random.default_rng(6)
    for _ in range(90):mancha(G,r.uniform(0,W),r.uniform(0,620),2,2,r.uniform(.3,.85))
    mo=np.interp(X[0],[0,200,420,640,860,1100,1320,1560,1760,1920],[1030,985,1040,975,1035,1000,1050,985,1030,1000])+26*ruido(H,W,26,9)[0];t=n((Y>mo[None]).astype(float),2);G=G*(1-t)+(.06+.03*ruido(H,W,8,2)+.07*np.exp(-((Y-mo[None])/16)**2))*t
    pega(G,np.clip(c*.74,0,1),m,1120,690)
    luz(G,330,215,1.35,4)
    guarda(G,'columbia.png')
if q in globals():globals()[q]()
