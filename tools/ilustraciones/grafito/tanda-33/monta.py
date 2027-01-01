"""Pega las figuras sobre las fotos libres y deja el tono listo para lapiz.py."""
import sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
F='/tmp/ref/foto/';W,H=1200,800
def foto(n,crop,w=W,h=H):
    a=Image.open(F+n+'.jpg').convert('L');x,y=a.size;return a.crop((int(crop[0]*x),int(crop[1]*y),int(crop[2]*x),int(crop[3]*y))).resize((w,h),Image.LANCZOS)
def capa(n):
    import os
    a=Image.open(n+'.png' if os.path.exists(n+'.png') else 'p_'+n+'.png').convert('RGBA').resize((W,H),Image.LANCZOS);z=np.asarray(a,float)/255;return z[...,:3]@[.3,.59,.11],z[...,3]
A=lambda i:np.asarray(i,float)/255
def sal(R,n):Image.fromarray((np.clip(R,0,1)*255).astype('uint8')).save('c_'+n+'.png')
def sobre(B,n,k=1):g,al=capa(n);return B*(1-al)+g*k*al
def halo(R,x,y,s,e):yy,xx=np.mgrid[0:H,0:W];return R+e*np.exp(-((xx-x)**2+(yy-y)**2)/(2*s*s))
def tobago():sal(sobre(A(foto('windward',(.33,.30,1,.896)))*.9+.05,'tobago'),'tobago')
def soumankoi():
    B=foto('mandiana',(0,.10,1,.989));sal(sobre(A(B)*.92+.06,'soumankoi'),'soumankoi')
def kudah():B=A(foto('dhaalu',(0,.39,1,.89)));y=np.arange(H)[:,None]/H;B=np.where(y<.53,B*.62+.06,B*.9);sal(sobre(B,'kudah',.97),'kudah')
def kwaj():
    a=Image.open(F+'pk1.jpg').convert('L');z=np.asarray(a);h,w=z.shape
    T=[(18,645,372,463),(155,645,447,476),(308,645,556,476),(490,645,690,470),(604,645,770,466),(691,645,828,468),(790,645,940,395),(883,645,960,458)];m=np.zeros_like(z)
    for x0,y0,x1,y1 in T:cv2.line(m,(x0-6,y0+2),(x1,y1),255,11)
    for l in((595,445,700,375),(700,462,762,405),(783,450,850,383),(822,470,888,390)):cv2.line(m,l[:2],l[2:],255,20)
    for x,y in((370,464),(445,477),(552,478),(766,467),(826,469),(893,470),(955,466)):cv2.circle(m,(x,y),22,255,-1)
    z=cv2.inpaint(z,m,7,cv2.INPAINT_TELEA);b=Image.fromarray(z).crop((0,87,960,727)).resize((W,H),Image.LANCZOS);R=A(b)*.80
    # punta del misil que cae; estela hacia arriba a la izquierda no: viene de arriba a la derecha
    o=Image.new('L',(W*2,H*2));d=ImageDraw.Draw(o);p=(520,395);q=(700,-40)
    for i in range(160):
        t=i/160;x=p[0]+(q[0]-p[0])*t;y=p[1]+(q[1]-p[1])*t;r=9*(1-t)**.7+1.4;v=int(255*(1-t)**.9);d.ellipse((2*x-r,2*y-r,2*x+r,2*y+r),fill=v)
    rn=np.random.default_rng(3)
    for k in range(15):                         # restos del tanque
        t=rn.uniform(.10,.42);x=p[0]+(q[0]-p[0])*t+rn.uniform(-90,26);y=p[1]+(q[1]-p[1])*t+rn.uniform(-25,30);l=rn.uniform(10,38);v=int(rn.uniform(110,220));dx,dy=(q[0]-p[0])/471,(q[1]-p[1])/471;d.line((2*x,2*y,2*(x+dx*l),2*(y+dy*l)),fill=v,width=int(rn.integers(3,7)))
    t_=A(o.resize((W,H),Image.LANCZOS));R=R+t_*.95+A(o.resize((W,H)).filter(ImageFilter.GaussianBlur(9)))*.5;R=halo(R,p[0],p[1],13,.8)
    # objeto en forma de plato invertido, arriba y a la derecha
    o=Image.new('L',(W*2,H*2));d=ImageDraw.Draw(o);x,y=735*2,255*2
    d.pieslice((x-74,y-62,x+74,y+62),180,360,fill=190);d.ellipse((x-150,y-20,x+150,y+24),fill=150);d.ellipse((x-150,y-2,x+150,y+26),fill=70)
    o=o.rotate(-10,center=(x,y)).filter(ImageFilter.GaussianBlur(7));s=A(o.resize((W,H),Image.LANCZOS));R=R+s*.62
    sal(sobre(R,'kwaj',.72),'kwaj')
