import sys,numpy as np
sys.path.insert(0,'/tmp/t36/graf')
from objetos import *
from PIL import Image,ImageDraw,ImageFilter
I='/tmp/t36/im/';E='/tmp/t36/esc/';Fg='/tmp/t36/graf/figuras/';O='/tmp/t36/sal/'
import os;os.makedirs(O,exist_ok=True)
g=nd.gaussian_filter
def foto(f,cr=None,w=1920):
    a=Image.open(f).convert('L')
    if cr:a=a.crop(cr)
    return np.asarray(a.resize((w,round(w*a.height/a.width)),3),float)/255
def capa(G,png,dy=0,k=1.,gm=1.):
    a=Image.open(png).convert('RGBA').resize((1920,1280),3);a=np.asarray(a,float)/255;t=np.clip(((a[...,:3]@[.3,.59,.11])*k),0,1)**gm;al=a[...,3]
    h=min(G.shape[0]-dy,1280);G[dy:dy+h]=G[dy:dy+h]*(1-al[:h])+t[:h]*al[:h]
def poli(sh,P,bl=0):
    m=Image.new('L',(sh[1],sh[0]));ImageDraw.Draw(m).polygon([tuple(p) for p in P],fill=255);return g(np.asarray(m,float)/255,bl)
def luz(G,x,y,r,v=1.,halo=3.,f=.5):
    Y,X=np.mgrid[:G.shape[0],:G.shape[1]];d=np.hypot(X-x,Y-y);G[:]=np.maximum(G,f*np.exp(-d/(r*halo)));m=np.clip(r-d+.5,0,1);G[:]=G*(1-m)+v*m
def sal(G,n):Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(O+n+'.png')
def malta():
    G=foto(I+'mal2.jpg',(0,0,960,640));h=G.shape[0]
    im=np.asarray(Image.open(I+'mal2.jpg').convert('RGB').crop((0,0,960,640)).resize((1920,h),3),float);az=(im[...,2]>im[...,0]+12)&(G>.25)&(np.arange(h)[:,None]<520);az=nd.binary_opening(az,iterations=2);lab,n=nd.label(az);az=g((lab==lab[10,900]).astype(float),1.3)
    G=G*(1-az)+az*(.58+.28*np.clip(np.arange(h)[:,None]/460,0,1))
    c=(1060,205);P=np.array([(-92,6),(-18,-46),(86,-10),(26,44)])+c;r=poli(G.shape,P,0);r=nd.gaussian_filter(r,(5,9));s=poli(G.shape,(P-c)*[.62,.5]+c+[-4,3],9)
    G=G*(1-r)+(.17-.08*s)*r
    sal(G,'xemxija-1989')
def andorra():
    G=foto(I+'and3.jpg',(0,20,960,560));h=G.shape[0]
    im=np.asarray(Image.open(I+'and3.jpg').convert('RGB').crop((0,20,960,560)).resize((1920,h),3),float);az=((im[...,2]>im[...,0]+14)|(im.min(2)>190))&(np.arange(h)[:,None]<720);az=np.cumprod(nd.binary_closing(np.pad(az,((40,0),(0,0)),constant_values=True),np.ones((9,9)))[40:],0);sk=az.sum(0);sk=nd.median_filter(sk,61);az=(np.arange(h)[:,None]<sk[None]);az=g(az.astype(float),1.3);az=np.maximum(az,(np.arange(h)[:,None]<300)*1.)
    y=np.arange(h)[:,None]/640;G=(G*.62+.03)*(1-az)+az*(.34+.26*np.clip(y,0,1)**1.5)
    U=210;G=np.concatenate([np.full((U,1920),G[2,900]),G]);h+=U
    G[:U+560]=np.where(G[:U+560]>9,0,G[:U+560])
    cx,cy,R=1180,225,128;Q=np.array([(0,-R),(R,0),(0,R),(-R,0)])+[cx,cy]
    G+=.20*g(poli(G.shape,Q),34);p=poli(G.shape,Q,1.2);Y,X=np.mgrid[:h,:1920];br=.80+.13*np.cos((X-cx+(Y-cy))/15.);G=G*(1-p)+p*br
    rn=np.random.default_rng(4)
    for _ in range(11):
        u,v=rn.uniform(-.62,.62,2)*R
        if abs(u)+abs(v)<R*.75:luz(G,cx+u,cy+v,4.5,.12,.1,0)
    for q in Q:luz(G,q[0],q[1],25,1.,1.5,.75)
    figs=[('a1',330,1180,0),('a3',840,1150,0),('a2',1420,1150,0),('r2',1730,1165,0)]
    for n,x,al,gi in figs:
        im=Image.open(Fg+n+'.png');bb=im.getchannel('A').getbbox();k=bb[3]-bb[1];H=al*(1.17 if n=='a3' else 1)
        figura(G,Fg+n+'.png',x,h+(600 if n!='a3' else 640),H,gi,.95,0)
    sal(G,'andorra-enclar-1967')
