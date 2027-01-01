"""Mauricio: tienda de chapa de Treize Cantons (carrotmadman6, CC BY 2.0) de noche + salto + ronda; touni.py tre.jpg figs salida.png"""
import sys,numpy as np
from PIL import Image
from scipy import ndimage as N
K=3;im=Image.open(sys.argv[1]).convert('RGB').resize((960*K,720*K),3);c=np.asarray(im,float)/255;R=c[...,0];L=c@[.3,.59,.11];UP=130
y0=np.arange(720*K)[:,None]/K;x0=np.arange(960*K)[None]/K
# cielo: desde arriba, azul o nube, sin pasar del tejado
cz=(np.minimum(c[...,2],c[...,1])>.40)&(c[...,2]>=c[...,0]-.03);techo=np.interp(x0[0],[0,160,255,370,740,742,812,908,945,960],[300,300,296,188,92,92,200,189,250,240]);cz&=y0<techo-1.0
cz=N.binary_closing(cz,iterations=3)&(y0<techo-1);cz|=(y0<techo-1)&(x0>745)&(x0<806)|(y0<85)|(y0<techo-1)&(x0>355)&(x0<385);s=N.gaussian_filter(cz.astype(float),1.3)
for x1,y1,x2,y2 in((706,203,734,234),(368,296,402,326)):   # letreros
    L[y1*K:y2*K,x1*K:x2*K]=np.median(L[y1*K:y2*K,(x2+2)*K:(x2+9)*K]) if x1>700 else .08
# segunda casa: tejado de chapa de frente, con la chapa real del primero; apoya en la pared que ya está en la foto
import cv2
q=lambda P:np.float32([(a*K,b*K) for a,b in P]);T2=cv2.warpPerspective(L.astype('float32'),cv2.getPerspectiveTransform(q([(395,188),(728,102),(596,256),(275,290)]),q([(780,198),(985,187),(985,284),(838,288)])),(960*K,720*K))
m2=np.zeros(L.shape,'uint8');cv2.fillPoly(m2,[q([(790,197),(985,187),(985,284),(856,288),(742,92)]).astype('int32')],1);m2=(m2>0)&(y0>198-(x0-780)*.0537)
borde=742+(y0-92)*(858-742)/(286-92);m2&=x0>borde+1.5
u=(x0+(284-y0)*.38)/5.2;T2=np.clip(T2/np.median(T2[m2]),.5,1.6)*.30*(1+.38*np.sin(2*np.pi*u))
cab=198-(x0-780)*.0537;T2=np.where(y0<cab+3.5,.85,T2);ale=287-(x0-838)*.02;T2=np.where(y0>ale-3,.75,T2)
L=np.where(m2,T2,L);som=(y0>ale)&(y0<ale+16)&(x0>860);L=np.where(som&~m2,L*.35,L);s=np.where(N.binary_dilation(m2,iterations=2),0,s);cz&=~m2
nube=N.gaussian_filter(R,5);nube=np.where(cz,nube,np.nan);nube=np.where(np.isnan(nube),.5,nube)
cielo=.10+.20*np.clip((nube-.25)/.75,0,1)**1.5
pad=lambda a,v=None:np.vstack([a[:UP*K][::-1] if v is None else np.full((UP*K,a.shape[1]),v),a])
arr=cielo[:82*K][::-1];arr=np.asarray(Image.fromarray((arr*255).astype('uint8')).resize((960*K,UP*K),3),float)/255;cielo=np.vstack([arr,cielo]);L=pad(L);s=pad(s,1.);H,W=L.shape;y,x=np.mgrid[0:H,0:W]/K;y-=UP
cielo=N.gaussian_filter(cielo,2)+.50*np.exp(-((x-812)/150)**2-((y-70)/120)**2)           # luna velada detras del salto
luz=.20+.10*np.exp(-((x-470)/260)**2-((y-560)/90)**2)
luz=luz+.80*np.exp(-((x-742)/95)**2-((y-225)/115)**2)+.30*np.exp(-((x-560)/120)**2-((y-400)/130)**2)     # charcos de linterna
teja=(y<268)&(x>262)&(x<745);luz+=.20*N.gaussian_filter(teja.astype(float),4)
luz+=.22*np.exp(-((x-905)/60)**2-((y-330)/75)**2);M=(L**1.15*luz+.015)*(1-s)+cielo*s
haz=np.zeros_like(M)
def rayo(x1,y1,x2,y2,a,f):
    global haz
    dx,dy=x2-x1,y2-y1;n=(dx*dx+dy*dy)**.5;u=((x-x1)*dx+(y-y1)*dy)/n;v=abs((x-x1)*dy-(y-y1)*dx)/n;an=1.5+u*a
    haz=np.maximum(haz,f*np.clip((an-v)/(an*.35),0,1)*(u>0)*np.exp(-u/(n*1.6)))
FI=[('ron3',338,578,1.5),('ron0',468,586,1.7),('ron1',402,622,1.5),('ron2',572,628,1.7)];PX=.335
def pon(Mi,n,cx,pie,k,al):
    f=Image.open(f'{sys.argv[2]}/{n}.png').convert('RGBA');f=f.resize((round(f.width*al),round(f.height*al)),3);b=np.asarray(f,float)/255;q=f.getchannel('A').getbbox()
    px=round(cx*K-f.width/2);py=round((pie+UP)*K-q[3]);h=min(f.height,H-py);w=min(f.width,W-px);A=b[:h,:w,3];Mi[py:py+h,px:px+w]=Mi[py:py+h,px:px+w]*(1-A)+np.clip((b[:h,:w,:3]@[.3,.59,.11])*k,0,1)*A
    return q,px,py
def alto(pie):return (pie-372)*1.02*K/(1.75*409)
# linternas: la mano derecha levantada queda a +.42 m, y a 1.95 m del suelo
for n,cx,pie,k in FI:
    if n in('ron0','ron2'):
        e=alto(pie)*409/K;rayo(cx+.43*e,pie-1.98*e,838,60,.10,.55)
M=1-(1-M)*(1-haz)
pon(M,'salto',832,160,1.7,118*1.62*K/(1.75*435))
M*=1-.75*np.exp(-((x-835)/13)**2-((y-113)/9)**2)      # cadera en sombra
for n,cx,pie,k in FI:pon(M,n,cx,pie,k,alto(pie))
for n,cx,pie,k in FI:
    if n in('ron0','ron2'):
        e=alto(pie)*409/K;d=((x-cx-.43*e)**2+(y-pie+1.98*e)**2);M=np.maximum(M,np.exp(-d/22));M+=.25*np.exp(-d/400)
a,b,c_,d=250*K,958*K,0,(UP+622)*K;Image.fromarray((np.clip(M,0,1)[c_:d,a:b]*255).astype('uint8')).save(sys.argv[3])
