"""Tanda 6 de Eberhart (Asia y Yemen). escenas.py <escena> <carpeta de fotos, sin uso> <carpeta de salida>
Montaje en grises hecho entero con código, sin foto de base; después, lapiz.py."""
import sys,os
G_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path[:0]=[os.path.join(G_,'tanda-46'),G_]
os.environ.setdefault('GRAF',G_)
import importlib.util as iu
_s=iu.spec_from_file_location('t46',os.path.join(G_,'tanda-46','escenas.py'));t46=iu.module_from_spec(_s);_s.loader.exec_module(t46)
globals().update({k:v for k,v in vars(t46).items() if not k.startswith('__')})
def ala(p,y,z0,lx,c0,c1,e,die=0.):   # ala: envergadura 2*lx a lo ancho (x), cuerda en z
    a=abs(p[...,0]);u=np.clip(a/lx,0,1);ch=c0+(c1-c0)*u;qz=(p[...,2]-z0)/ch;k=np.maximum(a-lx,0);return np.maximum(np.sqrt((qz*ch)**2+((p[...,1]-y-die*a)*ch/e)**2)-ch,k)*.18
def timon(p,z,y0,h,c):q=p-np.array([0,y0,z]);return np.maximum(np.maximum(abs(q[...,0])-.013,abs(q[...,1])-h),abs(q[...,2]+q[...,1]*.45)-c)*.8
def porkchop():
    H,W=1280,1920;Y,X=np.mgrid[:H,:W];x=np.arange(W);G=.66+.22*np.clip(Y/520,0,1)*np.ones((1,W));nubes(G,40,330,4,.5)
    r=lambda k,e:ruido(1,W,e,1,k,4)[0]
    for k,(y0,am,t) in enumerate(((470,40,.60),(560,62,.50),(690,80,.42))):
        f=y0+am*.55*r(k+3,150)+am*.16*r(k+9,26);m=n(np.clip(Y-f[None]+.5,0,1),1.2)
        L=ruido(H,W,34,46,k+20,4);s=t+.055*L+.10*np.exp(-np.maximum(Y-f[None],0)/36);G[:]=G*(1-m)+s*m
    def colina(cx,top,an,t,k):   # cerro pelado con trincheras y cráteres
        rr=np.random.default_rng(k);f=top+((abs(x-cx)/an)**1.5)*210+10*r(k,40);m=n(np.clip(Y-f[None]+.5,0,1),1.2);s=t+.05*ruido(H,W,22,30,k+4,4)-.10*np.clip((X-cx)/an,-.6,1);G[:]=G*(1-m)+s*m
        for d in(26,74):
            g=f+d+7*np.sign(np.sin(x/17.))*1.;a=np.exp(-((Y-g[None])/3.2)**2)*(abs(X-cx)<an*.72);G[:]=G*(1-.75*a)+.10*.75*a
        for _ in range(46):
            a=cx+rr.normal(0,an*.42);b=np.interp(a,x,f)+rr.uniform(40,260);e=rr.uniform(5,13);d=np.hypot((X-a),(Y-b)*2);G[:]-=.24*np.exp(-(d/e)**4);G[:]+=.18*np.exp(-((d-e*1.5)/3.)**2)*(Y>b)
    colina(520,800,430,.60,3);colina(1420,850,470,.56,8)
    def l19(p):
        f=suma(elip(p,(.085,.105,.34),(0,0,.24)),caps(p,(0,.02,.1),(0,.045,-.78),.045),.12);f=suma(f,elip(p,(.08,.10,.20),(0,.085,.13)),.03)
        f=np.minimum(f,ala(p,.185,.15,.98,.155,.13,.017,.015));f=np.minimum(f,ala(p,.05,-.74,.30,.085,.06,.009));f=np.minimum(f,timon(p,-.76,.15,.13,.085))
        for s in(-1,1):f=np.minimum(f,caps(p,(s*.07,-.07,.16),(s*.47,.185,.14),.009));f=np.minimum(f,caps(p,(s*.05,-.07,.24),(s*.20,-.25,.24),.011));f=np.minimum(f,elip(p,(.022,.062,.062),(s*.21,-.26,.24)))
        return f
    col=lambda P:np.where((P[...,1]>.055)&(P[...,1]<.165)&(P[...,2]>-.05)&(P[...,2]<.31)&(abs(P[...,0])<.1),.35,1.)
    for a,cx,cy,g in((860,520,390,6),(330,1150,215,4)):
        t,A=pinta(l19,a,1.05,rz(g)@rx(-15)@ry(-58),L=(-.3,.9,-.3),amb=.24,dif=.42,bri=.35,color=col);pega(G,np.clip(t,0,1),A,cx,cy)
    # objeto: delta redondeado, blanco y pequeño, con dos contornos tenues por la vibración
    def delta(p):   # triángulo redondeado, con la punta adelante
        q=p*np.array([1,2.2,1]);V=[(0,0,.62),(-.55,0,-.42),(.55,0,-.42)];c=np.minimum(np.minimum(caps(q,V[0],V[1],.34),caps(q,V[1],V[2],.34)),caps(q,V[2],V[0],.34))
        return np.minimum(c,np.maximum(np.maximum(-q[...,2]-.42,q[...,2]*.52+abs(q[...,0])*.85-.34),abs(q[...,1])-.335))*.45
    cx,cy=1470,610;d=np.hypot((X-cx)/1.6,Y-cy);G-=.20*np.exp(-np.maximum(d-50,0)/70)
    for o,f in((-15,.35),(15,.35),(0,1)):t,A=pinta(delta,185,1.15,rz(-5)@rx(-50)@ry(195),amb=.72,dif=.35,bri=.4);pega(G,np.clip(t,0,1),A,cx+o,cy+o*.35,fuerza=f)
    guarda(G,'porkchop.png')
