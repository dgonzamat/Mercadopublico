"""Tanda 42: seis composiciones sobre fotos libres de Commons. comp.py <carpeta con las bases> [nombre]
Bases y licencias en fichas.json; las figuras (c0, s1) salen de figuras/figura.py. Después: lapiz.py y publica.py."""
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as N
C=sys.argv[1]+'/';Q=sys.argv[2:];W=1200
def foto(n,w=None,box=None):
    i=Image.open(C+n+'.jpg').convert('L')
    if box:i=i.crop(box)
    return np.asarray(i.resize((w,round(i.height*w/i.width)),3) if w else i,float)/255
def saca(n,r):Image.fromarray((np.clip(r,0,1)*255).astype('uint8')).save(C+'c_'+n+'.png')
def rec(a,pol,w,giro=0,esp=False,borde=.8):
    """recorte de una foto (matriz) por polígono, a w px de ancho"""
    m=Image.new('L',(a.shape[1],a.shape[0]));ImageDraw.Draw(m).polygon(pol,255);b=m.getbbox();i=Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).crop(b);m=m.crop(b).filter(ImageFilter.GaussianBlur(borde));s=(w,round(i.height*w/i.width));i,m=i.resize(s,3),m.resize(s,3)
    if esp:i,m=i.transpose(0),m.transpose(0)
    e=10;I=Image.new('L',(i.width+2*e,i.height+2*e));M=I.copy();I.paste(i,(e,e));M.paste(m,(e,e));return np.asarray(I.rotate(giro,3,True),float)/255,np.asarray(M.rotate(giro,3,True),float)/255
def pega(r,t,m,x,y):
    H,W=r.shape;h,w=t.shape;x0,y0=max(x,0),max(y,0);x1,y1=min(x+w,W),min(y+h,H);s=(slice(y0-y,y1-y),slice(x0-x,x1-x));d=(slice(y0,y1),slice(x0,x1));r[d]=r[d]*(1-m[s])+t[s]*m[s];return r
def brillo(r,x,y,k,e):Y,X=np.mgrid[:r.shape[0],:r.shape[1]];d=np.hypot(X-x,Y-y);return r+(1-r)*k*np.clip(1.3*np.exp(-(d/(e*.45))**2)+.4*np.exp(-d/(e*1.5)),0,1)
def borra(g,Z):
    for x0,y0,x1,y1 in Z:
        for x in range(x0,x1):g[y0:y1,x]=np.linspace(g[y0-3:y0,x].mean(),g[y1:y1+3,x].mean(),y1-y0)
    return g
def oceano(h):                                    # mar abierto, de la foto de la NOAA (dominio público)
    f=foto('do3',None,(505,425,960,625));return np.asarray(Image.fromarray((f*255).astype('uint8')).resize((W,h),3),float)/255
def malvinas():                                   # Neptune bajo sobre el faro de cabo Pembroke
    r=foto('pe0',W);g=foto('np3');g=borra(g,[(214,362,233,387),(676,268,714,296),(642,338,712,363),(520,374,594,416),(604,384,672,414),(169,352,212,388),(358,368,386,380)])
    P=[(144,362),(160,352),(200,348),(225,335),(245,329),(271,332),(275,321),(282,321),(283,336),(330,342),(367,344),(369,317),(345,318),(328,308),(345,302),(410,306),(427,298),(434,318),(420,321),(437,348),(530,353),(614,361),(680,250),(698,237),(718,246),(728,258),(736,372),(820,383),(846,391),(842,401),(732,416),(700,418),(685,428),(610,429),(600,421),(440,424),(435,431),(350,433),(325,435),(295,434),(282,420),(279,436),(273,436),(272,400),(200,395),(165,388),(158,378)]
    t,m=rec(np.clip(g*.72-.02,0,1),P,455,3);return pega(r,t,m,95,150)
