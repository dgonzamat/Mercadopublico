from fot import *;from figura import *
from objetos import pinta,caps,rz as Rz,pega
limpia();w,h=1200,860;A=lee('rob',w,700);A=np.concatenate([np.tile(nd.gaussian_filter1d(A[4:16].mean(0),40),(160,1)),A]);A[120:200]=nd.gaussian_filter(A[120:200],(16,6));cam(1.7,42,.545,w,h);luz((50,0,215),2.6,.75);suelo_s(300)
def gorro(r):h=r.matrix_world@r.pose.bones['head'].tail;torno([(0,.055),(.05,.05),(.095,.025),(.125,-.02),(.137,-.07),(.134,-.12),(.118,-.15)],(h.x,h.y,h.z-.015),.06)
def g_(x,y,rz,pz,g,l):
    b,r,Q=pon('male_elegantsuit01','short02',CAS,[(1.0,g),(0,l)],pz,(x,y,0),rz);m=Q[0].modifiers.new('g','DISPLACE');m.strength=.03;m.mid_level=0;gorro(r)
M2={**MIRA,'neck01':(-14,0,0),'head':(-22,0,0)}
T=(-.35,6.6)
for k in range(3):a=k*2.094+.5;tubo([(T[0]+.05*math.cos(a),T[1]+.05*math.sin(a),1.32,.024,.024),(T[0]+.52*math.cos(a),T[1]+.52*math.sin(a),0,.02,.02)],.12,n=8,sub=0)
caja((T[0],T[1],1.36),(.18,.18,.05),.06,.4,.01);[caja((T[0]+s*.09,T[1],1.52),(.04,.11,.30),.07,.4,.012) for s in(-1,1)]
o=tubo([(-.20,0,-.05,.03,.03),(-.05,0,0,.05,.05),(.18,0,.08,.055,.055)],.05,.3,16,1);o.location=(T[0],T[1],1.56);o.rotation_euler=(0,0,math.radians(60))
g_(-.75,6.05,208,{**BR,'spine05':(8,0,0),'neck01':(0,0,0),'head':(-8,0,0),**OJO,'upperleg01.L':(-8,8,0),'upperleg01.R':(6,-8,0)},.12,.08)
g_(.75,7.6,186,{**M2,'upperarm01.R':(-118,-14,0),'lowerarm01.R':(-4,0,0)},.45,.1);g_(-2.1,8.4,170,M2,.18,.1);g_(1.75,8.7,196,{**M2,'upperarm01.L':(-60,20,0),'lowerarm01.L':(-95,0,-30)},.30,.08)
# el refugio
casa((3.9,15.5,0),-24,(4.2,3.0,2.1),.42,.10)
y,x=np.mgrid[0:h,0:w]
for X,Y,n in((560,130,150),(690,112,150)):
    C,K=pinta(lambda p:caps(p*np.array([1,1,1]),(0,-.66,0),(0,.66,0),.17+0*p[...,0]) if 0 else (lambda q:q)(np.linalg.norm(p/np.array([.19,1,.19]),axis=-1)*(np.linalg.norm(p/np.array([.19,1,.19]),axis=-1)-1)/(np.linalg.norm(p/np.array([.19,1,.19])**2,axis=-1)+1e-6)),n,1.05,amb=.30,dif=.5,bri=.6);pega(A,C,K,X,Y)
junta('robert',A)
