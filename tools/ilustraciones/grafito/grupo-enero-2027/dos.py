import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
B='/tmp/w/b3/';O='/tmp/ref/bl/'
def L(f,box=None):
    m=Image.open(f).convert('L');return np.asarray(m.crop(box) if box else m,float)/255
def S(a,f):Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(O+f)
rng=np.random.default_rng(4)
# West Midlands: el helicoptero real a contraluz, de noche, con dos luces a su altura
g=L(B+'h2.jpg');H,W=g.shape;print(g.shape)
hz=int(H*.625)
bg=nd.gaussian_filter(nd.grey_closing(g,size=(61,61)),12)
m=(g<bg*.62);m[hz:]=(g<.16)[hz:] if False else False
lb,n=nd.label(nd.binary_closing(m,iterations=1));sz=nd.sum(m,lb,range(1,n+1));k=int(np.argmax(sz))+1
m=(lb==k)|(m&(np.arange(H)[:,None]<hz*.72)&(nd.distance_transform_edt(lb!=k)<60));S(m.astype(float),'dbg.png')
w,h=1200,800;y,x=np.mgrid[0:h,0:w]
c=.30+.25*(y/h)**2+.05*nd.gaussian_filter(rng.standard_normal((h,w)),40)*40
# luces de la ciudad abajo
pts=np.zeros((h,w))
for i in range(150):
    d=rng.random()**2.6;xx=int(np.clip(rng.normal(.55,.25),0,.999)*w);yy=int(h*(.802+.07*d));pts[yy,xx]+=.35+.5*rng.random()
c=np.where(y>h*.795,.20,c);c=nd.gaussian_filter(c,3)+nd.gaussian_filter(pts,1.5)*9
ys,xs=np.where(m);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();print(x0,x1,y0,y1)
s=560/(x1-x0);al=nd.zoom(m[y0:y1+1,x0:x1+1].astype(float),s,order=1);tx=nd.zoom(g[y0:y1+1,x0:x1+1],s,order=1)
X,Y=430,300;hh,ww=al.shape;al=nd.gaussian_filter(np.clip(al,0,1),.8);c[Y:Y+hh,X:X+ww]=c[Y:Y+hh,X:X+ww]*(1-al)+np.clip(tx*.9,0,.5)*al
from PIL import ImageDraw
sk=Image.new('L',(w*2,h*2));D=ImageDraw.Draw(sk);b=Y+hh-3
def ln(a,b_,g=7):D.line([2*a[0],2*a[1],2*b_[0],2*b_[1]],255,g)
for q in(.66,.82):ln((X+ww*q,b),(X+ww*q-3,b+21))
ln((X+ww*.57,b+22),(X+ww*.90,b+22),9);ln((X+ww*.90,b+22),(X+ww*.93,b+15),9)
k=np.asarray(sk.resize((w,h)),float)/255;c=c*(1-k)+.06*k
for px,py,r in((180,395,1),(300,350,.8)):
    R=np.hypot(x-px,y-py);c=np.maximum(c,np.clip(1.5*np.exp(-(R/(13*r))**2)+.55*np.exp(-(R/(48*r))**2),0,1))
S(c,'c_wmid.png')
# Canarias: la corbeta ve el halo sobre Fuerteventura
g=L(B+'su3.jpg');g=nd.zoom(g,1200/g.shape[1],order=1);H,W=g.shape;print(H,W)
pad=300;c=np.full((H+pad,W),.2);y,x=np.mgrid[0:H+pad,0:W]
sky=L(B+'su3.jpg');
mt=g.copy();top=np.array([np.argmax(nd.gaussian_filter1d(g[:,i],2)<.47) for i in range(W)]);top=nd.median_filter(top,31);print(top.min(),top.max(),g[5].mean())
c[pad:]=g*.42
sk=.17+.10*(y/(H+pad))
land=np.zeros_like(c,bool)
for i in range(W):land[pad+top[i]:,i]=True
cx,cy=640,pad+top[640]+10
R=np.hypot(x-cx,y-cy)
halo=.42*np.clip((300-R)/300,0,1)**.25*(R<300)*(.55+.45*R/300)+.25*np.exp(-((R-297)/5)**2)
nu=np.exp(-(np.hypot((x-cx)/70,(y-(cy-70))/26))**2)*.35
th=np.linspace(0,5*np.pi,900);sp=np.zeros_like(c)
for t in th:
    yy=cy-95-t*13;xx=cx+np.sin(t)*(10+t*2.2);sp[int(yy),int(xx)]+=1
sp=nd.gaussian_filter(sp,3.0);sp=sp/sp.max()*.8
xe,ye=cx,cy-95-5*np.pi*13;Q=np.hypot(x-xe,y-ye);foc=1.4*np.exp(-(Q/12)**2)+.4*np.exp(-(Q/40)**2)
st=np.zeros_like(c);
for i in range(130):st[int(rng.random()*(pad+120)),int(rng.random()*W)]=rng.random()
st=nd.gaussian_filter(st,1.0)*6
S0=np.clip(sk+halo+nu+sp+foc+st*(R>300),0,1)
c=np.where(land,c,S0)
# reflejo en el mar
sea=pad+int(H*.685);k=np.exp(-((x-cx)/170)**2)*np.clip((y-sea)/20,0,1);c=c+k*.45*(c>.05)*(.4+nd.gaussian_filter(rng.standard_normal(c.shape),(1,9))*6).clip(0,1.3)
S(c,'c_can.png')
