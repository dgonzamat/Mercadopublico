from ut import *
W,H=1200,860;A=lee('a32',W,H,(0,0,1,.85));y,x=np.mgrid[0:H,0:W];s=W/650;t=H/(549*.85)
q=lambda P:[(a*s,b*t) for a,b in P]
izq=pol(H,W,q([(-6,106),(312,115),(314,262),(290,270),(-6,282)]),1.5);der=pol(H,W,q([(357,118),(660,108),(660,285),(352,266),(345,240)]),1.5);v=np.maximum(izq,der)
C=A**.8*.95+.045;hz=205*t
N=fbm(H,W,240,3.2,8);cie=.13+.16*np.clip(y/hz,0,1)**3;nub=.10+.34*np.clip((N-.35)*1.6,0,1)*np.clip((y-hz)/40,0,1)
F=np.where(y<hz,cie,nub);F=F+.10*np.exp(-((y-hz)/9)**2)
r=np.random.default_rng(2)
for _ in range(120):a,b=r.uniform(0,W),r.uniform(100*t,hz-12);F+=r.uniform(.2,.7)*np.exp(-((x-a)**2+(y-b)**2)/r.uniform(.6,1.6))
# «dos luces brillantes» a las 11, que siguen la misma trayectoria y se van subiendo
for (a,b),(c,d_),w in(((250,322),(-10,372),12),((455,232),(215,284),10)):
    dx,dy=c-a,d_-b;L=np.hypot(dx,dy);u=((x-a)*dx+(y-b)*dy)/L;n=abs(-(x-a)*dy+(y-b)*dx)/L;k=np.exp(-(n/(w*(.35+.65*np.clip(1-u/L,0,1))))**2)*np.clip(1-u/L,0,1)**1.3*(u>0);F=F+(1-F)*np.clip(k,0,1)*.9;F=halo(F,a,b,w*6.5,1.,.17)
B=C*(1-v)+F*v
B=B+.05*nd.gaussian_filter(izq,20)*(1-v);guarda(B,'irlanda')
