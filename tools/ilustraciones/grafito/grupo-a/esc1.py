from comp import *
import subprocess
def tilacino():
    G=foto('tar3',0,.08,1,1);h,w=G.shape;y,x=yx(G)
    X,P=990,1010
    L=np.exp(-(((x-X)/560)**2+((y-P+230)/360)**2)**1.3)
    G=G**1.25*(.13+.95*L)
    g,a=corte('tila');g,a=g[:, :],a
    g=tono(g,a,.12,.98,.85);g,a=escala(g,a,560);sombra(G,X+20,P-8,440,34,.7,14)
    yy=np.mgrid[0:a.shape[0],0:a.shape[1]][0]
    pon_(G,g,a,X,P)
    # hierba delante de las patas
    F=foto('tar3',0,.08,1,1)**1.25*(.13+.95*L);m=np.clip((y-(P-26)+14*nieb(G.shape,9,3))/14,0,1);G=G*(1-m)+F*m
    # lluvia
    im=Image.new('L',(w,h),0);d=ImageDraw.Draw(im)
    for _ in range(900):
        a0,b0=R.uniform(-60,w),R.uniform(-80,h);l=R.uniform(40,110);d.line([(a0,b0),(a0+l*.16,b0+l)],fill=int(R.uniform(80,220)),width=int(R.integers(1,4)))
    r=nd.gaussian_filter(np.asarray(im,float)/255,.8);G=G+(1-G)*r*(.25+.45*L)
    return G
def roseta(sh,al,g,sem,esc=1.,f=.45):
    """piel del marozi (ejemplar de Trent): en los flancos, manchas grandes separadas por lineas claras; en patas y vientre, motas pequenas; linea oscura en el lomo"""
    from scipy.spatial import cKDTree
    r=np.random.default_rng(sem);h,w=sh;yy,xx=np.mgrid[0:h,0:w].astype(float);d=nd.distance_transform_edt(al>.5)
    def pts(s):
        P=[]
        for _ in range(7000):
            X,Y=r.uniform(0,w),r.uniform(0,h)
            if all((X-a)**2+((Y-b)*1.25)**2>s*s for a,b in P):P.append((X,Y))
        return np.array(P)
    wx=xx+3*esc*nieb(sh,9,sem);wy=(yy+3*esc*nieb(sh,9,sem+1))*1.25
    P=pts(25*esc);D,_=cKDTree(P*[1,1.25]).query(np.stack([wx,wy],-1),k=2);cel=np.clip((D[...,1]-D[...,0]-4.2*esc)/(3.*esc),0,1)
    P=pts(19*esc);D,_=cKDTree(P*[1,1.25]).query(np.stack([wx,wy],-1),k=1);mot=np.clip((5.4*esc-D)/(2.*esc),0,1)
    t=np.clip((yy/h-.47+.03*nieb(sh,20,sem+2))/.10,0,1)*1.;b=np.clip(d/(16*esc),0,1);m=(cel*(1-t)*.80+mot*t)*b
    lomo=np.zeros(sh);top=np.argmax(al>.5,0);lomo=np.exp(-((yy-top[None]-6*esc)/(7*esc))**2)*(yy<h*.4)
    m=nd.gaussian_filter(m,.8*esc);return g*(1-f*m)*(1-.25*lomo)
def marozi():
    G=foto('ab22',0,0,1,1);h,w=G.shape;y,x=yx(G);print(G.shape);F=G.copy()
    def leon(n,alto,X,P,fl,sem,cab):
        g,a=corte(n);g=tono(g,a,.16,.95);g,a=escala(g,a,alto,fl);H,V=a.shape
        yy,xx=np.mgrid[0:H,0:V];gg=roseta(a.shape,a,g,sem,alto/470,.46);c=np.clip((((xx-cab[0]*V)/(cab[2]*V))**2+((yy-cab[1]*H)/(cab[3]*H))**2-1)*3,0,1);g=g*(1-c)+gg*c
        sombra(G,X,P-6,V*.40,H*.06,.6,12);pon_(G,g,a,X,P);m=np.clip((y-(P-30)+16*nieb(G.shape,8,sem))/14,0,1)*(abs(x-X)<V*.6);G[:]=G*(1-m)+F*m
    leon('leo17',420,1350,h*.80,False,3,(.08,.16,.24,.27));leon('leo19',560,700,h*.92,False,5,(.10,.18,.20,.26))
    return G
