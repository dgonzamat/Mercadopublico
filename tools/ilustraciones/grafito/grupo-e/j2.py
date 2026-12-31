from ce import *
def limpio(f,med=(),out=None,polis=None,volt=0):
    """Recorte sin rótulos (mediana dentro de rectángulos) y separado por polígono."""
    a=np.asarray(Image.open(CG+f).convert('RGBA')).copy()
    for x0,y0,x1,y1,k in med:
        for c in range(3):a[y0:y1,x0:x1,c]=nd.gaussian_filter(nd.median_filter(a[max(0,y0-k):y1+k,max(0,x0-k):x1+k,c],size=(k,k*3)),2)[min(k,y0):min(k,y0)+y1-y0,min(k,x0):min(k,x0)+x1-x0]
    im=Image.fromarray(a)
    if polis:
        k=Image.new('L',im.size,0);ImageDraw.Draw(k).polygon(polis,fill=255);b=np.asarray(im).copy();b[...,3]=(b[...,3]*(np.asarray(k)/255.)).astype('uint8');im=Image.fromarray(b)
    if volt:im=im.transpose(1)
    return im.crop(im.getbbox())
def vol(G,m,tono=.9,borde=.25,k=3,luz=(-.4,-.6)):
    """Forma con volumen a partir de una máscara."""
    d=nd.distance_transform_edt(m>.5);d=d/d.max();H=np.sqrt(np.clip(1-(1-d)**2,0,1));gy,gx=np.gradient(nd.gaussian_filter(H,k));s=tono*(.75+.25*H)+borde*(gx*luz[0]*-20+gy*luz[1]*-20);mm=nd.gaussian_filter(m.astype(float),1.);G[:]=G*(1-mm)+np.clip(s,0,1)*mm;return G
def ota():
    h,w=820,1200;Y,X=np.mgrid[0:h,0:w].astype(float);rng=np.random.default_rng(5)
    hz=430+6*np.sin(X/170)
    n=lambda s,z:nd.gaussian_filter(rng.standard_normal((h,w)),(s*z,s))
    C=.15+.24*np.clip(Y/430,0,1)**2
    T=foto('cra.jpg',cy=1,cx=0,z=2.4);T=T-nd.gaussian_filter(T,50)
    f=np.clip((Y-hz)/(h-430),0,1);S=.36-.16*f**.6+.55*nd.gaussian_filter(T,(1.2,5))*np.clip(f*2,.1,1)+.022*n(34,.22)/n(34,.22).std()
    G=np.where(Y<hz,C,S)
    for q,am in((445,.05),(470,.05),(500,.04)): # sierras lejanas
        r=q+nd.gaussian_filter1d(rng.standard_normal(w),22)*55;G-=am*np.clip((Y-r)/5,0,1)*np.exp(-np.clip(Y-r,0,None)/26)
    # luna casi llena y estrellas
    st=np.zeros((h,w))
    for a,c,s in zip(rng.integers(0,370,150),rng.integers(0,w,150),rng.uniform(.3,1,150)):st[a,c]+=s*s*8
    G+=np.clip(nd.gaussian_filter(st,.9),0,.8);halo(G,150,120,90,90,.35);m=((X-150)**2+(Y-120)**2)<34**2;G[m]=.97;G[((X-168)**2/9**2+(Y-112)**2/7**2<1)]=.8;G[((X-140)**2/8**2+(Y-132)**2/6**2<1)]=.84
    # poblaciones, muy abajo
    for cx,cy in((860,560),(1010,640),(560,520)):
        P=np.zeros((h,w))
        for _ in range(26):P[int(np.clip(cy+rng.normal(0,7),0,h-1)),int(np.clip(cx+rng.normal(0,30),0,w-1))]+=9
        G+=np.clip(nd.gaussian_filter(P,1.0),0,.6)
    # objeto en forma de vaina curva y sus cuatro círculos
    m=np.zeros((h,w),bool);cx,cy,R=330,455,235
    for t in np.linspace(-1,1,200):
        a=np.deg2rad(90+t*40);r=46*np.sqrt(max(0,1-abs(t)**2.4))+3;m|=((X-(cx+R*np.cos(a)))**2+(Y-(cy-0+R*np.sin(a)*.62))**2)<r*r
    halo(G,330,590,230,95,.5);vol(G,m,.60,.42,5)
    for x,y in((545,560),(600,622),(560,690),(195,690)):halo(G,x,y,22,22,.6);G[((X-x)**2+(Y-y)**2)<9**2]=1
    A=[(395,166,528,204,13),(146,166,236,214,17),(56,122,106,154,11)]
    f1=limpio('f84c-r.png',A,polis=[(0,0),(552,0),(552,212),(470,214),(452,250),(0,260)])
    f2=limpio('f84c-r.png',[(530,274,582,296,9),(752,262,790,280,9),(470,248,505,262,9)],polis=[(452,214),(560,212),(800,214),(800,318),(640,318),(640,330),(452,330)])
    pega(G,f2,1040,96,190,.85);pega(G,f2,905,178,235,.9);pega(G,f2,690,250,285,.95);pega(G,f1,935,378,455,1.);return G

