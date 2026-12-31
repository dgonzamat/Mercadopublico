from fot import *;from figura import *
import random;R=random.Random(7)
limpia();w,h=1200,840;A=lee('del_',w,h,(0,0,1,.93))
yq,xq=np.mgrid[0:h,0:w].astype(float);dx,dy=674-25,573-140;L=math.hypot(dx,dy);nq=(-(xq-25)*dy+(yq-140)*dx)/L;mk=np.clip((17-abs(nq))/5,0,1);sg=np.where(nq>0,1,-1)*36
A=A*(1-mk)+mk*nd.map_coordinates(A,[yq+sg*dx/L,xq-sg*dy/L],order=1,mode='nearest')
A=A[60:760,330:1200];A=nd.zoom(A,(h/700,w/870),order=1)
cam(1.95,40,.52,w,h);luz((55,0,215),.10,.05)
def tela(x,y,rz,g=.7):                      # durmiente tapado con una sábana, sobre un catre de cuerda
    e=bpy.data.objects.new('c',None);bpy.context.scene.collection.objects.link(e);O=[]
    for sx in(-.42,.42):O.append(caja((sx,0,.40),(.06,1.95,.06),.16,.6,.02))
    for sy in(-.95,.95):O.append(caja((0,sy,.40),(.86,.06,.06),.16,.6,.02));O+=[caja((s*.42,sy,.2),(.07,.07,.42),.14,.6,.02) for s in(-1,1)]
    O.append(caja((0,0,.41),(.80,1.85,.03),.45,.9));b=tubo([(0,-.86,.50,.05,.05),(0,-.80,.55,.13,.13),(0,-.62,.53,.10,.09),(0,-.45,.56,.24,.14),(0,-.1,.55,.22,.14),(.03,.15,.55,.20,.12),(.05,.5,.53,.15,.09),(.04,.8,.52,.11,.08),(.02,.92,.55,.10,.12),(0,.98,.5,.03,.03)],g);ruido(b,.05,.16);O.append(b);O.append(caja((0,.12,.45),(.74,1.6,.03),g,.95,.01))
    for o in O:o.parent=e
    e.location=(x,y,0);e.rotation_euler=(0,0,math.radians(rz))
s=caja((0,4.2,-.1),(16,9.2,.2),.34,.95);mancha(s,.22,.42,1.5)
p=caja((0,8.8,.45),(16,.26,.92),.45,.95);mancha(p,.30,.52,1.2);caja((0,8.8,.93),(16,.40,.08),.55,.95)
tela(-1.9,7.0,76);tela(.75,6.1,84,.8);tela(2.6,7.6,98,.62)
b,r=simio(.075,15000,.045,.16);r.scale=(.88,)*3
pose(r,{**CUCLI,'spine05':(24,0,0),'head':(-22,0,14)});r.rotation_euler=(0,0,math.radians(-14));bpy.context.view_layer.update()
zz=min((r.matrix_world@r.pose.bones[k].tail).z for k in('foot.L','foot.R'));r.location=(.75,8.72,.97-zz+.04)
pon('male_casualsuit02','short02','young_asian_male',[(1.0,.62),(0,.3)],{**BR,'upperarm01.R':(-60,-40,0),'lowerarm01.R':(-60,0,0),'upperarm01.L':(-24,30,0),'lowerarm01.L':(-40,0,0),'upperleg01.L':(-16,6,0),'upperleg01.R':(12,-6,0),'lowerleg01.R':(10,0,0)},(-1.05,4.5,0),200,{},'shoes01')
r2=[o for o in bpy.data.objects if o.type=='ARMATURE'][-1];q=r2.matrix_world@r2.pose.bones['wrist.R'].tail;pass
foco((2.4,6.4,3.4),190,.5);foco((-2.5,2.2,3.4),60,.6)
for o in bpy.data.objects:
    if o.type=='LIGHT':o.visible_glossy=False
y,x=np.mgrid[0:h,0:w];g0=nd.gaussian_filter(A,2);lb,_=nd.label((g0>.80)&(y<420));sk=lb==lb[4,300];sk=nd.gaussian_filter(nd.binary_closing(np.pad(sk,9,mode='edge'),iterations=4)[9:-9,9:-9].astype(float),1.4)
xs,ys=P(.75,8.7,1.5);g=np.exp(-(((x-xs)/330)**2+((y-ys)/240)**2));B=A**1.4*(.26+.75*g);B=B*(1-sk)+sk*(.15+.12*y/400+.30*g)
junta('delhi',np.clip(B,0,1))