def clona(G,x0,y0,x1,y1,dx,dy=0,bl=10):
    m=np.zeros_like(G);m[y0:y1,x0:x1]=1;m=nd.gaussian_filter(m,bl);S=np.roll(np.roll(G,-dx,1),-dy,0);G[:]=G*(1-m)+S*m
def puma():
    G=foto('milf',0,.17,1,1);h,w=G.shape;y,x=yx(G)      # 1440x1920 -> recorta cielo
    k=h/(1440*.83)
    # quita vehiculos y senal: calzada vacia
    G0=G.copy()
    clona(G,265,790,510,858,300,30);clona(G,1085,770,1250,905,-175,0,6);clona(G,930,770,1085,860,0,75,8);clona(G,1210,745,1275,830,130,0,5)
    cielo=np.clip((G0-.55)/.25,0,1)*(y<800)
    fx,fy=960,820
    haz=np.exp(-((x-960)/(150+.75*np.clip(y-780,0,None)))**2)*np.clip((y-800)/90,0,1)*np.exp(-np.clip(y-1000,0,None)/420)
    lat=np.exp(-((x-960)/700)**2)*np.clip((y-560)/260,0,1)
    N=G**1.3*(.16+.95*haz+.30*lat)
    g,a=corte('puma');g,a=np.pad(g,((0,0),(230,0))),np.pad(a,((0,0),(230,0)));H,V=a.shape
    pts=np.array([(318,95),(262,140),(200,215),(140,262),(80,268),(28,238)],float);t=np.linspace(0,1,260);from scipy.interpolate import CubicSpline as CS;c=CS(np.linspace(0,1,6),pts)(t)
    yy,xx=np.mgrid[0:H,0:V];D=np.full((H,V),9e9);T=np.zeros((H,V));S=np.zeros((H,V))
    for (px,py),q in zip(c,t):d=np.hypot(xx-px,yy-py)/(17-5*q);k=d<D;D[k]=d[k];T[k]=q;S[k]=((yy-py)/(17-5*q))[k]
    ac=np.clip((1.05-D)*9,0,1);gc=np.clip(.55-.22*S-.42*np.clip((T-.80)/.08,0,1)+.05*nieb((H,V),4,3),0.02,1);g,a=g*a+gc*ac*(1-a),a+ac*(1-a);g=g/np.maximum(a,.02)
    g=tono(g,a,.05,.50,1.2);g,a=escala(g,a,345);X,P=880,1085
    sombra2(N,a,X+14,P,.34,.85,8,.0,-6);pon_(N,g,a,X,P)
    # capo del auto
    return N
