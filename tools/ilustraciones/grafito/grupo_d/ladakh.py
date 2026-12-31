from fot import *;from figura import *
from ut import fbm
limpia();A=lee('lad13',1200,800);cam(1.65,44,.60,1200,800);luz((62,0,205),.5,.30);suelo_s(300,0)
def gorro(r):h=r.matrix_world@r.pose.bones['head'].tail;torno([(0,.055),(.05,.05),(.095,.025),(.125,-.02),(.137,-.07),(.134,-.12),(.118,-.15)],(h.x,h.y,h.z-.015),.06)
def g_(x,y,rz,pz,g):
    b,r,Q=pon('male_elegantsuit01','short02',ASI,[(0,g)],pz,(x,y,0),rz);m=Q[0].modifiers.new('g','DISPLACE');m.strength=.028;m.mid_level=0;gorro(r)
T=(-.95,6.2)                                # teodolito sobre trípode
for k in range(3):a=k*2.094+.5;tubo([(T[0]+.05*math.cos(a),T[1]+.05*math.sin(a),1.32,.024,.024),(T[0]+.50*math.cos(a),T[1]+.50*math.sin(a),0,.02,.02)],.08,n=8,sub=0)
caja((T[0],T[1],1.36),(.18,.18,.05),.06,.4,.01);[caja((T[0]+s*.09,T[1],1.52),(.04,.11,.30),.07,.4,.012) for s in(-1,1)]
o=tubo([(-.20,0,-.02,.03,.03),(-.05,0,0,.05,.05),(.18,0,.04,.055,.055)],.05,.3,16,1);o.location=(T[0],T[1],1.56);o.rotation_euler=(0,0,math.radians(52))
g_(-1.38,5.75,212,{**BR,'spine05':(8,0,0),'neck01':(8,0,0),**OJO,'upperleg01.L':(-8,8,0),'upperleg01.R':(6,-8,0)},.10)
g_(.35,7.2,176,{**BR,'upperarm01.R':(-104,-14,0),'lowerarm01.R':(-4,0,0),'upperleg01.L':(-4,7,0),'upperleg01.R':(4,-7,0)},.13)
g_(-3.0,8.4,190,CADERA,.08)
y,x=np.mgrid[0:800,0:1200];g0=nd.gaussian_filter(A,1.5)
g1=nd.gaussian_filter(A,2.2);gm=np.hypot(nd.sobel(g1,0),nd.sobel(g1,1));gm[:12]=0;li=np.argmax(gm>.085,0).astype(float);li=nd.median_filter(li,15);sk=np.clip((li[None]-1-y)/2+.5,0,1)
lago=(g0<.40)&(y>470);X0,Y0=800,185
g=np.exp(-(np.hypot(x-X0,(y-Y0)*1.05)/170)**1.2)
M=A**1.2*(.50+.35*np.exp(-(np.hypot(x-X0,y-420)/420)**2));cie=.15+.26*np.clip(y/330,0,1)**2+.05*fbm(800,1200,300,2,3);B=M*(1-sk)+cie*sk
B=B+(1-B)*g*.55*sk
rf=np.clip((fbm(800,1200,34,6,9,3)-.40)*6,0,1);re=np.exp(-((x-X0)/(20+np.clip(y-470,0,None)*.16))**2)*rf*lago;B=B+(1-B)*re*.85
junta('ladakh',np.clip(B,0,1),lambda R,a:halo(R,X0,Y0,50,1.,.32))
