import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from figura import *
def cam():luz((48,0,-60),2.6,.55);camara((3.2,5.2,1.5),(0,.05,.95),18)
G=lambda n:(math.radians(n))
limpia();b,r,P=humano(('male_elegantsuit01','shoes03','fedora_cocked'),'short01',dict(age=.95,weight=.62,height=.45),'old_caucasian_male')
tinta(P[0],[(0,.12)]);tinta(P[2],[(0,.05)])
pose(r,{**SEN,'spine05':(10,0,0),'spine03':(8,0,0),'neck01':(-8,0,0),'upperarm01.L':(-28,40,0),'upperarm01.R':(-28,-40,0),'lowerarm01.L':(-48,0,-12),'lowerarm01.R':(-48,0,12)})
cam();saca('wolski.png',600,760)
for k,giro in(('s1',16),('s2',-22)):
    limpia();b,r,P=humano(('male_casualsuit01','shoes03'),None,dict(age=.5,weight=.32,height=.3,muscle=.45),'young_asian_male');tinta(P[0],[(0,.40)]);tinta(P[1],[(0,.3)])
    pose(r,{**SEN,'spine05':(6,0,0),'spine03':(8,0,0),'neck01':(0,0,giro/2),'head':(0,0,giro),'upperarm01.L':(-22,44,0),'upperarm01.R':(-22,-44,0),'lowerarm01.L':(-52,0,-22),'lowerarm01.R':(-52,0,22)})
    cam();saca(k+'.png',600,760)
