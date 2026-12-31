from comp import *
def santos():
    G=lee('popo4');G=G[60:1153];h,w=G.shape;y,x=np.mgrid[0:h,0:w]
    G=np.clip(.30+.62*G,0,1)*np.where(y<330,1,1);G=G+.16*np.clip(1-y/430,0,1)
    g,a=png('santos');s=1.28;pon2(G,(g,a),800-20,590,int((np.nonzero(a.max(0)>.02)[0].ptp()+1 if hasattr(np.ndarray,'ptp') else np.ptp(np.nonzero(a.max(0)>.02)[0])+1)*1.12),k=1.05)
    guarda(G,'santos_')
def agua(h,w,hor,sem=1,t=.42,amp=.13):
    """Mar en perspectiva: ondas alargadas que se afinan hacia el horizonte."""
    r=np.random.default_rng(sem);y,x=np.mgrid[0:h,0:w].astype(float);p=np.maximum(y-hor,.7);u=(x-w/2)/p*60;v=9000/p;S=0
    N=nd.gaussian_filter(r.standard_normal((1024,1024)),(1.2,3.5),mode='wrap');N/=N.std()
    for e,k in((1.,1.),(2.3,.6),(.4,.8)):S=S+k*nd.map_coordinates(N,[(v*e*1.7)%1024,(u*e)%1024],order=1,mode='wrap')
    return t+amp*S/1.4*np.clip(p/60,.12,1)+.22*np.exp(-p/70)
def candarli():
    G=lee('t37');h,w=G.shape;y,x=np.mgrid[0:h,0:w]
    im=cv2.resize(cv2.imread(B+'t37.jpg'),(w,h));m=np.full((h,w),cv2.GC_BGD,np.uint8)
    cuerpo=[(262,592),(300,555),(480,478),(515,430),(640,425),(760,110),(955,112),(860,430),(935,405),(1010,372),(1008,285),(1080,288),(1150,243),(1202,250),(1130,355),(1160,425),(1100,460),(800,560),(636,705),(520,720),(570,600),(420,634),(300,625)]
    k=Image.new('L',(w,h),0);ImageDraw.Draw(k).polygon(cuerpo,fill=255);k=np.asarray(k)>0
    m[nd.binary_dilation(k,iterations=9)]=cv2.GC_PR_BGD;m[k]=cv2.GC_PR_FGD;m[nd.binary_erosion(k,iterations=9)]=cv2.GC_FGD
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);M=((m==1)|(m==3));lb,nn=nd.label(M);M=lb==lb[520,700];M=nd.binary_fill_holes(M)
    for p in([(675,170),(885,170),(870,330),(800,440),(660,440)],[(318,540),(520,500),(520,560),(320,585)],[(565,640),(650,640),(650,700),(565,700)],[(960,405),(1040,402),(1040,452),(960,452)],[(1035,335),(1105,335),(1110,410),(1040,410)],[(1025,305),(1062,305),(1062,345),(1025,345)],[(405,595),(440,595),(440,625),(405,625)],[(860,310),(815,310),(820,350),(862,350)]):
        q=poli(G,p,0)>.5;b=q&(G>.27)&M;b=nd.binary_dilation(b,iterations=4)&q;G=borra(G,b.astype(float),5)
    M=nd.binary_opening(nd.binary_erosion(M,iterations=2),iterations=3);A=nd.gaussian_filter(M.astype(float),1.);hor=300
    F=np.where(y<hor,.80-.20*np.clip(1-y/hor,0,1)+.16*(nubes(h,w,5)-.5),agua(h,w,hor,2,.52,.075))
    r=np.random.default_rng(6);c=np.interp(np.arange(w),np.linspace(0,w,40),r.uniform(4,46,40)*np.r_[np.linspace(.2,1,14),np.ones(12),np.linspace(1,.0,14)]);c=nd.gaussian_filter1d(c,16)
    F=np.where((y>hor-c)&(y<=hor+2),.40+.05*np.sin(x/7+y/3),F);F=nd.gaussian_filter(F,.8)
    G=np.clip(G*1.1+.17,0,1);F=F-.22*np.exp(-(((x-400)/380)**2+((y-190)/190)**2));G=F*(1-A)+G*A
    pon2(G,'candarli_o',400,190,520,rot=7,k=1.0)
    guarda(G[:,:1560],'candarli')
def campeche():
    G=lee('c26b',1600);h,w=G.shape;M=np.zeros_like(G)
    for p in([(262,655),(262,628),(300,628),(312,760),(262,760)],[(640,690),(690,690),(690,790),(640,790)],[(716,652),(765,652),(765,705),(716,705)],[(480,508),(690,508),(690,528),(480,528)]):M=np.maximum(M,poli(G,p,0))
    G=borra(G,(M>.5).astype(float),9);y,x=np.mgrid[0:h,0:w]
    G=np.clip((G-.22)*1.25+.10,0,1)
    n=nubes(h,w,11,(200,80,34,14));z=np.clip((y-640-90*(nubes(h,w,31,(300,120))-.5)*2)/190,0,1)*np.clip((h+40-y)/90,0,1);G=G*(1-z)+z*(.12+.30*n)
    r=np.random.default_rng(5)
    for a,b,t in((150,905,15),(262,880,12),(395,935,17),(470,890,11),(610,960,18),(705,915,13),(820,978,16),(905,925,12),(1040,990,17),(1150,940,13),(1290,1000,16)):
        d=np.hypot(x-a,y-b);G=brillo(G,a,b,t*.62,1.,2.4)
    guarda(G[210:],'campeche')