def albania():
    a=foto('/tmp/t36/g3/mar.jpg');h=a.shape[0];hz=800;rn=np.random.default_rng(2)
    H=1240;G=np.zeros((H,1920));y=np.arange(H)[:,None]
    G[:]=.10+.17*np.clip(y/620,0,1)**1.6
    nu=foto('/tmp/t36/g3/mar.jpg',(0,0,960,360));nu=nu-g(nu,60);G[:640]+=nu[:640]*.30*np.clip(1-np.arange(640)/640,0,1)[:,None]
    agua=foto('/tmp/t36/g3/mar.jpg',(330,400,960,560));agua=(agua-g(agua,40))*1.5
    for i in range(620,930):
        j=min(int((i-620)*1.0),agua.shape[0]-1);G[i]=.13+.05*(i-620)/310+agua[j]
    # orilla con espuma y arena
    X=np.arange(1920);ola=930+16*np.sin(X/310)+5*np.sin(X/97+1);ar=(y>ola);z=foto('/tmp/t36/g3/mar.jpg',(330,400,960,560));n=g(rn.standard_normal((H,1920)),(1.2,3.5));n/=n.std()
    G=np.where(ar,.20+.07*np.clip((y-930)/300,0,1)+.022*n,G)
    for d,w,v in((0,7,.34),(-52,4,.15),(-104,3,.09)):
        o=ola+d+5*np.sin(X/33+d);G+=v*np.exp(-((y-o)/w)**2)*(.55+.45*(g(rn.standard_normal((1,1920)),(0,22))[0]*22>-.8))
    ox,oy=1085,505;G+=.16*np.exp(-((X-ox)/46)**2)*np.exp(-((y-640)/170)**2)*(y>620)*(y<ola)*(1+.9*np.sin(y*.9+6*np.sin(X/9)))
    luz(G,ox,oy,11,1,3.2,.55)
    m=np.exp(-np.abs(X-ox)/46)*np.exp(-((y-oy)/2.6)**2)+np.exp(-np.abs(y-oy)/46)*np.exp(-((X-ox)/2.6)**2)+.55*np.exp(-np.hypot(X-ox,y-oy)/30)*(np.abs(np.abs(X-ox)-np.abs(y-oy))<2.2);G=np.clip(G+m*.85,0,1)
    figura(G,Fg+'g1.png',560,1185,830,0,1.45,1);figura(G,Fg+'g2.png',820,1205,850,0,1.25,1)
    sal(G,'seman-2007')
def lux():
    G=foto(I+'lux3.jpg',(0,0,960,640));h=G.shape[0]
    def t(x0,y0,x1,y1):tapa(G,x0,y0,x1,y1)
    t(735,80,800,318)
    im=np.asarray(Image.open(I+'lux3.jpg').convert('RGB').crop((0,0,960,640)).resize((1920,h),3),float);Y,X=np.mgrid[:h,:1920]
    G=np.clip(G,0,1);az=g((G>.70).astype(float),2)*(Y<460);G=(G*.72+.04)*(1-az)+az*(.36+.30*np.clip(Y/430,0,1))
    G=np.concatenate([np.full((60,1920),.36),G])[:1280];Y,X=np.mgrid[:G.shape[0],:1920]
    def bola(x,y,r,L,f=1.):
        u=X-x;w=r*np.clip(1-u/L,0,1)**.55;col=np.exp(-((Y-y)/(w*.62+1))**2)*(u>0)*(u<L)*np.clip(1-u/L,0,1)**.7
        cab=np.exp(-(np.hypot(u,(Y-y)*1.05)/r)**4);G[:]=np.clip(np.maximum(G,f*np.maximum(col*.97,cab)),0,1)
        G[:]=np.maximum(G,f*.66*np.exp(-np.hypot(u,Y-y)/(r*1.9)))
    bola(640,185,44,300)
    for x,y,r,L in((985,196,15,120),(1105,172,12,105),(1190,203,11,95),(1305,182,9,85),(1390,196,8,75),(1470,180,6,62)):bola(x,y,r,L)
    capa(G,E+'tejado.png',60 if 0 else 0,.95)
    sal(G,'luxemburgo-1986')
