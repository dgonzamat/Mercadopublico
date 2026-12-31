"""Escenas del grupo B que se arman sobre una foto libre del lugar o del animal."""
import sys;sys.path.insert(0,'/tmp/w')
from objetos import *
from PIL import ImageDraw
B='/tmp/w/b/';C='/tmp/w/c/'
rng=np.random.default_rng(5)
def foto(f,caja_=(0,0,1,1),w=1920,h=None):
    im=Image.open(f).convert('L');a,b,c,d=caja_;im=im.crop((int(a*im.width),int(b*im.height),int(c*im.width),int(d*im.height)));return np.asarray(im.resize((w,h or round(w*im.height/im.width)),Image.LANCZOS),float)/255
def niveles(G,g=1.,a=0.,b=1.):return np.clip((G-a)/(b-a),0,1)**g
def pieza(f,crop=None,rot=0,giro=0):
    im=Image.open(f).convert('RGBA')
    if crop:im=im.crop([int(v*(im.width,im.height)[i%2]) for i,v in enumerate(crop)])
    if giro:im=im.transpose(Image.FLIP_LEFT_RIGHT)
    A=np.asarray(im.getchannel('A'));l,_=nd.label(A>30);q=np.bincount(l.ravel());q[0]=0;im.putalpha(Image.fromarray(np.where(l==q.argmax(),A,0).astype('uint8')))
    if rot:im=im.rotate(rot,Image.BICUBIC,expand=True)
    return im.crop(im.getchannel('A').point(lambda v:255*(v>30)).getbbox())
def pon2(G,im,cx,pie,ancho,tono=1.,cont=1.,mascara=None,fuerza=1,suelo=0,add=0.):
    im=im.resize((int(ancho),max(2,round(im.height*ancho/im.width))),Image.LANCZOS);a=np.asarray(im,float)/255;g=a[...,:3]@[.3,.59,.11];m=g[a[...,3]>.5].mean();g=np.clip((m+(g-m)*cont)*tono+add,0,1)
    if suelo:sombra(G,cx,pie-4,ancho*.45,ancho*.06,suelo,ancho*.03)
    pega(G,g,a[...,3],cx,pie-im.height/2,mascara,fuerza)
def ri():
    G=foto(B+'dug12.jpg',(0,.06,1,.98));h,w=G.shape;y,x=np.mgrid[0:h,0:w]
    G=niveles(G,.72,.05,.80);z=niveles(foto(B+'dug12.jpg',(0,.06,1,.98)),.8,.1,.62)
    dentro=np.exp(-(((x-1090)/330)**2+((y-560)/330)**2)**2);G=G*(1-dentro)+z*dentro
    pon2(G,pieza('/tmp/w/p_bz1.png',giro=1),470,560,560,.95);pon2(G,pieza('/tmp/w/p_bz2.png'),1625,430,400,1.05,fuerza=.9)
    r=np.random.default_rng(2);k=Image.fromarray(G.astype('f'));d=ImageDraw.Draw(k)
    for X,Y in((735,395),(1430,255)):
        for i in range(16):t=i/16;q=r.uniform(3,9)*(1+t);a=X+r.normal(0,16+20*t);b=Y-t*Y*.95;d.ellipse([a-q,b-q*.8,a+q,b+q*.8],fill=.95,outline=.25)
    return np.asarray(k,float)
def gorila():
    G=foto(B+'sab14.jpg',(0,.13,1,.73));h,w=G.shape;G=niveles(G,.72,.02,.92);F0=G.copy()
    a=pieza(C+'gor40.png',(.40,0,1,1));b=pieza(C+'gor22.png')
    for im,x,p,n,g in((a,1240,1290,560,0),(b,640,1075,330,0),(a,930,770,260,0),(b,1335,730,190,0),(a,1090,500,150,0)):
        if g:im=im.transpose(Image.FLIP_LEFT_RIGHT)
        r=im.rotate(-14,Image.BICUBIC,expand=True);r=r.crop(r.getchannel('A').getbbox());y,x_=np.mgrid[0:h,0:w];bord=nd.gaussian_filter(rng.standard_normal((h,w)),(11,5));bord/=bord.std();sombra(G,x,p-n*.12,n*.5,n*.12,.35,n*.05)
        m=np.clip((p-n*(.17 if im is a else .26)-y+bord*n*.045)/3,0,1);pon2(G,r,x,p,n,1.0+.25*(n<200),1.25,m)
        # matas de la misma ladera delante de la base
        pw,ph=int(n*1.25),int(n*.42);yy,xx=np.mgrid[0:ph,0:pw];sx=300+int(x)%130;sy=930;T=F0[sy:sy+ph,sx:sx+pw]
        if T.shape!=(ph,pw):T=np.asarray(Image.fromarray(F0[930:1240,300:760].astype('f')).resize((pw,ph)),float)
        nn=nd.gaussian_filter(rng.standard_normal((ph,pw)),(ph*.05,pw*.03));nn/=nn.std();q=1-((xx-pw/2)/(pw*.47))**2;tp=ph*(.52-.30*np.clip(q,0,1)*0)+nn*ph*.10;al=np.clip((yy-tp)/4,0,1)*np.clip((ph*.97-yy)/(ph*.22),0,1)*np.clip(q*4,0,1);pega(G,T,al,x,p-n*.14)
    return G
