from ut import *
import sys
def tessalit():
    A=foto('dunaA',1700)[60:940,:1215];H,W=A.shape;Y,X=malla(A)
    rel=nd.gaussian_filter(A,5)-nd.gaussian_filter(A,45)          # relieve aproximado: deforma el borde de la sombra
    S=3;q=.66                                                     # aplastado por la vista oblicua
    def sil(draw,cx,cy,an,esc):
        m=Image.new('L',(W*2,H*2));d=ImageDraw.Draw(m);c,s=np.cos(an),np.sin(an)
        f=lambda P:[((cx+esc*(x*c-y*s))*2,(cy+esc*q*(x*s+y*c))*2) for x,y in P]
        draw(d,f);return np.asarray(m.resize((W,H),Image.BOX),float)/255
    def ju52(d,f):   # metros; morro hacia -y. Envergadura 29,25 y largo 18,9
        d.polygon(f([(-.75,-10),(.75,-10),(1.0,-8.0),(.95,2),(.75,6),(.35,10.2),(-.35,10.2),(-.75,6),(-.95,2),(-1.0,-8.0)]),255)
        for s in(-1,1):
            d.polygon(f([(0,-4.6),(s*2.6,-4.5),(s*14.2,-1.0),(s*14.62,-.3),(s*14.5,.55),(s*2.6,1.7),(0,1.8)]),255)
            d.polygon(f([(s*3.9,-7.2),(s*5.3,-7.0),(s*5.5,-2),(s*3.9,-2)]),255)
            d.polygon(f([(0,7.0),(s*4.6,7.6),(s*4.9,8.2),(s*4.7,9.3),(0,9.6)]),255)
    def ova(d,f):
        t=np.linspace(0,2*np.pi,90);d.polygon(f(list(zip(10.6*np.cos(t),8.2*np.sin(t)))),255)
    m=np.maximum(sil(ju52,510,400,np.deg2rad(38),16.5),sil(ova,850,575,np.deg2rad(20),14.5))
    dx,dy=rel*34+ruido(H,W,70,3)*2.2,rel*50+ruido(H,W,60,4)*2.2
    m=nd.map_coordinates(m,[Y+dy,X+dx],order=1,mode='nearest');m=nd.gaussian_filter(m,4.2)
    B=np.clip(.30+.85*(A-.18),0,1);b0=nd.gaussian_filter(A,1)-nd.gaussian_filter(A,30);B=.60+(nd.gaussian_filter(A,18)-A.mean())*.7+b0*1.0
    guarda(B*(1-m)+(.33+b0*.40)*m,'tessalit')
def yaunde():
    F=foto('y1');H0,W=F.shape;H=900;up=190;Y,X=malla(F)
    # dos arbustos de la misma foto tapan a las personas reales de 1917
    def copia(x0,y0,w,h,x1,y1,esp=1,k=1.):
        p=F0[y0:y0+h,x0:x0+w];p=p[:,::-1] if esp else p;yy,xx=np.mgrid[0:h,0:w]
        m=np.clip((1-((xx-w/2)/(w*.47))**2-((yy-h*.55)/(h*.50))**2)*5+ruido(h,w,14,x1)*.9,0,1);m=nd.gaussian_filter(m,1.2);t=(slice(y1,y1+h),slice(x1,x1+w));q=np.where(p>.36,.16+.25*p,p);F[t]=F[t]*(1-m)+q*m
    F0=F.copy();copia(60,405,135,165,812,455);copia(60,405,135,165,884,448,0);copia(60,405,135,165,850,470,1)
    m=nd.gaussian_filter(((X>808)&(X<1005)&(Y>590)&(Y<650)).astype(float),5);F=F*(1-m)+np.roll(F,-62,0)*m
    im=Image.new('L',(W,H0));ImageDraw.Draw(im).polygon([(0,0),(0,372),(40,368),(40,297),(15,295),(255,192),(475,243),(600,232),(665,203),(790,192),(905,143),(1035,215),(W,215),(W,0)],255)
    s=np.asarray(im,float)/255;ar=(X>935)&(Y>150)&(Y<460)&(F>.50)&(X>1030-(Y<215)*100);
    s=np.maximum(s*((X<1035)|(F>.42)),ar*((Y<330)|(X>1190)));s[:,1034:]=np.where(F[:,1034:]<.45,0,s[:,1034:]);s=nd.gaussian_filter(s,1.1)
    F=nd.gaussian_filter(F,.6);F=np.where(nd.gaussian_filter(F,3)-F>.10,nd.median_filter(F,7),F) if 0 else F
    A=np.zeros((H,W));s2=np.ones((H,W));n=min(H0,H-up);A[up:up+n]=F[:n];s2[up:up+n]=s[:n]
    Y,X=malla(A);cie=.20+.10*(Y/480)+.045*ruido(H,W,190,5);cie=estrellas(cie,190,Y<470,4,.6)
    cx,cy=505,150
    ilu=.62+.62*np.exp(-np.hypot((X-cx)/520,(Y-520)/330)**2)      # la luz del disco cae sobre la fachada y el patio
    B=(.05+.72*A)*ilu;B=B+.13*np.exp(-np.hypot((X-640)/330,(Y-800)/95)**2)
    C=cie*s2+B*(1-s2)
    C=luz(C,cx,cy-20,230,.40)
    g,a=capa('yaunde-objeto',400);g=np.clip(1.0-(g.max()-g)*.80,0,1);C=pon(C,g,a,cx-200,cy-112)
    g,a=capa('yaunde-gente');C=pon(C,np.clip(g*.85+.03,0,1),a,-150,-8);guarda(C,'yaunde')
