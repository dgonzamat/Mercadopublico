"""Europa (Eberhart, 2 ene 2027). escenas.py <escena> <carpeta con las fotos de Commons> <carpeta de salida>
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
def masc(G,pts,bl=1.):
    i=Image.new('L',(G.shape[1],G.shape[0]),0);d=ImageDraw.Draw(i)
    for p in pts:d.polygon(p,fill=255)
    return n(np.asarray(i,float)/255,bl)
def poli(G,pts,v,bl=1.):a=masc(G,[pts],bl);G[:]=G*(1-a)+v*a
def estrellas(G,hasta,k,N=150):
    r=np.random.default_rng(k);e=np.zeros(G.shape);e[r.integers(0,hasta,N),r.integers(0,G.shape[1],N)]=r.uniform(.3,1,N);G+=n(e,1.1)*5*(G<.4)
def ruido(h,w,ex,ey,k,oct=4):
    r=np.random.default_rng(k);N=np.zeros((h,w));a=1.
    for o in range(oct):g=n(r.standard_normal((h,w)),(max(.6,ey/2**o),max(.6,ex/2**o)));N+=a*g/g.std();a*=.55
    return N/N.std()
def suelo(G,y0,tono,con,k,ex=60):
    H,W=G.shape;h=H-y0;T=[0,.12,.35,1];N=[ruido(h,W,ex*(.15+t),3+10*t,k+7*a,3) for a,t in enumerate(T)];v=np.linspace(0,1,h)
    p=[np.interp(v,T,np.eye(4)[a])[:,None] for a in range(4)];G[y0:]=tono+con*sum(a*b for a,b in zip(p,N))/np.sqrt(sum(a*a for a in p))
def lisboa():   # cabina de un 707: la fila de luces ocupa las dos ventanillas delanteras
    G=base(C+'cab4.jpg');H,W=G.shape;Y,X=np.mgrid[:H,:W];G=np.clip(G*1.15+.02,0,1)
    v=masc(G,[[(32,470),(110,418),(252,414),(288,608),(95,738),(30,600)],[(298,416),(780,410),(780,542),(600,542),(395,562),(332,602)],[(834,410),(1306,416),(1256,584),(1212,556),(1000,542),(834,542)],[(1314,414),(1535,432),(1548,470),(1500,690),(1440,662),(1298,600)],[(1572,470),(1655,505),(1655,760),(1570,760)],[(110,255),(240,255),(236,335),(120,320)],[(320,290),(545,300),(550,340),(325,350)],[(1090,295),(1280,300),(1275,345),(1090,335)],[(1345,280),(1480,285),(1480,345),(1350,345)]],1)
    noche=.05+.2*np.clip((Y-400)/190,0,1)**2;G=G*(1-v)+noche*v
    L=np.zeros((H,W))   # seis paños de luz blanca
    for k in range(6):
        a=352+k*148;i=Image.new('L',(W,H),0);ImageDraw.Draw(i).rounded_rectangle((a,452+2*abs(k-2.5),a+136,506-2*abs(k-2.5)),18,fill=255);L+=np.asarray(i,float)/255
    d=v*(X>290)*(X<1310);L=n(L,1.5)*d;G+=(1-G)*np.clip(n(L,26)*1.5,0,.75)*d;G=G*(1-L)+L
    br=np.exp(-((Y-575)/70)**2)*np.exp(-((X-800)/420)**2)*(1-v);G+=br*.35*(.25+G)   # reflejo en el tablero
    for cx,cy,r in((1362,640,64),(262,770,70)):   # copiloto y capitán, de espaldas
        g0=G.copy()
        a=n((((X-cx)/r)**2+((Y-cy)/(r*1.22))**2<1).astype(float),1.5);t=.09+.16*np.clip(((1 if cx<800 else -1)*(X-cx))/r,0,1)**2;G=G*(1-a)+t*a
        b=n(((abs(np.hypot((X-cx)/r,(Y-cy)/(r*1.22))-1.02)<.028)&(Y<cy+4)).astype(float),1);G=G*(1-b)+.38*b
        for s in(-1,1):poli(G,[(cx+s*r*.9,cy-20),(cx+s*r*1.18,cy-16),(cx+s*r*1.18,cy+22),(cx+s*r*.9,cy+26)],.3,1)
        h=np.clip((Y-(cy+r*.95))/3,0,1);G=G*(1-h)+g0*h   # el respaldo tapa el cuello
    guarda(G[150:1150,60:1560],'lisboa.png')
def recorte(f,pts,e,bl=.8):   # (tono, alfa) de la silueta marcada, ampliada `e` veces
    im=Image.open(C+f).convert('L');g=np.asarray(im,float)/255;a=masc(g,pts,.0);x=[u for p in pts for u,_ in p];y=[v for p in pts for _,v in p]
    c=(max(0,min(x)-3),max(0,min(y)-3),min(im.width,max(x)+3),min(im.height,max(y)+3));R=lambda z:np.asarray(Image.fromarray((z*255).astype('uint8')).crop(c).resize((round((c[2]-c[0])*e),round((c[3]-c[1])*e)),Image.LANCZOS),float)/255
    return R(g),n(R(a),bl)
def gira(T,A,g):
    f=lambda z,v:np.asarray(Image.fromarray((np.clip(z,0,1)*255).astype('uint8')).rotate(g,Image.BICUBIC,expand=True,fillcolor=v),float)/255
    return f(T,90),f(A,0)
def grad(H,W,a,b,hz,e=1.6):return a+(b-a)*np.clip(np.arange(H)[:,None]/hz,0,1)**e*np.ones((1,W))
def pegar(G,T,A,x,y):   # esquina superior izquierda
    h,w=A.shape;a,b,c,d=max(0,y),min(G.shape[0],y+h),max(0,x),min(G.shape[1],x+w);al=A[a-y:b-y,c-x:d-x];G[a:b,c:d]=G[a:b,c:d]*(1-al)+T[a-y:b-y,c-x:d-x]*al
def elmas():   # tres AB-205 al crepúsculo y el círculo delante
    H,W=1280,1920;Y,X=np.mgrid[:H,:W];G=grad(H,W,.26,.62,900,1.5);N=ruido(H,W,170,20,5,5);G-=.10*np.clip(N*.6,0,1)*np.exp(-((Y-560)/260)**2)
    x=np.arange(W);f=870-60*np.exp(-((x-500)/330.)**2)-95*np.exp(-((x-1000)/260.)**2)-40*np.exp(-((x-1500)/200.)**2)+5*ruido(1,W,18,1,3,3)[0];a=n(np.clip(Y-f[None]+.5,0,1),1.2);G=G*(1-a)+(.36+.02*ruido(H,W,14,10,8,3))*a
    M=G.copy();suelo(M,905,.47,.05,9,130);m=np.clip((Y-905)/3,0,1);G=G*(1-m)+M*m
    cuerpo=[(47,240),(62,232),(75,235),(90,242),(160,298),(310,300),(498,298),(506,292),(462,290),(462,252),(505,250),(515,235),(540,240),(545,248),(640,240),(675,236),(725,240),(740,250),(820,247),(824,224),(835,224),(838,245),(865,247),(880,262),(905,295),(925,300),(945,320),(943,350),(915,362),(870,370),(790,382),(760,392),(590,393),(560,385),(500,370),(410,367),(320,355),(240,345),(120,338),(108,328),(100,316),(80,290)]
    rotor=[(170,267),(620,165),(630,158),(660,158),(665,142),(690,136),(690,150),(725,140),(958,82),(958,90),(725,152),(690,162),(677,170),(675,225),(685,228),(690,242),(650,242),(652,225),(665,222),(668,180),(625,178),(172,272)]
    cola=[(14,170),(22,162),(70,222),(72,234),(60,234),(55,222)];pat=[[(632,390),(640,390),(634,414),(628,414)],[(646,390),(653,390),(660,414),(654,414)],[(770,384),(777,384),(770,410),(764,410)],[(812,380),(819,380),(832,408),(826,408)],[(615,412),(880,404),(890,396),(893,399),(882,409),(615,417)]]
    cx,cy=1500,430;d=np.hypot(X-cx,Y-cy);G+=(1-G)*.7*np.exp(-np.maximum(d-70,0)/55)
    for e,x0,y0,g,k in((.34,150,250,-4,.9),(.26,1010,190,-4,.95),(1.18,90,430,-5,.62)):
        T,A=recorte('h2.jpg',[cuerpo,rotor,cola]+pat,e);T,A=gira(np.clip(T*k+.03,0,1),A,g);pegar(G,T,A,x0,y0)
    a=np.clip((74-d)/2+.5,0,1);G=G*(1-a)+a;r_=np.exp(-((X-cx)/(60+.25*np.abs(Y-905)))**2)*(Y>905)*(.5+.5*np.clip(ruido(H,W,50,5,4,3),-1,1));G+=(1-G)*.5*np.clip(r_,0,1)
    guarda(G[120:1240],'elmas.png')
def maastricht():   # el DC-9 y el destello justo delante
    H,W=1280,1920;Y,X=np.mgrid[:H,:W];G=grad(H,W,.10,.30,1150,1.8);estrellas(G,900,3,230)
    N=ruido(H,W,190,30,7,5);c=np.clip(N*.5+.25,0,1)*np.clip((Y-1000)/110,0,1);G+=(1-G)*c*.42
    fx,fy=1690,470;d=np.hypot((X-fx),(Y-fy));th=np.arctan2(Y-fy,X-fx);r=np.random.default_rng(2);ra=sum(r.uniform(.3,1)*np.cos(k*th+r.uniform(0,6.28)) for k in(3,5,7,11,13));ra=np.clip(.5+ra*.22,0,1)
    G+=(1-G)*np.clip(1.25*np.exp(-(d/(95+150*ra))**1.15),0,1);G+=(1-G)*.28*np.exp(-d/420)
    p=[(143,332),(165,322),(158,318),(104,244),(112,240),(84,232),(86,226),(100,223),(20,209),(25,206),(110,217),(160,216),(175,224),(190,240),(230,285),(250,302),(275,308),(780,309),(830,310),(860,320),(885,338),(925,355),(935,370),(930,385),(905,395),(870,397),(660,398),(500,398),(340,394),(270,382),(215,360),(160,345)]
    T,A=recorte('d2.jpg',[p],1.5);h,w=T.shape;v=np.linspace(.42,1.,w)[None];T=np.clip(T*.85*v+.04,0,1);T,A=gira(T,A,5);pegar(G,T,A,95,440)
    guarda(G[60:1250],'maastricht.png')
def sanbenedetto():   # el pesquero y la luz que sale del mar
    H,W=1280,1920;Y,X=np.mgrid[:H,:W];hz=700;G=grad(H,W,.17,.42,hz,1.9);estrellas(G,420,8,60);M=G.copy();suelo(M,hz,.24,.05,6,130);m=np.clip((Y-hz)/3,0,1);G=G*(1-m)+M*m
    lx,ly=1420,330;d=np.hypot(X-lx,Y-ly);t=np.clip((Y-ly)/(hz+30-ly),0,1);cx=lx+20*t;an=10+16*t;c=np.exp(-((X-cx)/an)**2)*(Y>ly)*(Y<hz+30)*(1-.75*t);G+=(1-G)*.75*c
    G+=(1-G)*.7*np.exp(-np.maximum(d-46,0)/95);a=np.clip((52-d)/2+.5,0,1);G=G*(1-a)+a
    e=np.exp(-(((X-lx-20)/120)**2+((Y-hz-34)/15)**2));G+=(1-G)*.8*np.clip(e*(1+.4*ruido(H,W,16,4,2,3)),0,1)
    r_=np.exp(-((X-lx-20)/(70+.5*np.abs(Y-hz)))**2)*(Y>hz)*np.clip(.45+.6*ruido(H,W,60,5,4,3),0,1)*np.exp(-np.clip(Y-hz,0,None)/330);G+=(1-G)*.6*r_
    im=Image.open(C+'p1.jpg').convert('L').crop((440,225,730,395));g=np.asarray(im.resize((290*3,170*3),Image.LANCZOS),float)/255;fondo=n(g,40)
    U=Image.new('L',(870,510),0);D=ImageDraw.Draw(U);casco=[(52,300),(70,322),(150,318),(165,300),(225,292),(240,268),(330,270),(345,300),(480,300),(590,300),(650,290),(660,235),(715,235),(760,325),(790,345),(790,440),(760,462),(520,475),(300,478),(90,470),(60,395)]
    D.polygon(casco,fill=255);A=np.asarray(U,float)/255;yy,xx=np.mgrid[:510,:870];A=np.maximum(A,np.clip((g-.40)*7,0,1)*(yy<330)*(yy>95)*(xx>30)*(xx<800));A=n(A,1.2);g=np.where((yy>335)&(yy<430)&(xx>120)&(xx<335),.16,g)
    pegar(G,np.clip(g*.75,0,1),A,230,560);b=np.exp(-((Y-1030)/9)**2)*(X>300)*(X<1010);G+=(1-G)*.45*b*np.clip(.6+.5*ruido(H,W,30,4,11,3),0,1)
    
    guarda(G[120:1240],'sanbenedetto.png')
def checoslovaquia():   # el disco quieto sobre la pista y un MiG-15 de guardia
    H,W=1280,1920;Y,X=np.mgrid[:H,:W];hz=800;G=grad(H,W,.08,.26,hz,2);estrellas(G,560,5,70)
    x=np.arange(W);f=hz-16-14*np.clip(ruido(1,W,60,1,3,3)[0],-1,1.5);a=n(np.clip(Y-f[None],0,1),1);G=G*(1-a)+.07*a
    s=(Y>hz);G=np.where(s,.20+.04*ruido(H,W,60,3,9,3)+.10*np.clip((Y-hz)/480,0,1),G)
    px,py=1230,360
    M=Image.new('L',(W,H),0);ImageDraw.Draw(M).polygon([(1180,hz),(1290,hz),(2300,H),(700,H)],fill=255);m=n(np.asarray(M,float)/255,1);G=G*(1-m)+(.40+.03*ruido(H,W,40,3,2,3))*m
    for y0,y1 in((815,828),(850,875),(915,960),(1030,1110)):
        c=lambda y:1235+(y-hz)*.55;w=lambda y:2+(y-hz)*.045;M=Image.new('L',(W,H),0);ImageDraw.Draw(M).polygon([(c(y0)-w(y0),y0),(c(y0)+w(y0),y0),(c(y1)+w(y1),y1),(c(y1)-w(y1),y1)],fill=255);m=n(np.asarray(M,float)/255,.8);G=G*(1-m)+.75*m
    for k in range(9):
        y=hz+6+k*k*6.5
        if y<H:
            for u in(-1,1):xx=1235+(y-hz)*.55+u*(62+(y-hz)*1.62); luz(G,xx,y,2+k*.4,1,4+k) if 0<xx<W else None
    R=np.sqrt(((X-px)/440.)**2+((Y-py)/78.)**2);G+=(1-G)*.55*np.exp(-np.maximum(R-1,0)*2.6);G=G+(.30-G)*n((R<1)*1.,1.2)
    b=(R>.80)&(R<1.02);G=G+(1-G)*n(b*1.,2);G+=(1-G)*.33*np.exp(-((X-px)/420.)**4)*np.clip((Y-py-60)/80,0,1)*np.exp(-np.clip(Y-hz,0,None)/160)
    av=[(90,135),(100,112),(115,107),(160,110),(200,117),(225,106),(245,103),(290,112),(320,130),(345,148),(400,170),(500,205),(560,222),(600,220),(700,187),(840,163),(890,172),(917,195),(905,212),(880,228),(930,268),(885,262),(860,250),(790,298),(740,305),(725,300),(705,342),(620,342),(530,330),(560,350),(618,397),(540,385),(480,368),(425,325),(385,295),(340,272),(200,222),(130,208),(98,190),(85,180),(95,178),(88,160)]
    ru=[[(168,215),(150,240),(150,262),(165,275),(182,262),(185,245),(172,225)],[(335,280),(348,345),(380,362),(400,358),(412,335),(418,315),(385,285)]]
    T,A=recorte('m2.jpg',[av]+ru,1.05);h,w=T.shape;yy,xx=np.mgrid[:h,:w];xx=xx/1.05+82;yy=yy/1.05+100
    q=n(((xx>520)&(xx<628)&(yy>250+(xx-520)*.17)&(yy<293+(xx-520)*.17))*1.,2);T=T*(1-q)+.55*q
    st=(np.abs(xx-162-(yy-225)*.05)<6)&(yy>205)&(yy<250);T=np.where(st,.12,T);A=np.maximum(A,st*1.);T,A=gira(np.clip(T*.85+.05,0,1),A,13.5);h,w=A.shape;x0,y0=40,735;yb=np.nonzero(A.max(1)>.5)[0].max()+y0;e=np.exp(-(((X-470)/400.)**2+((Y-yb+10)/22.)**2)**1.5);G*=1-.7*np.clip(e,0,1);pegar(G,T,A,x0,y0)
    guarda(G[110:1250],'checoslovaquia.png')
globals()[q]()
