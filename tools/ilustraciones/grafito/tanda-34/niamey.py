from base import *
limpia();atrapa(40)
# terraza cubierta: viga, dos pilares y muro bajo; un hombre de pie en el borde, otro se acerca
for x in(-2.45,2.62):caja((x,6.1,1.5),(.20,.20,3.2),.55,.9,.01)
caja((0,6.1,2.86),(9,.24,.20),.5,.9,.01)
for i in range(-9,10):caja((i*.5,4.4,3.02),(.07,4.2,.10),.4,.9)
caja((0,6.1,.36),(9,.18,.72),.6,.95,.02);caja((0,6.1,.75),(9,.26,.06),.7,.9,.01)
caja((0,3.5,-.05),(12,7,.1),.33,.9)
pon('male_casualsuit05','short02',CAS,[(1.0,.80),(0,.20)],ALZA|{'head':(-8,0,0),'neck01':(-5,0,0)},(.45,5.55,0),190)
pon('male_casualsuit03','short04',CAS,[(1.0,.62),(0,.10)],CAMINA,(1.42,4.75,0),146)
punto((-.8,.6,1.9),130,.5);luz((-62,0,20),.5,.05);cam(1.6,50,.54,1200,830);saca(O+'niamey.png',1200,830,56)
