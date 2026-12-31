from be import *
limpia();luz((55,0,-35),.55,.32)
F='young_caucasian_female';G2='middleage_caucasian_female'
B={**BR,'neck01':(-14,0,0),'head':(-20,0,0),'spine03':(-5,0,0)}
SE={**B,'upperarm01.L':(-118,10,0),'lowerarm01.L':(-10,0,0)};MA={**B,'upperarm01.R':(-46,-14,0),'lowerarm01.R':(-100,0,-40)}
Q=[(-1.55,4.6,196,'female_casualsuit01','long01',.5,B,.42),(-.95,4.1,186,'female_casualsuit02','bob01',.36,SE,.25),(-.42,4.7,176,'female_casualsuit01','ponytail01',.6,B,.18),(.16,4.2,170,'female_casualsuit02','long01',.22,MA,.5),(.72,4.75,176,'female_casualsuit01','bob02',.45,B,.3),(1.35,4.3,190,'female_casualsuit01','braid01',.3,B,.55)]
for x,y,rz,ro,pe,t,pz,ed in Q:
    pon(ro,pe,F if ed<.45 else G2,[(1.0,t),(0,.12)],pz,(x,y,0),rz-6,dict(age=.45+ed/4,gender=0.,height=.35+ed/3))
cam(1.5,46,3);rend('orcas',ms=30)
