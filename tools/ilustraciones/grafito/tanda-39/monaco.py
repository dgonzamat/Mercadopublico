import sys;sys.path.insert(0,'/tmp/ref/bl')
from objetos import *
a=Image.open('b/m3.jpg').convert('L').crop((20,16,944,655));W=1920;a=np.asarray(a.resize((W,round(W*a.height/a.width)),3),float)/255;c=150
G=np.concatenate([nd.gaussian_filter(a[6:6+c][::-1],30),a]);G[c-50:c+50]=nd.gaussian_filter(G[:c+160],14)[c-50:c+50];Y,X=np.mgrid[:G.shape[0],:W].astype(float)
L=nd.gaussian_filter(G,2);G=G*(.34+.36*np.clip((Y-60)/480,0,1))
x0,y0,x1,y1=420,212,1180,262  # estela casi horizontal
t=np.clip((X-x0)/(x1-x0),0,1);yc=y0+(y1-y0)*t;w=3+15*t;e=np.exp(-((Y-yc)/w)**2)*t**1.3*(X<x1);G=G+(1-G)*np.clip(1.1*e,0,1)
d=np.hypot(X-x1,Y-y1);G=G+(1-G)*.7*np.exp(-(d/46)**1.2);G=np.where(d<24,1,G)
Image.fromarray((G.clip(0,1)*255).astype('uint8')).save('monaco.png')
