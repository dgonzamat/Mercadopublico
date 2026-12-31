from be import *
limpia();luz((40,0,40),3,.9)
for i,(e,s) in enumerate(((0,1),(0,-1),(2,1),(2,-1))):
    b,r,P=pon('male_casualsuit03','short01',CAS,[(1,.3),(0,.1)],BR,(-1.8+1.2*i,5,0),0);mano(r,40,e,'LR',s)
cam(1,50,0);rend('t',1000,500,12)
