import sys;sys.path.insert(0,'/tmp/ref/bl')
from foto import *
limpia();atrapa(60,0) if False else None
tr=tubo([(-1.75,6.1,.24,.17,.17),(0,5.95,.25,.18,.18),(1.8,6.2,.23,.16,.16)],.22,.9,20,1);ruido(tr,.05,.3)
SE={**BR,'upperleg01.L':(-82,0,0),'upperleg01.R':(-82,0,0),'lowerleg01.L':(78,0,0),'lowerleg01.R':(78,0,0),'neck01':(-8,0,0),'head':(-8,0,0)}
for x,y,rz,ro,pe,z in((-1.05,6.3,188,'male_casualsuit02','short01',[(1.0,.6),(0,.2)]),(-.1,6.0,180,'male_casualsuit04','short04',[(1.0,.8),(0,.3)]),(.95,6.35,170,'male_casualsuit05','short02',[(1.0,.35),(0,.15)])):
    a=math.radians(rz)
    b,r,P=pon(ro,pe,CAS,z,SE,(x,y,0),rz,hz=-.42);r.location.y+=0
    if x==9:alcanza(r,'R',(.75,6.95,1.35),(0,0,-1),10)
luz((-62,0,14),5,.16);cam(1.5,.645,.40,45,1200,844);saca('fu.png',1200,844,48,False)
