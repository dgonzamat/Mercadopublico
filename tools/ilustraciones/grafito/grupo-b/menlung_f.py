from nieve import *
limpia();Q=float(sys.argv[1])
f=lambda t:(-.55+.12*t+.35*math.sin(t*.42),t)
def gr(X,Y):   # grieta que cruza el rastro
    c=5.3+.18*X+.12*np.sin(X*1.7);return -3*np.exp(-(np.abs(Y-c)/.36)**6)
P=[p for p in camino(f,-2.6,4.8,.62,.27,.33,'yeti3',.10,1)]+[p for p in camino(f,5.95,13,.62,.27,.33,'yeti3',.10,2)]
P+=[p for p in camino(lambda t:(1.25+.1*t,t),-1.5,2.2,.7,.22,.30,'bota',.07,3)]
o,z=nieve(P,-9,9,-3.2,13.5,.016,gr)
b,r,_=pon('male_casualsuit02','short02','middleage_caucasian_male',[(.90,.16),(0,.07)],{**MIRA,'neck01':(16,0,-6),'head':(20,0,-12)},(1.65,2.7,z(1.65,2.7)-.04),38,None,'shoes02')
hb=r.matrix_world@r.pose.bones['spine02'].head
import mathutils
e_=caja((0,0,0),(.32,.17,.46),.30,.8,.07);e_.location=(hb.x-.10,hb.y+.19,hb.z+.02);e_.rotation_euler=(math.radians(10),0,math.radians(38))
e2=caja((0,0,0),(.36,.15,.12),.42,.8,.055);e2.location=(hb.x-.12,hb.y+.20,hb.z+.30);e2.rotation_euler=(math.radians(10),0,math.radians(38))
q=P[4];piolet((q[0]+.36,q[1]+.02,z(q[0]+.36,q[1])-.16),25)
luz((66,0,-62),4.2,.32);camara((-.15,-3.1,1.75),(.1,1.7,.42),50);w=int(1920*Q);saca('/tmp/w/r_menlung.png',w,int(w*.68),int(30*Q)+10)
fondo('/tmp/w/r_menlung.png','/tmp/w/b/melun1.jpg','/tmp/w/g_menlung.png',int(w*.68*.36),int(w*.44),.0,1,.02,.68,1.05)
