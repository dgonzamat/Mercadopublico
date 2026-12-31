from be import *
limpia();luz((50,0,30),.5,.35);piso()
G={**BR,'upperleg01.L':(-6,5,0),'upperleg01.R':(8,-5,0),'neck01':(-10,0,0),'head':(-14,0,0)}
T={**G,'upperarm01.L':(-98,14,-14),'lowerarm01.L':(-34,0,-34),'upperarm01.R':(-98,-14,14),'lowerarm01.R':(-34,0,34)}
P={**G,'upperarm01.R':(-88,-10,0),'lowerarm01.R':(-6,0,0)}
r=pon('male_casualsuit03','short02','young_caucasian_male',[(1.0,.22),(0,.07)],P,(.55,4.6,0),172,dict(age=.5),dedos=45)[1]
bpy.context.view_layer.update();c=r.matrix_world@r.pose.bones['finger3-2.R'].tail;caja((c.x,c.y+.02,c.z+.06),(.10,.014,.20),.05,.3,.01);emi(caja((c.x,c.y+.004,c.z+.06),(.085,.012,.18),1,.3),1.6)
pon('female_casualsuit01','ponytail01','young_caucasian_female',[(1.0,.45),(0,.12)],G,(-.65,5.3,0),166,dict(age=.45,gender=0.))
cam(1.6,54,6);rend('plesetsk',ms=32)
