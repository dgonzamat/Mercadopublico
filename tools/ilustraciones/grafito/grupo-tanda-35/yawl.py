"""Velero de la foto de Queensland (dominio público) iluminado desde abajo: yq.jpg + figuras -> barco.png (RGBA, 2x)."""
import numpy as np,cv2,sys
from PIL import Image,ImageDraw
from scipy import ndimage as N
foto,figs,out=sys.argv[1:4]
a=np.asarray(Image.open(foto).convert('L'));H,W=a.shape
q=np.zeros((H,W),'uint8')      # tripulación original fuera
for x0,y0,x1,y1 in((416,648,449,722),(588,684,650,728),(680,642,716,720)):q[y0:y1,x0:x1]=255
a=cv2.inpaint(a,q,5,cv2.INPAINT_TELEA).astype(float)/255
K=2;a=np.asarray(Image.fromarray((a*255).astype('uint8')).resize((W*K,900*K*H//900),3),float)/255
a=np.vstack([a,np.zeros((900*K-a.shape[0],W*K))]);H,W=a.shape
def pol(P,s=1.2):
    i=Image.new('L',(W,H));ImageDraw.Draw(i).polygon([(x*K,y*K) for x,y in P],fill=255);return N.gaussian_filter(np.asarray(i,float)/255,s)
may=[(294,8),(305,50),(324,112),(337,153),(348,215),(361,277),(368,299),(379,360),(389,400),(401,482),(405,491),(430,521),(462,556),(500,595),(547,636),(505,658),(447,679),(440,676),(425,658),(415,630),(400,585),(380,540),(365,505),(345,457),(327,407),(311,360),(300,325),(285,267),(267,205),(258,178),(226,99)]
f1=[(284,277),(299,322),(286,397),(272,502),(256,467),(252,440),(256,417),(260,397),(275,317)]
f2=[(324,399),(315,432),(297,485),(276,560),(277,592),(287,635),(257,659),(253,660),(255,622),(262,570),(272,520),(285,472),(305,427)]
f3=[(330,419),(342,447),(331,535),(347,577),(370,622),(394,659),(315,664),(307,642),(302,585),(304,530),(311,472),(320,437)]
mes=[(651,340),(670,450),(681,520),(700,555),(730,595),(770,630),(802,655),(829,672),(712,696),(700,662),(687,612),(672,550),(662,497),(650,395)]
casco=[(252,674),(335,682),(370,685),(420,686),(525,690),(527,680),(560,679),(589,681),(640,689),(712,698),(787,707),(832,719),(778,717),(768,726),(748,739),(715,749),(690,756),(385,756),(372,750),(345,729),(322,703),(312,686),(255,677)]
V=np.zeros((H,W))
for p in(f1,f2,f3,may,mes):V=np.maximum(V,pol(p))
C=pol(casco);y,x=np.mgrid[0:H,0:W]/K
g0=N.gaussian_filter(a,1.6)
def medio(M):return N.gaussian_filter(g0*M,26)/(N.gaussian_filter(M,26)+1e-3)
M_=(V>.9).astype(float);t=np.clip(.80+(g0-medio(M_))*1.5,.25,1.05)
luz=np.interp(y,[130,330,520,690],[.50,.72,.98,1.12])*np.interp(x,[230,430,830],[.85,1,1])
# sombra del casco cruzando las velas: media luna con los extremos levantados
u=(x-455)/255;c=468-46*u*u+26*u;g=np.clip(1-u*u,0,1)**.5*40
s=1/(1+np.exp((abs(y-c-.25*g)-g)/3.2))*(abs(u)<1)
vela=t*luz*(1-.52*s)
# casco: oscuro arriba, con la luz que sube del agua en los costados
sub=np.clip((y-700)/48,0,1)**1.3
h=np.clip(a*.42,0,.30)*(y<745)+.50*sub*np.clip(1-((x-560)/260)**2,.25,1)
cinta=np.interp(x,[312,352,405,490,555,650,780],[686,701,715,726,729,726,717]);v_=np.clip((y-cinta)/(752-cinta),0,1)
lado=.22+.55*v_**1.6*np.clip(1-((x-570)/300)**2,.3,1);h=np.where(y>cinta,lado,np.minimum(h,.22));h=np.where(abs(y-cinta)<1.1,.5,h)
for q_ in(.33,.66):h=np.where(abs(v_-q_)*(752-cinta)<.5,h*.6,h)
I=vela*V+h*(1-V);A=np.maximum(V,C)
L=Image.new('L',(W,H));d=ImageDraw.Draw(L)   # palos y jarcia iluminados por debajo
for p,w in(([(337,153),(361,277),(401,482),(428,690)],5),([(651,340),(681,520),(704,712)],4),([(226,99),(310,266)],3),([(258,178),(385,440)],3),([(447,679),(547,637)],5),([(712,697),(829,672)],4),
  ([(345,190),(512,430),(672,640)],1),([(372,330),(468,688)],1),([(372,330),(490,689)],1),([(361,277),(253,674)],1),([(401,482),(330,682)],1),([(829,672),(790,707)],1),([(547,637),(620,694)],1)):d.line([(a_*K,b*K) for a_,b in p],fill=255,width=w)
L=N.gaussian_filter(np.asarray(L,float)/255,.7)
pal=.34*luz*(1-.3*s);solo=L*(1-V);I=I*(1-solo)+pal*solo;A=np.maximum(A,solo);I=np.where((L>.3)&(V>.5),I*.55,I)
im=Image.fromarray((np.clip(I,0,1)*255).astype('uint8'));al=Image.fromarray((np.clip(A,0,1)*255).astype('uint8'))
E=float(sys.argv[4]) if len(sys.argv)>4 else 90     # px por metro de las figuras (a 1x)
for n,cx,asiento,k in(('mar0',614,722,1.25),('mar1',666,724,1.5)):
    f=Image.open(f'{figs}/{n}.png').convert('RGBA');e=E*K/362;f=f.resize((round(800*e),round(800*e)),3)
    b=np.asarray(f,float)/255;lum=np.clip((b[...,:3]@[.3,.59,.11])*k,0,1);z0=400*e+.95*E*K;ys=round(asiento*K-(z0-.45*E*K));xs=round(cx*K-400*e)
    yy=np.arange(b.shape[0])[:,None]+ys;m=b[...,3]*(yy<((692+(n=='mar1')*5)*K));M=Image.fromarray((m*255).astype('uint8'))   # la borda los corta
    im.paste(Image.fromarray((lum*255).astype('uint8')),(xs,ys),M);al.paste(255,(xs,ys),M)
Image.merge('RGBA',(im,im,im,al)).save(out)
