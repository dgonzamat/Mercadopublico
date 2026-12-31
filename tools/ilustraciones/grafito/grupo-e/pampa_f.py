from be import *
limpia();hdri('nowhere_road',.275,.22);piso()
# figura de más de dos metros, de pura luz, sin rostro, con un brazo sobre la cabeza del testigo
b,r,P=pon('male_casualsuit01',None,None,[(0,1)],{**BR,'upperarm01.L':(0,38,0),'upperarm01.R':(-112,-6,0),'lowerarm01.R':(6,0,0)},(-2.55,8.0,0),66,dict(height=.9,weight=.35),None);r.scale=(1.08,1.08,1.12)
for o in(b,*P):
    o.data.materials.clear();o.data.materials.append(mat(1))
    for f in o.data.polygons:f.material_index=0
    emi(o,3)
punto((-2.4,7.4,1.7),260,.6);punto((-3.4,16,1.2),1500,.8)
ES=dict(age=.55)
ATR={**BR,'spine05':(0,0,0),'upperleg01.L':(-12,5,0),'lowerleg01.L':(18,0,0),'upperleg01.R':(16,-6,0),'lowerleg01.R':(12,0,0),'upperarm01.L':(-34,24,0),'lowerarm01.L':(-52,0,-10),'upperarm01.R':(-20,-26,0),'lowerarm01.R':(-46,0,10),'neck01':(-8,0,0),'head':(-14,0,0)}
pon('male_casualsuit03','short04',CAS,[(1.0,.26),(0,.12)],ATR,(-1.45,7.7,0),-68,dict(age=.58,weight=.62))
F='young_caucasian_female'
P2={**BR,'upperleg01.L':(-6,6,0),'upperleg01.R':(6,-6,0),'upperarm01.L':(-40,12,0),'lowerarm01.L':(-96,0,36),'upperarm01.R':(-40,-12,0),'lowerarm01.R':(-96,0,-36)}
pon('female_casualsuit01','long01',F,[(.98,.6),(0,.2)],P2,(.55,9.6,0),-46,dict(age=.5,gender=0.,height=.4))
cam(1.5,50,1);rend('pampa')
