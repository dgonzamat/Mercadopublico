from ut import *;import math
W,H=1200,960;A=lee('hk',W,900);A=np.concatenate([A,A[-60:][::-1]]);y,x=np.mgrid[0:H,0:W]
# sin el rótulo publicitario
b=(x>338)&(x<426)&(y>288)&(y<424);A=np.where(b,A[:, :][np.ix_(np.arange(H),np.clip(np.arange(W)-92,0,W-1))],A)
g=nd.gaussian_filter(A,2);lb,_=nd.label((g>.50)&(y<140));sk=nd.gaussian_filter((lb==lb[4,300]).astype(float),1.5)
mas=(abs(x-740-(y/900)*4)<5)&(y<560);sk=np.where(mas&(y<140),0,sk)
C=fbm(H,W,420,1.9,3)
T=190;G0=A;A=np.concatenate([np.tile(A[4:5],(T,1)),A[:H-T]]);sk=np.concatenate([np.ones((T,W)),sk[:H-T]]);mas=np.concatenate([np.zeros((T,W),bool),mas[:H-T]]);y=y-T
cie=.10+.30*C**2+.20*np.exp(-((x-330)/300)**2-((y-40)/160)**2)
B=A**1.25*.34;B=B*(1-sk)+cie*sk
RF=np.clip((fbm(H,W,40,5,9,3)-.42)*6,0,1)*.85+.15
via=np.clip((y-560)/60,0,1);B=B+via*A**2*.10                                   # asfalto mojado
for i,(a,b_,r) in enumerate(((385,560,70),(420,575,38),(470,585,30),(560,560,50),(620,565,50),(800,575,50),(880,560,45),(1020,555,40),(170,560,30),(210,555,26))):
    B=halo(B,a,b_+T,r,.8,.10);L=np.exp(-((x-a)/(9+(y-b_)*.05))**2)*np.clip((y-b_-20)/30,0,1)*np.exp(-np.clip(y-b_,0,None)/190.)*RF;B=B+(1-B)*np.clip(L,0,1)*.75
mas=mas&(y>-75);B=np.where(mas,np.minimum(B,.10),B)
B=rayo(B,330,-10,215,T+62,3,7,5);B=rayo(B,1000,-10,1060,T+110,11,6,5);B=rayo(B,560,40,470,T+60,21,3,3)
# el farol: un anillo de focos en lo alto de un mástil que casi no se ve, como en la foto que circuló
X,Y=742,-75
G=np.exp(-((((x-X)/170)**2+((y-Y)/80)**2)**.75));B=B*(1-G*.55)
for k in range(8):
    t=k*math.pi/4+.35;fr=(math.sin(t)+1)/2;a,b_=X+74*math.cos(t),Y+22*math.sin(t);q=np.clip(1.6-np.hypot((x-a)/(8+5*fr),(y-b_)/(4.5+4*fr)),0,1);B=B*(1-q)+q*(.72+.32*fr);B=halo(B,a,b_,16+10*fr,.35+.35*fr,.05)
ll=np.random.default_rng(5);im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im)      # lluvia
for _ in range(900):a,b_=ll.uniform(0,W),ll.uniform(0,H);l=ll.uniform(14,40);d.line([(a,b_),(a-l*.22,b_+l)],fill=int(ll.uniform(40,120)))
B=B+(1-B)*np.asarray(im,float)/255*.30;guarda(B,'hongkong')
