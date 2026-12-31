from comp import *
import subprocess
def ojo(N,x,y,r,k=1.,h=.6):
    Y,X=yx(N);d=np.hypot(X-x,Y-y);N[:]=np.maximum(N,k*np.clip((r-d)/3+.5,0,1));N[:]=N+(1-N)*h*np.exp(-(d/(r*2.2))**2)
def bl(n):
    p=np.asarray(Image.open(O+n+'.png').convert('RGBA'),float)/255;g,a=p[...,:3]@[.3,.59,.11],p[...,3];Y=np.nonzero(a.max(1)>.1)[0];X=np.nonzero(a.max(0)>.1)[0];c=slice(Y[0],Y[-1]+1),slice(X[0],X[-1]+1);return g[c],a[c]
def clona(G,x0,y0,x1,y1,dx,dy=0,b=10):
    y,x=yx(G);S=np.roll(G,(-dy,-dx),(0,1));m=nd.gaussian_filter(((x>x0)&(x<x1)&(y>y0)&(y<y1)).astype(float),b);G[:]=G*(1-m)+S*m
def mothman():
    """noche en la carretera 62: auto de frente con los faros y la criatura detras, con las alas quietas"""
    G=foto('wv0',0,.13,.775,.97);h,w=G.shape;y,x=yx(G)
    clona(G,1480,400,1840,1030,-440,0,14)
    s=nd.gaussian_filter(G,(9,16));m=np.clip((y-h*.70)/30,0,1);G=G*(1-m)+(.75*s+.25*G)*m          # calzada sin marcas
    cielo=np.clip((G-.62)/.12,0,1)*(y<h*.62);N=(.03+G**1.3*.36)*(1-cielo)+(.20+.05*nieb(G.shape,120,3)*.5)*cielo
    # poste moderno de la derecha: fuera
    X,P=1130,h*.945
    N+=.20*np.exp(-(((x-X)/620)**2+((y-P-10)/80)**2))
    CX,CY=640,440
    N+=.34*np.exp(-(((x-CX)/520)**2+((y-CY-30)/330)**2)**1.3)*(cielo*.8+.2)
    m=np.exp(-(((x-CX)/250)**2+((y-CY-130)/150)**2)**2);N=N*(1-m)+np.minimum(N,.30+.05*nieb(G.shape,60,8))*m
    # criatura
    g,a=corte('agui');H,V=a.shape;yy,xx=np.mgrid[0:H,0:V];u=np.abs(xx/V-.49)
    k=np.clip((u-.055)/.02,0,1)*(1-np.clip((yy/H-(.30+.55*np.clip(u-.05,0,1)))/.03,0,1)*np.clip((.22-u)/.02,0,1));a=a*k;g=.03+.40*np.clip((g-.05)/.6,0,1)**1.1;g,a=escala(g,a,440);pon_(N,g,a,CX,CY+225)
    g,a=bl('mot_g');g=np.clip(.02+.34*nd.gaussian_filter(g,2.4),0,1);g*=1-.75*np.clip((.17-np.mgrid[0:g.shape[0],0:1][0]/g.shape[0])/.05,0,1);g,a=escala(g,a,640,False,0,1.22);pon_(N,g,a,CX+4,CY+470)
    for q in(-1,1):ojo(N,CX+4+q*34,CY-112,11,1,.10)
    # auto
    g,a=corte('chev');H,V=a.shape;yy,xx=np.mgrid[0:H,0:V];a=a*(1-np.clip((yy/H-.885)/.01,0,1));g=.02+.62*g;g[(yy/H>.33)&(yy/H<.43)&(abs(xx/V-.485)<.14)]*=.35
    g,a=escala(g,a,430);H,V=a.shape;b=P-32-H*.115
    m=np.clip((V*.47-abs(x-X))/60,0,1)*np.clip((y-(b-60))/20,0,1)*np.clip((P+22-y)/50,0,1);N=N*(1-m)+.03*m
    for q in(-1,1):m=np.clip((40-abs(x-X-q*V*.35))/5,0,1)*np.clip((y-(b-40))/10,0,1)*np.clip((P+16-y)/7,0,1);N=N*(1-m)+.012*m
    pon_(N,g,a,X,P-32)
    for q in(-1,1):ojo(N,X-V/2+V*(.085 if q<0 else .905),P-32-H+H*(.385),36)
    return np.clip(N,0,1)
