import os
# objeto de Emilcin (caja blanca, 4 postes) sobre la foto real del claro
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
b=Image.open(os.environ.get('BASES','bases')+'/emilcin.jpg').convert('RGB').resize((1920,1278),Image.LANCZOS)
W,H=b.size;S=2
f=1500;cx,cy=560,830   # horizonte aprox.
a=np.radians(-24);ca,sa=np.cos(a),np.sin(a)
def P(x,y,z):          # metros, y hacia arriba desde el suelo
    X=ca*x+sa*z-1.0;Z=-sa*x+ca*z+25
    return((cx+f*X/Z)*S,(cy-f*(y-1.6)/Z)*S)
L,D,y0,y1=4.9,1.9,2.7,7.0
im=Image.new('RGBA',(W*S,H*S),(0,0,0,0));d=ImageDraw.Draw(im)
def q(p,c):
    c=int(np.clip(c,0,255));d.polygon([P(*v) for v in p],fill=(c,c,c,255))
def tubo(x,z,ya,yb,r,c0):
    for i in range(13):
        t=-1+2*(i+.5)/13;r2=r*f/25*S;c=int(c0*(1-.6*abs(t+.35)));A=P(x,ya,z);B=P(x,yb,z)
        d.polygon([(A[0]+r2*(t-.1),A[1]),(A[0]+r2*(t+.1),A[1]),(B[0]+r2*(t+.1),B[1]),(B[0]+r2*(t-.1),B[1])],fill=(c,c,c,255))
for x in(-L+.5,L-.5):tubo(x,D-.5,0,y0+.3,.12,120)
# cuerpo: perfil de cantos redondos extruido a lo largo
R=.95;pf=[]
for (cy_,cz,a0) in((y1-R,D-R,0),(y1-R,-D+R,90),(y0+R,-D+R,180),(y0+R,D-R,270)):
    for k in range(16):
        t=np.radians(a0+90*k/15);pf.append((cy_+R*np.cos(t-0) if 0 else cy_+R*np.sin(np.radians(90-0))*0+R*np.cos(np.radians(a0-0+90*k/15)), cz+R*-np.sin(np.radians(a0+90*k/15-0)) if 0 else cz+0))
def rr():
    o=[]
    for cy_,cz,a0 in((y0+R,-D+R,180),(y1-R,-D+R,90),(y1-R,D-R,0),(y0+R,D-R,-90)):
        for k in range(17):
            t=np.radians(a0-90*k/16);o.append((cy_+R*np.sin(t),cz+R*np.cos(t),np.sin(t),np.cos(t)))
    return o
o=[]
for cy_,cz,a0,a1 in((y0+R,-D+R,270,180),(y1-R,-D+R,180,90),(y1-R,D-R,90,0),(y0+R,D-R,0,-90)):
    for k in range(17):
        t=np.radians(a0+(a1-a0)*k/16);o.append((cy_+R*np.sin(t),cz+R*np.cos(t),np.sin(t),np.cos(t)))
o.append(o[0])
cam=(1.6,-25)
fac=[]
for A,B in zip(o,o[1:]):
    ny,nz=(A[2]+B[2])/2,(A[3]+B[3])/2
    if ny*(cam[0]-A[0])+nz*(cam[1]-A[1])<=0:continue
    for m in range(1 if abs(A[0]-B[0])<1 else 24):
        M=1 if abs(A[0]-B[0])<1 else 24
        u,v=m/M,(m+1)/M;ya,yb=A[0]+(B[0]-A[0])*u,A[0]+(B[0]-A[0])*v;za,zb=A[1]+(B[1]-A[1])*u,A[1]+(B[1]-A[1])*v
        for h in range(20):
            xa,xb=-L+2*L*h/20,-L+2*L*(h+1)/20
            c=128+82*ny*(1 if ny<.8 else .55)-46*min(0,nz)-34*(1-(ya-y0)/(y1-y0))+10*(h/20)-(8 if abs(h%5)==0 and 0 else 0)
            q([(xa,ya,za),(xb,ya,za),(xb,yb,zb),(xa,yb,zb)],c)
capa=[(-L,p[0],p[1]) for p in o]
for g in range(12):
    k=1-g/12*.12;q([(-L,(p[0]-(y0+y1)/2)*k+(y0+y1)/2,p[1]*k) for p in o],96+2*g)
z=-D-.01;q([(1.5,y0+1.0,z),(2.8,y0+1.0,z),(2.8,y0+3.2,z),(1.5,y0+3.2,z)],34)
q([(2.62,y0+1.0,z),(2.8,y0+1.0,z),(2.8,y0+3.2,z),(2.62,y0+3.2,z)],105)
for x in(-L+.5,L-.5):tubo(x,-D+.5,0,y0+.12,.12,200)
im=im.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8))
b.paste(b.crop((640,400,700,520)),(530,400)) ; B=np.asarray(b,float);O=np.asarray(im,float);al=O[...,3:]/255
# la vegetación cercana tapa el pie de los postes
yy=np.arange(H)[:,None,None];al=al*np.clip((905-yy)/90,0,1)
# sombra suave bajo el objeto
sh=Image.new('L',(W,H),0);ImageDraw.Draw(sh).ellipse([P(-L,0,0)[0]/S,850,P(L,0,0)[0]/S,985],fill=120)
sh=np.asarray(sh.filter(ImageFilter.GaussianBlur(26)),float)[...,None]/255
out=(B*(1-sh))*(1-al)+O[...,:3]*al
Image.fromarray(out.clip(0,255).astype('uint8')).save('emilcin-comp.png')
