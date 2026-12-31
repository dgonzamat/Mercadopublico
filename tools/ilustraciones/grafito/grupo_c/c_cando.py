from clib import *;from pan import *
limpia();hdri('dreifaltigkeitsberg',.62,.28);sombra()
caja((0,10,-.045),(400,5.2,.10),.12,.9);
for k in range(-12,13):caja((k*3.2,10,.012),(1.5,.12,.01),.7)
auto((-2.4,8.6,0),78,.55,'sedan',1988,300)
pon('male_casualsuit05','short01',CAS,[(1.0,.14),(0,.08)],{**SEN_},(1.1,7.0,0),196)
pon('female_casualsuit02','bob01','middleage_caucasian_female',None,{**ARRIBA,'upperarm01.L':(-46,20,0),'lowerarm01.L':(-118,0,10)},(2.15,7.35,0),188,dict(gender=0.,height=.42),'shoes01')
cam(1.5,58,9);junta('/tmp/ref/c/cando',1200,820,26,lambda A:A*.7)