def bodmin():
    G=niveles(foto(B+'fowey33.jpg'),.8,.03,.95);h,w=G.shape;y,x=np.mgrid[0:h,0:w];s=pieza(C+'skull29.png',rot=-8);X,P=1000,985;n=640
    ag=G.copy();lin=P-150+10*np.sin(x/47.)+6*np.sin(x/19.+1);sombra(G,X+30,P-120,n*.46,70,.45,30)
    pon2(G,s,X,P,n,.98,1.15,np.clip((lin-y)/3,0,1));pon2(G,s,X,P,n,.62,.8,np.clip((y-lin)/3,0,1),.55)
    b=nd.gaussian_filter(rng.standard_normal((h,w)),(2,9));b/=b.std();G+=.22*np.clip(b,0,2)*np.exp(-((y-lin-5)/9)**2)*(abs(x-X)<n*.5)
    return np.clip(G,0,1)
def kal():
    G=foto(B+'kal1.jpg',(0,.0,1,.93));h,w=G.shape;y,x=np.mgrid[0:h,0:w];hz=round(h*.50);m=np.zeros((h,w));im=Image.open(B+'kal1.jpg').convert('RGB');im=im.crop((0,0,im.width,int(.93*im.height))).resize((w,h),Image.LANCZOS);c=np.asarray(im,float)/255;lb=(nd.gaussian_filter(c[...,2]-c[...,0],1.5)>.06)&(nd.gaussian_filter(c[...,2]-c[...,1],1.5)>.03)|(c.min(-1)>.62);l,_=nd.label(lb);m=(l==l[4,w//2])
    m[hz+115:]=0;m=np.pad(m,12,mode='edge');m=nd.binary_closing(m,iterations=3)[12:-12,12:-12];l,n_=nd.label(~m);k_=np.bincount(l.ravel());m=m|np.isin(l,np.nonzero(k_<900)[0]);
    pi_=Image.new('L',(w,h));dp=ImageDraw.Draw(pi_);cx=lambda a:(.25*w+a*.25*w/1000);cy=lambda b:(.2+b*.35/1050)/.93*h
    for PL in ([(155,680),(175,650),(217,515),(270,650),(282,680),(282,900),(155,900)],[(372,540),(408,350),(450,530),(470,640),(470,900),(290,900),(290,650),(310,632),(357,500),(376,560)],[(458,530),(497,640),(523,665),(523,900),(458,900)],[(535,900),(535,650),(555,635),(598,512),(640,640),(663,660),(663,900)]):dp.polygon([(cx(a),cy(b)) for a,b in PL],fill=255)
    pi_=np.asarray(pi_)>0;R_=(x>cx(60))&(x<cx(760))&(y<cy(740));m=np.where(R_,~pi_,m&~pi_);m=nd.gaussian_filter(m.astype(float),1.2);m[:6]=1
    T=G*.62*(1-m)+m*(.20+.16*np.clip(y/hz,0,1));r=np.random.default_rng(3);k=Image.fromarray(T.astype('f'));d=ImageDraw.Draw(k)
    for _ in range(260):
        a,b=r.uniform(0,w),r.uniform(0,hz-60);q=r.uniform(.8,2.4)
        if m[int(b),int(a)]>.9:d.ellipse([a-q,b-q,a+q,b+q],fill=.9)
    T=np.asarray(k,float).copy();p0,p1=np.array([1250,330.]),np.array([90,60.]);u=(p1-p0)/np.hypot(*(p1-p0));s=(x-p0[0])*u[0]+(y-p0[1])*u[1];t=-(x-p0[0])*u[1]+(y-p0[1])*u[0]
    n=nd.gaussian_filter(rng.standard_normal((h,w)),12);n/=n.std();L=np.hypot(*(p1-p0));an=5+.030*np.clip(s,0,None);hu=np.exp(-((t+n*an*.35)/an)**2)*np.clip(s/20,0,1)*np.clip(1.15-s/L,0,1)*(.75+.18*n);T+=(1-T)*np.clip(hu,0,1)*.85
    def luz_(X,Y,R):
        nonlocal T;q=np.hypot(x-X,y-Y);T=T+(1-T)*np.clip(np.exp(-(q/(R*3.2))**2)*.6+np.clip((R-q)/3,0,1),0,1)
    luz_(1262,333,20)
    for i,(D,o) in enumerate(((120,16),(205,-12),(300,20),(380,-4))):luz_(1262+u[0]*D-u[1]*o,333+u[1]*D+u[0]*o,(9,7,6,5)[i])
    pl=h-190+22*np.sin(x/260.)+8*np.sin(x/61.);sr=nd.gaussian_filter(rng.standard_normal((h,w)),1.4);sr/=sr.std();T=np.where(y>pl,.34+.05*sr+.05*np.clip((y-pl)/200,0,1),T);T=np.where(abs(y-pl)<4,.8,T)
    pon2(T,pieza('/tmp/w/p_espalda.png'),520,h-50,200,.45,1.2,suelo=.4);return np.clip(T,0,1)
if __name__=='__main__':
    for n in sys.argv[1:]:Image.fromarray((np.clip(globals()[n](),0,1)*255).astype('uint8')).save(f'/tmp/w/g_{n}.png')
