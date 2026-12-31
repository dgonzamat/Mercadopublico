"""Montajes del refuerzo: lakenheath, lisboa, berwyn."""
from comp import *
H='/tmp/ref/h/'
def leeh(f,w=1600):
    im=Image.open(f).convert('L');return np.asarray(im.resize((w,round(w*im.height/im.width)),Image.LANCZOS),float)/255
def lakenheath():
    im=np.asarray(Image.open(H+'fotos/ven2.jpg').convert('RGB'),float)/255;g=im@[.3,.59,.11];hh,ww=g.shape
    bg=nd.median_filter(g[::6,::6],41);bg=np.asarray(Image.fromarray((bg*255).astype('uint8')).resize((ww,hh),Image.BICUBIC),float)/255
    sat=np.abs(im-im[:12,:12].reshape(-1,3).mean(0)).sum(2);m=nd.gaussian_filter(sat,1.2)>.30;m=nd.binary_closing(m,iterations=2);hu=nd.label(~m);sz=nd.sum(~m,hu[0],range(hu[1]+1));m=m|(sz<.004*m.size)[hu[0]];lb,n=nd.label(m);s=nd.sum(m,lb,range(1,n+1));m=lb==(1+np.argmax(s));m=nd.gaussian_filter((nd.gaussian_filter(m.astype(float),2.5)>.62).astype(float),1.)
    h,w=1090,1600;y,x=np.mgrid[0:h,0:w];n_=nubes(h,w,5,(240,90,40));G=.10+.13*np.clip(y/900,0,1)+.09*n_
    r=np.random.default_rng(3)
    for _ in range(70):G=np.maximum(G,np.exp(-((x-r.uniform(0,w))**2+(y-r.uniform(0,760))**2)/2.5)*r.uniform(.3,.8))
    t=nubes(h,w,8,(80,30,12));G=np.where(y>900+6*np.sin(x/140),.06+.10*t,G)
    for k in range(13):q=k/12;X=560+q*230;Y=1040-q*120;s=1-.62*q;[None for _ in()]; G=brillo(G,X,Y,4.2*s,.9,2.6);G=brillo(G,X+190*s,Y+6*s,4.2*s,.9,2.6)
    G=brillo(G,1395,560,30,1.,2.1)
    pon2(G,(np.clip(g*.72+.12,0,1),m),720,430,1080,rot=9,k=1.0);guarda(G,'lakenheath')
def lisboa():
    G=leeh(H+'fotos/a1.jpg');h,w=G.shape;y,x=np.mgrid[0:h,0:w]
    im=np.asarray(Image.open(H+'fotos/a1.jpg').convert('RGB').resize((w,h),Image.LANCZOS),float)/255
    cielo=nd.gaussian_filter(((im[...,2]>im[...,0]*.98)&(y<h*.66)&~((x>w*.50)&(x<w*.70)&(y>h*.57))).astype(float),1.2)
    n=nubes(h,w,6,(220,90,40));G=G**1.2*.42*(1-cielo)+cielo*(.12+.16*np.clip(y/(h*.62),0,1)+.06*n)
    X,Y=560,330;t=np.clip((x-X)/-430.,0,1);cy=Y-250*t**.8;an=14+80*t+20*np.sin(t*17)*t;z=np.exp(-((y-cy)/an)**2)*(x<X)*np.clip(1-t,0,1)**.6;q=nubes(h,w,12,(60,26,12,6));q=(q-q.min())/(q.max()-q.min());z=np.clip(z*2.2*np.clip(q-.22,0,1)**.8*(.45+.55*t+.3),0,1);G=G+(1-G)*.66*z
    G=brillo(G,X,Y,26,1.,2.1);G=G+(1-G)*.10*np.exp(-(((x-X)/420)**2+((y-h*.68)/90)**2))*(1-cielo)
    G[728:868,814:1087]=.17+.03*nubes(h,w,9,(60,20))[728:868,814:1087]      # letrero en blanco
    q,a=png('clio');t=np.linspace(0,1,q.shape[0])[:,None];G=brillo(G,590,h*.80+25,4,.5,2.);pon2(G,(np.clip(q*.55+.04,0,1),a),610,h*.785,300);guarda(G[60:],'lisboa')
def berwyn():
    G=leeh(H+'fotos/ber2.jpg');h,w=G.shape;y,x=np.mgrid[0:h,0:w]
    c=np.interp(np.arange(w),[0,200,530,756,1139,1454,1600],[330,350,399,407,432,471,487])[None]
    cielo=nd.gaussian_filter((y<c).astype(float),1.5);n=nubes(h,w,2,(240,100,40));L=np.exp(-(((x-660)/330)**2+((y-430)/130)**2))
    G=G**1.3*(.26*(1-.68*np.exp(-((y-c-60)/95)**2)))*(1-cielo)+cielo*(.10+.10*n)
    G=brillo(G,660,335,19,1.,2.9)
    for a,b,k in((470,450,7),(545,480,6),(800,455,7),(868,490,6),(925,462,5),(730,500,5)):G=brillo(G,a,b,k*.9,.95,3.4)
    f=np.zeros_like(G);cv2.fillPoly(f,[np.int32([[1242,872],[1242,892],[1560,880],[1560,800]])],1.);G=G+(1-G)*.13*nd.gaussian_filter(f,18)
    z=G[790:865,890:1040];G[790:865,890:1040]=np.minimum(z,np.median(z)*1.15);q,a=png('morris');pon2(G,(np.clip(q*.40,0,1),a),1090,865,330)
    G=brillo(G,1238,866,5,1.,2.6);G=brillo(G,1192,870,5,1.,2.6)
    g=np.asarray(Image.open(H+'recortes/enf.png').convert('RGBA'),float)/255;pon2(G,(np.clip(g[...,:3]@[.3,.59,.11]*.62,0,1),g[...,3]),640,880,235)
    k=np.zeros_like(G);cv2.fillPoly(k,[np.int32([[550,868],[668,868],[684,1040],[532,1046]])],1.);k=nd.gaussian_filter(k,1.2);G=G*(1-k)+k*(.17+.05*np.cos((x-608)/11.)*np.clip((y-880)/150,0,1)+.05*np.clip((x-608)/70,-1,1));guarda(G[90:],'berwyn')
if __name__=='__main__':
    for n in sys.argv[1:]:globals()[n]()
