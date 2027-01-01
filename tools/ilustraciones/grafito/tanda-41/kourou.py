"""Kourou 1977: el punto de luz que dibuja figuras y baja en espiral. kourou.py <foto> <salida>
Base: «Kourou centre 2013» (Wikimedia Commons); los letreros de las tiendas se borran."""
import sys;from noche import *
W,H=1200,800;rng=np.random.default_rng(8);I0=366;I=Image.open(sys.argv[1]).convert("RGB").crop((0,0,760,I0))
k=W/760;h=int(I0*k);f=np.asarray(I.resize((W,h),3),float)/255;o=H-h;f=np.concatenate([np.repeat(f[:1],o,0),f]);a=f@[.3,.59,.11];Y,X=rejilla(W,H)
P=lambda x,y:(int(x*k),int(y*k)+o)
for x0,y0,x1,y1 in((75,219,184,240),(228,234,262,248),(300,232,342,248),(340,225,412,246),(88,246,178,276)):
    (p,q),(s,t)=P(x0,y0),P(x1,y1);a[q:t,p:s]=np.linspace(a[q-3,p:s].mean(),a[min(t+3,H-1),p:s].mean(),t-q)[:,None]
m=(f[...,2]>f[...,0]+.02)&(a>.45)&(Y<P(0,262)[1]);m|=(Y<P(0,80)[1]);l,n=N.label(N.binary_opening(m));cielo=N.binary_closing(l==l[3,3],iterations=2)
cs=N.gaussian_filter(cielo.astype(float),1);suelo=Y>P(0,275)[1]
r=cs*(.10+.20*(Y/520)**2)+(1-cs)*np.where(suelo,.05+.40*a,.04+.46*a**1.1)
r=estrellas(r,cielo,110,rng,420)
# dos farolas encendidas y tres ventanas
for x,y in((34,178),(289,212)):px,py=P(x,y);r=suma(r,halo(X,Y,px,py,9,26,.4))
for x0,y0,x1,y1 in((196,214,232,224),(262,214,300,224)):
    (p,q),(s,t)=P(x0,y0),P(x1,y1);v=np.zeros((H,W));v[q:t,p:s]=1;r=suma(r,.75*N.gaussian_filter(v,2))
# recorrido: ángulos que se cruzan, trazados de una vez, y espiral de bajada
v=[(330,300),(405,95),(640,235),(395,215),(590,70),(700,240),(520,150),(820,105)]
xs,ys=[],[]
for (x0,y0),(x1,y1) in zip(v,v[1:]):t=np.linspace(0,1,500);c=14*np.sin(np.pi*t);d=np.hypot(x1-x0,y1-y0);xs+=list(x0+(x1-x0)*t+c*(y1-y0)/d);ys+=list(y0+(y1-y0)*t-c*(x1-x0)/d)
s=np.linspace(0,1,2500);R=52*(1-.75*s);xs+=list(820+R*np.sin(s*6*np.pi)+110*s);ys+=list(105+215*s+R*.45*(1-np.cos(s*6*np.pi)))
p=np.linspace(.1,1,len(xs))**1.3;r=suma(r,.62*trazo(W,H,xs,ys,1.4,p));r=suma(r,.14*trazo(W,H,xs,ys,5,p))
r=suma(r,halo(X,Y,xs[-1],ys[-1],10,18,.45));guarda(r,sys.argv[2])
