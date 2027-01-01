import sys;sys.path.insert(0,'/tmp/ref/bl')
from objetos import *
from PIL import ImageDraw
T='/tmp/t37/';rng=np.random.default_rng(5)
def L(f,w=1200,crop=None):
    m=Image.open(T+f).convert('L')
    if crop:a,b=m.size;m=m.crop((int(crop[0]*a),int(crop[1]*b),int(crop[2]*a),int(crop[3]*b)))
    return np.asarray(m.resize((w,round(w*m.height/m.width)),Image.LANCZOS),float).copy()/255
def XY(G):y,x=np.mgrid[0:G.shape[0],0:G.shape[1]].astype(float);return x,y
def fig(G,f,x,pie,alto,giro=0,tono=1.,som=.5,gam=1.):
    im=Image.open(f).convert('RGBA');a=np.asarray(im,float)/255;ys,xs=np.where(a[...,3]>.97);s=alto/(ys.max()-ys.min());cx=(xs.min()+xs.max())/2
    im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);a=np.asarray(im,float)/255
    if giro:a=a[:,::-1];cx=Image.open(f).width-cx
    al=np.where(a[...,3]>.9,a[...,3],a[...,3]*som);c=np.clip((a[...,:3]@[.3,.59,.11])**gam*tono,0,1)
    Y,X=round(pie-ys.max()*s),round(x-cx*s);h,w=G.shape;y0,x0=max(0,Y),max(0,X);y1,x1=min(h,Y+a.shape[0]),min(w,X+a.shape[1])
    q=al[y0-Y:y1-Y,x0-X:x1-X];G[y0:y1,x0:x1]=G[y0:y1,x0:x1]*(1-q)+c[y0-Y:y1-Y,x0-X:x1-X]*q
def glow(G,x,y,r,k=1.,rx_=1,an=0):
    X,Y=XY(G);X-=x;Y-=y;c,s=np.cos(np.radians(an)),np.sin(np.radians(an));u=(X*c+Y*s)/rx_;v=-X*s+Y*c;R=np.hypot(u,v)
    a=np.clip(k*(1.3*np.exp(-(R/r)**2)+.35*np.exp(-(R/(3.2*r))**2)),0,1);G+=(1-G)*a
def estrellas(G,hz,n=90):
    s=np.zeros_like(G)
    for _ in range(n):s[int(rng.random()*hz),int(rng.random()*G.shape[1])]=rng.random()
    G+=nd.gaussian_filter(s,1.1)*4
def S(G,n):Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(f'c_{n}.png')
def suave(m,s):return nd.gaussian_filter(m.astype(float),s)

def pamir():
    G=L('r2/img/tj1.jpg',1200);h,w=G.shape
    G[385:432,540:640]=np.where(G[385:432,540:640]>.62,np.nan,G[385:432,540:640]);z=G[370:445,520:660];m=np.isnan(z);z[m]=np.nanmedian(z)*1.02;m=suave(m,2);z2=nd.gaussian_filter(np.where(np.isnan(z),.5,z),3);G[370:445,520:660]=z*(1-m)+z2*m
    fig(G,'f_cria.png',596,422,38,0,.5,0);fig(G,'f_mochila.png',255,1290,850,0,1.,0,1.1);return G[60:]
