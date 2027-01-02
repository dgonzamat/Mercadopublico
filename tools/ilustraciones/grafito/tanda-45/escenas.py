"""Tanda 45: kadori, shillong y arauz. escenas.py <escena> <carpeta con las fotos de Commons> <carpeta de salida>
Hace el montaje en grises; después, lapiz.py. Fotos base en fichas.json."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from objetos import *
from PIL import ImageDraw
q,C,S=sys.argv[1],sys.argv[2]+'/',sys.argv[3]+'/'
n=nd.gaussian_filter
def guarda(G,f):Image.fromarray((np.clip(G,0,1)*255).astype('uint8')).save(S+f)
def ruido(H,W,e,s):
    r=np.random.default_rng(s);a=sum(n(r.standard_normal((H,W)),k)*k*p for k,p in((e,1),(e/2,.6),(e/4,.35)));return a/np.abs(a).max()
def luz(G,x,y,r,f=1.,halo=6):
    Y,X=np.mgrid[:G.shape[0],:G.shape[1]];d=np.hypot(X-x,Y-y);G[:]=np.maximum(G,np.clip((r-d)/2+1,0,1)*f);G+=(1-G)*.55*f*np.exp(-(d/(r*halo*.5))**1.1)
def kadori():
    G=base(C+'Ayodha_Hills.jpg');H,W=G.shape;Y,X=np.mgrid[:H,:W];cx,cy=560,500
    G=np.clip(G*1.05,0,1);z=ruido(H,W,26,5)
    for s in(-1,1):   # humo por los dos extremos
        u=(X-cx)*s-120;v=Y-cy-4-.0006*np.clip(u,0,None)**2;a=np.where(u>-25,np.exp(-(v/(24+.34*np.clip(u,0,None)))**2)*np.exp(-np.clip(u,0,None)/230),0)*(1.5+1.3*z);a=n(np.clip(a,0,1),2);G=G*(1-.9*a)+np.clip(.30+1.0*ruido(H,W,18,9)-.003*v,.08,.8)*.9*a
    t,A=pinta(lambda p:suma(elip(p,(1,.16,1)),elip(p,(.5,.26,.5),(0,.06,0)),.1),290,1.1,rx(-10),amb=.28,dif=.55,bri=.2);pega(G,t*.72,A,cx,cy)
    m=np.exp(-(((X-cx)/26)**2+((Y-cy-12)/10)**2)**2);G=G*(1-m)+.05*m
    guarda(G[120:1420],'kadori.png')
def shillong():
    G=base(C+'Mawkdok_Dympep_Valley_,Shillong-Cherrapunjee_Highway,_Cherrapunjee,_India.jpg');H,W=G.shape;Y,X=np.mgrid[:H,:W]
    G=np.clip(G*(.82+.25*np.clip((Y-500)/500,0,1)),0,1);y0,y1=170,1010;t=np.clip((Y-y0)/(y1-y0),0,1)   # atardecer de tormenta
    nub=np.exp(-((Y-215)/120)**2)*np.exp(-((X-870)/620)**2)*(1+.7*ruido(H,W,60,2));G=G*(1-np.clip(.75*nub,0,.85))+.20*np.clip(.75*nub,0,.85)
    c=870+70*np.sin(t*2.6)-60*t;r=210*(1-t)**2.6+22+8*np.sin(t*9)
    a=np.clip((r-np.abs(X-c))/(5+.35*r)+.2,0,1)*np.clip((Y-y0)/150,0,1)*(Y<y1);rr_=np.random.default_rng(3).standard_normal((H,1));fr=n(rr_,(3,0));fr=fr/np.abs(fr).max();gi=.5+.5*fr[np.clip(Y+(.30*(X-c)).astype(int),0,H-1),0]
    T=.10+.34*np.clip(.5+(X-c)/(2*r),0,1)**1.3+.30*gi*np.clip(t*1.5+.3,0,1);a=n(a,2);G=G*(1-.92*a)+T*.92*a
    p=np.exp(-((X-c)/150)**2-((Y-y1+10)/62)**2)*(1+1.6*ruido(H,W,9,7));p=np.clip(p,0,1);G=G*(1-.85*p)+.88*.85*p   # agua levantada
    rng=np.random.default_rng(1)
    for k in range(40):
        an=rng.uniform(0,np.pi);d=rng.uniform(90,260);x=800+np.cos(an)*d;y=y1-np.sin(an)*d*.75;e=np.exp(-((X-x)**2+((Y-y))**2)/rng.uniform(4,26));G=G*(1-e)+(.8 if k%4==0 else .06)*e
    guarda(G[90:1400],'shillong.png')
def arauz():
    G=base(C+'RN_35_en_el_Bajo_Giuliani,_La_Pampa.jpg')
    for a,b,c,d in((770,1100,850,1210),(1290,1120,1390,1220),(1605,1180,1680,1270),(1070,1110,1110,1150),(820,1040,860,1100),(1000,1120,1030,1180),(910,1115,960,1150),(400,1310,530,1440)):tapa(G,a,b,c,d)
    H,W=G.shape;Y,X=np.mgrid[:H,:W];hz=832
    rng=np.random.default_rng(6);e=np.zeros((H,W));e[rng.integers(0,hz-40,260),rng.integers(0,W,260)]=rng.uniform(.25,1,260)
    cielo=.06+.16*np.clip(Y/hz,0,1)**3+n(e,1.1)*5
    su=.03+.22*G;su=np.where(Y<1120,.05+.10*G,su)
    lago=(X>930)&(Y>925)&(Y<1115);su=np.where(lago,.07+.02*ruido(H,W,12,4),su);sal=(X<800)&(Y>925)&(Y<1070);su=np.where(sal,.08+.03*ruido(H,W,12,8),su)
    m=np.clip((Y-hz)/10+.5,0,1);R=cielo*(1-m)+su*m
    f=np.exp(-((X-1000-.55*(Y-1180))/(120+.9*np.clip(Y-1100,0,None)))**2)*np.clip((Y-1080)/170,0,1);R+=f*1.25*G   # faros del camión
    cx,cy=1130,905;a0=-5   # hilera de ventanillas a pocos metros de la ruta
    A=np.zeros((H,W))
    for k in range(26):
        s=(k-12.5)/12.5;x=cx+s*400;y=cy+s*-22;w=11*(1-.18*abs(s));i=Image.new('L',(W,H),0);ImageDraw.Draw(i).rounded_rectangle((x-w,y-15,x+w,y+15),4,fill=255);A+=np.asarray(i,float)/255
    A=n(np.clip(A,0,1),1.);gl=n(A,26)*2.0+n(A,90)*2.6;cu=np.exp(-((((X-cx)/455)**2+((Y-cy+(X-cx)*.055)/42)**2)**4));R=R*(1-.9*cu)+.035*cu
    R+=(1-R)*np.clip(gl,0,1)*.62;R=R*(1-A)+A
    pi=np.exp(-((X-cx)/420)**2-((Y-1085)/70)**2);R+=pi*.35*(.3+.7*G);luz(R,cx-430,cy+24,9,1,7);luz(R,cx+6,cy-46,8,1,6)
    guarda(R[190:1440],'arauz.png')
globals()[q]()
