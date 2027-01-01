from pega import *
import sys,os
P=sys.argv[1];B='/tmp/w/b2/'
def npg(a,s):return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(s)),float)/255
def pin(f):
    h,w=f.shape
    def cp(x0,x1,sx,y0,y1):
        X0,X1,Y0,Y1,S=int(x0*w),int(x1*w),int(y0*h),int(y1*h),int(sx*w);m=np.zeros_like(f);m[Y0:Y1,X0:X1]=1;m=npg(m,w/110);g=np.roll(f,X0-S,1);f[:]=f*(1-m)+g*m
    cp(.28,.45,.06,.67,.92);cp(.45,.60,.79,.67,.92);cp(.60,.72,.84,.78,.92)
    y=np.arange(h)[:,None]/h
    return np.where(y>.70,np.clip(f*1.2+.10,0,1),f)
def nie(R,al):
    h,w=R.shape;y=np.arange(h)[:,None]/h;n=np.clip((.62-y)/.16,0,1)**.8*.88;n=np.where(y<.45,.9,n);return R*(1-n*(1-al*.8))+.80*n*(1-al*.8)
pega(B+'rd71.jpg',P+'vins.png','/tmp/ref/bl/c_vins.png',crop=(.12,.22,1,1))
pega(B+'ik2.jpg',P+'ilk.png','/tmp/ref/bl/c_ilk.png',niebla=nie)
pega(B+'pan.jpg',P+'pinuno.png','/tmp/ref/bl/c_pinuno.png',pre=pin,crop=(.2,.3,1,1))
