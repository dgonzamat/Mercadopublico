from be import *
limpia();hdri('bloem_train_track_clear',.595,.35);piso()
# masa oscura de 6 x 3 m sobre la vía, con la puerta iluminada
o=bola((.15,14,1.72),1,.035,(3.05,2.2,1.5),.42)
d=caja((-.75,12.05,1.35),(.95,.75,1.45),1,.3,.12);emi(d,.9)
for x in(-1.3,1.6):
    for y in(12.9,15.2):tubo([(x,y,.7,.07,.07),(x*1.15,y,.05,.07,.07)],.1)
punto((-.75,11.0,1.4),22,.4)
def ser(x,y,rz,pz):
    b,r,P=pon('male_casualsuit01',None,'middleage_caucasian_male',[(0,.07)],pz,(x,y,.12),rz,dict(weight=.95,height=.35,proportions=.2));tinta(P[1],[(0,.02)])
    r.scale=(.70,.62,.52);c=cab(r)
    v=bola((c.x,c.y,c.z-.03),.17,.10,(1,1,1.0),.12);return r
CORRE={'upperleg01.L':(-46,3,0),'lowerleg01.L':(40,0,0),'upperleg01.R':(26,-3,0),'lowerleg01.R':(52,0,0),'upperarm01.L':(30,34,0),'upperarm01.R':(-34,-34,0),'lowerarm01.L':(-50,0,0),'lowerarm01.R':(-60,0,0),'spine05':(8,0,0)}
ser(-2.35,9.6,128,CORRE);ser(-1.45,10.3,150,{**CORRE,'upperleg01.L':(20,3,0),'lowerleg01.L':(50,0,0),'upperleg01.R':(-40,-3,0),'lowerleg01.R':(30,0,0)})
# Dewilde, de espaldas, con la linterna
A={**BR,'upperarm01.R':(-46,-10,0),'lowerarm01.R':(-28,0,8),'upperleg01.L':(-8,6,0),'upperleg01.R':(8,-6,0)}
b,r,P=pon('male_casualsuit03','short04',CAS,[(1.0,.16),(0,.10)],A,(1.45,6.3,.0),186,dict(age=.6))
m=r.matrix_world@r.pose.bones['wrist.R'].tail;L=tubo([(m.x,m.y-.04,m.z,.022,.022),(m.x-.02,m.y+.2,m.z+.01,.026,.026),(m.x-.02,m.y+.22,m.z+.01,.045,.045)],.1);foco((m.x-.02,m.y+.28,m.z),(-1.7,10,.7),420,24);emi(bola((m.x-.02,m.y+.2,m.z+.02),.05,1),8)
luz((60,0,30),.25,0) if 0 else None
cam(1.6,54,3);rend('quarouble')