def corte(f,x0,y0,x1,y1,w=1200):
    im=Image.open(CG+f).convert('L').crop((x0,y0,x1,y1));return G_(im.resize((w,round(w*im.height/im.width)),Image.LANCZOS))
def disco(G,x,y,r,tono=.8,luz=(-.5,-.6),plano=1.):
    h,w=G.shape;Y,X=np.mgrid[0:h,0:w].astype(float);u=(X-x)/r;v=(Y-y)/(r*plano);q=np.clip(1-u*u-v*v,0,1);z=np.sqrt(q);s=np.clip(.32+.75*(z*.62-u*.5*-luz[0]*-1.0*0+(u*luz[0]+v*luz[1])*.62),0,1)*tono/.8;m=nd.gaussian_filter((q>0).astype(float),.8);G[:]=G*(1-m)+np.clip(s,0,1)*m;return G
def pori():
    h,w=820,1200;Y=np.mgrid[0:h,0:w][0]
    F=corte('pr2.jpg',330,225,958,538);G=np.zeros((h,w));k=F.shape[0];o=h-k # avión, torre y terminal de 1969
    t=F[:60].mean();G[:]=t;G[o:]=F;c=np.clip((Y-(o-10))/90,0,1);G=G*c+(t-.26*(1-Y/h)**1.2)*(1-c)
    for x,y,r in((470,150,19),(560,92,18),(662,136,20),(590,205,19),(742,214,18),(498,258,17),(716,70,17)):halo(G,x,y,r*2,r*2,.35);disco(G,x,y,r,.93,plano=.96)
    f=limpio('fg3-r.png',[(543,193,585,229,17),(365,250,425,284,13)],volt=1);pega(G,f,250,340,290,1.15,.9,rot=48)
    return G
def pretoria():
    h,w=820,1200;Y=np.mgrid[0:h,0:w][0]
    a=Image.open(CG+'ma1.jpg').size;F=corte('ma1.jpg',0,int(a[1]*.03),a[0],a[1]);G=np.zeros((h,w));o=330;k=min(h-o,F.shape[0]);hz=o+20
    C=.16+.42*np.clip(Y/hz,0,1)**2.2;rng=np.random.default_rng(4);n=nd.gaussian_filter(rng.standard_normal((h,w)),(9,90));C+=.045*n/n.std()*np.clip(Y/hz,.1,1)
    S=np.zeros((h,w));S[o:o+k]=F[:k];d=S-nd.gaussian_filter(S,40);S=.27+.75*d-.05*np.clip((Y-hz)/400,0,1);c=np.clip((Y-hz)/14,0,1);G=C*(1-c)+S*c
    P=np.zeros((h,w))
    for a,b in zip(rng.uniform(0,1,150)**1.5*330+hz+14,rng.integers(0,w,150)):P[int(min(a,h-1)),b]+=5+9*(a-hz)/330
    G+=np.clip(nd.gaussian_filter(P,1.1),0,.6)
    Y2,X2=np.mgrid[0:h,0:w];d2=np.hypot(X2-330,(Y2-170)/.92);G+=(1-G)*np.clip(.30*np.exp(-(d2/150)**2)+.16*(1+np.cos(d2/11.))/2*np.exp(-(d2/120)**2),0,1);kk=np.clip(48-d2,0,1);G=G*(1-kk)+kk;G-=.10*np.exp(-((d2-52)/3.)**2)
    b=limpio('bo1-r.png',[(383,410,500,452,21),(565,382,710,414,9)]);pega(G,b,800,275,620,.95);im=Image.new('L',(w*2,h*2),0);dd=ImageDraw.Draw(im);[dd.line([(788*2,190*2),(q*2,p*2)],fill=255,width=5) for q,p in((560,176),(1015,206),(735,199),(845,181))];kk=np.asarray(im.resize((w,h),3),float)/255;G=G*(1-.8*kk)+.08*kk;return G
