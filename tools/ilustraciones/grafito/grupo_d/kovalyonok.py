from fot import *;from figura import *
from ut import fbm
limpia();w,h=1200,860;cam(0,44,.5,w,h);luz((60,0,-50),.5,.16)
A=lee('ear',w,h,(0,0,.93,.955),1)
def aro(perf,g,met=False,rug=.4):o=torno(perf,(0,0,0),g,met,rug,128);o.rotation_euler=(math.radians(90),0,0);o.location=(0,3,0);return o
R=.86                                      # ventanilla redonda en la pared de la estación
aro([(6,.02),(R+.24,.0),(R+.235,.05),(R+.13,.09),(R+.02,.07),(R,.0),(R-.03,-.16),(R-.05,-.20)],.42)
for k in range(16):a=k*math.pi/8+.1;o=torno([(0,.03),(.022,.028),(.026,0)],(0,0,0),.6,True,.3,16);o.rotation_euler=(math.radians(90),0,0);o.location=((R+.185)*math.cos(a),2.93,(R+.185)*math.sin(a))
for z,x0 in((1.22,-2.4),(-1.20,-2.4)):caja((0,2.96,z),(5,.05,.05),.55,.5,.01)
for x_ in(-1.42,1.5):caja((x_,2.94,0),(.07,.07,2.2),.5,.5,.02)
foco((-1.6,.6,1.3),26,.5);foco((1.8,.8,.9),12,.5)
y,x=np.mgrid[0:h,0:w]
sk=nd.gaussian_filter(A,2)<.20;A=np.where(sk,.05,A);r_=np.random.default_rng(1)
# objeto elíptico translúcido que se parte en dos, «como una pesa», con una emisión de gas en un extremo
a=math.radians(-14);X,Y=600,205;u=(x-X)*math.cos(a)+(y-Y)*math.sin(a);n=-(x-X)*math.sin(a)+(y-Y)*math.cos(a)
gas=np.clip((u-165)/60,0,1)*np.exp(-np.clip(u-175,0,None)/95.)*np.exp(-(n/(20+np.clip(u-165,0,None)*.42))**2)*(.45+.9*fbm(h,w,60,1,4));A=A+(1-A)*np.clip(gas,0,1)*.95
T0=np.zeros((h,w))
N=fbm(h,w,70,1,12);fil=np.exp(-((N-.5)/.035)**2)                 # estructura interna: filamentos tenues
for c,ra,rb in((-92,92,60),(88,70,47)):
    d=np.sqrt(((u-c)/ra)**2+(n/rb)**2);dentro=np.clip((1-d)*14+.5,0,1);so=np.clip((-(u-c)/ra*.5-n/rb*.8),-1,1)
    T0=np.maximum(T0,dentro*np.clip(.30+.42*np.clip(d,0,1)**4+.16*so+.26*fil*np.clip(1-d,0,1)*1.6,0,1))
cu=np.clip((10+abs(u-6)*.26-abs(n))/3+.5,0,1)*(abs(u-6)<40);T0=np.maximum(T0,cu*.55)
A=A+(1.0-A)*nd.gaussian_filter(T0,1.2);A=A+(1-A)*nd.gaussian_filter((T0>.2).astype(float),20)*.30
junta('kovalyonok',np.clip(A,0,1),None,40)
