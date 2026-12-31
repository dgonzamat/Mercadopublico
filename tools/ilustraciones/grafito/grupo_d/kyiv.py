from fot import *;from figura import *
from ut import pol
limpia();A=lee('kyi',1200,800);cam(1.5,40,1.02,1200,800);luz((45,0,-60),2.6,.7)
# cámara de meteoros en su trípode, apuntando al cielo
T=(-1.02,4.0);z=2.42
for k in range(3):a=k*2.094+.5;tubo([(T[0]+.03*math.cos(a),T[1]+.03*math.sin(a),z,.022,.022),(T[0]+.62*math.cos(a),T[1]+.62*math.sin(a),z-1.7,.018,.018)],.12,n=10,sub=0)
tubo([(T[0],T[1],z-.06,.05,.05),(T[0],T[1],z+.06,.045,.045)],.2,.4,16,0)
d=Vector((.22,-.12,1)).normalized();p0=Vector((T[0],T[1],z+.08))
def cil(a,b,r,g,rug=.35):tubo([(*(p0+d*a),r,r),(*(p0+d*b),r,r)],g,rug,40,0)
cil(0,.18,.085,.55);cil(.18,.20,.092,.1);cil(.20,.27,.062,.08);cil(.27,.30,.070,.12);cil(.298,.302,.052,.9,.05)
for a in(.04,.08,.12):cil(a,a+.012,.089,.15)
y,x=np.mgrid[0:800,0:1200]
A=.10+.90*A;cu=(x>220)&(x<1010)&(y>150)
r_=np.random.default_rng(6)
for X,Y,l,w,k in((560,92,46,17,.78),(735,150,38,14,.7),(905,95,30,11,.62),(1075,190,42,15,.7),(1120,330,24,9,.55),(420,60,22,8,.5)):   # «Phantoms»: manchas oscuras con estela
    a=math.radians(-24);u=(x-X)*math.cos(a)+(y-Y)*math.sin(a);n=-(x-X)*math.sin(a)+(y-Y)*math.cos(a)
    A*=1-k*np.exp(-((u/l)**2+(n/w)**2)**2);A*=1-.30*np.exp(-(n/(w*.55))**2)*np.clip(1+u/(l*4),0,1)*(u<0)
junta('kyiv',np.clip(A,0,1))
