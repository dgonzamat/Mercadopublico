from comp import *
import math
G=np.asarray(Image.open(C+'china.png').convert('L'),float)/255;h,w=G.shape;y,x=np.mgrid[0:h,0:w];X,Y=600,235
r=math.radians(-14) if 'math' in globals() else -.244
u=(x-X)*np.cos(r)+(y-Y)*np.sin(r);v=(-(x-X)*np.sin(r)+(y-Y)*np.cos(r))/.52;d=np.hypot(u,v)+1e-3;a=np.arctan2(v,u)
S=np.zeros_like(G);n=nubes(h,w,3,(60,24,9))                 # banda que se abre: r = 26·e^(.155·θ)
for k in range(-1,4):
    t=a+2*np.pi*k;R=30*np.exp(.150*t);an=4+.115*R;S=np.maximum(S,np.exp(-((d-R)/an)**2)*(t>-.6)*np.clip((17.2-t)/4,0,1)*np.clip(1.08-R/420,0,1)**.6)
S=nd.gaussian_filter(S,1.6)*(.72+.5*n);sky=np.asarray(Image.open(C+'china.png').convert('L'),float)<999
hor=nd.gaussian_filter((y<470).astype(float),12);G=G+(1-G)*np.clip(S*.95,0,1)*hor
E=np.random.default_rng(2)
for _ in range(60):
    a_,b_=E.uniform(0,w),E.uniform(0,380);
    if np.hypot(a_-X,b_-Y)>90:G=np.maximum(G,np.exp(-((x-a_)**2+(y-b_)**2)/3.)*E.uniform(.4,.9)) if abs(a_-X)<560 else G
guarda(brillo(G,X,Y,15,1.,2.4),'china2')