def korat():
    H,W=1280,1920;Y,X=np.mgrid[:H,:W];G=.10+.16*np.clip(Y/820,0,1)**2*np.ones((1,W));estrellas(G,760,5,230);x=np.arange(W)
    perfil(G,860+10*np.sin(x/260.)+6*ruido(1,W,30,1,3,3)[0],.13,2);m=Y>880;G=np.where(m,.12+.03*ruido(H,W,90,8,6,4)+.05*(Y-880)/400,G)
    r=np.random.default_rng(4)   # luces de la ciudad
    for _ in range(95):
        a=r.normal(1180,260);b=905+abs(r.normal(0,1))*70
        if 0<a<W:luz(G,a,b,r.uniform(1.3,2.8),r.uniform(.6,1),4)
    cx,cy=1480,500;d=np.hypot(X-cx,Y-cy);G+=(1-G)*.85*np.exp(-np.maximum(d-120,0)/95)
    G=np.where(d<132,.95,G);a=np.clip((74-d)/26+.5,0,1);G=G*(1-a)+.16*a;G=G-.22*np.exp(-((d-131)/6)**2)
    d2=np.hypot(X-cx-168,Y-cy-8);G+=(1-G)*.6*np.exp(-np.maximum(d2-34,0)/40);a=np.clip((38-d2)/3+.5,0,1);G=G*(1-a)+.72*a;G-=.35*np.exp(-((d2-38)/4)**2)
    def t6(p):
        f=suma(elip(p,(.13,.135,.20),(0,0,.58)),elip(p,(.105,.125,.52),(0,0,.20)),.05);f=suma(f,elip(p,(.055,.07,.55),(0,.015,-.42)),.10);f=suma(f,elip(p,(.062,.085,.33),(0,.115,.07)),.02)
        f=np.minimum(f,ala(p,-.075,.20,1.0,.20,.10,.020,.07));f=np.minimum(f,ala(p,.04,-.84,.33,.10,.06,.010));return np.minimum(f,timon(p,-.86,.16,.15,.10))
    col=lambda P:np.where((P[...,1]>.115)&(P[...,2]>-.25)&(P[...,2]<.39)&(abs(P[...,0])<.08),np.where(abs((P[...,2]*9)%1-.5)<.09,1.1,.34),1.)
    t,A=pinta(t6,1060,1.1,rz(4)@rx(-17)@ry(-64),L=(.75,.45,-.35),amb=.30,dif=.62,bri=.4,color=col);pega(G,np.clip(t,0,1),A,590,520)
    guarda(G,'korat.png')
