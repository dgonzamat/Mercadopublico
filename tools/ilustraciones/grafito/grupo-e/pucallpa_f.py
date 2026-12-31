from be import *
limpia();luz((50,0,25),.8,.35);piso(120)
# canoa de madera, larga y baja
n=33;L=6.2;vs=[];fs=[];K=9
for i in range(n):
    t=i/(n-1)*2-1;W=.46*(1-abs(t)**3)+.03;z0=-.12+.34*abs(t)**4;H=.30+.24*abs(t)**3
    for k in range(K):
        a=math.pi*k/(K-1);vs.append((t*L/2,-W*math.cos(a),z0+H*(1-math.sin(a)**.8)))
for i in range(n-1):
    for k in range(K-1):fs.append((i*K+k,i*K+k+1,(i+1)*K+k+1,(i+1)*K+k))
me=bpy.data.meshes.new('c');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('c',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.20,.7))
for f in me.polygons:f.use_smooth=True
m=o.modifiers.new('s','SOLIDIFY');m.thickness=.05;o.location=(.1,8,0);o.rotation_euler=(0,0,math.radians(-14))
c,s=math.cos(math.radians(-14)),math.sin(math.radians(-14));w=lambda a,b,z:(.1+a*c-b*s,8+a*s+b*c,z)
for a in(-1.5,-.2,1.3):k=caja(w(a,0,.17),(.2,.78,.03),.3,.7);k.rotation_euler=(0,0,math.radians(-14))
# pescador solo, sentado, que alza la vista y se cubre con un brazo; red en la canoa
P={**SEN,'spine05':(-6,0,0),'neck01':(-10,0,0),'head':(-16,0,0),'upperarm01.R':(-26,-26,0),'lowerarm01.R':(-52,0,14),'upperarm01.L':(-26,26,0),'lowerarm01.L':(-52,0,-14)}
x,y,z=w(-.2,0,.19);r=pon('male_casualsuit04','short04','middleage_asian_male',[(1.0,.55),(0,.16)],P,(x,y,0),32,dict(age=.55),hz=0,dedos=55)[1]
bpy.context.view_layer.update();h=r.matrix_world@r.pose.bones['upperleg01.L'].head;r.location.z+=z+.12-h.z
bpy.context.view_layer.update();a,b=[r.matrix_world@r.pose.bones['wrist.'+q].tail for q in 'RL'];u=(b-a).normalized();p=lambda t:a+u*t+Vector((0,0,.0))
tubo([(*p(-.75),.018,.018),(*p(1.1),.018,.018)],.3,n=8,sub=0);tubo([(*p(1.08),.03,.02),(*p(1.2),.09,.02),(*p(1.55),.10,.02),(*p(1.72),.03,.01)],.3)
random_=__import__('random');random_.seed(1)
for i in range(9):bola(w(-1.9+random_.uniform(-.35,.35),random_.uniform(-.16,.16),.12+random_.uniform(0,.08)),.12,.4,(1.3,1,.6),.9)
punto((-1.8,11,4.),900,.6);punto((2.8,12,4.5),700,.6)
cam(1.5,46,0);rend('pucallpa',ms=30)