def oregon():
    im=Image.open(CG+'ea1.jpg');h,w=820,1200;G=foto('ea1.jpg',cy=.55)
    s=w/im.width;Y,X=np.mgrid[0:h,0:w]
    G=G-.10*np.clip(1-Y/260,0,1)
    z=G[668:762,1125:1190].copy();z=np.hstack([z,z[:,::-1],z,z[:,::-1]])[:,:236];G[668:762,952:1188]=z*.0+G[668:762,905:950].mean(1,keepdims=True)+.02*np.random.default_rng(1).standard_normal((94,236))
    a=Image.open('/tmp/ref/e/oregon-o.png');a=a.crop(a.getbbox());k=Image.new('L',(w,h),0);ImageDraw.Draw(k).polygon([(590,345),(596,300),(620,272),(645,266),(672,274),(694,302),(699,345)],fill=255);k=nd.gaussian_filter(G_(k),2);G=G*(1-k)+k*(.30+.25*np.clip((345-Y)/80,0,1));n=230;pega(G,a,290,150,n,1.05);Y,X=np.mgrid[0:h,0:w];return G
def orcas():
    h,w=820,1200;F=foto('or1.jpg',cx=.9,cy=1);m=mcielo(F,.50,640);G=noche(F,m,560,.13,.34,.36,.10,260)
    for x,y,r in((200,130,24),(330,75,20),(310,235,16)):
        halo(G,x,y,r*1.7,r*1.7,.7);halo(G,x,y,r*.6,r*.6,1.)
        Y,X=np.mgrid[0:h,0:w];g=np.exp(-np.abs(X-x)/(r*1.1)-np.abs(Y-y)/2.4)+np.exp(-np.abs(Y-y)/(r*1.1)-np.abs(X-x)/2.4);G+=(1-G)*np.clip(g,0,1)
    P=[(930,60),(850,150),(890,205),(790,280),(822,330),(742,395)];im=Image.new('L',(w*2,h*2),0);d=ImageDraw.Draw(im)
    for i in range(len(P)-1):
        for k in range(30):
            t=(i+k/30)/(len(P)-1);q=lambda j:tuple(2*(P[i][z]+(P[i+1][z]-P[i][z])*j) for z in(0,1));d.line([q(k/30),q((k+1)/30)],fill=int(40+215*t),width=int(2+7*t))
    L=nd.gaussian_filter(np.asarray(im.resize((w,h),3),float)/255,1.2);G+=(1-G)*np.clip(L*1.1,0,1);halo(G,742,395,26,26,.95);halo(G,742,395,70,70,.4)
    capa(G,'orcas-o.png',tono=1.25);return G
def pucallpa():
    h,w=820,1200;F=corte('ya3.jpg',290,55,925,160);A=nd.zoom(F[118:190],(5,1),order=1);F=np.vstack([F[:190],nd.gaussian_filter(A,(0,1))]);G=np.zeros((h,w));k=F.shape[0];o=330;Y,X=np.mgrid[0:h,0:w];hz=o+75
    S=np.zeros((h,w));S[o:]=np.vstack([F,F[::-1]])[:h-o]
    agua=np.clip((Y-(hz+52))/12,0,1);d=S-nd.gaussian_filter(S,30);C=.12+.24*np.clip(Y/hz,0,1)**2
    m=((S>.62)&(Y<hz+30))|(Y<o);m=nd.gaussian_filter(nd.binary_opening(m,iterations=1).astype(float),1.)
    G=C*m+(.13+.35*d)*(1-m)*(1-agua)+agua*(.24+.42*d+.05*np.sin(Y/3.1+3*np.sin(X/90))*np.clip((Y-hz)/200,0,1))
    rng=np.random.default_rng(3);st=np.zeros((h,w))
    for a,b in zip(rng.integers(0,o,130),rng.integers(0,w,130)):st[a,b]+=5*rng.random()
    G+=np.clip(nd.gaussian_filter(st,.9),0,.8)
    for x,y,r in((150,235,17),(330,300,12),(520,205,19),(745,290,13),(905,190,18),(1070,300,14)):
        halo(G,x,y,r*3.4,r*3.4,.55);halo(G,x,y,r,r,1.)
        yy=2*(hz+60)-y;halo(G,x,min(yy,760),r*1.1,75,.42)
    capa(G,'pucallpa-o.png',som=.25);return G