def cuero():
    """el animal muerto, tumbado de costado en la tierra, en la postura de las fotos de 2007"""
    import cv2
    L=np.asarray(Image.open('/tmp/ref/b/ly26.jpg').convert('L'),float)/255;A=np.asarray(Image.open('/tmp/ref/cut/ly26.png'))[...,3]/255.
    h,w=L.shape;y,x=np.mgrid[0:h,0:w].astype(float);A=A*(1-((x>164)&(y>545)&(x<240)))
    # suelo: se borra la cabeza original clonando tierra
    m=np.clip((x-655)/12,0,1)*np.clip((905-x)/12,0,1)*np.clip((y-135)/12,0,1)*np.clip((300-y)/12,0,1);G=L.copy()
    G=G*(1-m)+np.roll(np.roll(L,-330,0),0,1)*m*1.0;m=np.clip((x-120)/8,0,1)*np.clip((310-x)/10,0,1)*np.clip((y-572)/8,0,1)*np.clip((670-y)/10,0,1)*(A<.4);G=G*(1-m)+np.roll(L,-330,1)*m
    m=np.clip((x-290)/14,0,1)*np.clip((620-x)/14,0,1)*np.clip((y-300)/10,0,1)*np.clip((398-y)/10,0,1);G=G*(1-m)+np.roll(L,-115,0)*m*.50;G=.5+(G-.5)*.62+.16
    # cuerpo: sin manchas ni pelo, gris oscuro
    B=A*(1-np.clip((x-690)/14,0,1)*(y<298));solid=(B>.5)
    man=((nd.gaussian_filter(L,2)<.40)&solid&(((x>280)&(x<470)&(y>180)&(y<385))|((x<160)&(y<350))))
    man=nd.binary_dilation(man|(((x-424)**2+(y-296)**2)<20**2)|(((x-596)**2+(y-258)**2)<20**2),iterations=11)&nd.binary_dilation(solid,iterations=3)
    I=cv2.inpaint((np.where(solid,L,L)*255).astype('uint8'),(man|~nd.binary_erosion(solid,iterations=2)).astype('uint8'),7,cv2.INPAINT_TELEA)/255.
    I=nd.gaussian_filter(I,2.2)*(1-man)+nd.gaussian_filter(I,10)*man;I=.75*nd.gaussian_filter(I,1.5)+.25*nd.gaussian_filter(I,9)
    lo,hi=np.percentile(I[solid],[3,97]);I=np.clip((I-lo)/(hi-lo),0,1);I=.13+.45*I**1.15
    b=np.exp(-((x-440)/105)**2);yb=205+(y-205)*(1+.24*b);yb=np.where(y>205,yb,y);I=nd.map_coordinates(I,[yb,x],order=1);B=nd.map_coordinates(B,[yb,x],order=1)
    # cuello y cabeza de perro sin pelo, apoyada en la tierra
    X2=np.asarray(Image.open('/tmp/ref/cut/xolo2.png').convert('RGBA'),float)/255;xa=X2[...,3];xl=(X2[...,:3]*[.3,.59,.11]).sum(2);H2,W2=xa.shape;k=W2/P2W
    ang,esc=np.radians(CAB[0]),CAB[1];cx,cy=CAB[2]*k,CAB[3]*k;dx,dy=(x-CAB[4])/esc*k,(y-CAB[5])/esc*k
    xs=cx+dx*np.cos(ang)+dy*np.sin(ang);ys=cy-dx*np.sin(ang)+dy*np.cos(ang)
    ha=nd.map_coordinates(xa,[ys,xs],order=1);hl=nd.map_coordinates(xl,[ys,xs],order=1);hl=nd.gaussian_filter(hl,1);hl=np.clip(hl,0,.42);ii=ha>.6;lo,hi=np.percentile(hl[ii],[4,97]);hl=.24+.34*np.clip((hl-lo)/(hi-lo),0,1);cr=nd.gaussian_filter((nd.map_coordinates(xl,[ys,xs],order=1)>.36).astype(float),3);hl=hl*(1-np.clip(cr*2,0,1))+.29*np.clip(cr*2,0,1)
    f=np.clip((xs/k-CAB[6]+(CAB[7]-ys/k)*.6)/60,0,1);f=f*f*(3-2*f);ha=ha*f*(1-np.clip((y-300)/30,0,1)*np.clip((706-x)/20,0,1))
    # orejas grandes y ojo cerrado
    from PIL import ImageDraw
    def pol(P,s=1.6):
        i=Image.new('L',(w*3,h*3));ImageDraw.Draw(i).polygon([(a*3,b*3) for a,b in P],fill=255);return nd.gaussian_filter(np.asarray(i.resize((w,h),Image.LANCZOS),float)/255,s)
    for P,v,Q in OREJAS:
        e=pol(P);hl=hl*(1-e)+v*e;ha=np.maximum(ha,e)
        if Q:q_=pol(Q,3);hl=hl*(1-.8*q_)+.50*.8*q_
    (ex,ey)=OJO;e=np.exp(-((y-ey-.012*(x-ex)**2)/2.4)**2)*(abs(x-ex)<11);hl=hl*(1-e)+.02*e;e=np.exp(-((y-ey+5-.012*(x-ex)**2)/2.2)**2)*(abs(x-ex)<12);hl=hl*(1-.5*e)+.42*.5*e
    # cola fina
    T=np.zeros_like(L);t=np.linspace(0,1,260)
    for q in t:
        px,py=132-128*q,318+60*q-70*q*q;r=8.5*(1-q)+2;T=np.maximum(T,np.clip(r+.7-np.hypot(x-px,y-py),0,1))
    M=np.maximum(np.maximum(B,ha),T);som=nd.gaussian_filter(np.roll(np.roll(M,9,0),5,1),6);G*=1-.78*som
    G=G*(1-T)+(.24+.10*np.clip((330-y)/20,-1,1))*T;G=G*(1-B)+I*B;G=G*(1-ha)+hl*ha
    np.save('/tmp/ref/cz.npy',ha);return nd.zoom(np.clip(G[40:690],0,1),2,order=3)