def niamey():
    F=foto('n1');W=1200;H=830;up=250;n=H-up;Y,X=malla(F)
    lim=205+14*np.sin(X/97)+9*ruido(900,W,60,5)[:,:1].mean()+7*np.sin(X/31);cl=nd.gaussian_filter(F,1)
    s=np.clip((lim-Y)/10+.5,0,1);pal=(X<300)|(X>960);s=np.where(pal&(Y<420),np.maximum(s*0,np.clip((cl-.70)*9,0,1))*np.clip((lim-Y)/10+.5,0,1),s);s=nd.gaussian_filter(s,1.1)
    A=np.zeros((H,W));s2=np.ones((H,W));A[up:]=F[:n];s2[up:]=s[:n];Y,X=malla(A)
    cie=.17+.13*np.clip(Y/450,0,1)**2+.035*ruido(H,W,200,8);cie=estrellas(cie,420,Y<430,6,.8)
    B=.10+.33*A
    cx,cy=500,328
    agua=nd.gaussian_filter(((A>.55)&(Y>522)&(Y<605)&(X>250)&(X<1000)).astype(float),5)*(.55+.6*nd.zoom(ruido(H,W//5+2,5,9,2),(1,5),order=1)[:H,:W].clip(-.9,1))
    B=B+.50*np.exp(-np.abs((X-cx)/62)**1.5)*agua+.06*np.exp(-((X-cx)/330)**2)*(Y>450)
    C=cie*s2+B*(1-s2)
    d=np.hypot(X-cx,Y-cy);d=d*(1+.03*ruido(H,W,120,2));cub=(1-.75*(1-s2))
    C=C+(1-C)*np.clip(.34*(1-np.clip((d-88)/46,0,1))*(.72+.28*(d/110))*cub,0,1)          # halo
    C=C+(1-C)*.16*np.exp(-(d/185)**2)*cub
    C=C+(1.05-C)*np.clip(1.15*np.exp(-(d/36)**2.6),0,1)                                     # bola de borde difuso
    g,a=capa('niamey');C=pon(C,np.clip(g*1.15+.02,0,1),a);guarda(C,'niamey')
def ventana():
    W,H=1200,800;Y,X=np.mgrid[0:H,0:W].astype(float)
    F=foto('ch',1300);h0,w0=F.shape
    # el limbo real de la foto: se aplana un poco la curva y se coloca en la mitad baja de la ventanilla
    V=np.zeros((H,W))+.05;dy=300;g=F[:H-dy,40:40+900];V[dy:dy+g.shape[0],90:90+g.shape[1]]=np.maximum(.05,g[:,:W-90])
    V[:dy]=.05;V=nd.gaussian_filter(V,1.0);V=np.clip(.05+.84*(V-.05),0,1)
    # punto diminuto: base plana, copete encima
    px,py=455,262;m=(np.hypot((X-px)/11,(Y-py)/8.5)<1)&(Y<py+2);m=m|(np.hypot((X-px)/3.5,(Y-py+9)/4)<1);m=nd.gaussian_filter(m.astype(float),1.7)
    V=V+(1-V)*np.clip(m*1.25,0,1);V=luz(V,px,py-2,13,.40)
    def caja_(cx,cy,a,b,r):
        q=np.maximum(np.stack([abs(X-cx)-a+r,abs(Y-cy)-b+r]),0);return np.hypot(*q)+np.minimum(np.maximum(abs(X-cx)-a+r,abs(Y-cy)-b+r),0)-r
    d=caja_(500,345,330,285,120)
    pared=.40+.07*np.cos((X-300)/420)-.10*(Y/H)+.012*ruido(H,W,8,2,2)
    for xx in(60,945):pared-=.10*np.exp(-((X-xx)/3.0)**2)          # juntas del panel
    an=np.arctan2(Y-345,X-500);bis=.30-.16*np.sin(an)              # marco: la cara de abajo recibe la luz de fuera
    A=np.where(d<0,V,0.);rf=np.clip(1-d/46,0,1)
    A=np.where(d>=0,bis+.02,A);A=np.where((d>=0)&(d<5),.10,A);A=np.where((d>40)&(d<46),.56,A);A=np.where(d>=46,pared,A);A=np.where((d>=46)&(d<66),A-.12*(1-(d-46)/20),A)
    A=nd.gaussian_filter(A,1.0)
    g,a=capa('concorde');A=pon(A,np.clip(g*1.25+.03,0,1),a,-145,30);guarda(A,'ventana')
def lome():
    F=foto('l1');F=nd.rotate(F,-2.1,reshape=False,order=1,mode='nearest')
    def parche(x0,x1,y0,y1,dx,dy=0,sg=4):
        m=np.zeros_like(F);m[y0:y1,x0:x1]=1;m=nd.gaussian_filter(m,sg);F[:]=F*(1-m)+np.roll(np.roll(F,-dx,1),-dy,0)*m
    parche(158,180,446,486,34,6);parche(472,502,498,538,40,14);parche(240,306,438,478,0,-2) if 0 else None
    F=F[:765,18:];F=np.asarray(Image.fromarray((F*255).astype('uint8')).resize((1200,777),Image.LANCZOS),float)/255;H,W=F.shape;Y,X=malla(F);hy=428
    L=nd.gaussian_filter(F,1);cie=((Y<hy-6)&(L>.43)).astype(float);cie=nd.gaussian_filter(cie,.9)
    C=.15+.10*(Y/hy).clip(0,1)**2+.03*ruido(H,W,210,4);C=estrellas(C,620,Y<hy-15,11,.95)
    B=.03+.36*F;B=np.where(Y<hy+70,np.where((X<290)&(L<.40),B*.75,B),B)
    # plano del agua en perspectiva: ondas concentricas desde el hoyo
    D=1039/np.maximum(Y-hy,2.);xw=(X-600)/1039*D;cx=760;yo=497;D0=1039/(yo-hy);x0=(cx-600)/1039*D0;R=np.hypot(xw-x0,(D-D0)*.95)
    az=np.arctan2(D-D0,xw-x0);R2=R+.07*ruido(H,W,90,6)*np.clip(R/6,0,1)
    borde=4.55+0*X;Rm=D0-3.62+ .22*np.sin(X/90)+.12*np.sin(X/37)             # hasta donde llega el agua en la playa
    ag=np.clip((Rm-R2)*9,0,1)*(Y>hy+2)*np.clip((X-120)/90,0,1)
    fase=(R2-2.2)/1.45;cr=np.exp(-((fase-np.round(fase))/.16)**2)*(R>1.9);fren=np.where(fase-np.floor(fase)<.5,1,.55)
    mar=.17+.05*ruido(H,W//3+2,9,7,3).repeat(3,1)[:,:W]+(.50*np.exp(-R/9)+.10)*cr*fren*(.75+.3*ruido(H,W,18,12,2))
    hoyo=np.clip((2.15-R)/.5,0,1);mar=mar*(1-hoyo)+(.06+.05*np.cos(R*9))*hoyo;mar=mar+.42*np.exp(-((R-2.15)/.14)**2)
    Re=R+.05*ruido(H,W,120,8)+.035*ruido(H,W,16,9);esp=(.9*np.exp(-np.clip(Re-Rm,0,9)/.035)*np.exp(-np.clip(Rm-Re,0,9)/.30)*(.62+.38*ruido(H,W,9,10,2)).clip(.1,1)+.5*np.exp(-((Rm-.75-Re)/.10)**2)*(.5+.5*ruido(H,W,12,13,2)).clip(0,1))*(Y>hy+40)*np.clip((X-120)/90,0,1)
    B=B*(1-ag*.92)+mar*ag*.92;B=B+(.72-B).clip(0)*esp*.8
    A=C*cie+B*(1-cie)
    # objeto oscuro: cuerpo alargado en volumen, borde tenue
    ox,oy,a,b=cx,352,182,36;u=(X-ox)/a;v=(Y-oy)/b;q=abs(u)**2.6+v*v;den=np.clip((1-q)*9,0,1);nz=np.sqrt(np.clip(1-q,0,1))
    cuerpo=.055+.13*np.clip(-v,0,1)**2*(nz<.75)+.20*np.clip(v,0,1)**3+.04*nz
    A=luz(A,ox,oy+10,330,.16);A=A*(1-den)+cuerpo*den
    # tres focos hacia la orilla y haces de los costados
    def haz(x,y,ang,ab,lar,k):
        an=np.arctan2(Y-y,X-x);d=np.hypot(X-x,Y-y);e=np.angle(np.exp(1j*(an-np.deg2rad(ang))));return k*np.exp(-(e/np.deg2rad(ab))**4)*np.exp(-d/lar)*np.clip(d/6,0,1)
    for i_,(dx,an) in enumerate(((-88,141),(0,137),(88,133))):A=A+(1-A)*haz(ox+dx,oy+6,an,7.5,520,.40)
    for x,an in((ox-176,192),(ox+176,-12),(ox-176,172),(ox+176,8)):A=A+(1-A)*haz(x,oy,an,5,170,.45)
    for dx in(-88,0,88):
        d=np.hypot(X-ox-dx,Y-oy-6);A=A+(1-A)*np.clip(1.3*np.exp(-(d/13)**2.4)+.45*np.exp(-d/24),0,1)
    A=luz(A,255,500,150,.13)
    g,al=capa('lome-gente');g,al=g[:,::-1],al[:,::-1];A=pon(A,np.clip(g*.85+.10,0,1),al,-585,8);guarda(A,'lome')
def gambo():
    F=foto('g2');H,W=F.shape;Y,X=malla(F)
    def parche(x0,x1,y0,y1,dx,s=6):
        m=np.zeros_like(F);m[y0:y1,x0:x1]=1;m=nd.gaussian_filter(m,s);F[:]=F*(1-m)+np.roll(F,-dx,1)*m
    parche(282,392,425,760,120)                                    # quita a la persona real de la foto
    parche(20,60,455,500,60,3);parche(325,395,426,455,-95,3);parche(445,500,426,455,95,3);parche(975,1012,448,478,45,3)
    F=nd.gaussian_filter(F,.8);A=np.where(Y>435,.36+F*.62,.20+F*.66)
    A=np.vstack([A,A[-101:-1][::-1]]);A=A*np.clip(1.0-.10*np.clip((430-np.mgrid[0:889,0:1200][0])/430,0,1),0,1)
    Y9=np.mgrid[0:889,0:1200][0];g,a=capa('gambo');g=np.where(Y9>520,np.minimum(g,.80)**1.75*1.15,g);A=pon(A,np.clip(g*(1+.05*ruido(889,1200,40,3)),0,1),a);Y9,X9=np.mgrid[0:889,0:1200];d=np.hypot((X9-318)/1.3,Y9-726);A=A+.13*np.exp(-(d/12)**2);A=np.where(d<4,.0,A);guarda(A[165:],'gambo')
if __name__=='__main__':
    for f in sys.argv[1:]:globals()[f]()
