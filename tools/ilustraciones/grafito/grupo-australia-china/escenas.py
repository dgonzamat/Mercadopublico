"""Grupo Australia y China: burkes, ca933 y changping. escenas.py <escena> <carpeta con las fotos de Commons> <carpeta de salida>
Hace el montaje en grises; después, lapiz.py (HI=.9). Fotos base en fichas.json."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from objetos import *
from PIL import ImageDraw
q,C,S=sys.argv[1],sys.argv[2]+'/',sys.argv[3]+'/'
FIG='/mnt/project-files/diseno/grafito-tanda-37/'   # figuras hechas con tanda-37/figs.py
n=nd.gaussian_filter
def guarda(G,f):Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(S+f)
def luz(G,x,y,r,f=1.,halo=6):
    Y,X=np.mgrid[:G.shape[0],:G.shape[1]];d=np.hypot(X-x,Y-y);G[:]=np.maximum(G,np.clip((r-d)/2+1,0,1)*f);G+=(1-G)*.55*f*np.exp(-(d/(r*halo*.5))**1.1)
def masc(sh,pts,bl=1.):
    i=Image.new('L',(sh[1],sh[0]),0);ImageDraw.Draw(i).polygon(pts,fill=255);return n(np.asarray(i,float)/255,bl)
def poli(G,pts,v,bl=1.):a=masc(G.shape,pts,bl);G[:]=G*(1-a)+v*a
def estrellas(G,h,k,s=5):
    r=np.random.default_rng(s);e=np.zeros(G.shape);e[r.integers(0,h,k),r.integers(0,G.shape[1],k)]=r.uniform(.25,1,k);G+=n(e,1.1)*5
def ca933():
    im=Image.open(C+'B-747_Air_China.jpg').convert('L').crop((30,190,960,430)).resize((1860,480),3);g=np.asarray(im,float)/255
    v=[(35,262),(45,244),(90,215),(185,170),(235,142),(290,136),(520,146),(640,158),(760,180),(850,197),(1262,216),(1408,42),(1452,48),(1418,232),(1436,240),(1620,230),(1626,236),(1440,262),(1855,252),(1858,262),(1510,285),(1452,326),(1444,352),(1400,372),(1330,380),(1292,362),(1284,322),(1100,366),(1050,384),(990,402),(910,406),(884,378),(700,375),(640,377),(630,392),(560,408),(530,398),(524,376),(300,368),(170,335),(70,290)]
    m=masc(g.shape,v,1.1)
    for x0,y0,x1,y1 in((275,155,312,185),(450,202,495,230),(552,204,696,238),(755,204,1000,246),(1222,242,1290,262),(170,278,222,324)):tapa(g,x0,y0,x1,y1)
    g[95:215,1355:1428]=np.where(masc(g.shape,v)[95:215,1355:1428]>.5,n(np.full(g.shape,.85),1)[95:215,1355:1428],g[95:215,1355:1428])
    f=.10+.42*g                     # de noche
    w=Image.new('L',(1860,480),0);d=ImageDraw.Draw(w)   # ventanillas encendidas
    for a,b,y in((110,336,256),(465,600,262),(732,800,268),(830,880,270),(940,1064,275),(362,500,180),(548,645,188)):
        for x in range(a,b,13):d.rectangle((x,y-5,x+6,y+4),fill=255)
    d.polygon([(190,171),(222,156),(252,158),(252,171)],fill=190);w=n(np.asarray(w,float)/255,.8);f=f*(1-w)+.97*w
    H,W=1240,1920;Y,X=np.mgrid[:H,:W];G=.13+.16*(Y/H)**2;estrellas(G,1000,240)
    rng=np.random.default_rng(2);t=np.zeros((H,W))       # cordones de montañas del desierto, muy abajo
    for k,(y0,am,to) in enumerate(((1075,20,.20),(1120,26,.15),(1175,24,.10))):
        r=y0+am*(n(rng.standard_normal(W),60)*14+n(rng.standard_normal(W),16)*3);a=np.clip((Y-r[None])/3+.5,0,1);G=G*(1-a)+to*a
    cx,cy=560,330                    # punto y anillo, a la derecha y por delante del avión
    u=np.hypot((X-cx)/430,(Y-cy)/225);ab=np.clip((Y-cy)/225*.5+.5,0,1)   # borde cercano más nítido
    an=np.where(u<1,np.exp(-((u-1)/.16)**2),np.exp(-((u-1)/(.035+.10*(1-ab)))**2));G+=(1-G)*an*(.50+.34*ab);G+=(1-G)*.10*(u<1)
    luz(G,cx,cy,26,1,6)
    R=lambda z:np.asarray(Image.fromarray((np.clip(z,0,1)*255).astype('uint8')).resize((1240,320),3).rotate(0),float)/255
    pega(G,R(f),R(m),1230,820);guarda(G,'ca933.png')
def changping():
    Image.open(C+'MingTombsReservoir.jpg').convert('L').crop((380,60,960,285)).save(S+'_m.png');T=base(S+'_m.png');H,W=T.shape
    gy=np.zeros(W,int);T[540:,1340:1400]=T[540:,1270:1330];g=n(T,1.5)
    for x in range(W):
        c=g[:,x];z=np.nonzero(c<np.maximum.accumulate(c)-.045)[0];z=z[z>60];gy[x]=z[0] if len(z) else H//2
    gy=n(nd.median_filter(gy,61).astype(float),2);H2=1260;dy=230;Y,X=np.mgrid[:H2,:W];r=gy+dy;print(gy[::120])
    G=.17+.36*np.clip(Y/690.,0,1)**2.4;estrellas(G,700,220,7)
    M=np.full((H2,W),.3);M[dy:dy+H]=T;M[dy+H-150:dy+H+330]=T[H-500:H-20][:,::-1][:330+150] if 0 else M[dy+H-150:dy+H+330];M=np.clip((M-.2)*.42+.05,.03,.28);a=np.clip((Y-r[None])/2+.5,0,1)
    lx=1010;ly=int(r[lx])-18         # la luz asoma tras la ladera
    d=np.hypot(X-lx,Y-ly);L=(1-G)*.75*np.exp(-(d/150)**1.2);G+=L
    D=np.clip((74-d)/2+.5,0,1);o=np.clip((40-d)/12+.5,0,1);G=G*(1-D)+D*(1-.42*o)
    G=G*(1-a)+M*a;G+=(1-G)*.20*a*np.exp(-((Y-r[None])/26.)**2)*np.exp(-(np.abs(X-lx)/260.)**1.5)
    r2=1010+40*np.sin(X[0]/210.)-120*np.exp(-((X[0]-470)/330.)**2);rng=np.random.default_rng(4);r2+=n(rng.standard_normal(W),9)*14-70   # roca en primer plano, con la textura de la ladera
    a=np.clip((Y-r2[None])/2+.5,0,1);q_=T[330:620,1050:1700];tx=np.asarray(Image.fromarray((q_*255).astype('uint8')).resize((W,860),3),float)/255;tx=tx-n(tx,40);tx=np.concatenate([np.zeros((H2-860,W)),tx]);G=G*(1-a)+np.clip(.16+.9*tx+.16*np.exp(-((Y-r2[None])/16.)**2)-.07*(Y-r2[None])/300,.03,.4)*a
    for f,x,al,gi in(('f_g2',330,330,0),('f_camara',500,335,0),('f_g1',680,325,0)):figura(G,FIG+f+'.png',x,float(r2[x])+14,al,gi,.62,0)
    guarda(G,'changping.png')
def burkes():
    W,H=1920,1240;Y,X=np.mgrid[:H,:W];h=560;G=.12+.14*(Y/h)**2;G[h:]=.07;estrellas(G,h-60,170,9)
    B=np.asarray(Image.open(C+'Manangatang_Mallee_Highway_002.JPG').convert('RGB'),float);b=B[340:482,500:815]/255   # arboleda
    al=n((b[...,2]-b[...,0]<.20).astype(float),.7);gr=b.mean(-1)
    def arb(x0,an,alt,fl,to):
        r=lambda z:np.asarray(Image.fromarray((z*255).astype('uint8')).resize((an,alt),3),float)/255
        g_,a_=r(gr),r(al)
        if fl:g_,a_=g_[:,::-1],a_[:,::-1]
        pega(G,np.clip(np.minimum(g_,.5)*to,0,1),a_,x0+an//2,h+10-alt//2)
    arb(-60,1000,330,1,.36);arb(900,620,170,0,.36);arb(1440,620,230,0,.50)
    vx=880;z=np.clip((Y-h)/(H-h),.001,1)                       # carretera en perspectiva
    u=(X-vx)/z/1000;G[h:]=np.where(Y>=h,.085,G)[h:]
    rng=np.random.default_rng(1);tx=n(rng.standard_normal((H,W)),(2,7));tx/=tx.std()
    suelo=.42+.05*tx;ca=(u>-.62)&(u<1.15);suelo=np.where(ca,.60+.02*tx,suelo*.8);suelo=np.where(np.abs(u+.60)<.02,.95,suelo)
    suelo=np.where((np.abs(u-.27)<.018)&((np.log(z)*3.2%1)<.5),1,suelo);sur=np.abs(((u*6)%1)-.5)<.2;suelo=np.where((u>1.35)&sur,suelo*.7,suelo)
    # haz de los faros: recto y luego torcido hacia la derecha
    t=np.clip((1130-Y)/490.,0,1);cx=1120+820*t**2.1;an=330-170*t;f=np.exp(-((X-cx)/an)**2)*np.clip((Y-h-20)/50,0,1)*(1.05-.15*t)
    G=np.where(Y>h,suelo*(.24+.90*f),G);G+=np.where((Y<=h)&(X>1180),G*.9*np.exp(-((X-1560)/300.)**2)*np.exp(-((h-Y)/110.)),0)
    for k in range(9):                                          # cerca del campo
        zz=.10*1.34**k;x=vx+1.32*1000*zz;y=h+zz*(H-h);al_=150*zz+6
        if x<W:poli(G,[(x-2-5*zz,y-al_*1.5),(x+2+5*zz,y-al_*1.5),(x+2+5*zz,y),(x-2-5*zz,y)],.30+.6*float(f[min(H-1,int(y)),min(W-1,int(x))]),1)
    bx,by=1290,612                                              # luces del campo: tubos, más anchas arriba
    G+=(1-G)*.75*np.exp(-((X-bx)/120.)**2-((Y-by)/22.)**2)
    for k in range(11):
        s=(k-5)/5;x0,x1=bx+s*36,bx+s*112;i=Image.new('L',(W,H),0);ImageDraw.Draw(i).line([(x0,by),(x1,by-300)],fill=255,width=9);e=n(np.asarray(i,float)/255,1.2)
        e*=np.clip((Y-(by-300))/40+.1,0,1);G[:]=G*(1-e)+e*(.98 if k%2 else .74);G+=(1-G)*.22*n(e,14)
    tb=1085+30*((X[0]-960)/960.)**2;a=np.clip((Y-tb[None])/2+.5,0,1);G=G*(1-a)+(.05+.05*np.exp(-((Y-tb[None])/9.)**2)*4)*a   # tablero
    i=Image.new('L',(W,H),0);d=ImageDraw.Draw(i);d.ellipse((1010,985,1630,1605),outline=255,width=30);d.line([(1040,1290),(1600,1290)],fill=255,width=26);e=n(np.asarray(i,float)/255,1.3);G=G*(1-e)+.20*e
    d=np.hypot(X-1320,Y-1295);G+=.35*np.exp(-((d-297)/4.)**2)*(Y<1250)
    guarda(G[40:],'burkes.png')
globals()[q]()