def popo():
    h,w=820,1200;F=foto('po3.jpg',cy=.75,cx=.1);Y,X=np.mgrid[0:h,0:w].astype(float)
    from scipy.interpolate import interp1d
    P=[(-1,460),(60,440),(200,395),(330,300),(430,250),(520,226),(590,212),(640,222),(700,262),(760,300),(900,370),(1010,425),(1201,440)];hz=np.interp(X,[p[0] for p in P],[p[1] for p in P]);m=np.clip((hz-Y)/5+.5,0,1)
    B=F-nd.gaussian_filter(F,50);C=.13+.20*np.clip(Y/420,0,1)**1.6+.35*np.clip(nd.gaussian_filter(F,3)-.45,0,1)*np.clip(1-np.hypot((X-430)/330,(Y-230)/170),0,1)
    rng=np.random.default_rng(4);st=np.zeros((h,w))
    for a,b in zip(rng.integers(0,400,170),rng.integers(0,w,170)):st[a,b]+=6*rng.random()
    bosque=np.clip((Y-430)/60,0,1);kv=np.clip((480-Y)/80,0,1);S=np.clip(nd.gaussian_filter(F,1.2)**1.1*.20+.05+.32*B*kv,.03,.32);S=S+bosque*(.05+1.6*B*(1-kv));G=np.clip((C+np.clip(nd.gaussian_filter(st,.9),0,.8))*m+S*(1-m),0,1)
    k=(X>1060)&(Y<330)&(F<.12);G[k]=.05
    n=lambda a,b:nd.gaussian_filter(rng.standard_normal((h,w)),(b,a));N=n(16,9);N/=N.std();N2=n(6,4);N2/=N2.std()
    t=(X-600)/520;cy=205-150*np.clip(t,0,1)**.8;an=10+75*np.clip(t,0,1);pl=np.exp(-((Y-cy)/an)**2)*np.clip(t*9,0,1)*np.clip((1.05-t)/.3,0,1);G+=(1-G)*np.clip(pl*(.42+.16*N+.08*N2),0,.75)*m
    a=np.array([505,38.]);b=np.array([528,172.]);d=b-a;L=np.hypot(*d);u=((X-a[0])*d[0]+(Y-a[1])*d[1])/L/L;v=((X-a[0])*d[1]-(Y-a[1])*d[0])/L
    f=nd.gaussian_filter(((np.abs(v)<13)&(u>0)&(u<1)).astype(float),1.1);lado=np.where(v>-3,1.,.30);halo(G,517,105,34,80,.10);G=G*(1-f)+f*nd.gaussian_filter(lado,1.2)
    halo(G,560,214,60,14,.15);return G
def medusa(G,x,y,L,ap,ang,fil=26,sem=2,f=.8,vel=0):
    """Estela en abanico con filamentos: vértice en (x,y), se abre hacia abajo-atrás."""
    h,w=G.shape;Y,X=np.mgrid[0:h,0:w].astype(float);a=np.deg2rad(ang);u=((X-x)*np.cos(a)+(Y-y)*np.sin(a))/L;v=(-(X-x)*np.sin(a)+(Y-y)*np.cos(a))/L
    r=np.hypot(u,v);th=np.arctan2(v,u);q=th/np.deg2rad(ap);rng=np.random.default_rng(sem)
    den=np.clip(1-np.abs(q)**4,0,1)*(u>0);t=np.linspace(-1,1,400);k=nd.gaussian_filter1d(rng.standard_normal(400),3.5);k=(k-k.min())/(k.max()-k.min());fl=np.interp(q,t,k)**1.8
    borde=np.exp(-((np.abs(q)-.93)/.05)**2)*(u>0)
    lon=np.exp(-(r/.62)**2)*(1-.55*np.exp(-((r-.18)/.09)**2));R=.42*(1-.10*np.clip(np.abs(q),0,1.2)**2);cu=1/(1+np.exp((r-R)/.028));ve=(.16+vel+.34*(r/R)**1.6)*cu+.24*np.exp(-((r-R)/.03)**2)+.30*np.exp(-(r/.10)**2);col=np.clip(fl-.35,0,1)*np.exp(-((r-R)/.20)**2)*(r>R)*.38;g=np.clip(1-np.abs(q)**6,0,1)*(u>0)*(ve*(.78+.30*fl)+col)
    G+=(1-G)*np.clip(f*nd.gaussian_filter(g,2.2),0,1);halo(G,x,y,11,11,1.);halo(G,x,y,34,34,.55);return G
