import sys;sys.path.insert(0,'/tmp/ref/bl')
from objetos import *
a=Image.open('b/s4.jpg').convert('L');print(a.size);W=1920;k=W/a.width;f=a.height/960
a=a.crop((0,round(118*f),a.width,round(872*f)));a=np.asarray(a.resize((W,round(W*a.height/a.width)),3),float)/255;c=360;q=W/720
G=np.concatenate([np.full((c,W),.9),a]);H=len(G);Y,X=np.mgrid[:H,:W].astype(float)
m=np.clip((c+50-Y)/40,0,1);G=G*(1-m)+.70*m
F='/tmp/ref/bl/figuras/'
S=lambda x,y:(x*q,(y-118)*q+c)
for x,y,f_,g in sorted([(262,640,'t0',0),(300,655,'t1',0),(345,628,'t3',1),(385,660,'t2',0),(430,640,'t3',0),(470,668,'t0',1),(250,705,'t2',1),(300,720,'t3',0),(350,700,'t1',1),(400,725,'t0',0),(445,712,'t3',1),(215,765,'t3',0),(285,780,'t0',1),(360,770,'t2',0),(425,785,'t3',0),(330,590,'t3',0),(400,595,'t0',1)],key=lambda p:p[1]):
    X0,Y0=S(x,y);figura(G,F+f_+'.png',X0,Y0,92+(y-590)*.20,g,.45 if f_!='t3' else .7,1)
for x,y,s in((700,262,13),(830,190,11),(930,290,14),(1060,200,11),(1150,262,12),(600,292,10),(1290,225,12)):
    d=np.hypot(X-x,Y-y);G=G*(1-.5*np.exp(-np.clip(d-s,0,None)/13));k=np.clip(s-d+.5,0,1);G=G*(1-k)+k
Image.fromarray((G.clip(0,1)*255).astype('uint8')).save('marino.png')