def nemuro():   # sala de radar a oscuras: la pantalla con el punto lento y dos operadores
    H,W=1280,1920;Y,X=np.mgrid[:H,:W];G=.15+.05*np.clip(1-Y/H,0,1)*np.ones((1,W))+.006*ruido(H,W,60,60,2,3)
    # consola
    poli(G,[(470,1060),(560,300),(1390,300),(1480,1060)],.26,2);poli(G,[(560,300),(600,262),(1350,262),(1390,300)],.34,1)
    cx,cy,R=975,620,300;d=np.hypot(X-cx,Y-cy);a=np.clip((R+34-d)+.5,0,1);G=G*(1-a)+.10*a;G+=.30*np.exp(-((d-R-22)/7)**2)
    a=np.clip(R-d+.5,0,1);G=G*(1-a)+.30*a
    an=np.degrees(np.arctan2(X-cx,cy-Y));b=(250-an)%360;G+=a*.26*np.exp(-b/38.)
    for q in(.25,.5,.75):G+=a*.16*np.exp(-((d-R*q)/1.6)**2)
    G+=a*.10*np.exp(-((X-cx)/1.5)**2)+a*.10*np.exp(-((Y-cy)/1.5)**2)
    # costa: el cabo y la isla de enfrente, dibujados como ecos del terreno
    def eco(px,py,k,w=9):
        r=np.random.default_rng(k);t=np.linspace(0,1,70);u=np.interp(t,np.linspace(0,1,len(px)),px);v=np.interp(t,np.linspace(0,1,len(py)),py)
        for i in range(70):e=w*r.uniform(.5,1.2);q=np.exp(-(((X-u[i]-r.normal(0,4))/e)**2+((Y-v[i]-r.normal(0,4))/(e*.7))**2));G[:]+=(1-G)*.30*q*a
    eco([700,770,850,905,975],[470,520,540,585,618],1,6);eco([730,800,870,905,975],[745,700,690,650,622],2,6);eco([1045,1090,1150,1190],[540,500,455,400],3,8)
    for i,f in enumerate((.35,.5,.7,1)):luz(G,1022-i*17,352+i*58,5+i*1.6,f,3.4 if i==3 else 2.2)
    for k,(u,v) in enumerate([(640+62*i,1000) for i in range(5)]+[(1060+62*i,1000) for i in range(5)]):dd=np.hypot(X-u,Y-v);G=np.where(dd<15,.5,G);G=np.where(abs(dd-15)<2,.1,G)
    poli(G,[(0,1280),(0,1085),(1920,1085),(1920,1280)],.20,2);G[1083:1089]=.42
    d=np.hypot((X-cx)/1.25,Y-cy);G+=(1-G)*.14*np.exp(-np.maximum(d-R,0)/170)
    for f_,xx,pie,al,g_,t in(('s1.png',520,1560,1120,1,.95),('t3.png',1560,1840,1480,0,.72)):figura(G,F+f_,xx,pie,al,g_,t,0)
    guarda(G,'nemuro.png')
