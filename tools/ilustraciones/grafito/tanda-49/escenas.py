"""Tanda 9 de Eberhart: Argentina y Brasil. escenas.py <escena> <carpeta sin uso> <carpeta de salida>
Montajes hechos enteros con código (sin foto de base); después, lapiz.py."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
import importlib.util as iu
s_=iu.spec_from_file_location('e46',os.path.join(os.path.dirname(D),'tanda-46','escenas.py'));e46=iu.module_from_spec(s_);s_.loader.exec_module(e46)
globals().update({k:v for k,v in vars(e46).items() if not k.startswith('__')})
H,W=1280,1920
Y,X=np.mgrid[:H,:W]
def medanos():
    G=noche_mar(H,W,520,4,.24);G[:520]=.20+.26*np.clip(Y[:520]/520,0,1)**2;estrellas(G,420,7,120)
    # el objeto: oscuro, redondeado, por la popa
    cx,cy=1330,300;d=np.hypot((X-cx)/1.5,Y-cy);G+=(1-G)*.22*np.exp(-d/190)*(Y<520)
    t,A=pinta(lambda p:elip(p,(1,.62,1)),300,1.1,amb=.06,dif=.10,bri=0.,L=(-.3,.9,-.3));pega(G,t,A,cx,cy)
    # estela y borda de popa
    for s in(-1,1):poli(G,[(960+s*18,540),(960+s*150,860),(960+s*210,860),(960+s*30,540)],.48,9)
    poli(G,[(0,860),(0,1280),(1920,1280),(1920,860),(1500,800),(420,800)],.2,2)
    for k in range(13):x=120+k*140;y=800+max(0,(420-x))*.14+max(0,(x-1500))*.14;poli(G,[(x-5,y),(x-5,y-120),(x+5,y-120),(x+5,y)],.5,1)
    for h in(120,70):poli(G,[(0,860-h-5),(420,800-h-5),(1500,800-h-5),(1920,860-h-5),(1920,860-h+4),(1500,800-h+4),(420,800-h+4),(0,860-h+4)],.55,1)
    # bitácora con la rosa de los vientos, vista desde arriba
    cx,cy,R,k=700,1010,330,.55
    poli(G,[(cx-R*.9,cy),(cx-R*.7,1280),(cx+R*.7,1280),(cx+R*.9,cy)],.34,2)
    im=Image.new('L',(W,H),0);dr=ImageDraw.Draw(im);el=lambda r,f:dr.ellipse((cx-r,cy-r*k,cx+r,cy+r*k),fill=f)
    el(R,110);el(R-26,45);el(R-40,232)
    giro=np.radians(25);P=lambda r,a:(cx+r*np.sin(a),cy-r*np.cos(a)*k)
    for i in range(72):a=giro+i*np.pi/36;r0=R-(86 if i%18==0 else 72 if i%6==0 else 58);dr.line([P(r0,a),P(R-44,a)],fill=30,width=7 if i%18==0 else 3)
    for i in range(8):
        a=giro+i*np.pi/4;L=200 if i%2==0 else 120;b=np.pi/8 if i%2 else np.pi/10
        dr.polygon([P(L,a),P(46,a+b),(cx,cy)],fill=40);dr.polygon([P(L,a),P(46,a-b),(cx,cy)],fill=165)
    dr.polygon([P(238,giro),P(198,giro-.13),P(198,giro+.13)],fill=20);el(12,20)
    dr.polygon([(cx-7,cy-(R-26)*k),(cx+7,cy-(R-26)*k),(cx+4,cy-(R-66)*k),(cx-4,cy-(R-66)*k)],fill=15)   # línea de fe
    a=np.asarray(im,float)/255;m=n((np.hypot(X-cx,(Y-cy)/k)<R).astype(float),1);G=G*(1-m)+n(a,.7)*m
    g=np.exp(-np.hypot(X-cx,(Y-cy)/k)/420);G+=(1-G)*.10*g*(Y>800)
    guarda(G,'medanos.png')
def chascomus():
    G=.13+.22*np.clip(Y/600,0,1)**2*np.ones((1,W));estrellas(G,330,3,130);S0=np.zeros((H,W));suelo(S0,600,.17,.03,5,80);hi=S0.copy();hierba(hi,600,.19,.05,6)
    m=np.clip((Y-600)/4,0,1);G=G*(1-m)+hi*m
    poli(G,[(930,600),(990,600),(1720,1280),(200,1280)],.33,2)
    for i in range(8):z=(i/7)**2.1;y0=612+560*z;y1=y0+6+90*z;x0=960;w0=1.5+13*(y0-600)/680;poli(G,[(x0-w0,y0),(x0+w0,y0),(x0+w0*1.2,y1),(x0-w0*1.2,y1)],.74,1)
    for s in(-1,1):   # alambrado y postes
        for i in range(8):
            z=(i/7)**2;x=960+s*(110+1000*z);y=606+330*z;h=16+190*z
            poli(G,[(x-1-5*z,y),(x-1-5*z,y-h),(x+1+5*z,y-h),(x+1+5*z,y)],.07,1)
    # haces de los faros
    b=Image.new('L',(W,H),0);ImageDraw.Draw(b).polygon([(880,820),(1180,820),(1120,600),(1000,560),(900,600)],fill=255);G+=(1-G)*.35*n(np.asarray(b,float)/255,34)
    # banco de niebla
    f=np.clip(ruido(H,W,210,60,9,5)*.16+.9,0,1.15)*np.exp(-((np.maximum(np.abs(X-1020)-430,0))/260)**2)*np.exp(-((Y-560)/190.)**4);f=np.clip(f,0,1);G=G*(1-.9*f)+(.66+.05*ruido(H,W,90,40,2,4))*.9*f
    # Peugeot visto por detrás: tres volúmenes, baúl bajo, luneta curva
    cx,cy,w=1040,1010,470;u=lambda p:[(cx+a*w,cy-b*w) for a,b in p]
    sombra(G,cx,cy+2,w*.56,w*.07,.75,8)
    for s in(-1,1):poli(G,u([(s*.45,-.02),(s*.45,.15),(s*.31,.15),(s*.31,-.02)]),.03,1)
    poli(G,u([(-.5,.1),(-.505,.26),(-.47,.37),(-.36,.42),(.36,.42),(.47,.37),(.505,.26),(.5,.1),(.44,.06),(-.44,.06)]),.30,2)
    poli(G,u([(-.37,.41),(-.30,.62),(-.22,.685),(.22,.685),(.30,.62),(.37,.41)]),.24,2)
    poli(G,u([(-.285,.44),(-.24,.60),(-.18,.635),(.18,.635),(.24,.60),(.285,.44)]),.72,1.5)
    for x0 in(-.125,.125):   # cabezas de la pareja a contraluz
        d=np.hypot((X-(cx+x0*w))/1.,(Y-(cy-.53*w))/1.2);a=n((d<.052*w).astype(float),1);G=G*(1-a)+.07*a;poli(G,u([(x0-.1,.44),(x0-.07,.478),(x0+.07,.478),(x0+.1,.44)]),.07,1)
    poli(G,u([(-.27,.40),(-.25,.17),(.25,.17),(.27,.40)]),.36,2);poli(G,u([(-.255,.395),(-.24,.385),(.24,.385),(.255,.395)]),.55,1)
    poli(G,u([(-.53,.095),(-.53,.135),(.53,.135),(.53,.095)]),.66,1);poli(G,u([(-.09,.20),(-.09,.25),(.09,.25),(.09,.20)]),.6,1)
    for s in(-1,1):luz(G,cx+s*.425*w,cy-.27*w,11,.92,5);poli(G,u([(s*.37,.41),(s*.30,.62),(s*.285,.62),(s*.352,.41)]),.5,1)
    guarda(G,'chascomus.png')
def carlospaz():
    G=np.full((H,W),.30);G+=.05*ruido(H,W,200,200,3,2)
    # piso de baldosas en perspectiva
    hz=800;v=np.clip((Y-hz)/(H-hz),0,1);z=1/(v*.9+.1);u=(X-960)*z/220;c=((np.floor(u)+np.floor(z*5))%2);P=.30+.10*c+.10*v;G=np.where(Y>hz,P,G)
    # muro de piedra al fondo
    r=np.random.default_rng(4);im=Image.new('L',(W,H),0);dr=ImageDraw.Draw(im);y=250;k=0
    while y<hz:
        h=int(r.integers(44,70));x=-int(r.integers(0,90))
        while x<1250:
            w=int(r.integers(70,170));dr.rounded_rectangle((x+4,y+4,x+w-4,min(y+h-4,hz-2)),14,fill=int(r.integers(95,165)));x+=w
        y+=h
    p=n(np.asarray(im,float)/255,1.6);m=(X<1250)&(Y>=250)&(Y<hz);G=np.where(m,.13+p*.75+.03*ruido(H,W,6,6,8,3),G)
    poli(G,[(0,0),(0,250),(1920,250),(1920,0)],.24,2)
    for x0 in(260,900):poli(G,[(x0,150),(x0+20,120),(x0+380,120),(x0+400,150)],.98,2)   # tubos fluorescentes
    d=np.abs(Y-140)/300.;G+=(1-G)*.20*np.exp(-d)*(Y<800)
    # puerta lateral
    poli(G,[(1460,802),(1460,330),(1760,330),(1760,802)],.16,2);poli(G,[(1484,800),(1484,354),(1736,354),(1736,800)],.07,1)
    for xx in(1484,1606):poli(G,[(xx+8,780),(xx+8,370),(xx+112,370),(xx+112,780)],.14,1)
    # mesas
    def mesa(x,y,e):
        poli(G,[(x-150*e,y),(x-110*e,y-34*e),(x+110*e,y-34*e),(x+150*e,y)],.74,1);poli(G,[(x-150*e,y),(x+150*e,y),(x+150*e,y+14*e),(x-150*e,y+14*e)],.5,1)
        for s in(-130,130):poli(G,[(x+s*e-5,y+12),(x+s*e-5,y+150*e),(x+s*e+5,y+150*e),(x+s*e+5,y+12)],.12,1)
    mesa(330,850,1.1);mesa(1270,830,.9)
    # el hombre: dos metros largos, rubio, traje claro con brillo de escamas
    cx,pie,al=790,1120,730
    g=np.hypot((X-cx)/.75,Y-(pie-al*.5));G+=(1-G)*.30*np.exp(-np.maximum(g-240,0)/150)
    f=F+'c0.png';im=Image.open(f).convert('RGBA');im=im.crop(im.getchannel('A').getbbox());a=np.asarray(im,float).copy();h,w=a.shape[:2];ya,xa=np.mgrid[:h,:w]
    esc=12*np.sin(xa/2.6+np.pi*(np.floor(ya/7)%2))*np.sin(ya/7*np.pi);cu=(ya>h*.155);a[...,:3]=np.where(cu[...,None],np.clip(a[...,:3]*.55+62+esc[...,None],0,255),a[...,:3])
    Image.fromarray(a.clip(0,255).astype('uint8')).save(S+'_hc.png');rubio(G,S+'_hc.png',cx,pie,al,0)
    poli(G,[(cx-64,pie-al*.535),(cx-64,pie-al*.505),(cx+66,pie-al*.505),(cx+66,pie-al*.535)],.2,1.5)
    # esfera con el haz
    ex,ey=cx+196,pie-int(al*.69);b=Image.new('L',(W,H),0);ImageDraw.Draw(b).polygon([(ex,ey-26),(1560,ey+20),(1560,ey+330),(ex,ey+26)],fill=255);G+=(1-G)*.30*n(np.asarray(b,float)/255,22)
    d=np.hypot(X-ex,Y-ey);G*=1-.55*np.exp(-np.maximum(d-46,0)/26)*(X<ex+20);t,A=pinta(lambda p:elip(p,(1,1,1)),104,1.1,amb=.80,dif=.25,bri=.3);pega(G,np.clip(t,0,1),A,ex,ey)
    # María, de espaldas junto al mostrador
    poli(G,[(1180,1280),(1180,1010),(1920,950),(1920,1280)],.17,2);poli(G,[(1150,1012),(1230,962),(1920,902),(1920,955)],.52,1.5)
    gente(G,F+'t1.png',1330,1275,640,1,.62)
    guarda(G,'carlospaz.png')
def duaspontes():
    G=.52+.34*np.clip(Y/560,0,1)*np.ones((1,W));nubes(G,40,330,6,.45);x=np.arange(W)
    perfil(G,430+60*np.sin(x/260.+1)+24*np.sin(x/83.)+5*ruido(1,W,8,1,3,3)[0],.44,1.6);perfil(G,520+26*np.sin(x/190.)+10*np.sin(x/47.)+6*ruido(1,W,6,1,4,3)[0],.32,1.4)
    S0=np.zeros((H,W));suelo(S0,640,.60,.045,8,50);m=np.clip((Y-640)/10,0,1);G=G*(1-m)+S0*m
    for a in((1790,660,150,3),(1660,655,100,4),(1725,660,90,7),(960,650,80,5),(1010,650,60,8)):arbol(G,*a,tono=.24)
    # rancho de adobe con techo de paja
    poli(G,[(60,960),(60,560),(760,560),(760,930)],.50,2);a=ruido(H,W,16,12,5,4)*.05;m=(X>60)&(X<760)&(Y>560)&(Y<940);G=np.where(m,np.clip(G+a,.2,.8),G)
    poli(G,[(0,590),(150,380),(700,380),(830,590)],.30,2);p=ruido(H,W,2,40,7,2)*.07;im=Image.new('L',(W,H),0);ImageDraw.Draw(im).polygon([(0,590),(150,380),(700,380),(830,590)],fill=255);G=G+p*(np.asarray(im)>0)
    poli(G,[(470,940),(470,660),(610,660),(610,936)],.07,1);poli(G,[(200,770),(200,690),(300,690),(300,770)],.1,1)
    sombra(G,420,960,420,26,.35,12)
    gente(G,F+'j3.png',545,940,205,0,.62)   # el niño en la puerta
    # remolino de polvo
    cx=1270
    for k,(yy,rx_,ry_,f) in enumerate(((1010,330,52,.5),(930,260,60,.5),(830,200,80,.45),(710,155,90,.36),(590,120,90,.25))):
        d=np.hypot((X-cx-22*np.sin(k*1.7))/rx_,(Y-yy)/ry_);q=np.clip(1.1-d,0,1)**.7*np.clip(.75+.28*ruido(H,W,40,14,20+k,4),0,1.2);G+=((.50+.20*np.clip((X-cx)/rx_*-1,-1,1))-G)*np.clip(q*f*2.1,0,.9)
    i=Image.new('L',(W,H),0);dr=ImageDraw.Draw(i)
    for k in range(15):
        t=np.linspace(0,2*np.pi*.8,60)+k*1.9;yy=1030-k*33;rr=320-k*15;dr.line([(cx+rr*np.cos(q),yy+rr*.17*np.sin(q)-4*q) for q in t],fill=150,width=4)
    G-=.16*n(np.asarray(i,float)/255,2.2)
    # los dos objetos pequeños, uno negro y otro rayado
    raya=lambda P:np.where(np.sin(P[...,0]*17)>0,1.,.16)
    for ex,ey,col,am in((1120,1075,None,.07),(1345,1095,raya,.62)):
        sombra(G,ex,ey+34,78,12,.5,5);t,A=pinta(lambda p:np.minimum(elip(p,(.82,.46,.46)),caps(p,(.75,0,0),(1.05,.1,0),.05)),170,1.15,rx(-18),amb=am,dif=.3,bri=.3,color=col);pega(G,np.clip(t,0,1),A,ex,ey)
    gente(G,F+'t3.png',880,1150,440,0,.75)   # el padre se acerca
    guarda(G,'duaspontes.png')
def caxias():
    G=.15+.22*np.clip(Y/760,0,1)**2*np.ones((1,W));estrellas(G,420,5,110);x=np.arange(W)
    perfil(G,640+70*np.sin(x/300.+2)+40*np.sin(x/110.)+6*np.sin(x/29.),.12,2)
    luz(G,1700,210,40,.72,3)   # la Luna
    cx,cy=800,290;d=np.hypot((X-cx)/1.5,Y-cy);G+=(1-G)*.62*np.exp(-np.maximum(d-70,0)/150)
    an=np.arctan2(Y-cy,(X-cx)/1.5);r=ruido(1,720,4,1,2,2)[0];ray=np.interp((an+np.pi)/(2*np.pi)*719,np.arange(720),r);G+=(1-G)*np.clip(ray,0,2)*.20*np.exp(-np.maximum(d-85,0)/120)*(d>70)
    t,A=pinta(lambda p:elip(p,(1,.45,1)),330,1.08,amb=.96,dif=.1);pega(G,np.clip(t,0,1),A,cx,cy)
    # naves con techo en diente de sierra
    def nave(x0,y0,n_,w,h,t_):
        for k in range(n_):a=x0+k*w;poli(G,[(a,y0),(a,y0-h),(a+w,y0-h*.62),(a+w,y0)],t_,1);poli(G,[(a,y0-h*.66),(a,y0-h),(a+w*.14,y0-h*.94),(a+w*.14,y0-h*.66)],.62,1)
        r=np.random.default_rng(3)
        for k in range(n_*3):a=x0+(k+.3)*w/3;poli(G,[(a,y0-h*.16),(a,y0-h*.4),(a+w*.2,y0-h*.4),(a+w*.2,y0-h*.16)],.85 if r.random()<.45 else .1,1)
    nave(-40,880,9,150,210,.27);nave(1300,880,5,150,170,.22)
    poli(G,[(1318,880),(1318,520),(1362,520),(1366,880)],.3,1.5);poli(G,[(1310,530),(1310,512),(1370,512),(1370,530)],.4,1)
    S0=np.zeros((H,W));suelo(S0,878,.34,.03,6,70);m=np.clip((Y-878)/6,0,1);G=G*(1-m)+S0*m;G+=(1-G)*.20*np.exp(-np.hypot((X-cx)/2.2,(Y-980)*2)/210)*(Y>878)
    for f,xx,pie,al,g in(('t0.png',560,1120,300,1),('t3.png',830,1085,265,0),('t2.png',1050,1130,310,1),('j1.png',690,1060,240,0),('t3.png',1270,1100,280,1),('t0.png',1480,1160,340,0)):
        if f!='j1.png':gente(G,F+f,xx,pie,al,g,.8)
    guarda(G,'caxias.png')
def pratinha():
    hz=760;G=.50+.38*np.clip(Y/hz,0,1)*np.ones((1,W));nubes(G,470,690,5,.55);nubes(G,60,260,9,.3);x=np.arange(W)
    S0=np.zeros((H,W));suelo(S0,hz-30,.50,.05,9,90);S0+=.25*np.exp(-(Y-hz+30)/90.)*(Y>=hz-30);m=np.clip((Y-hz+30)/16,0,1);G=G*(1-m)+S0*m
    c=np.clip(ruido(H,W,80,14,17,4)-.5,0,1)*np.clip((Y-hz)/160,0,1);G-=.22*c
    x=np.arange(W);perfil(S0:=G.copy(),hz-60+26*np.sin(x/210.+1)+12*np.sin(x/77.)+5*ruido(1,W,8,1,3,3)[0],.52,2);G=np.where(Y<hz-16,S0,G)
    r=np.random.default_rng(12)   # parcelas en perspectiva
    for a_ in range(46):
        v=r.uniform(.04,1)**1.5;y0=hz+18+480*v;h=8+70*v;w=60+330*v;x0=r.uniform(-100,W);k=(x0-W/2)*.10*v
        m=np.zeros((H,W));q_=Image.new('L',(W,H),0);ImageDraw.Draw(q_).polygon([(x0,y0),(x0+w,y0),(x0+w+k,y0+h),(x0+k-20*v,y0+h)],fill=255);m=n(np.asarray(q_,float)/255,1.2);G+=m*r.uniform(-.16,.16)
    yy=np.linspace(hz+20,1280,60);xc=1350+170*np.sin(yy/95.)*((yy-hz)/500);w_=4+60*((yy-hz)/520)**1.3;poli(G,list(zip(xc-w_,yy))+list(zip(xc+w_,yy))[::-1],.86,2)   # río
    # dos palanganas unidas por el borde
    def bac(p):
        r=np.hypot(p[...,0],p[...,2]);y=np.abs(p[...,1]);a=np.maximum(y-np.clip((1.02-r)*1.05,0,.34),r-1)*.66;return np.minimum(a,toro(p,1,.035))
    cx,cy=1500,430;d=np.hypot((X-cx)/1.5,Y-cy);G+=(1-G)*.55*np.exp(-np.maximum(d-60,0)/60)
    col=lambda P:np.where(np.abs(P[...,1])<.035,.35,1.)
    t,A=pinta(bac,250,1.12,rx(-10),amb=.40,dif=.34,bri=.2,color=col);pega(G,np.clip(t,0,1),A,cx,cy)
    # avioneta de ala alta, vista desde atrás y arriba
    def ala(p,y,z0,lx,c0,c1,e):
        u=np.clip(abs(p[...,0])/lx,0,1);ch=c0+(c1-c0)*u;qz=(p[...,2]-z0)/ch;k=np.maximum(abs(p[...,0])-lx,0);return np.maximum(np.sqrt((qz*ch)**2+((p[...,1]-y)*ch/e)**2)-ch,k)*.18
    def av(p):
        f=suma(elip(p,(.115,.13,.42),(0,0,.22)),caps(p,(0,.0,.1),(0,.05,-.66),.045),.12);f=np.minimum(f,ala(p,.135,.2,.98,.15,.105,.02));f=np.minimum(f,ala(p,.06,-.62,.33,.085,.055,.009))
        q=p-np.array([0,.17,-.64]);f=np.minimum(f,np.maximum(np.maximum(abs(q[...,0])-.013,abs(q[...,1])-.15),abs(q[...,2]+q[...,1]*.45)-.085)*.8)
        for s in(-1,1):f=np.minimum(f,np.minimum(caps(p,(s*.1,-.08,.2),(s*.5,.12,.2),.011),np.minimum(caps(p,(s*.08,-.08,.16),(s*.2,-.24,.16),.012),elip(p,(.025,.055,.055),(s*.21,-.25,.16)))))
        return f
    f0=av;av=lambda p:np.minimum(f0(p),np.minimum(elip(p,(.035,.035,.07),(0,0,.65)),elip(p,(.085,.09,.10),(0,0,.56))))
    col=lambda P:np.where((abs(P[...,1]-.045)<.045)&(P[...,2]>-.06)&(P[...,2]<.42)&(abs(P[...,0])<.13),.3,1.)*np.where((abs(P[...,1]+.045)<.014)&(P[...,2]<.5)&(abs(P[...,0])<.13),.45,1.)
    t,A=pinta(av,1000,1.06,rz(5)@rx(-16)@ry(-52),L=(.35,.85,-.3),amb=.34,dif=.5,bri=.3,color=col);pega(G,np.clip(t,0,1),A,650,560)
    guarda(G,'pratinha.png')
if __name__=='__main__':globals()[q]()
