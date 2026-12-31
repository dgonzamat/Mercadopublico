from clib import *
import sys
limpia()
if sys.argv[-1]=='nave':     # nave redonda con ventanas encendidas, posada en la ladera
    torno([(0,2.6),(1.2,2.5),(2.3,2.1),(3.1,1.5),(5.2,.95),(6.6,.35),(6.9,.0),(6.6,-.3),(5,-.9),(2.6,-1.35),(0,-1.45)],(0,0,0),.5,False,.3)
    for k in range(22):
        a=2*math.pi*k/22;o=caja((2.80*math.cos(a),2.80*math.sin(a),1.72),(.10,.50,.42),1,.3,.06,(0,38,0));o.rotation_euler=(0,math.radians(-32),a);o.data.materials.clear();o.data.materials.append(emisor(8))
    for k in range(18):a=2*math.pi*(k+.5)/18;luzbrillante((6.3*math.cos(a),6.3*math.sin(a),-.42),.17,14)
    for k in range(3):a=math.radians(30+120*k);tubo([(3*math.cos(a),3*math.sin(a),-1.1,.14,.14),(3.9*math.cos(a),3.9*math.sin(a),-2.4,.10,.10)],.3)
    luz((60,0,-40),.35,.10);camara((0,-30,2.2),(0,0,.1),29);saca('/tmp/ref/c/cap_nave.png',900,520,28,False)
else:                        # tres vecinos de espaldas, uno señala
    pon('male_casualsuit03','short04',CAS,[(1.0,.30),(0,.10)],SEN_,(-1.0,0,0),160);pon('female_casualsuit01','long01','young_caucasian_female',[(1.0,.62),(0,.16)],{**ARRIBA,**CAMINA,'upperarm01.R':(0,-30,20),'lowerarm01.R':(0,0,60)},(0,.35,0),195,dict(gender=0.,height=.4),'shoes01');pon('male_casualsuit05','short02',CAS,[(1.0,.18),(0,.35)],ARRIBA,(1.0,-.1,0),200)
    luz((60,0,170),1.1,.30);camara((0,-7,1.9),(0,0,.9),24);saca('/tmp/ref/c/cap_gente.png',900,640,28,False)