def bulawayo():
    h,w=1090,1600;y,x=np.mgrid[0:h,0:w];n=nubes(h,w,21,(220,90,40))
    G=.30+.52*np.clip((y-250)/700,0,1)**1.4+.05*(n-.5);hor=935
    r=np.random.default_rng(3);c=nd.gaussian_filter1d(np.interp(np.arange(w),np.linspace(0,w,30),r.uniform(0,34,30)),20)
    t=nubes(h,w,4,(60,24,9,4));G=np.where(y>hor-c,.30+.22*(t-.5)+.10*np.clip((y-hor)/150,0,1),G)
    g,a=png('hawk');pon2(G,(np.clip(g*1.35+.08,0,1),a),610,570,1080)
    G=brillo(G,1255,215,19,1.,2.0)
    guarda(G,'bulawayo')
def capilla():
    G=lee('uri2');h,w=G.shape;y,x=np.mgrid[0:h,0:w]
    X,Y=1030,560;L=np.exp(-(((x-X)/330)**2+((y-Y-70)/120)**2))
    sky=y<np.interp(np.arange(w),[0,300,560,730,950,1120,1390,1600],[485,425,405,372,430,470,450,490])[None]
    G=np.where(sky,.24+.10*np.clip(y/480,0,1),G**1.15*(.42+.85*L));G=nd.gaussian_filter(G,.7)
    for a,b,s_ in((760,655,1.),(800,668,1.3),(842,662,.9),(1240,668,1.1),(1280,655,.8)):      # pasto ardiendo
        r=np.random.default_rng(int(a));
        for _ in range(9):
            u=r.uniform(-16,16)*s_;H=r.uniform(18,42)*s_;t=np.clip((b-y)/H,0,1);m=(abs(x-a-u-5*np.sin((b-y)/9+u))<(5*s_*(1-t)))&(y<=b)&(y>b-H);G=np.where(m,.98,G)
        G=G+(1-G)*.35*np.exp(-(((x-a)/60)**2+((y-b)/26)**2))
        hu=np.clip(1-np.abs(x-a-28*np.sin((b-y)/80+a)-(b-y)*.12)/(12+(b-y)*.10),0,1)*(y<b-30)*np.clip((y-b+260)/200,0,1);G=G+(1-G)*.28*nd.gaussian_filter(hu,5)
    sombra(G,X,Y+112,250,18,.5);pon2(G,'cap_nave',X,Y,470,k=1.35);pon2(G,'cap_gente',430,905,760,k=1.9)
    guarda(G[90:1130],'capilla')
def colbun():
    G=lee('colb2',1600);h,w=G.shape;y,x=np.mgrid[0:h,0:w];LX,LY=905,300
    cr=np.interp(np.arange(w),[0,60,180,330,520,590,650,790,880,1000,1100,1200,1290,1340,1450,1600],[415,425,445,465,470,458,468,455,455,472,485,483,498,512,505,500])[None]
    G=np.where(y<cr,.26+.12*(nubes(h,w,9)-.5)+.06*np.clip(y/470,0,1),G*.55+.02);agua_=y>535;G=np.where(agua_,G*.75+.06,G)
    G=G+(1-G)*.26*np.exp(-(((x-LX)/150)**2+((y-LY)/110)**2))
    ha=np.clip(1-abs(x-LX-(y-LY)*.02)/(16+(y-LY)*.42),0,1)*((y>LY)&(y<530));G=G+(1-G)*.42*nd.gaussian_filter(ha,6)
    r=np.random.default_rng(1);col=np.exp(-((x-LX-(y-535)*.03)/(30+(y-535)*.16))**2)*agua_*np.clip(1.05-(y-535)/620,0,1);on=(nd.gaussian_filter(np.random.default_rng(4).standard_normal((h,w)),(1.3,11))*(20)+.15>0);G=G+(1-G)*col*np.where(on,.85,.18)
    G=brillo(G,LX,LY,38,1.,3.4)
    for a,b,t in((742,356,13),(1062,232,15),(1108,372,11)):G=brillo(G,a,b,t,1.,3.)
    or_=965+10*np.sin(x/90)+5*np.sin(x/23);G=np.where(y>or_,.20+.16*nubes(h,w,7,(30,10,4)),G)
    pon2(G,'col_gente',560,800,1000,k=1.5);guarda(G,'colbun')
if __name__=='__main__':
    for n in sys.argv[1:]:globals()[n]()
