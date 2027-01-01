import sys;sys.path.insert(0,'/tmp/ref/bl')
from figura import *
limpia();import random;random.seed(9)
# cigarro con bandas y antena; platillos alrededor: se pega sobre una foto de colinas con chubasco
L=6.0
prof=[(0,-L/2)]+[(.52*max(0,1-abs(2*z/L)**4.2)**.5,z) for z in [(-.5+i/60)*L for i in range(1,60)]]+[(0,L/2)]
o=torno(prof,(0,0,0),.52,False,.55);o.rotation_euler=(0,math.pi/2,0)
for x in(-1.9,-.95,0,.95,1.9):
    r=.52*(1-abs(2*x/L)**4.2)**.5+.006;b=torno([(r,-.13),(r,.13)],(x,0,0),.10,False,.6);b.rotation_euler=(0,math.pi/2,0)
tubo([(-2.9,0,.05,.02,.02),(-3.25,0,.32,.014,.014),(-3.45,0,.55,.008,.008)],.15,n=8,sub=0)
luz((55,0,30),2.4,.7);camara((1.2,-30,-3.5),(0,0,0),30,8);saca('cig.png',1400,300,48,False)
limpia()
torno([(0,.34),(.25,.33),(.42,.24),(.5,.10),(1.0,.0),(1.02,-.03),(.9,-.10),(.4,-.2),(0,-.22)],(0,0,0),.55,False,.5)
luz((55,0,30),2.4,.7);camara((1.2,-30,-4.5),(0,0,0),30,2.4);saca('plat.png',500,260,48,False)
