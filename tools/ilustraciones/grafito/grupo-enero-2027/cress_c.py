from pega import *
f=np.asarray(Image.open('/tmp/w/b2/poat.jpg').convert('L'),float)/255;h,w=f.shape
def bl(m,s):return np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(s)),float)/255
m=np.zeros_like(f);m[int(.545*h):int(.64*h),int(.13*w):int(.86*w)]=1;m=bl(m,6);g=np.roll(f,-int(.09*h),0);f=f*(1-m)+g*m
im=Image.fromarray((f*255).astype('uint8')).crop((0,0,w,int(.97*h))).resize((1200,int(1200*.97*h/w)),Image.LANCZOS);f=np.asarray(im,float)/255;H,W=f.shape
y,x=np.mgrid[0:H,0:W];y=y/H;x=x/W
up=np.clip((.56-y)/.06,0,1);f=f*(1-up)+(.50+.35*(f-f[:int(.5*H)].mean()))*up                     # colinas lejanas mas claras
r=np.random.default_rng(2);ray=np.asarray(Image.fromarray((r.random((6,W))*255).astype('uint8')).resize((W,H)),float)/255
ray=np.stack([np.roll(ray[j],-int(j*.28)) for j in range(H)]);ray=(ray-ray.min())/(np.ptp(ray))
c=np.clip((x-.60-.10*y)/.10,0,1)*np.clip((.66-y)/.10,0,1);f=f*(1-.85*c)+(.34+.30*ray)*.85*c               # chubasco a la derecha
nub=np.clip((.13-y+.03*np.sin(x*17)+.02*np.sin(x*41))/.09,0,1);f=f*(1-nub)+(.42+.1*np.sin(x*9+1))*nub
R=f.copy()
def pon(p,cx,cy,an,k=1.,m=1.):
    global R
    i=Image.open(p).convert('RGBA');i=i.crop(i.getbbox());hh=int(an*i.height/i.width);i=np.asarray(i.resize((an,hh),Image.LANCZOS),float)/255;g=(i[...,:3]@[.3,.59,.11])*k;a=i[...,3]*m;Y,X=int(cy*H-hh/2),int(cx*W-an/2);R[Y:Y+hh,X:X+an]=R[Y:Y+hh,X:X+an]*(1-a)+g*a
S='/tmp/ref/bl/'+sys.argv[1]
pon(S+'cig.png',.46,.36,400,.72)
for cx,cy,an in((.20,.25,74),(.34,.20,62),(.57,.19,60),(.19,.44,80),(.50,.50,72),(.69,.33,58)):pon(S+'plat.png',cx,cy,an,1.1)
Image.fromarray((np.clip(R,0,1)*255).astype('uint8')).save('/tmp/ref/bl/c_cressy.png')
