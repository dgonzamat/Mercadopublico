"""Montajes de la tanda 35: comp.py saladare|leribe|dowa. Fotos en ../src, recortes y figuras en la carpeta actual."""
import sys,math,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
S='../src/'
def rgb(n,k=1.25):a=Image.open(S+n).convert('RGB');return np.asarray(a.resize((round(a.width*k),round(a.height*k)),3),float)/255
def gris(a):return a@np.array([.3,.59,.11])
def ruido(h,w,s,k):r=np.random.default_rng(k).standard_normal((h//s+4,w//s+4));z=nd.zoom(r,s,order=3)[:h,:w];return z/z.std()
def humo(h,w,k,s0=130):
    z=sum(ruido(h,w,max(4,int(s0/2**i)),k+i)*.62**i for i in range(5));z-=z.min();return z/z.max()
def capa(f,png,alto,x,pie,g=1.,sombra=0,flip=False,lum=None):
    """Pega un PNG recortado: alto en px, x del centro, y de los pies."""
    a=Image.open(png).convert('RGBA');a=a.crop(a.getchannel('A').point(lambda v:255*(v>60)).getbbox())
    if flip:a=a.transpose(0)
    a=a.resize((round(a.width*alto/a.height),round(alto)),3);b=np.asarray(a,float)/255;l=gris(b[...,:3]);al=b[...,3]
    L=np.zeros(f.shape);A=np.zeros(f.shape);x0=round(x-a.width/2);y0=round(pie-alto);h,w=f.shape
    X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(w,x0+a.width),min(h,y0+a.height)
    L[Y0:Y1,X0:X1]=l[Y0-y0:Y1-y0,X0-x0:X1-x0];A[Y0:Y1,X0:X1]=al[Y0-y0:Y1-y0,X0-x0:X1-x0];return L,A
def guarda(f,n):Image.fromarray((np.clip(f,0,1)*255).astype('uint8')).convert('RGB').save(n)
def llamas(h,w,puntos,k=5):
    """Fuego de pasto: lenguas finas e irregulares, inclinadas por el viento; puntos=[(x,y,alto)]."""
    r=np.random.default_rng(k);im=Image.new('L',(w*2,h*2));d=ImageDraw.Draw(im)
    for x,y,H in puntos:
        for _ in range(9):
            hh=H*abs(r.normal(.45,.33))+4;ww=hh*r.uniform(.10,.20)+1.5;bx=x+r.normal(0,1)*H*.9;by=y+r.normal(0,3);fa=r.uniform(0,6);iz=[];de=[];le=r.uniform(.1,.5)
            for i in range(13):
                t=i/12;c=bx+math.sin(t*5+fa)*hh*.10*t+hh*le*t*t;a=ww*(1-t)**.9*(.6+1.2*t*(1-t));iz.append((2*(c-a),2*(by-hh*t)));de.append((2*(c+a),2*(by-hh*t)))
            d.polygon(iz+de[::-1],fill=int(r.uniform(190,255)))
    return np.asarray(im.resize((w,h),3).filter(ImageFilter.GaussianBlur(.7)),float)/255
def saladare():
    c=(rgb('vh.jpg')*255).astype('uint8')[:,:,::-1].copy();h,w=c.shape[:2];k=1.25
    # fuera lo posterior a 1970: torres y antenas parabólicas
    m=np.zeros((h,w),'uint8')
    for x0,y0,x1,y1 in((55,84,78,152),(110,112,121,156)):m[int(y0*k):int(y1*k),int(x0*k):int(x1*k)]=255
    for x,y,r in((393,632,9),(775,411,8),(800,276,7),(683,98,9)):cv2.circle(m,(int(x*k),int(y*k)),int(r*k),255,-1)
    c=cv2.inpaint(c,m,5,cv2.INPAINT_TELEA)
    # árbol que se arranca: se recorta y se tapa su hueco
    X0,Y0,X1,Y1=[int(v*k) for v in(556,398,722,578)];q=c[Y0:Y1,X0:X1].astype(float);R,G,B=q[...,2],q[...,1],q[...,0]
    t=((G>R-6)&(G>B-4)&(q.mean(2)<135))|(q.mean(2)<38);yy,xx=np.mgrid[:t.shape[0],:t.shape[1]];t&=((xx-t.shape[1]*.50)/(t.shape[1]*.50))**2+((yy-t.shape[0]*.53)/(t.shape[0]*.50))**2<1
    Yt=yy/k+398;Xt=xx/k+556;t&=~((Yt<470-.43*(Xt-556))&(Xt<668))
    t=nd.binary_closing(t,iterations=5);l,n=nd.label(nd.binary_opening(t,iterations=2));t=l==1+np.argmax(nd.sum(t,l,range(1,n+1)));t=nd.binary_fill_holes(t);ta=nd.gaussian_filter(t.astype(float),1)
    arb=np.dstack([q[:,:,::-1],ta*255]).astype('uint8');Image.fromarray(arb).save('arbol.png')
    f=gris(c[:,:,::-1].astype(float)/255)
    H2=f.copy();d=int(150*k);zona=np.zeros((h,w));zona[Y0:Y1,X0:X1]=nd.binary_dilation(t,iterations=7);zona=nd.gaussian_filter(zona,3)
    rel=np.roll(f,(int(-6*k),-int(232*k)),(0,1));f=f*(1-zona)+rel*zona
    yy,xx=np.mgrid[:h,:w].astype(float)
    bx,by,br=528*k,510*k,49*k        # la bola sale por la mitad derecha de la casa gris
    r=np.random.default_rng(4)
    # casa gris: queda en pie el lado de la ventana, con el borde roto; dentro, sombra
    bor=(484+9*np.sin(yy/9.)+6*np.sin(yy/3.7+1)+(yy/k-480)*.10)*k;roto=(xx>bor)&(xx<548*k)&(yy>474*k)&(yy<586*k);roto=nd.gaussian_filter(roto.astype(float),.9);f=f*(1-roto)+(.10+.10*humo(h,w,60,30))*roto
    est=np.zeros((h,w))
    for i in range(18):
        u=i/17;X=bx+18*k+u*250*k;Y=by+22*k-u*8*k+r.normal(0,8);s=(40+34*u)*k
        est=np.maximum(est,np.exp(-(((xx-X)/s)**2+((yy-Y+s*.25)/(s*.78))**2)*1.2)*(1-.45*u))
    est=np.maximum(est,.75*np.exp(-(((xx-470*k)/(60*k))**2+((yy-572*k)/(24*k))**2)))
    hm=humo(h,w,11,120);A=np.clip(est*(.55+.9*hm)*1.0,0,.90);som=nd.gaussian_filter(hm,4);rel=(som-nd.shift(som,(7,7)))*1.6
    tono=.60+.34*np.clip((hm-.25)*1.5,0,1)+rel
    f=f*(1-A)+np.clip(tono,.22,.98)*A
    # árbol arrancado: tronco y raíces al aire, la copa hacia la derecha
    a=Image.open('arbol.png');gap=46;can=Image.new('RGBA',(a.width+200,a.height+190));dr=ImageDraw.Draw(can);px=100+a.width*.5;py=a.height-26;bb=py+gap+22
    def rama(x,y,an,L,g):
        if g<1.2:return
        for s in range(6):
            nx,ny=x+math.cos(an)*L/6,y+math.sin(an)*L/6;dr.line((x,y,nx,ny),fill=(int(40+20*r.random()),)*3+(255,),width=round(g));x,y=nx,ny;an+=r.normal(0,.22);g*=.86
            if r.random()<.3:rama(x,y,an+r.choice((-.7,.7)),L*.45,g*.7)
    dr.polygon([(px-9,py-30),(px+9,py-30),(px+13,bb),(px-13,bb)],fill=(70,62,55,255));dr.line([(px-6,py-20),(px-9,bb)],fill=(135,125,112,255),width=3)
    for j in range(13):rama(px+r.normal(0,8),bb-4,math.radians(5+170*j/12),r.uniform(45,80),r.uniform(5,9))
    can.alpha_composite(a,(100,0));can=can.rotate(-58,expand=True,resample=3);can.save('arbol2.png')
    A3=.9*np.exp(-(((xx-726*k)/(40*k))**2+((yy-515*k)/(46*k))**2)**2);f=f*(1-A3)+np.clip(tono-.12,.3,.9)*A3
    A2=np.clip(.6*np.exp(-(((xx-612*k)/(58*k))**2+((yy-566*k)/(26*k))**2))*(.3+hm),0,.9);f=f*(1-A2)+np.clip(tono,.3,.98)*A2
    # bola: resplandor que oscurece el contorno, núcleo blanco y costra moteada; estela corta detrás
    rr=np.hypot(xx-bx,yy-by)/br
    est2=np.clip(1-np.abs(yy-by+3)/(br*(.92-.0016*(xx-bx))),0,1)**.7*(xx>bx)*np.exp(-(xx-bx)/(95*k))*(.6+.6*humo(h,w,71,18));f=np.clip(f+.9*est2,0,1)*(1-.45*np.clip(np.sin(yy/3.1+2*np.sin(xx/60)),0,1)**4*np.exp(-np.abs(yy-by)/(br*.9))*(xx>bx)*np.exp(-(xx-bx)/(150*k)))
    f=f*(1-np.where(rr>1,np.exp(-((rr-1.0)/.45)**2)*.72*np.where(xx>bx+br*.5,.35,1),0))
    mo=humo(h,w,40,26);sup=1-.62*np.clip(rr,0,1)**3.5*(.5+.9*mo)-.34*np.clip((mo-.55)*6,0,1)*np.clip(rr*1.5-.3,0,1);b=np.clip((1-rr)*br/1.6+.5,0,1);f=f*(1-b)+np.clip(sup,0,1)*b
    L,Al=capa(f,'arbol2.png',200*k,682*k,543*k);f=f*(1-Al)+np.clip(L*1.15,0,1)*Al
    a=Image.open('escombro.png');E=2*br/3.6/(1300/(2*60*math.tan(math.radians(7)))) ;a=a.resize((round(a.width*E),round(a.height*E)),3);b_=np.asarray(a,float)/255;L=np.zeros((h,w));Al=L.copy();x0=round(bx-a.width/2);y0=round(by-a.height*.5-.6*2*br/3.6);L[y0:y0+a.height,x0:x0+a.width]=gris(b_[...,:3]);Al[y0:y0+a.height,x0:x0+a.width]=b_[...,3]
    Al=Al*np.clip((rr-.62)*6,0,1);f=f*(1-Al)+np.clip(L*1.1,0,1)*Al
    guarda(f[int(262*k):int(262*k+440*k),int(205*k):int(205*k+660*k)],'saladare.png')
def leribe():
    c=rgb('sep.jpg');f=gris(c);h,w=f.shape;yy,xx=np.mgrid[:h,:w].astype(float)
    cielo=(c[...,2]>c[...,0]+.06)|((c.min(2)>.62)&(yy<480)&(xx<820));l,n=nd.label(cielo);cielo=nd.binary_fill_holes(l==l[5,5]);cielo[:int(.085*h)]|=xx[:int(.085*h)]<860
    sk=nd.gaussian_filter(cielo.astype(float),1.1)
    dx,dy=655,548; D=500                       # disco: 18 m = 500 px
    r=np.random.default_rng(8);P=[];tr=[]
    for a in r.uniform(0,2*math.pi,210):
        fr=math.sin(a)>.05 and abs(math.cos(a))<.86      # claro delante: se ve el disco
        if fr or math.sin(3*a+1)+.8*math.sin(7*a)<-.55:continue
        R=1+r.uniform(0,.34);x=dx+math.cos(a)*D*.66*R;y=dy+12+math.sin(a)*92*R;P.append((x,y,r.uniform(14,44)*(1.1 if math.sin(a)>0 else .8)))
    for i in range(26):x=r.choice((520,560,800,985,1040))+r.normal(0,24);P.append((x,dy+118+14*math.sin(x/60)+r.normal(0,9),r.uniform(10,26)))
    P=[p for p in P if not(p[0]<470 and p[1]>dy+70)]
    atr=[p for p in P if p[1]<dy+12];ade=[p for p in P if p[1]>=dy+12]
    luz=np.zeros((h,w))
    for x,y,H in P:luz+=np.exp(-(((xx-x)/95)**2+((yy-y)/58)**2))
    luz=np.clip(luz/9,0,1)
    noche=.13+.10*(yy/h);t=np.clip(f*1.1,0,1)
    f=t*(.34+.85*luz)+.03
    sky=.30-.06*(yy/480)+.03*humo(h,w,5,200);f=f*(1-sk)+sky*sk
    # estrellas pocas
    for i in range(70):
        x,y=int(r.uniform(0,w)),int(r.uniform(0,400))
        if sk[y,x]>.99:f[y-1:y+1,x-1:x+1]=.75
    # humo que sube y se inclina, aclarado por el fuego
    hm=humo(h,w,21,150);u=np.clip((dy-20-yy)/430,0,1);cx=dx-60+150*u;an_=230+170*u;A=np.exp(-((xx-cx)/an_)**4)*np.clip((dy-yy)/70,0,1)*(1-u)**1.1*np.clip((hm-.30)*2.1,0,1)*.75;f=f*(1-A)+(.50+.22*(1-u))*A
    fl=llamas(h,w,atr,3);f=np.clip(f+nd.gaussian_filter(fl,9)*.45,0,1)*(1-fl)+fl
    a=Image.open('disco.png');e_=D/18*(2*70.8*math.tan(math.radians(12.5)))/1400;a=a.resize((round(a.width*e_),round(a.height*e_)),3);a.save('disco2.png')
    b_=np.asarray(a,float)/255;L=np.zeros((h,w));A=L.copy();x0=round(dx-a.width/2);y0=round(dy-a.height/2);L[y0:y0+a.height,x0:x0+a.width]=gris(b_[...,:3]);A[y0:y0+a.height,x0:x0+a.width]=b_[...,3]
    A*=np.clip((1.02-np.hypot((xx-dx)/(D*.80),(yy-dy-18)/(D*.175)))/.28+.0,0,1)**.8*(1)+0;f=f*(1-A)+np.clip(.03+L*1.15,0,.80)*A
    fl=llamas(h,w,ade,9);f=np.clip(f+nd.gaussian_filter(fl,8)*.45,0,1)*(1-fl)+fl
    # los hombres, lejos y a contraluz
    pie=h-34;L,A=capa(f,'les.png',232,300,pie);borde_=np.clip(nd.gaussian_filter(A,1)-nd.shift(nd.gaussian_filter(A,1.5),(1,-2)),0,1)*A
    f=f+np.exp(-(((xx-300)/270)**2+((yy-pie+10)/60)**2))*.16
    for x in(205,300,396):f*=1-.45*np.exp(-(((xx-x+45)/80)**2+((yy-pie+4)/9)**2))
    f=f*(1-A)+np.clip(L*.5+.55*borde_,0,1)*A
    guarda(f[70:],'leribe.png')
def dowa():
    k=1.25;c=rgb('g1.jpg');h,w0=c.shape[:2];E=250
    w=w0+E;e=np.zeros((h,w,3));e[:,:w0]=c
    e[:,w0:]=c[:,w0-E-340:w0-340];e[:480,w0:]=c[:480,int(560*k):int(560*k)+E]   # muro y suelo copiados; los tapa el hombre
    e[300:480,w0:]=c[90:270,int(560*k):int(560*k)+E];e[480:624,w0:]=c[50:194,int(560*k):int(560*k)+E]
    f=gris(e);yy,xx=np.mgrid[:h,:w].astype(float)
    # la cabra del fondo se tapa con ladrillo del mismo muro (seis hiladas más arriba): el haz pasaba por su lomo y se leía como una botella
    m=((xx>682*k)&(yy>268*k)&(yy<np.where(xx<872*k,394*k,381*k))).astype(float);m=nd.gaussian_filter(m,2);f=f*(1-m)+np.roll(f,int(141*k),0)*m
    verde=(e[...,1]>e[...,0]*1.03)&(e[...,1]>e[...,2]*1.12)&(yy>370*k)&(xx<330*k);verde=nd.gaussian_filter(nd.binary_closing(nd.binary_opening(verde),iterations=2).astype(float),.8)
    # el cielo y la maleza del fondo, de noche
    lum=np.clip(f,0,1)**1.05
    e2=nd.gaussian_filter(lum[640:,w0-E:w0],3);lum[480:,w0:]=.12+.05*humo(h-480,E,9,40);lum[640:,w0:]=lum[640:,w0-E:w0][:,::-1]
    lum=np.minimum(lum,.18+.66*lum);lum=lum*(1-.45*verde)
    verde=verde*np.clip((yy-500*k)/(14*k),0,1)
    L,A=capa(lum,'hiena.png',268*k,168*k,546*k,flip=True);L=.86*np.clip(L+1.1*(L-nd.gaussian_filter(L,11)),.03,1);A=A*(1-verde)
    g=lum*(1-.55*np.exp(-(((xx-235*k)/(185*k))**2+((yy-540*k)/(17*k))**2)))
    g=g*(1-A)+np.clip(L*1.1,0,1)**1.5*A
    tx,ty=0,0
    a=Image.open('pol.png').convert('RGBA');bb=a.getchannel('A').point(lambda v:255*(v>60)).getbbox();W,H=a.size
    lx,ly=.6086*W,(1-.5958)*H;alto=1010;s=alto/(bb[3]-bb[1]);cx=1235;pie=h+300
    ancho=(bb[2]-bb[0])*s;tx=cx-ancho/2+(bb[2]-lx)*s;ty=pie-alto+(ly-bb[1])*s
    # haz: cono desde la linterna hacia la cabeza del animal
    ox,oy=345*k,428*k;dx,dy=ox-tx,oy-ty;n=math.hypot(dx,dy);ux,uy=dx/n,dy/n;X=(xx-tx)*ux+(yy-ty)*uy;Y=-(xx-tx)*uy+(yy-ty)*ux
    ang=np.abs(Y)/np.maximum(X,1);haz=np.clip((.27-ang)/.13,0,1)*(X>0);haz=nd.gaussian_filter(haz*np.clip((n+150-X)/150,0,1),3)
    amb=.27+.05*np.clip(1-xx/w,0,1);r=amb+haz*.50
    osc=1-.28*np.clip((250*k-xx)/(210*k),0,1)   # el cuerpo se pierde en la sombra del cobertizo
    f=g*r*osc+haz*.15*(1-np.clip(X/n,0,1)*.6)
    # cielo de noche
    f=np.where((yy<250*k)&(xx<442*k),np.minimum(f,.30),f)
    L,A=capa(f,'pol.png',alto,cx,pie,flip=True);f=f*(1-A)+np.clip(L*.95,0,1)*A
    gl=.9*np.exp(-((xx-tx)**2+(yy-ty)**2)/(2*9**2))+.25*np.exp(-np.hypot(xx-tx,yy-ty)/40);f=np.clip(f+gl*1.3,0,1)
    guarda(f[90:,50:-50],'dowa.png')
def gustave():
    G='../gu/';a=Image.open(G+'r4.jpg').convert('L').resize((1200,900),3);f=np.asarray(a,float)/255;h,w=f.shape;yy,xx=np.mgrid[:h,:w].astype(float);r=np.random.default_rng(6)
    X0,Y0,K=150,185,.74;P=lambda x,y:(X0+x*K,Y0+y*K)
    agua=lambda x:P(0,496)[1]+(x-P(227,0)[0])*(427-496)/(1165-227)      # nivel del agua junto a la jaula
    # orilla de barro: tierra de la foto de las cabras, oscurecida hacia el agua
    t=gris(rgb('g1.jpg'))[715:900];t=np.vstack([t,t[::-1],t])[:h//2];T=np.zeros((h,w));T[440:440+len(t)]=t[:h-440,:w]
    n=humo(h,w,31,120);sup=agua(xx)-62+14*n;inf=agua(xx)+34*np.clip((xx-560)/260,-1.5,1)+26*(n-.5)+5*np.sin(xx/23)
    m=np.clip((yy-sup)/10,0,1)*np.clip((inf-yy)/3,0,1)*np.clip((xx-430)/60,0,1);m=nd.gaussian_filter(m,1.2)
    f=f*(1-m)+np.clip(.20+.45*T,0,.62)*(1-.35*np.clip(1-(inf-yy)/16,0,1))*m
    bo=np.exp(-((yy-inf-3)/2.5)**2)*np.clip((xx-520)/60,0,1);f=f*(1-.5*bo)
    def png(n_,W,x,y,flip=False):
        q=Image.open(n_).convert('RGBA');q=q.resize((round(W),round(q.height*W/q.width)),3);b=np.asarray(q,float)/255
        if flip:b=b[:,::-1]
        L=np.zeros((h,w));A=L.copy();x,y=round(x),round(y);x1,y1=min(w,x+q.width),min(h,y+q.height);L[y:y1,x:x1]=gris(b[...,:3])[:y1-y,:x1-x];A[y:y1,x:x1]=b[...,3][:y1-y,:x1-x];return L,A
    # cabra dentro, sobre el barro
    q=Image.open('cabra.png');q=q.crop(q.getchannel('A').point(lambda v:255*(v>90)).getbbox());q.save('cabra2.png');cx,cy=P(905,452);H=104;L,A=png('cabra2.png',q.width*H/q.height,cx-30,cy-H+8)
    osc=np.exp(-(((xx-cx+5)/95)**2+((yy-cy+62)/46)**2)**2);f=f*(1-.55*osc)
    f*=1-.5*np.exp(-(((xx-cx)/42)**2+((yy-cy-7)/5)**2));fo=nd.gaussian_filter(A,9);f=f*(1-.45*fo);f=f*(1-A)+np.clip(.95*(L+.5*(L-nd.gaussian_filter(L,5)))+.06,0,.93)*A;cab=A
    # jaula: lo que queda bajo el agua se pierde; reflejo quebrado
    L,A=png('jaula.png',1400*K,X0,Y0);seco=np.clip((xx-600)/40,0,1);bajo=np.clip((agua(xx)-yy)/3+.5,0,1);R=np.zeros((h,w));yr=np.clip(2*agua(xx)-yy+4*np.sin(yy/3.3)+2,0,h-1).astype(int);R=nd.gaussian_filter(A,1)[yr,np.arange(w)[None,:]]*(yy>agua(xx))*(1-seco);R*=np.exp(-np.clip(yy-agua(xx),0,None)/26);f=f*(1-.55*R)
    A=A*np.maximum(bajo,seco)*(1-.35*cab);f=f*(1-A)+np.clip(L*.55,0,1)*A
    # cocodrilo: recorte sumergido hasta la línea del agua
    c=Image.open(G+'k4r.png');c=c.crop(c.getchannel('A').point(lambda v:255*(v>110)).getbbox());W=930;c=c.resize((W,round(c.height*W/c.width)),3);b=np.asarray(c,float)/255;l=gris(b[...,:3]);al=b[...,3];hh,ww=l.shape;y_,x_=np.mgrid[:hh,:ww]
    l=np.clip(l+.6*(l-nd.gaussian_filter(l,8)),0,1)
    top=np.array([np.argmax(al[:,i]>.5) if (al[:,i]>.5).any() else hh for i in range(ww)])
    linea=.385*hh*np.ones(ww)+1.6*np.sin(np.arange(ww)/11.);linea+=np.interp(np.arange(ww)/ww,[0,.16,.25,.62,1],[-.03*hh,.05*hh,0,.03*hh,.34*hh])
    ma=np.exp(-(((x_-.158*ww)/(.022*ww))**2+((y_-top[int(.158*ww)]-.07*hh)/(.085*hh))**2)**2);l=l*(1-.9*ma)          # mancha oscura en lo alto de la cabeza
    al=al*np.clip((linea[None,:]-y_)/2+.5,0,1);x0,y0=130,672
    yl=np.full(w,1e4);yl[x0:x0+ww]=y0+linea
    vis=np.zeros(w);vis[x0:x0+ww]=(al.max(0)>.5);vis=nd.gaussian_filter1d(nd.binary_closing(vis>.5,iterations=12).astype(float),5)
    d=yy-np.where(yl>9e3,0,yl)[None,:]
    so=np.exp(-np.clip(d,0,None)/24)*(d>0)*vis[None,:]*(.6+.4*np.sin(yy/2.4+np.sin(xx/17)*1.8));f=f*(1-.62*so)
    es=np.exp(-((d-2.5)/1.8)**2)*vis[None,:]*(.5+.5*np.sin(xx/7+np.sin(xx/19)*3));f=np.clip(f+.5*es,0,1)
    # estela que se abre desde el hocico
    ox=x0+8;oy=y0+linea[8]
    for k_,s_ in((.20,1),(.115,1),(-.10,-1)):
        for j in range(3):
            Y=oy+(xx-ox)*k_+j*13*s_+5*np.sin(xx/43+j*2+k_*20)+3*np.sin(xx/17+j)+(6 if s_>0 else -4);g=np.exp(-((yy-Y)/2.6)**2)*np.clip((xx-ox-j*50)/60,0,1)*np.exp(-(xx-ox)/650)*(d*0+1);g*=np.where(vis[None,:]*(np.abs(d)<45)*(d<2)>.3,0,1);f=np.clip(f*(1-.30*g*(.35+.65*(np.sin(xx/29+j*2.1+k_*30)>-.2)))+.12*np.roll(g,-5,0)*(s_),0,1)
    L=np.zeros((h,w));A=L.copy();L[y0:y0+hh,x0:x0+ww]=l;A[y0:y0+hh,x0:x0+ww]=al;f=f*(1-A)+np.clip(L*.95,0,1)*A
    guarda(f[215:880,70:1130],'gustave.png')
def lukwata():
    c=cv2.imread('../lu/a8.jpg');M=cv2.getRotationMatrix2D((0,357),math.degrees(math.atan2(11,960)),1.0);c=cv2.warpAffine(c,M,(960,720),borderMode=cv2.BORDER_REFLECT)
    # fuera lanchas y basura de hoy: agua y orilla copiadas del tramo limpio (x 275-595)
    m=np.zeros((720,960),'uint8')
    for x,y,a,b in((728,680,16,24),(106,695,12,8),(206,692,12,8),(238,710,12,9),(578,691,12,9),(365,590,22,12),(290,632,18,8),(298,606,10,7),(275,549,10,8)):cv2.ellipse(m,(x,y),(a,b),0,0,360,255,-1)
    c=cv2.inpaint(c,m,5,cv2.INPAINT_TELEA);f=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY).astype(float)/255;g=f.copy();W=320
    for x in range(960):
        if x<275 or x>=595:
            u=(x-275)%(2*W);u=u if u<W else 2*W-1-u;f[357:512,x]=g[357:512,275+u]
    for x0,x1,d in((700,840,-250),(0,125,380)):      # red y pasto: se cubren con arena vecina
        m_=np.zeros_like(f);m_[530:625,x0:x1]=1;m_=nd.gaussian_filter(m_,7);f=f*(1-m_)+np.roll(f,-d,1)*m_
    h,w=860,1200;H=250    # horizonte
    def banda(y0,y1,Y0,Y1):return cv2.resize(f[y0:y1],(w,Y1-Y0),interpolation=cv2.INTER_CUBIC)
    F=np.vstack([banda(0,357,0,H),banda(357,478,H,H+42),banda(478,520,H+42,H+66),banda(520,715,H+66,h)])
    yy,xx=np.mgrid[:h,:w].astype(float);r=np.random.default_rng(2)
    F=F+np.clip((yy-H-60)/200,0,1)*(.016*ruido(h,w,3,5)+.022*ruido(h,w,40,6));F[:H]=np.clip(F[:H]*(.98-.14*yy[:H]/H)+.035*(humo(H,w,9,160)-.5),0,1)
    F[H+66:]=nd.gaussian_filter(np.clip(F[H+66:]*1.2,0,.92),.8)
    # hombres
    L,A=capa(F,'bell.png',310,880,H+178)
    for X,Y in((800,H+174),(965,H+150)):
        F*=1-.55*np.exp(-(((xx-X-45)/70)**2+((yy-Y)/7)**2))
    F=F*(1-A)+np.clip(.04+.90*np.clip(L,0,1)**.85,0,.93)*A
    # tortuga: vista desde arriba; se aplasta para acercarla al punto de vista de la escena
    t=cv2.imread('tortuga.png',-1).astype('float32');ys,xs=np.nonzero(t[...,3]>120);t=t[ys.min():ys.max()+1,xs.min():xs.max()+1]
    W_=520;t=cv2.resize(t,(W_,round(t.shape[0]*W_/t.shape[1]*.66)),interpolation=cv2.INTER_CUBIC);l=gris(np.clip(t[...,2::-1],0,255)/255);a=np.clip(t[...,3]/255,0,1);hh,ww=l.shape
    l=np.clip(l+.7*(l-nd.gaussian_filter(l,12)),0,1);l=np.clip(.03+1.25*l,0,1);x0,y0=250,h-hh-48
    L=np.zeros((h,w));A=L.copy();L[y0:y0+hh,x0:x0+ww]=l;A[y0:y0+hh,x0:x0+ww]=a
    so=nd.shift(nd.gaussian_filter(A,5),(13,13));F=F*(1-.6*np.clip(so,0,1));F=F*(1-A)+L*A
    guarda(F[60:,95:1145],'lukwata.png')
for n in sys.argv[1:]:globals()[n]()