def pluma(G,x,y,L,ang,sem=3,f=1.,ancho=.27,oscuro=.92):
    # nube del cohete vista de lado: punta brillante, dos lóbulos alargados y una franja oscura entre ellos
    h,w=G.shape;Y,X=np.mgrid[0:h,0:w].astype(float);a=np.deg2rad(ang);u=((X-x)*np.cos(a)+(Y-y)*np.sin(a))/L;v=(-(X-x)*np.sin(a)+(Y-y)*np.cos(a))/L
    uu=np.clip(u,0,1);B1=ancho*1.15*np.sqrt(uu)*np.sqrt(np.clip(1-uu**2.4,0,1))*1.25;B2=ancho*.62*np.sqrt(uu)*np.sqrt(np.clip(1-uu**2.2,0,1))*1.2
    q=np.where(v<0,-v/(B1+1e-4),v/(B2+1e-4));d=np.clip(1-q**3,0,1)*(u>0)*(u<1);s_=np.where(v<0,1,.8)
    g=d*s_*(.62+.38*q**2)*(1.05-.35*uu);eje=np.exp(-((v+.015-.03*uu*(1-uu)*4)/(.010+.055*uu))**2)*np.clip(uu*4,0,1)*(1-uu**3);g*=1-oscuro*eje
    rng=np.random.default_rng(sem);k=nd.gaussian_filter1d(rng.standard_normal(300),7);k/=k.std();g*=1+.10*np.interp(np.clip(q,0,1)*np.sign(v),np.linspace(-1,1,300),k)
    G+=(1-G)*np.clip(f*nd.gaussian_filter(g,5),0,1);halo(G,x,y,8,8,1.);halo(G,x,y,26,18,.6);return G
def sabah():
    h,w=820,1200;Y=np.mgrid[0:h,0:w][0].astype(float)
    F=corte('kk1.jpg',0,85,800,632);G=np.zeros((h,w));k=F.shape[0];o=h-k+265;hz=o+22
    G[:]=.13+.13*np.clip(Y/hz,0,1)**2;S=np.zeros((h,w));S[o:]=F[:h-o];c=np.clip((Y-(o+4))/10,0,1);G=G*(1-c)+np.clip(S**.75*.95+.05,0,1)*c
    rng=np.random.default_rng(6);st=np.zeros((h,w))
    for a,b in zip(rng.integers(0,o,150),rng.integers(0,w,150)):st[a,b]+=5*rng.random()
    G+=np.clip(nd.gaussian_filter(st,.9),0,.8);g0=G.copy();X=np.mgrid[0:h,0:w][1].astype(float);x0,y0=815,190
    r=np.hypot(X-x0,Y-y0);th=np.rad2deg(np.arctan2(-(Y-y0),-(X-x0)));k=nd.gaussian_filter1d(np.random.default_rng(5).standard_normal(721),9);k/=k.std();fi=np.interp(th,np.linspace(-180,180,721),k)
    ala=lambda c,an,L,ed:np.exp(-((th-c)/an)**2)*np.exp(-(r/L)**1.6)*(1+.28*fi)
    g=.95*ala(26,8,430,0)+.36*ala(12,13,330,0)+.90*ala(-22,8,210,0)+.22*ala(-6,12,230,0)
    G+=(1-G)*np.clip(nd.gaussian_filter(g,3),0,.95);halo(G,x0,y0,9,9,1.);halo(G,x0,y0,30,30,.6);kk=np.clip((o+18-Y)/22,0,1);G=G*kk+g0*(1-kk);return G
def plesetsk():
    h,w=820,1200;G=recorte('rural_evening_road',.20,54,1200,820,8);m=mcielo(G,.27,560);G=noche(G,m,540,.17,.44,1.25,.1,130)
    g0=G.copy();pluma(G,905,95,560,157,f=1.)
    P=[(388,316),(352,338),(322,346),(318,372),(296,388),(300,408),(270,424),(262,446),(236,462),(226,488)];im=Image.new('L',(w*2,h*2),0);dr=ImageDraw.Draw(im)
    from scipy.interpolate import splprep,splev
    tk,_=splprep(np.array(P,float).T,s=0);xs,ys=splev(np.linspace(0,1,160),tk)
    for q in range(159):dr.line([(xs[q]*2,ys[q]*2),(xs[q+1]*2,ys[q+1]*2)],fill=int(255-120*q/159),width=int(26-22*(q/159)**.6))
    E=nd.gaussian_filter(np.asarray(im.resize((w,h),3),float)/255,2.);G+=(1-G)*np.clip(E,0,.95);G=G*m+g0*(1-m);capa(G,'plesetsk-o.png',som=.2);return G
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:fin(globals()[n](),n)