def ra():                                         # la cúpula de luz y la balsa de papiro
    H=800;h0=455;Y,X=np.mgrid[:H,:W];s=oceano(H-h0)
    cx,cy=330,h0;d=np.hypot(X-cx,(Y-cy)*1.05);cie=.10+.10*(Y/h0)**3
    borde=1/(1+np.exp((d-215)/7));cup=borde*(.62+.30*(d/215)**3)+.33*np.exp(-np.clip(d-215,0,None)/110)*(1-borde);rng=np.random.default_rng(5)
    est=np.zeros((H,W));est[rng.integers(0,h0-30,170),rng.integers(0,W,170)]=rng.uniform(.3,1,170);cie=cie+(1-cie)*cup+N.gaussian_filter(est,1)*5*(1-np.clip(cup*3,0,1))
    nub=N.gaussian_filter(rng.standard_normal((H,W)),(7,30));nub/=nub.std()
    for x,y,a,b in((215,395,105,15),(455,425,85,11)):q=.72*np.clip(1.25-np.hypot((X-x)/a,(Y-y)/b)+.55*nub,0,1);cie=cie*(1-q)+.12*q
    w=np.zeros((H,W));p=(s-s.mean())/s.std();w[h0:]=.15+.045*p+.03*np.linspace(1,0,H-h0)[:,None]
    an=60+(Y-h0)*.42;cam=np.exp(-((X-cx)/an)**2)*np.clip(.48+np.pad(p,((h0,0),(0,0)))*.33,0,1)*(Y>=h0);w=w+(1-w)*.95*cam;r=np.where(Y<h0,cie,w)
    g=foto('ra3');P=[(131,420),(135,380),(150,290),(162,256),(175,240),(188,237),(196,250),(190,290),(192,330),(205,365),(235,395),(300,425),(352,447),(345,300),(341,152),(562,54),(560,66),(551,90),(527,300),(522,348),(560,345),(600,322),(640,326),(696,326),(692,278),(703,277),(718,335),(734,340),(724,352),(732,360),(765,545),(752,530),(740,545),(690,560),(600,590),(500,610),(430,612),(350,598),(280,575),(215,540),(165,495),(140,455)]
    yy,xx=np.mgrid[:g.shape[0],:g.shape[1]];luz=.27+.33*np.exp(-((xx-130)/210)**2);t,m=rec(np.clip(g*luz+.03*np.clip(g-.3,0,1),0,1),P,640,-1)
    yb=632;x0,y0=505,118;hh,ww=t.shape;Yt=np.arange(hh)+y0;ond=yb+6*np.sin((np.arange(ww))/37.)+4*np.sin(np.arange(ww)/13.);m=m*np.clip((ond[None]-Yt[:,None])/5,0,1)
    r=pega(r,t,m,x0,y0)
    som=np.zeros((H,W));som[yb:yb+70,x0+40:x0+ww-20]=1;som=N.gaussian_filter(som,(16,24));r=r*(1-.45*som*(Y>yb-4))
    return r
