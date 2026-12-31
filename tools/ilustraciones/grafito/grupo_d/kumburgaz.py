from fot import *;from figura import *
from ut import fbm
limpia();w,h=1200,820;A=lee('kum',w,h,(0,.06,1,1));cam(1.65,46,.46,w,h);luz((60,0,200),.55,.30)
suelo_s(300)
# el vigilante de noche con su videocámara y el teleobjetivo, desde la orilla
T=(1.02,3.9);z=1.42
for k in range(3):a=k*2.094+.9;tubo([(T[0]+.03*math.cos(a),T[1]+.03*math.sin(a),z,.02,.02),(T[0]+.46*math.cos(a),T[1]+.46*math.sin(a),0,.016,.016)],.06,n=10,sub=0)
C=bpy.data.objects.new('cam',None);bpy.context.scene.collection.objects.link(C);O=[caja((0,0,0),(.09,.24,.11),.10,.4,.015),caja((0,-.02,.075),(.03,.14,.03),.06,.4,.01)]
O.append(tubo([(0,.12,0,.035,.035),(0,.16,0,.045,.045),(0,.40,0,.045,.045),(0,.42,0,.06,.06),(0,.56,0,.062,.062)],.07,.3,28,0));O.append(caja((-.10,-.03,.0),(.10,.012,.075),.35,.2,.004));O.append(tubo([(0,-.12,.03,.022,.022),(0,-.20,.04,.026,.026)],.04,.5,16,0))
for o in O:o.parent=C
C.location=(T[0],T[1],z+.09);C.rotation_euler=(math.radians(9),0,math.radians(24))
pon('male_elegantsuit01','short01','middleage_caucasian_male',[(1.0,.16),(0,.07)],{**BR,'spine05':(5,0,0),'neck01':(10,0,0),**OJO,'upperleg01.L':(-6,8,0),'upperleg01.R':(5,-8,0)},(1.28,3.32,0),200,dict(age=.65))
y,x=np.mgrid[0:h,0:w];H=int(.46*h);g0=nd.gaussian_filter(A,1.5)
barca=A<.22;X,Y=430,185
g=np.exp(-(((x-X)/250)**2+((y-Y)/130)**2)**.8)
cie=.12+.20*np.clip(y/H,0,1)**2+.05*fbm(h,w,300,2,2);r=np.random.default_rng(3)
for _ in range(90):a,b=r.uniform(0,w),r.uniform(0,H-40);cie+=r.uniform(.2,.6)*np.exp(-((x-a)**2+(y-b)**2)/r.uniform(.6,1.5))
B=np.where(y<H,cie,.16+(A-nd.gaussian_filter(A,25))*1.1);B=B+(1-B)*g*.5*(y<H);B=np.where(barca&(y>H+20),A*.45,B)
rf=np.clip((fbm(h,w,30,7,9,3)-.42)*6,0,1);re=np.exp(-((x-X)/(34+np.clip(y-H,0,None)*.20))**2)*rf*np.clip((y-H)/6,0,1)*(~(barca&(y>H+20)));B=B+(1-B)*re*.8
from objetos import pinta,elip,toro,rx
def f(p):return np.minimum(np.minimum(elip(p,(1,.15,1)),elip(p,(.40,.34,.40),(0,.10,0))),toro(p*np.array([1,1.4,1]),.96,.035))
def col(P):an=np.arctan2(P[...,0],-P[...,2]);R=np.hypot(P[...,0],P[...,2]);return np.where((abs(((an*5/np.pi)%1)-.5)<.24)&(R>.60)&(R<.80)&(P[...,1]<0),1.9,np.where((abs(P[...,1]-.27)<.05)&(abs(((an*6/np.pi)%1)-.5)<.3)&(R<.42),.35,1.))
C_,K=pinta(f,330,1.08,rx(9),amb=.44,dif=.42,bri=.5,color=col)
from objetos import pega;pega(B,np.clip(C_,0,1),K,X,Y)
junta('kumburgaz',np.clip(B,0,1))