def moa():
    G=foto('harp4',0,0,1,1);h,w=G.shape;y,x=yx(G);m=np.clip((y-720-60*nieb(G.shape,60,2))/120,0,1);G=G*(1-m)+(.50+.50*G)*m
    g,a=corte('emu');H,V=a.shape
    # patas mas gruesas: ensancha en horizontal por debajo del cuerpo
    im=np.stack([g*a,a]);yy,xx=np.mgrid[0:H,0:V].astype(float);t=np.clip((yy/H-.66)/.10,0,1)
    lab=nd.gaussian_filter1d(np.array([ (np.nonzero(a[r]>.4)[0].mean() if (a[r]>.4).any() else V/2) for r in range(H)]),4)
    izq=xx<lab[:,None]
    out=np.zeros_like(im)
    for lado in(0,1):
        m=a*((xx<lab[:,None]) if lado==0 else (xx>=lab[:,None]));c=nd.gaussian_filter1d((m*xx).sum(1)/np.maximum(m.sum(1),1e-3),3)[:,None];e=1+.85*t
        q=np.stack([nd.map_coordinates(z*(m if lado==0 else m)/np.maximum(a,1e-3),[yy,c+(xx-c)/e],order=1) for z in im]);out=np.where(q[1:2]>out[1:2],q,out)
    ar=np.where(t[None]>0,out,im);a=np.clip(ar[1],0,1);g=np.clip(ar[0]/np.maximum(a,.02),0,1)
    g=tono(g,a,.02,.42,1.1);g,a=escala(g,a,430,True);X,P=1150,945
    q=np.clip(1.25-np.sqrt(((x-X)/330)**2+((y-700)/230)**2),0,1);q=np.clip(q*2,0,1);G=G*(1-.75*q)+(.80+.12*G)*.75*q
    sombra(G,X+30,P-6,150,16,.6,8);pon_(G,g,a,X,P)
    p=np.asarray(Image.open(O+'moa_g.png').convert('RGBA'),float)/255;gg,aa=p[...,:3]@[.3,.59,.11],p[...,3];yy=np.nonzero(aa.max(1)>.1)[0];xx=np.nonzero(aa.max(0)>.1)[0];c=slice(yy[0],yy[-1]+1),slice(xx[0],xx[-1]+1)
    gg,aa=escala(gg[c],aa[c],690);X,P=500,1390
    for d in(-.36,.02,.36):sombra(G,X+d*aa.shape[1]+40,P-22,90,14,.55,8)
    pon_(G,np.clip(gg*.75,0,1),aa,X,P);return G
def pico():
    G=foto('sw3');print(G.shape);return G