def aland():                                      # huso sin alas con llama blanca, del mar de Åland hacia Suecia
    g=foto('al3');ho=g.copy();b=(540,430,625,484)   # quita el crucero moderno
    for x in range(b[0],b[2]):
        t=(x-b[0])/(b[2]-b[0]);ho[b[1]:b[3],x]=g[b[1]:b[3],b[0]-6]*(1-t)+g[b[1]:b[3],b[2]+5]*t
    yy,xx=np.mgrid[:g.shape[0],:g.shape[1]];sil=(g<.40)&(yy>440)&~((xx>530)&(xx<640)&(yy<478));ho=np.where(sil,g,ho);sil=np.asarray(Image.fromarray((N.gaussian_filter(sil*1.,.7)*255).astype('uint8')).resize((W,800),3),float)/255;r=np.asarray(Image.fromarray((ho*255).astype('uint8')).resize((W,800),3),float)/255;Y,X=np.mgrid[:800,:W]
    ce=np.clip((606-Y)/3,0,1)*(1-sil);r=ce*(.10+.42*(r-.35)+.26*np.clip(Y/608,0,1)**2)+(1-ce)*(.02+.50*r);r=np.clip(r,0.03,1)
    cx,cy,a=760,250,np.deg2rad(14);u=(X-cx)*np.cos(a)+(Y-cy)*np.sin(a);v=-(X-cx)*np.sin(a)+(Y-cy)*np.cos(a)   # va hacia la izquierda
    L=185;k=np.clip(1-(u/(L/2))**2,0,1)**.8*19;cu=1/(1+np.exp((abs(v)-k)/1.0))*(abs(u)<L/2);f=u-L/2
    lla=np.where((f>-4)&(f<92),np.exp(-(v/(3+13*np.clip(1-f/92,0,1)**.7*np.clip((f+8)/22,0,1)))**2)*np.clip(1.15-f/110,0,1),0);rng=np.random.default_rng(2);halo=np.exp(-np.hypot(f-35,v*1.3)/60)
    r=r+(1-r)*.16*halo;r=r+(1-r)*np.clip(N.gaussian_filter(lla,1.5)*1.25,0,1)
    vol=np.clip(.22+.42*np.clip(-v/20+.15,0,1)+.25*np.clip(f/60+1,0,1)*.5,0,1);return r*(1-cu)+vol*cu
def gibraltar():                                  # dron sobre la pista, de noche, y el avión a la espera
    a=foto('gb9',W,(0,0,960,620));H=a.shape[0];Y,X=np.mgrid[:H,:W];e=1.25;r=.05+.30*a;cie=Y<112*e-30;r=np.where(Y<np.interp(X[0],[0,300,700,1000,1200],[100,92,86,96,86])[None],.13+.10*(Y/110)**2,r);rng=np.random.default_rng(4)
    L=lambda x0,y0,x1,y1,n:[(x0+(x1-x0)*t,y0+(y1-y0)*t) for t in np.linspace(0,1,n)]
    q=np.zeros((H,W));seco=(a>.55)&(Y>118)&(Y<330)&(X>760);p=np.argwhere(seco);s=p[rng.choice(len(p),260)];q[s[:,0],s[:,1]]=rng.uniform(.3,1,260)
    seco=(a>.55)&(Y>300)&(Y<520)&(X<640);p=np.argwhere(seco);s=p[rng.choice(len(p),90)];q[s[:,0],s[:,1]]=rng.uniform(.3,.9,90)
    seco=(Y>98)&(Y<135)&(X>380);p=np.argwhere(seco);s=p[rng.choice(len(p),120)];q[s[:,0],s[:,1]]=rng.uniform(.2,.6,120);r=np.clip(r+N.gaussian_filter(q,1.3)*8+N.gaussian_filter(q,10)*22,0,1)
    for x,y in L(120,304,1195,430,30)+L(42,322,1195,506,32):r=brillo(r,x,y,.95,7)
    for fx,fy,k,E in((640,50,1,13),(665,48,.6,5),(619,47,.5,4)):r=brillo(r,fx,fy,k,E)   # el avión, lejos, sobre la bahía
    S=4;im=Image.new('L',(430*S,210*S));m=im.copy();D=ImageDraw.Draw(im);M=ImageDraw.Draw(m)
    def el(x,y,a,b,g):
        for d_,gg in((D,g),(M,255)):d_.ellipse([(x-a)*S,(y-b)*S,(x+a)*S,(y+b)*S],fill=gg)
    def ln(p,g,w):
        for d_,gg in((D,g),(M,255)):d_.line([(x*S,y*S) for x,y in p],fill=gg,width=int(w*S),joint='curve')
    for x,y,f in((118,62,.8),(312,62,.8),(66,92,1),(364,92,1)):
        ln([(215+(x-215)*.22,86),(x,y+10)],46 if f<1 else 62,9*f);el(x,y+8,9*f,13*f,54);M.ellipse([(x-58*f)*S,(y-9-7*f)*S,(x+58*f)*S,(y-9+7*f)*S],fill=70);D.ellipse([(x-58*f)*S,(y-9-7*f)*S,(x+58*f)*S,(y-9+7*f)*S],fill=120);ln([(x-54*f,y-7),(x+54*f,y-11)],95,3)
    D.rounded_rectangle([168*S,70*S,262*S,112*S],18*S,fill=70);M.rounded_rectangle([168*S,70*S,262*S,112*S],18*S,fill=255);D.rounded_rectangle([174*S,71*S,256*S,86*S],8*S,fill=112);el(215,120,13,13,34);el(215,121,6,6,150)
    for s_ in(-1,1):ln([(215+s_*36,108),(215+s_*48,142)],50,5);ln([(215+s_*48-16,143),(215+s_*48+16,143)],50,5)
    w=(265,129);t=np.asarray(im.resize(w,1).rotate(-7,3,True),float)/255;mm=np.asarray(m.resize(w,1).rotate(-7,3,True),float)/255;x,y=215,112;r=pega(r,t*1.5+.06,mm,x,y)
    for fx,fy,k in((x+50,y+63,.9),(x+232,y+85,.9)):r=brillo(r,fx,fy,k,6)
    return r
