from clib import *
limpia()   # objeto entre cono y disco, con patas de apoyo, muy luminoso
torno([(0,1.25),(.10,1.20),(.32,.80),(.62,.38),(1.05,.12),(1.55,-.02),(1.6,-.08),(1.5,-.16),(.9,-.28),(0,-.32)],(0,0,0),.95,False,.25)
torno([(1.62,-.055),(1.62,-.105)],(0,0,0),.2)
for k in range(4):
    a=math.radians(45+90*k);tubo([(.75*math.cos(a),.75*math.sin(a),-.25,.05,.05),(1.05*math.cos(a),1.05*math.sin(a),-.85,.035,.035)],.3,.3,10,0);torno([(0,.03),(.15,.02),(.16,-.02),(0,-.03)],(1.05*math.cos(a),1.05*math.sin(a),-.87),.3)
luz((48,0,-50),1.5,.38);camara((-1.0,-8,-.9),(0,0,.12),28);saca('/tmp/ref/c/candarli_o.png',800,700,32,False)