def bosnia():
    G=np.zeros((1280,1920));a=foto(I+'bos3.jpg',(150,60,810,465));G[:a.shape[0]]=a[:1280];ry=np.clip((G-g(G,14))*3.2,0,1);G=np.clip(.05+.62*g(G,2)+ry,0,1);z=a.shape[0]
    G=np.roll(G,-330,0) if z>1000 else G
    capa(G,E+'patio_bo.png',0,1.25,1.05);sal(G,'gornji-lajici-2007')
def bielorrusia():
    G=np.zeros((1280,1920));Y,X=np.mgrid[:1280,:1920];G[:]=.05+.10*np.clip(Y/900,0,1)**2
    nb=np.random.default_rng(5).standard_normal((1280,1920));a=g(nb,(14,95));G+=.03*a/a.std()*np.exp(-((Y-420)/320)**2)
    def anillo(cx,cy,A,B,ang,n,la,an,v):
        t0=np.radians(ang)
        for k in range(n):
            t=2*np.pi*k/n+.1;px,py=A*np.cos(t),B*np.sin(t);tx,ty=-A*np.sin(t),B*np.cos(t);q=np.hypot(tx,ty);f=.45+.55*q/A
            x=cx+px*np.cos(t0)-py*np.sin(t0);y=cy+px*np.sin(t0)+py*np.cos(t0);d=np.arctan2(ty,tx)+t0;u=(X-x)*np.cos(d)+(Y-y)*np.sin(d);w=-(X-x)*np.sin(d)+(Y-y)*np.cos(d)
            r=np.sqrt((u/(la*f))**2+(w/an)**2);G[:]=np.maximum(G,v*np.clip(1.6-r**2*.9,0,1));G[:]=np.maximum(G,.42*v*np.exp(-np.sqrt((u/(la*f*2))**2+(w/(an*3.2))**2)))
    anillo(930,330,560,185,-9,22,40,12,1.);anillo(930,330,300,96,-9,13,25,8,.85)
    capa(G,E+'aldea_by.png',0,1.35,.9);sal(G,'logoisk-2006')
def macedonia():
    f=foto(I+'mac1.jpg',(470,330,960,640),2600);f=f[60:1340,380:2300];f=f[:1280,:1920];G=np.clip(.10+.80*f,0,1);h=G.shape[0];rn=np.random.default_rng(7)
    Y,X=np.mgrid[:h,:1920].astype(float);x=(X-905)/335;y=(Y-610)/225;ro=np.radians(-8);x,y=x*np.cos(ro)-y*np.sin(ro),x*np.sin(ro)+y*np.cos(ro)
    r=np.hypot(x,y);t=np.arctan2(y,x);L=np.zeros_like(G);B=np.zeros_like(G)
    lim=g(rn.standard_normal(G.shape),7);lim/=lim.std();r=r+.008*lim
    for k in range(3):
        u=np.mod(t-k*2*np.pi/3+.3,2*np.pi)/np.radians(205)          # 0 = cabeza ancha, 1 = punta
        c=.57+.41*np.clip(u,0,1)**.7;w=.215*np.sqrt(np.clip(u*8,0,1))*np.clip(1-u,0,1)**.62;d=(w-np.abs(r-c))*(u<1)
        m=np.clip(d/.012,0,1)*(u<1);e=np.exp(-(d/.020)**2)*(u<1)*(w>.01);L=np.maximum(L,m);B=np.maximum(B,e)
    L=g(L,1.1);surco=.045*np.sin(r*95+2*np.sin(t*3))+.02*g(rn.standard_normal(G.shape),1.2)*3
    loc=g(G,40);G=G*(1-.0*L);G=G*(1-L)+L*(loc+.27+surco*1.6);G=G*(1-.75*g(B,1))
    a=Image.open(E+'piernas.png').convert('RGBA');a=a.crop(a.getbbox());a=a.resize((round(a.width*620/a.height),620),3);q=np.asarray(a,float)/255
    pega(G,np.clip((q[...,:3]@[.3,.59,.11])*.42,0,1),q[...,3],1560,h-250)
    for x0,x1 in((1290,1390),(1830,1800)):
        m=Image.new('L',(1920,h));ImageDraw.Draw(m).line([(x0,h),(x1,0)],fill=255,width=5);m=np.asarray(m,float)/255;G=G*(1-m)+.1*m
    sal(G,'karbinci-2012')
for n in sys.argv[1:]:globals()[n]()