SX,SY=95,330
def tiburon():                                    # tiburón blanco de perfil, con la boca abierta
    i=Image.open(C+'s7.jpg').convert('L');P=[(112,473),(160,470),(235,458),(330,462),(330,486),(250,489),(170,487)];m=Image.new('L',i.size);ImageDraw.Draw(m).polygon(P,255);G=(262,466);a=30
    o=i.copy();d=ImageDraw.Draw(o);d.polygon([(95,466),(200,462),(262,455),(300,475),(262,500),(215,530),(150,556)],fill=14)
    o.paste(i.rotate(a,3,center=G),(0,0),m.rotate(a,3,center=G));d=ImageDraw.Draw(o)
    for x in range(112,222,13):d.polygon([(x,466),(x+10,465),(x+6,478)],fill=250)
    for k in range(7):x=152+k*12;y=527-k*6.9;d.polygon([(x,y),(x+8,y-4),(x+2,y-11)],fill=235)
    return np.asarray(o,float)/255
def stpierre():                                   # el tiburón muerde el costado del doris, en la rada
    f=foto('sp4',W,(0,40,960,520));h0=int(355*1.25-50);ci=f[:h0];mar=oceano(800-h0);mar=mar*np.clip(np.linspace(1.5,1,800-h0),0,2)[:,None]*.9
    r=np.concatenate([ci,mar]);H=800;Y,X=np.mgrid[:H,:W];r=np.where(Y<h0,.16+.34*(r-.3)+.34*(Y/h0)**2,.05+.62*r)
    b=foto('do2');P=[(72,324),(100,318),(122,331),(152,345),(158,366),(185,384),(250,376),(400,352),(600,310),(770,268),(842,248),(862,246),(866,290),(858,330),(820,420),(770,520),(752,546),(735,546),(650,548),(480,545),(330,528),(210,495),(140,455),(105,410),(92,370),(76,345)]
    t,m=rec(b*.62+.02,P,760,9);bx,by=395,250
    def fig(n,w,caja,x,y,giro,k=1,esp=False):
        i=Image.open(C+'fig/'+n+'.png').convert('RGBA');i=i.crop(i.getbbox());i=i.crop((0,0,i.width,int(i.height*caja)));i=i.resize((w,round(i.height*w/i.width)),3)
        if esp:i=i.transpose(0)
        i=i.rotate(giro,3,True);a_=np.asarray(i.convert('L'),float)/255;pega(r,np.clip(a_*k,0,1),np.asarray(i.split()[3],float)/255,x,y)
    fig('c0',150,.62,590,215,10,.55);fig('s1',140,.62,830,185,-4,.45)
    s=tiburon();S=[(64,452),(128,404),(230,345),(340,303),(440,277),(470,225),(503,166),(514,168),(524,236),(546,268),(640,268),(640,370),(560,410),(470,448),(375,470),(330,500),(250,545),(180,566),(140,560),(120,540),(150,515),(190,488),(100,474),(70,466)]
    ts,ms=rec(s*.60+.02,S,400,38,True)
    r=pega(r,t,m,bx,by);hs=ts.shape[0];ms=ms*np.clip((hs*.80-np.arange(hs)[:,None]+5*np.sin(np.arange(ts.shape[1])/19.)[None])/7,0,1);r=pega(r,ts,ms,SX,SY)
    # remo en alto
    im=Image.new('L',(W*2,H*2));d=ImageDraw.Draw(im);d.line([(1540,600),(1130,980)],fill=255,width=17);d.polygon([(1150,945),(1172,970),(1020,1120),(985,1135),(1000,1098)],fill=255);o=np.asarray(im.resize((W,H),3),float)/255;r=r*(1-o)+o*(.62-.0003*X)
    # línea de agua y espuma
    rng=np.random.default_rng(3);n=N.gaussian_filter(rng.standard_normal((H,W)),(2,5));n/=n.std()
    lin=np.interp(np.arange(W),[0,120,300,470,640,900,1060,1200],[640,640,628,660,700,690,640,640]);z=Y-lin[None]-5*np.sin(X/19.)
    base=np.concatenate([np.zeros((h0,W)),.05+.62*mar]);k=np.clip(z/6,0,1)*(Y>560);r=r*(1-k)+base*k
    esp=np.exp(-(z/11)**2)*np.clip(.15+.6*n,0,1)*np.clip((X-120)/120,0,1)*np.clip((1090-X)/120,0,1);r=r+(1-r)*.8*np.clip(esp,0,1)
    for x,y,q in((230,640,85),(400,600,60)):
        g=np.exp(-np.hypot(X-x,(Y-y)*1.3)**2/q**2)*np.clip(n*.7-.55,0,1);r=r+(1-r)*.8*g
    return r