P2W=900.;CAB=(20,1.38,560,120,700,246,520,170)
OREJAS=[([(776,166),(778,136),(800,100),(812,128),(806,170)],.20,None),([(738,176),(722,146),(726,98),(752,124),(778,168)],.27,[(746,166),(734,144),(731,112),(750,134),(766,164)])];OJO=(786,236)
def minhocao():
    """orilla de rio con araucarias; cuerpo grueso y corto, hocico de cerdo, sin patas a la vista"""
    A=foto('serr',0,.05,1,.62);f=foto('foca',0,0,1,1)[330:];h=1230;w=W;G=np.ones((h,w))*.5;y,x=yx(G);n=min(h,A.shape[0]);G[:n]=A[:n];y0=h-f.shape[0];F=np.zeros_like(G);F[y0:]=f
    al=np.asarray(Image.open('/tmp/ref/cut/foca.png').convert('RGBA').resize((1920,1080),3),float)[...,3]/255;C=np.zeros_like(G);C[y0:]=al[330:];C[:,:215]=0
    t=nd.gaussian_filter(F*C,16)/np.maximum(nd.gaussian_filter(C,16),.05);d=F-nd.gaussian_filter(F,5)
    r=np.clip(1.25-np.sqrt(((x-1095)/170)**2+((y-y0-395)/95)**2),0,1);r=np.clip(r*3,0,1);d=d*(1-r)
    topy=np.where(C.max(0)>.4,np.argmax(C>.4,0),0);boty=h-1-np.argmax(C[::-1]>.4,0);v=(y-topy)/np.maximum(boty-topy,1)
    cu=.42-.34*np.clip(v,0,1)**1.3+.8*d+.012*nieb(G.shape,14,4)+.030*np.sin((x+.35*(y-y0))/21+1.5*nieb(G.shape,90,8));C=np.where(x>1580,C*np.clip((1660-x)/60,0,1),C)
    b=np.interp(x[0],[0,560,800,1920],[262,250,62,70])+y0+9*nieb(G.shape,26,2)[0]
    m=np.clip((y-b[None]-7*nieb(G.shape,6,3))/18,0,1);G=G*(1-m)+F*m
    G=G*(1-C)+np.clip(cu,.02,1)*C
    p=np.asarray(Image.open('/tmp/ref/cut/jab.png').convert('RGBA'),float)/255;g=p[...,:3]@[.3,.59,.11];a=p[...,3];yy,xx=np.mgrid[0:720,0:960]
    a=a*np.clip((520-xx)/110,0,1)*np.clip((yy-(300-.75*(xx-330)))/12,0,1)*np.clip((640-yy)/12,0,1);g=np.clip(.03+.72*g,0,1);z=.55
    g,a=[np.asarray(Image.fromarray(q.astype('f')).resize((int(960*z),int(720*z)),3)) for q in(g*a,a)];g=np.clip(g/np.maximum(a,.02),0,1);ox,oy=150,y0+196;H,V=a.shape;S=G[oy:oy+H,ox:ox+V];a=a[:S.shape[0]];g=g[:S.shape[0]];S[:]=S*(1-a)+g*a
    g,a=bl('fig_t3');g=.05+.85*g;g,a=escala(g,a,900);pon_(G,g[:h-440],a[:h-440],1640,h)
    return G
def pr():
    """la ventana de Campo Rico: patio, casa vecina y la criatura cerca, entre la hierba"""
    G=foto('vent',.17,.03,.83,.93);h,w=G.shape;y,x=yx(G);F=G.copy()
    luzv=(x>500)&(x<1395)&(y>140)&(y<h*.80);k=nd.gaussian_filter(luzv.astype(float),14)*np.exp(-((x-1000)/330)**4)*np.clip((y-600)/200,0,1);G=G*(1-.6*k)+.86*.6*k
    g,a=bl('pr_g');g=np.clip(.02+.72*g,0,1);g,a=escala(g,a,1060);X,P=985,h*1.035;pon_(G,g[:int(h-(P-1060))],a[:int(h-(P-1060))],X,min(P,h))
    alf=h*.845;hi=np.clip((y-(h*.79+26*nieb(G.shape,9,3)))/18,0,1);G=G*(1-hi)+F*hi
    return G
if __name__=='__main__':
    for n in sys.argv[1:]:
        guarda(globals()[n](),n)
        if '-n' not in sys.argv:subprocess.run([sys.executable,'/tmp/ref/bl/lapiz.py',O+n+'.png',O+n+'.jpg'])
        print(n)