def kellas():
    """rio Lossie (los0) + hierba de invierno (kel) + ejemplar real de gato de Kellas (kab)"""
    G=foto('kel',0,.12,1,.86);h,w=G.shape;y,x=yx(G);F=G.copy()
    # borra el gato domestico de la foto: hierba de la izquierda en su lugar
    S=np.roll(F,(30,560),(0,1));m=np.clip(1.6-np.sqrt(((x-1040)/300)**4+((y-930)/440)**4)**.5*1.15+.10*nieb(G.shape,14,5),0,1);m=np.clip((m-.3)/.25,0,1);G=G*(1-m)+S*m
    g,a=corte('kab');g=g*1.
    H,V=a.shape;yy,xx=np.mgrid[0:H,0:V];g0=Image.open('/tmp/ref/cut/kab.png');al=np.asarray(g0)[...,3]/255.;Y,X=np.nonzero(al>.1);oy,ox=0,0
    # sombra de la vitrina entre las patas
    fx,fy=xx/V,yy/H;a=a*(1-((fx>.505)&(fx<.62)&(fy>.565)&(g>.10)))
    lb,_=nd.label(a>.4);s=nd.sum(a,lb,range(1,_+1));a=a*nd.binary_dilation(lb==1+int(np.argmax(s)),iterations=2)
    fr=slice(round(V*.86),round(V*.905));T=(fy<.30);u=(xx-fr.start)/(fr.stop-fr.start);li=np.where(T&(u>=0)&(u<=1),.055,g);g=li   # reflejo del vidrio en la cola
    g=np.where(fy>.90,np.minimum(g,.12),g)
    # volumen liso (sin reflejos de la vitrina) + pelo dibujado que sigue el cuerpo; se conservan ojo, bigotes y mancha del pecho
    gg=np.where(g>.30,.30,g);B=nd.gaussian_filter(gg*a,7)/np.maximum(nd.gaussian_filter(a,7),.05)
    cara=np.clip((.235-fx)/.03,0,1)*np.clip((.62-fy)/.04,0,1);B=B*(1-cara)+(.07+.05*np.clip((fy*0+.34-fy)/.12,0,1)+.05*np.exp(-(((fx-.075)/.035)**2+((fy-.47)/.05)**2)))*cara
    B=.04+.50*np.clip(B/.26,0,1)**.9
    r=np.random.default_rng(4);im=Image.new('L',(V*2,H*2),128);D=ImageDraw.Draw(im);d=nd.distance_transform_edt(a>.5)
    for _ in range(9000):
        X,Y=r.uniform(0,V),r.uniform(0,H);k=d[int(Y),int(X)]
        if k<3:continue
        u,v=X/V,Y/H;t=-.35 if v<.55 else 1.35;t+=(.5 if u<.25 else 0)+r.normal(0,.16);l=r.uniform(5,13)*(.6 if u<.22 else 1);D.line([(2*X,2*Y),(2*X+2*l*np.cos(t),2*Y+2*l*np.sin(t)*(1 if v>.55 else -1))],fill=int(128+r.choice([-1,1],p=[.6,.4])*r.uniform(20,70)),width=2)
    pe=(np.asarray(im.resize((V,H),Image.LANCZOS),float)/255-.5)
    pecho=np.clip((g-.30)/.15,0,1)*(fx>.13)*(fx<.28)*(fy>.50);pecho=nd.gaussian_filter(pecho,.8)
    n=B+.30*pe;n=n*(1-pecho)+.92*pecho
    # cara: relieve de la propia foto (ojo, orejas, hocico, bigotes) sin las franjas del vidrio
    A=np.asarray(Image.open('/tmp/ref/cut/kab.png').convert('RGBA'),float)/255;q=corte('kab')[1];AL=np.clip((A[...,3]-.25)/.5,0,1);Y_,X_=np.nonzero(AL>.1);lb,_=nd.label(AL>.4)
    Z=A[...,:3]@[.3,.59,.11];from scipy.signal import fftconvolve
    g0=corte('kab')[0];best=min(((abs(Z[yy0:yy0+40,xx0+300:xx0+340]-g0[:40,300:340]).sum(),yy0,xx0) for yy0 in range(100,135) for xx0 in range(140,175)));oy,ox=best[1:]
    f=lambda P:[((150+X/2.185-ox)*2,(230+Y/2.185-oy)*2) for X,Y in P]
    im=Image.new('L',(V*2,H*2),0);D=ImageDraw.Draw(im)
    for P in ([(240,95),(290,95),(395,215),(392,282),(345,282),(262,232),(280,205),(335,228)],[(300,30),(345,30),(395,220),(355,220)],[(200,130),(260,60),(275,75),(215,150)]):D.polygon(f(P),fill=255)
    vid=nd.gaussian_filter(np.asarray(im.resize((V,H),Image.LANCZOS),float)/255,1.5)
    c2=np.clip((.36-fx)/.04,0,1)*np.clip((.66-fy)/.04,0,1);dd=g0-nd.gaussian_filter(np.where(q>.5,g0,.12),5);dd=np.clip(dd,-.10,.5)*(1-vid)
    n=n*(1-c2)+(n*.8+.03+2.6*dd)*c2
    ex,ey=(150+240/2.185-ox),(230+205/2.185-oy);u=(xx-ex)*.92-(yy-ey)*.39;v=(xx-ex)*.39+(yy-ey)*.92;al_=lambda A,B:np.clip((1-np.abs(u/A)**1.7-np.abs(v/B)**2)*3,0,1)
    n=n*(1-.85*al_(15,9.5))+.02*al_(15,9.5);o=al_(11.5,6);n=n*(1-o)+.80*o;p_=np.clip((1-((u+1.5)/2.3)**2-(v/6.5)**2)*3,0,1);n=n*(1-p_)+.01*p_;g=np.clip(n,0,.97)*(a>0)
    g2,a2=escala(g,a,270,True);X,P=1560,640;sombra2(G,a2,X,P,.16,.6,6);pon_(G,g2,a2,X,P)
    g1,a1=escala(g,a,760);X,P=850,1210;sombra2(G,a1,X,P,.16,.75,10);pon_(G,g1,a1,X,P)
    return G
if __name__=='__main__':
    for n in sys.argv[1:]:
        guarda(globals()[n](),n);subprocess.run([sys.executable,'/tmp/ref/bl/lapiz.py',O+n+'.png',O+n+'.jpg']);print(n)