def autillo():                                    # egagrópilas en un hueco de la roca
    f=foto('op1',W,(40,40,800,640));su=N.gaussian_filter(f,9);ma=np.clip(N.gaussian_filter((N.gaussian_filter(f,5)<.43)*1.,7)*2.2,0,1);f=ma*N.gaussian_filter(f,1.2)+(1-ma)*(su*.85+.15*f);H=800;f=np.pad(f,((0,0),(0,0)))[:H];r=f[:H].copy();H=r.shape[0];Y,X=np.mgrid[:H,:W]
    r=np.clip((r-.10)*1.55,0,1);t=np.clip((300-Y)/160,0,1);r=(1-t)*r+t*N.gaussian_filter(r,7);r=r*(.16+.84*np.clip((Y-130)/260,0,1))
    k=foto('ca3',W)[330:330+H];rng=np.random.default_rng(8);n=N.gaussian_filter(rng.standard_normal((H,W)),22);n/=n.std();n2=N.gaussian_filter(rng.standard_normal((H,W)),5);n2/=n2.std()
    d=np.hypot((X-600)/520,(Y-500)/np.where(Y<500,400,330));d=np.maximum(d,0)+.035*n+.003*n2   # boca del hueco
    fuera=1/(1+np.exp(-(d-1)/.008));som=np.clip((1.0-d)/.28,0,1);r=r*(.25+.75*som**.8)
    bo=np.exp(-((d-1.03)/.035)**2)*np.clip((Y-200)/500,0.15,1);roc=np.clip(.27+.52*N.gaussian_filter(k,2)+.15*bo,0,1);return r*(1-fuera)+roc*fuera
F=dict(malvinas=malvinas,ra=ra,aland=aland,gibraltar=gibraltar,stpierre=stpierre,autillo=autillo)
if __name__=='__main__':
    for n in Q or F:saca(n,F[n]())
