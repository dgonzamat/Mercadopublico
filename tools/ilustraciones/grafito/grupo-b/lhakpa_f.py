from gen import *;from nieve import *
limpia();Q=float(sys.argv[1])
gr=lambda X,Y:.30*np.clip(Y+1,0,99)+.012*np.clip(Y,0,99)**2*0+.35*np.sin(X*.35+1)+.10*np.sin(Y*.8+X*.3)
P=camino(lambda t:(-1.9+.42*t,t),-2.5,9,.95,.0,.34,'liebre',.05,1)
P+=camino(lambda t:(1.9-.42*t+.2*math.sin(t),t),-2.5,9,.42,.10,.10,'pata',.05,2)
P+=[(-.22,.62,10,.46,'pie',1,.075)]
P+=camino(lambda t:(2.6+.10*t,t),-2.5,14,.45,.24,.32,'bota',.10,3)
o,z=nieve(P,-8.5,9.5,-3,16,.013,gr)
R=[];pelos=('short01','short02','short03')
for k,(y,p) in enumerate(((4.2,'middleage_caucasian_male'),(7.0,'middleage_asian_male'),(9.8,'middleage_asian_male'),(12.6,'middleage_asian_male'))):
    x=2.6+.10*y;pz={**CAMINA,'spine05':(16,0,0),'spine03':(8,0,0),'neck01':(4,0,0)}
    if k%2:pz={**pz,'upperleg01.L':(16,3,0),'lowerleg01.L':(24,0,0),'upperleg01.R':(-34,-3,0),'lowerleg01.R':(30,0,0)}
    b,r,_=persona('male_casualsuit02',None,p,[(.90,(.10,.22,.14,.2)[k]),(0,(.05,.12,.06,.1)[k])],pz,(x,y,z(x,y)-.10),176,None,'shoes02','fedora01',.15)
    mochila(r,(.16,.24,.2,.18)[k],180,1.0)
    a=en(r,'wrist.R');q=tubo([(a.x+.05,a.y+.1,a.z+.12,.014,.016),(a.x+.10,a.y+.25,z(a.x,a.y+.25)-.05,.012,.014)],.12,n=8,sub=0)
    R.append(en(r,'spine05',0))
for a,b in zip(R,R[1:]):
    tubo([(*(a+(b-a)*t-Vector((0,0,.75*4*t*(1-t)))),.013,.013) for t in np.linspace(0,1,14)],.12,n=6,sub=0)
for k in range(5):
    y=15.5+k*.9;x=2.6+.1*y
luz((72,0,-75),3.0,.38);camara((0,-3.0,1.25),(.75,3.2,1.75),54);w,h=fin('lhakpa',Q)
cieloliso('lhakpa',h,w,lambda y:.42+.6*y)