def barein():
    G=L('r3/base-bh1.jpg',1200);h,w=G.shape;X,Y=XY(G);hz=int(.548*h)
    b=suave(Y<hz,2);cielo=.16+.17*(Y/hz)**1.6;mar=.10+.12*np.clip((Y-hz)/(h-hz),0,1)+.9*(G-nd.gaussian_filter(G,14))
    boat=np.clip((.17-L('r3/base-bh1.jpg',1200))/.05,0,1)*(Y>hz-50)*(Y<hz+70);G=cielo*b+mar*(1-b);G=G*(1-boat)+.03*boat;estrellas(G,hz-60)
    # cuerpo de arriba-izquierda a abajo-derecha: luces blancas delante, cola ancha de bolas de fuego
    P0=np.array([150.,80]);P1=np.array([800.,300]);d=(P1-P0)/np.linalg.norm(P1-P0);n=np.array([-d[1],d[0]]);Lg=np.linalg.norm(P1-P0)
    u=(X-P0[0])*d[0]+(Y-P0[1])*d[1];v=(X-P0[0])*n[0]+(Y-P0[1])*n[1];t=np.clip(u/Lg,0,1);an=7+40*(1-t)**.8
    hu=np.exp(-(v/an)**2)*np.clip(u/90,0,1)*(u<Lg)*(.05+.42*t**2)*(.75+.5*suave(rng.random(G.shape)>.5,7));G+=(1-G)*np.clip(hu,0,1)
    for i in range(46):
        q=rng.random()**.8;p=P0+d*Lg*q+n*rng.normal(0,.45)*(8+50*(1-q));r=rng.uniform(2.5,6)*(.6+.5*q);glow(G,*p,r,.8,1.8,np.degrees(np.arctan2(d[1],d[0])))
    for q,r in((1.0,11),(1.05,9),(1.095,7),(.95,12)):glow(G,*(P0+d*Lg*q),r,1.2,1.5,18)
    ref=np.exp(-((X-800)/90)**2)*np.clip((Y-hz)/15,0,1)*np.exp(-(Y-hz)/190);G+=ref*.55*np.clip(.5+nd.gaussian_filter(rng.standard_normal(G.shape),(1.2,10))*9,0,1.4)
    for k,x,p,a,g in((1,250,905,330,0),(3,395,900,338,0),(0,545,912,326,1),(4,680,902,330,0),(2,1010,905,322,1)):fig(G,f'f_g{k}.png',x,p,a,g,.72,0,1.2)
    return G[:890]
def catar():
    G=L('r3/base-qa2.jpg',1200);G=np.concatenate([np.tile(G[4:8].mean(0),(120,1)),G]);h,w=G.shape;X,Y=XY(G);hz=int(120+.47*(h-120))
    ci=cielo(G,.46,hz);O=G.copy();N=np.where(Y<120+.58*(h-120),O**1.5*.62,.13+.9*(O-nd.gaussian_filter(O,20))+.05)
    G=N*(1-ci)+(.15+.14*np.clip(Y/hz,0,1)**2)*ci;estrellas(G,330,70)
    G[:]=np.clip(G,0,1)
    f=lambda p:np.minimum(elip(p,(.80,.46,.8),(0,.07,0)),elip(p,(1.02,.17,1.02)))
    def col(P):return np.where((P[...,0]<.06)&(P[...,1]>.16)&(P[...,1]<.45)&(abs(((P[...,0]+.02)%.27)-.13)<.115),.35,1.)
    C,A=pinta(f,440,1.1,rx(-9)@rz(-3),amb=.34,dif=.34,bri=.5,color=col);glow(G,610,262,105,.40,2.0);pega(G,C,A,610,262)
    for dx,dy,r,k in((-196,12,19,1.25),(4,50,15,1.05),(198,-8,11,.6)):glow(G,610+dx,262+dy,r,k)
    for dx,a in((-196,.5),(4,.45),(198,.16)):
        ref=np.exp(-((X-610-dx)/26)**2)*np.clip((Y-(120+.60*(h-120)))/20,0,1);G+=ref*a*np.clip(.5+nd.gaussian_filter(rng.standard_normal(G.shape),(1.5,9))*8,0,1.4)
    for x,y in((205,hz+52),(305,hz+60),(655,hz+58),(715,hz+62),(700,hz+38)):glow(G,x,y,4,.9)
    return G[:-60]