def hewaheta():
    B=foto('te',(0,.20,1,.90),W,576+24);b=np.zeros((H,W));b[:600]=A(B);b=np.clip(.07+.30*(b-.15),.02,.5)
    yy,xx=np.mgrid[0:H,0:W];R=b
    ox,oy=735,170;R=R*.8+.14*np.exp(-(((xx-ox)/200)**2+((yy-oy)/130)**2))
    R=sobre(R,'hewaheta',1.5)
    K=3;o=Image.new('L',(W*K,H*K));al=Image.new('L',(W*K,H*K));d=ImageDraw.Draw(o);e=ImageDraw.Draw(al);S=lambda x,y:((ox+x)*K,(oy+y)*K)
    w=[S(-20,-62),S(-178,42),S(-150,52),S(150,52),S(178,42),S(20,-62)]
    d.polygon(w,fill=120);e.polygon(w,fill=255)
    for s in(-1,1):
        d.line([S(s*20,-62),S(s*178,42)],fill=205,width=8)
        for k in(70,92,118,140):x0=s*k;d.rectangle((*S(min(x0,x0+s*12),44),*S(max(x0,x0+s*12),58)),fill=90);e.rectangle((*S(min(x0,x0+s*12),44),*S(max(x0,x0+s*12),58)),fill=255)
    d.ellipse((*S(-66,-66),*S(66,62)),fill=255);e.ellipse((*S(-66,-66),*S(66,62)),fill=255)
    L=60;d.ellipse((*S(-65,-65),*S(65,61)),outline=40,width=18);d.line([S(0,-62),S(0,58)],fill=40,width=30);d.line([S(0,-8),S(-45,40)],fill=40,width=27);d.line([S(0,-8),S(45,40)],fill=40,width=27)
    o=A(o.rotate(6,center=S(0,0)).resize((W,H),Image.LANCZOS));al=A(al.rotate(6,center=S(0,0)).resize((W,H),Image.LANCZOS));R=R*(1-al)+o*al
    for s_,e_ in((50,.25),):R=halo(R,ox,oy,s_,e_)
    for x in(-34,0,34):R=halo(R,ox+x,oy+78-x*.1,5,1.2);R=halo(R,ox+x,oy+78,10,.25)
    # camioneta Morris, recortada de la foto
    a=Image.open(F+'morris.jpg').convert('L');P=[(125,118),(160,92),(280,55),(430,28),(620,14),(790,28),(835,60),(862,140),(905,133),(932,160),(932,225),(922,285),(895,335),(862,345),(745,462),(700,480),(688,560),(650,615),(610,628),(585,600),(462,640),(455,665),(370,712),(320,700),(272,650),(268,690),(240,692),(222,640),(140,585),(75,560),(42,500),(60,470),(62,410),(22,385),(18,355),(40,312),(85,290)]
    m=Image.new('L',a.size);ImageDraw.Draw(m).polygon(P,fill=255);m=m.filter(ImageFilter.GaussianBlur(1.2));g=ImageDraw.Draw(a);g.polygon([(125,457),(200,490),(210,567),(145,530)],fill=60);g.rectangle((480,225,530,280),fill=45);g.polygon([(650,198),(697,186),(698,212),(655,224)],fill=45)
    n=(365,279);a=a.resize(n,Image.LANCZOS).rotate(-7,expand=True,resample=3);m=m.resize(n,Image.LANCZOS).rotate(-7,expand=True,resample=3);X,Y=40,505
    c=np.zeros((H,W));mm=np.zeros((H,W));hh=min(H-Y,a.height);c[Y:Y+hh,X:X+a.width]=A(a)[:hh];mm[Y:Y+hh,X:X+a.width]=A(m)[:hh]
    sh=A(Image.fromarray((mm*255).astype('uint8')).filter(ImageFilter.GaussianBlur(16)));R=R*(1-.6*np.roll(sh,18,0)*(yy>640));R=R*(1-mm)+(.04+.62*c)*mm
    sal(R,'hewaheta')
def beira():
    rn=np.random.default_rng(5);b=cv2.GaussianBlur(cv2.resize(rn.random((14,10)),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),22);R=.50+.14*(b-.5);yy,xx=np.mgrid[0:H,0:W];R=R+.25*np.clip((xx/W),0,1)*np.exp(-((yy-470)/90)**2)
    R=np.where(yy>468,.10+.05*(yy-468)/60,R);R=np.clip(R*.72,0,1)
    K=3;o=Image.new('L',(W*K,H*K));d=ImageDraw.Draw(o);ox,oy=455,292
    for i,(w,h_,dy,v) in enumerate(((84,14,-22,78),(98,16,-1,92),(90,14,20,74))):d.rounded_rectangle(((ox-w)*K,(oy+dy-h_)*K,(ox+w)*K,(oy+dy+h_)*K),h_*K,fill=v);d.line(((ox-w+14)*K,(oy+dy+h_)*K,(ox+w-14)*K,(oy+dy+h_)*K),fill=12,width=11)
    o=o.rotate(5,center=(ox*K,oy*K)).filter(ImageFilter.GaussianBlur(3)).resize((W,H),Image.LANCZOS);s=A(o);gl=A(o.filter(ImageFilter.GaussianBlur(40)));R=R*.85+.10*gl;al=np.clip(s*9,0,1);R=R*(1-al)+s*al
    for x,y in((-58,18),(58,10),(0,-22)):R=halo(R,ox+x,oy+y,8,1);R=halo(R,ox+x,oy+y,17,.25)
    sal(sobre(R,'beira',1.25),'beira')
for s in sys.argv[1:]:globals()[s]()