def mukalla():
    H,W=1280,1920;Y,X=np.mgrid[:H,:W];x=np.arange(W);G=.34+.42*np.clip(Y/700,0,1)**1.5*np.ones((1,W));estrellas(G,230,3,26)
    r=lambda k,e:ruido(1,W,e,1,k,4)[0]
    perfil(G,640+26*r(4,170)-70*np.exp(-((x-500)/420.)**2)+4*r(5,18),.44,1.5);perfil(G,700-150*np.exp(-((x-120)/330.)**2)+22*r(7,90)+5*r(8,14),.30,1.4);m=Y>640
    G=np.where(m,G+.035*ruido(H,W,16,30,5,4),G);mar=(Y>722)&(X>1020+.0*Y);S0=G.copy();suelo(S0,722,.60,.05,9,120);G=np.where(mar,S0,G)
    # casas claras de la ciudad, de techo plano
    q_=np.random.default_rng(6)
    for i in range(34):
        u=q_.uniform(-40,1230);v=q_.uniform(770,960)+i*1.5;w=q_.uniform(80,150);h=q_.uniform(70,150);t=q_.uniform(.70,.86);poli(G,[(u,v),(u,v-h),(u+w*.72,v-h),(u+w*.72,v)],t,.8);poli(G,[(u+w*.72,v),(u+w*.72,v-h),(u+w,v-h*.94),(u+w,v)],t*.62,.8)
        for a in(.14,.42):
            for b in(.30,.62):poli(G,[(u+w*a,v-h*b),(u+w*a,v-h*(b+.17)),(u+w*(a+.11),v-h*(b+.17)),(u+w*(a+.11),v-h*b)],.22,.6)
    def alminar(a,y0,h,w):
        poli(G,[(a-w,y0),(a-w*.8,y0-h*.66),(a+w*.8,y0-h*.66),(a+w,y0)],.88,1);poli(G,[(a+w*.25,y0),(a+w*.25,y0-h*.66),(a+w*.8,y0-h*.66),(a+w,y0)],.62,1)
        poli(G,[(a-w*1.35,y0-h*.66),(a-w*1.35,y0-h*.70),(a+w*1.35,y0-h*.70),(a+w*1.35,y0-h*.66)],.5,.8);poli(G,[(a-w*.6,y0-h*.70),(a-w*.55,y0-h*.88),(a+w*.55,y0-h*.88),(a+w*.6,y0-h*.70)],.84,.8)
        t,A=pinta(lambda p:elip(p,(1,1.1,1)),int(w*1.5),1.15,amb=.5,dif=.4);pega(G,t,A,a,y0-h*.89);poli(G,[(a-1.5,y0-h*.9),(a-1.5,y0-h),(a+1.5,y0-h),(a+1.5,y0-h*.9)],.3,.6)
    alminar(250,1090,800,58)
    # azotea con pretil
    f=np.full((H,W),0.)+.70+.02*ruido(H,W,60,12,11,3);m=np.clip((Y-1010)/3,0,1);G=G*(1-m)+f*m;G[1010:1024]=.9;G[1024:1100]=.56+.02*ruido(H,W,40,10,13,3)[1024:1100];G[1100:1106]=.3
    # tres discos blancos que bajan hacia el este
    for a,b,w in((1130,250,250),(1420,350,300),(1700,210,230)):
        d=np.hypot((X-a)/1.9,Y-b);G-=.16*np.exp(-np.maximum(d-w*.18,0)/60);t,A=pinta(lambda p:elip(p,(1,.15,1)),w,1.1,rz(-4)@rx(-16),amb=.80,dif=.3,bri=.2);pega(G,np.clip(t,0,1),A,a,b)
    def tunica(f_,xx,pie,al,g_):   # camisa clara y futa (paño) hasta el tobillo
        figura(G,F+f_,xx,pie,al,g_,.95);w=al*.088;poli(G,[(xx-w,pie-al*.52),(xx-w*1.25,pie-al*.10),(xx+w*1.25,pie-al*.10),(xx+w,pie-al*.52)],.34,1.2)
        for k in(-.5,0,.55):poli(G,[(xx+w*k,pie-al*.5),(xx+w*k*1.25-2,pie-al*.11),(xx+w*k*1.25+2,pie-al*.11)],.16,.8)
    for a in(('t3.png',760,1215,420,0),('t2.png',985,1235,440,0),('t3.png',1190,1215,415,1)):tunica(*a)
    guarda(G,'mukalla.png')
if __name__=='__main__':globals()[sys.argv[1]]()