def cielo(G,um,tope):
    lb,_=nd.label(nd.gaussian_filter(G,1.2)>um);m=lb==lb[2,G.shape[1]//2];m[tope:]=False;return suave(nd.binary_closing(np.pad(m,9,mode='edge'),iterations=3)[9:-9,9:-9],1.1)
def mary():
    G=L('r1/fotos/mary_apt.jpg',1200);h,w=G.shape
    y0,y1=205,505;z=G[y0:y1].copy();md=nd.median_filter(z,61);lb,n=nd.label((z>.66)&(z-md>.07));sz=nd.sum(np.ones_like(z),lb,range(1,n+1));m=np.isin(lb,[i+1 for i,q in enumerate(sz) if q<1500])
    m=nd.binary_dilation(m,iterations=4);r_=np.random.default_rng(1);lo=np.where(m,np.nan,z);fill=np.where(np.isnan(np.roll(z*np.where(m,np.nan,1),62,1)),md,np.roll(z,62,1));m=suave(m,1.3);G[y0:y1]=z*(1-m)+(.6*md+.4*fill)*m
    G=np.concatenate([np.tile(nd.gaussian_filter1d(G[4:40].mean(0),80),(360,1)),G]);h,w=G.shape;X,Y=XY(G);G[300:380]=nd.gaussian_filter(G[300:380],(18,5))
    ci=cielo(G,.42,640) if False else 0
    def f(p):return np.minimum(elip(p,(1,.15,1)),elip(p,(.52,.24,.52),(0,.06,0)))
    def col(P):
        a=np.arctan2(P[...,0],-P[...,2]);R=np.hypot(P[...,0],P[...,2]);return np.where((R>.80)&(R<.93)&(abs(((a*57.3)%15)-7.5)<3.4)&(P[...,1]<.02),.30,1.)
    C,A=pinta(f,900,1.1,rx(13),amb=.30,dif=.42,bri=.25,color=col);DX,DY=560,215;pega(G,C,A,DX,DY)
    k=Image.new('L',(w*2,h*2));d=ImageDraw.Draw(k);hum=np.zeros_like(G)
    for (a,b),(c,e),(s,t) in(((990,610),(1035,470),(880,262)),((1085,600),(1118,395),(925,228)),((890,612),(930,520),(800,290))):
        d.line([2*s,2*t,2*c,2*e],255,13)
        for q in np.linspace(0,1,70):
            xx=a+(c-a)*q+10*np.sin(q*5)*(1-q);yy=b+(e-b)*q;r=3.5+9*(1-q);hum=np.maximum(hum,np.exp(-((X-xx)**2+(Y-yy)**2)/r**2)*(.55+.45*q))
    hum=nd.gaussian_filter(hum,2)*(.8+.3*suave(rng.random(G.shape)>.5,3));G+=(1-G)*np.clip(hum,0,1)*.95
    b=np.asarray(k.resize((w,h)),float)/255;G+=(1-G)*np.clip(b+.5*nd.gaussian_filter(b,7),0,1)
    for c,e in((1035,470),(1118,395),(930,520)):
        glow(G,c,e,20,1.1)
        for i in range(18):aa=rng.random()*6.28;r=rng.uniform(18,46);x,y=int(c+r*np.cos(aa)),int(e+r*np.sin(aa));G[y-2:y+3,x-2:x+3]=.12
    return G[:1010]
def singapur():
    G=L('r4/src/sg-bungalow1.jpg',1200);h,w=G.shape;X,Y=XY(G);ci=cielo(G,.58,int(.55*h));z=G[330:520,400:720];z[:]=np.minimum(z,.36);G=(.08+.62*nd.gaussian_filter(G,.8)**1.05)*(1-ci)+(.20+.10*Y/h)*ci
    estrellas(G,230,40)
    for x,y,r,a in((370,140,20,-18),(520,178,18,14)):glow(G,x,y,r,.95,1.9,a)
    fig(G,'f_camara.png',330,1085,760,0,.80,0,1.1);return G[:900]
def jafr():
    G=L('r4/src/jafr-main.jpg',1200);h,w=G.shape;X,Y=XY(G);hz=int(.60*h);O=G.copy();ci=cielo(O,.50,hz)
    G=(O**1.2*.50)*(1-ci)+(.12+.16*(Y/hz)**2)*ci;G=np.clip(G,0,1);estrellas(G,300,60)
    suel=np.exp(-(((X-330)/420)**2+((Y-700)/150)**2))*(Y>.62*h);G+=O*suel*.75
    f=lambda p:np.minimum(elip(p,(1,.20,1)),elip(p,(.46,.42,.46),(0,.05,0)))
    def col(P):a=np.arctan2(P[...,0],-P[...,2]);R=np.hypot(P[...,0],P[...,2]);return np.where((P[...,1]>.20)&(P[...,1]<.30)&(abs(((a*57.3)%30)-15)<7),1.6,1.)
    for cx,cy,n,g in((150,520,230,6),(610,500,200,-5),(375,560,420,0)):
        b=cy+n*.30;t=np.clip((Y-cy)/(b-cy),0,1.4);an=n*(.13+.22*t);ray=.75+.25*np.cos((X-cx)/(an+1)*9);G+=(1-G)*np.clip(1-(abs(X-cx)/an)**4,0,1)*(Y>cy)*(Y<b)*ray*.95
        glow(G,cx,b,n*.10,.9,3.2);C,A=pinta(f,n,1.1,rx(8)@rz(g),amb=.34,dif=.34,bri=.35,L=(0,.6,-.6),color=col);pega(G,C,A,cx,cy)
    for x,p,a in((285,752,158),(365,760,170),(455,750,162)):
        m=np.zeros_like(G)+0;B=G.copy();fig(B,'f_g0.png',x,p,a,0,.06,0);G[:]=B
    for k,x,p,a,g in((3,660,935,330,1),(1,800,930,322,0),(0,930,940,328,0)):fig(G,f'f_g{k}.png',x,p,a,g,.62,0,1.2)
    return G[120:900]
def shaitan():
    G=L('img/kg5.jpg',1200);h,w=G.shape;X,Y=XY(G);r=np.random.default_rng(2)
    for x0,y0,x1,y1,dx,dy in((520,590,905,650,0,80),(330,690,705,800,-330,0),(20,660,130,760,140,0),(560,560,760,620,0,75),(760,735,860,790,120,0),(590,520,700,580,0,110),(880,600,1010,680,60,60)):
        m=np.zeros_like(G);m[y0:y1,x0:x1]=1;m=suave(m,9);G=G*(1-m)+np.roll(np.roll(G,-dx,1),-dy,0)*m
    G=np.clip(G*.85+.16*np.clip((Y-.35*h)/(.35*h),0,1),0,1)
    fig(G,'f_mi8.png',830,640,215,0,1.,.7);fig(G,'f_g2.png',560,905,360,1,.55,.5,1.1);fig(G,'f_mayor.png',330,945,420,0,.55,.5,1.2);fig(G,'f_video.png',150,930,400,0,.8,.5);fig(G,'f_g4.png',700,770,225,0,.5,.4)
    return G
def balakan():
    im=Image.open('e_balakan.png').convert('RGBA');a=np.asarray(im,float)/255;al=a[...,3];c=a[...,:3]@[.3,.59,.11];B=L('r2/img/az0-gazangul.jpg',1200)
    h,w=al.shape;F=np.full((h,w),.10);hh=230;sky=nd.gaussian_filter(B[:hh],1);mon=sky<.47;top=np.array([np.argmax(nd.gaussian_filter1d((sky[:,i]<.50).astype(float),3)>.5) for i in range(w)]);top=nd.gaussian_filter1d(top.astype(float),8)
    X,Y=XY(F);o=185;F[o:o+hh]=B[:hh]*.45+.06;F=np.where(Y<o+top[None],.17+.13*(Y/300),F);glow(F,905,70,27,1.3);estrellas(F,170,60)
    G=F*(1-al)+np.clip(c*1.12,0,1)*al;fig(G,'f_tirador.png',300,960,660,0,.75,0,.9);return G
def dubai():
    G=L('img/du4b.jpg',1200,(0,0,.78,.84));G=np.concatenate([np.tile(nd.gaussian_filter1d(G[4:12].mean(0),30),(130,1)),G]);h,w=G.shape;X,Y=XY(G);hz=130+int(.40*(h-130))
    ci=cielo(G,.60,hz);G=(.06+.55*G**1.3)*(1-ci)+(.15+.16*(Y/hz)**2)*ci;estrellas(G,330,70)
    r=np.random.default_rng(6)
    for _ in range(46):glow(G,r.uniform(10,1190),r.uniform(540,606),r.uniform(1.4,2.6),.9)
    OX,OY=690,235;u=np.hypot((X-OX)/150,(Y-OY)/66);a=np.clip(1.25-u**2.2*.75,0,1)*np.exp(-np.clip(u-.9,0,9)**2*9)+.28*np.exp(-(u/2.1)**2);G+=(1-G)*np.clip(a,0,1)
    ref=np.exp(-((X-OX)/100)**2)*np.clip((Y-650)/14,0,1)*np.exp(-(Y-650)/420);G+=ref*.5*np.clip(.5+nd.gaussian_filter(rng.standard_normal(G.shape),(1.4,10))*9,0,1.4)
    im=Image.open('f_lancha.png').convert('RGBA');im=im.crop(im.getchannel('A').getbbox());im=im.resize((700,round(im.height*700/im.width)),Image.LANCZOS);a=np.asarray(im,float)/255;al=a[...,3];c=(a[...,:3]@[.3,.59,.11])*.95
    x0,y0=470,h-a.shape[0]+105;Hh=h-y0;al=al[:Hh];G[y0:h,x0:x0+700]=G[y0:h,x0:x0+700]*(1-al)+c[:Hh]*al
    for q in(642,757):glow(G,q,y0+155,9,1.1)
    return G[40:]
if __name__=='__main__':
    for n in sys.argv[1:]:S(eval(n)(),n)
