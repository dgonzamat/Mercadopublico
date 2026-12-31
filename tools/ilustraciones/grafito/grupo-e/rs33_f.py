from be import *
limpia();hdri('small_hangar_01',.47,1.);piso()
# aparato metálico dañado sobre caballetes, a medio cubrir con una lona
X,Y=.35,10.5
o=torno([(0,1.05),(.5,1.02),(1.1,.86),(1.45,.62),(2.4,.42),(3.2,.16),(3.36,0),(3.2,-.12),(2.4,-.34),(1.2,-.5),(0,-.55)],(X,Y,1.35),.5,True,.32);ruido(o,.05,.7);o.rotation_euler=(math.radians(7),math.radians(-5),0)
for i in range(18):
    a=2*math.pi*i/18;tubo([(X+1.5*math.cos(a),Y+1.5*math.sin(a),1.98-.14*math.sin(a)*0+.0,.012,.012),(X+3.1*math.cos(a),Y+3.1*math.sin(a),1.55+math.sin(a)*.36,.012,.012)],.08,n=6,sub=0)
for x in(-1.9,0,1.9):
    for y in(-1.2,1.2):
        caja((X+x,Y+y,.86),(1.1,.16,.14),.35)
        for q in(-.42,.42):k=caja((X+x+q,Y+y,.42),(.09,.12,.86),.32);k.rotation_euler=(0,math.radians(-9 if q>0 else 9),0)
C={**BR,'upperleg01.L':(-6,6,0),'upperleg01.R':(6,-6,0)}
AT={**C,'upperarm01.L':(18,26,0),'lowerarm01.L':(-34,40,0),'upperarm01.R':(18,-26,0),'lowerarm01.R':(-34,-40,0),'neck01':(6,0,0)}
SN={**C,'upperarm01.R':(-66,-12,0),'lowerarm01.R':(-14,0,0)}
CU={**C,'upperarm01.L':(-44,8,0),'lowerarm01.L':(-52,0,24),'upperarm01.R':(-40,-10,0),'lowerarm01.R':(-66,0,-22),'neck01':(16,0,0),'head':(12,0,0)}
pon('male_elegantsuit01','fedora01' if 0 else 'short02',CAS,[(0,.09)],SN,(-2.35,6.3,0),158,dict(age=.62,weight=.6))
pon('male_elegantsuit01','short01',CAS,[(0,.20)],CU,(-1.45,6.0,0),172,dict(age=.6))
pon('male_elegantsuit01','short04',CAS,[(0,.05)],AT,(3.05,6.6,0),208,dict(age=.68,weight=.68))
cam(1.65,54,2);rend('rs33',ms=36)
