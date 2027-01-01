from ut import *
H,W=800,1200
F=foto('r1');k=1.25;h0=F.shape[0]                                 # 960 -> 1200: escala 1,25
F[490:680,1095:1200]=F[490:680,990:1095][:,::-1]                     # torre de antena y casas, a la derecha: se cubren con la orilla vecina
A=np.zeros((H,W));A[:565]=F[230:795];A[565:]=F[780:795].mean(0)
Y,X=malla(A)
# cielo de la temporada de lluvias
c=nd.zoom(ruido(H,W//3+2,110,4,5),(1,3),order=1)[:H,:W];cie=(Y<352)*(nd.gaussian_filter(A,.8)>.60);cie=nd.gaussian_filter(cie.astype(float),1)
nub=.50+.11*c-.05*np.exp(-((Y-130)/90)**2)+.22*np.exp(-((Y-335)/55)**2);A=A*(1-cie)+np.clip(nub,.2,.9)*cie
tie=(1-cie)*(Y<405);A=np.where(tie>.5,A*.92,A)
ag=np.clip((Y-398)/10,0,1);A=A*(1-.45*ag)+(.40+.05*nd.zoom(ruido(H,W//8+2,8,3,3),(1,8),order=1)[:H,:W])*.62*ag+.0
# piragua y su reflejo
g,a=capa('canoa');yl=505
rf,ra=np.roll(g[::-1],2*yl-H-14,0),np.roll(a[::-1],2*yl-H-14,0);ra=nd.gaussian_filter(ra,(5,2))*(Y>yl-12)*np.clip((590-Y)/70,0,1)*.5
A=A*(1-ra)+.16*ra;A=pon(A,np.clip(np.where(g>.5,g*1.02,g*.62),0,1),a)
# orilla y cocodrilo del Nilo, de la otra foto
i=Image.open(R+'bases/c4.jpg').convert('L');q=Image.new('L',(960*3,639*3),0);d=ImageDraw.Draw(q)
P=[(0,222),(120,216),(246,212),(236,198),(200,165),(130,126),(78,106),(74,96),(100,78),(180,77),(245,69),(300,79),(420,87),(470,87),(520,67),(600,51),(690,46),(800,57),(880,73),(960,103),(1060,133),(1180,152),(1290,155),(1400,170),(1530,174),(1640,198),(1720,228),(1800,262),(1860,270)]
P=[(340*3+x,365*3+y) for x,y in P];d.polygon([(0,365*3+232)]+P+[(960*3,365*3+272),(960*3,639*3),(0,639*3)],255)
s=1.42;n=(round(960*s),round(639*s));C=np.asarray(i.resize(n,Image.LANCZOS),float)/255;M=np.asarray(q.resize(n,Image.LANCZOS),float)/255
yy,xx=np.mgrid[0:n[1],0:n[0]];rag=(365+74)*s+5*ruido(n[1],n[0],9,2)[40][None]   # borde irregular del pasto
M=M*np.where((xx<425*s)&(yy<rag),((xx/s>340+20)&(yy/s<365+74)).astype(float),1);M=nd.gaussian_filter(M,.8)
x0=round(222*s);C=C[:,x0:];M=M[:,x0:];f=W-C.shape[1]
if f>0:C=np.hstack([C[:,:-12],C[:,8:f+20]]);M=np.hstack([M[:,:-12],np.where(np.arange(M.shape[0])[:,None]>(365+91)*s,1.,0.)*np.ones((1,f+12))])
e=C.shape[1]-(f+12);v=90;w_=np.linspace(0,1,v)[None]*(np.arange(C.shape[0])[:,None]>(365+93)*s)   # funde la junta del agua y del pasto
C[:,e-v:e]=C[:,e-v:e]*(1-w_)+C[:,8:8+v]*w_
C[:,e:]=C[:,8+v:8+v+f+12];M[:,e-25:]=np.maximum(M[:,e-25:],0)
C,M=C[:,:W],M[:,:W];C=np.clip((C-.08)*1.12,0,1);yc,xc=np.mgrid[0:C.shape[0],0:W]
C=np.where(yc>480*s,.30+.42*C,C)
A=pon(A,C,M,0,round(530-382*s));guarda(A[95:],'cacheu')
