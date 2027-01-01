import sys,random;sys.path.insert(0,'/tmp/ref/bl')
from figura import *
from t36_f import AR,BR,Y,M,F
O='/tmp/t36/esc/'
import os;os.makedirs(O,exist_ok=True)
def tejado():
    limpia();a=math.radians(32);random.seed(3)
    # faldón de pizarra que mira a la cámara, cumbrera en y=3, hileras de 22 cm
    def P(s,x,h=0):return Vector((x,3-(s)*math.cos(a)-0,2.2-s*math.sin(a)))+Vector((0,-math.sin(a),math.cos(a)))*h
    me=bpy.data.meshes.new('p');vs=[];fs=[];mi=[]
    for i in range(26):
        x=-5.2+(.17 if i%2 else 0)
        while x<5.2:
            w=.33;q=len(vs);h=random.uniform(.0,.012)
            if not(3.0<x<4.4 and 5<i<11):
                vs+=[P(i*.22,x,.005),P(i*.22,x+w,.005),P(i*.22+.25,x+w,.035+h),P(i*.22+.25,x,.035+h),P(i*.22+.25,x+w,0),P(i*.22+.25,x,0)];fs+=[(q,q+3,q+2,q+1),(q+3,q+5,q+4,q+2)];k=random.randrange(4);mi+=[k,k]
            x+=w+.008
    me.from_pydata([tuple(v) for v in vs],[],fs);o=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(o)
    for g in(.10,.13,.17,.22):me.materials.append(mat(g,.5))
    for f,k in zip(me.polygons,mi):f.material_index=k
    c=P(3,0,-.03);caja(tuple(c),(10.4,6.1,.03),.35,.9,0,(32,0,0))
    for s in range(6,12):caja(tuple(P(s*.22,3.7,.0)),(1.5,.05,.03),.7,.8,0,(32,0,0))   # listones a la vista: tejado a medio hacer
    tubo([(-5.2,3,2.24,.07,.07),(5.2,3,2.24,.07,.07)],.3,.5,16,0)
    caja((-3.6,2.7,2.55),(.75,.6,1.5),.45,.9,.02);caja((-3.6,2.7,3.33),(.9,.75,.1),.6,.9,.02)
    for k in(-.18,.18):tubo([(-3.6+k,2.7,3.35,.11,.11),(-3.6+k,2.7,3.7,.10,.10)],.3,n=20,sub=0)
    # escalera tendida
    for x in(1.95,2.35):
        p,q=P(.1,x,.08),P(5,x,.08);tubo([(*p,.022,.022),(*q,.022,.022)],.75,n=8,sub=0)
    for s in range(1,17):p,q=P(.1+s*.29,1.95,.08),P(.1+s*.29,2.35,.08);tubo([(*p,.015,.015),(*q,.015,.015)],.75,n=8,sub=0)
    def pie(s,x):v=P(s,x,.03);return tuple(v)
    b,r,_p=pon('male_worksuit01','short01',M,[(0,.42)],{**AR,'upperleg01.L':(-34,8,0),'lowerleg01.L':(40,0,0),'head':(-14,0,0)},pie(1.9,-.85),188);alcanza(r,'L',tuple(r.location+Vector((-.55,.35,1.95))),(0,0,-1))
    b,r,_p=pon('male_casualsuit04','short02',Y,[(1.02,.8),(0,.22)],{**AR,'upperleg01.R':(-34,-8,0),'lowerleg01.R':(40,0,0),'head':(-14,0,0)},pie(2.3,.75),170);alcanza(r,'R',tuple(r.location+Vector((.13,.17,1.68))),(1,0,-.3),12)
    b,r,_p=pon('male_casualsuit02','short01',Y,[(1.0,.6),(0,.15)],{**AR,'upperleg01.L':(-30,8,0),'lowerleg01.L':(36,0,0),'head':(-14,0,0)},pie(1.0,-2.15),176)
    luz((62,0,75),2.2,.55);camara((0,-5.6,2.6),(0,3,2.75),52);saca(O+'tejado.png',1200,800,36)
def patio_bo():
    limpia();random.seed(5)
    s=suelo(30,300,((.10,2.),(.03,.3)),.10,(0,8,0),.9);R=random.Random(9);vs=[];fs=[];mm=[]
    for _ in range(70000):
        y=-2.95+7.5*R.random()**2.2;x=R.uniform(-1,1)*(.25+(y+3)*.75)
        if math.hypot(x*.8,(y+1.84))<.15+.05*R.random() or (abs(x)<.15 and -2.6<y<-1.8 and R.random()<.8):continue
        h=R.uniform(.02,.07)*(1 if y<0 else 1.3);a=R.random()*6.28;w=.0022+.0009*(y+3);dx,dy=R.gauss(0,.5)*h,R.gauss(0,.5)*h;q=len(vs)
        vs+=[(x-w*math.cos(a),y-w*math.sin(a),-.04),(x+w*math.cos(a),y+w*math.sin(a),-.04),(x+dx*.4+w*.6,y+dy*.4,h*.6),(x+dx,y+dy,h)];fs+=[(q,q+1,q+2),(q,q+2,q+3)];k=R.randrange(3);mm+=[k,k]
    me=bpy.data.meshes.new('h');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('h',me);bpy.context.scene.collection.objects.link(o)
    for g in(.10,.22,.42):me.materials.append(mat(g,.35))
    for f,k in zip(me.polygons,mm):f.material_index=k
    bpy.context.view_layer.update()
    # piedra pálida y cristalina, hundida
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=.15,location=(-.03,-1.80,.085));o=bpy.context.object;o.scale=(.66,.5,.47);o.rotation_euler=(.3,.4,.5)
    R=random.Random(4)
    import bmesh;m=bmesh.new();m.from_mesh(o.data)
    for _ in range(26):
        n=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized();d=R.uniform(.100,.140)
        for v in m.verts:
            e=v.co.dot(n)-d
            if e>0:v.co-=n*e
    m.to_mesh(o.data);m.free();g=mat(.62,.10);b=next(x for x in g.node_tree.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=.05;o.data.materials.clear();o.data.materials.append(g)
    for f in o.data.polygons:f.use_smooth=False
    for k in range(46):
        t=R.uniform(0,6.28);d=R.uniform(.12,.22);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=R.uniform(.006,.02),location=(.0+d*math.cos(t),-1.80+d*math.sin(t),.035));q=bpy.context.object;ruido(q,.012,.02);q.data.materials.append(mat(.05,.9))
    casa((6.2,13,0),-22,(8.5,6.5,3.1),.62,.10,3.2);casa((-5.8,10.5,0),28,(6.5,4.5,2.2),.28,.12)
    for x0,y0,x1,y1 in((-7,6.0,-1.2,6.6),(-1.2,6.6,-1.0,9.8)):
        n=int(math.hypot(x1-x0,y1-y0)/1.5)+1
        for k in range(n+1):t=k/n;caja((x0+(x1-x0)*t,y0+(y1-y0)*t,.5),(.1,.1,1.1),.35)
        for z in(.35,.65,.95):tubo([(x0,y0,z,.03,.03),(x1,y1,z,.03,.03)],.4,n=8,sub=0)
    for x,y,rz in((-4.6,7.9,20),(-3.2,7.6,-30),(-2.5,8.6,10)):
        c=math.cos(math.radians(rz));q=math.sin(math.radians(rz));f=lambda u,z:(x+u*c,y+u*q,z)
        w=tubo([(*f(-.5,.62),.10,.12),(*f(-.35,.66),.23,.24),(*f(0,.64),.26,.26),(*f(.35,.68),.22,.23),(*f(.5,.74),.12,.14)],.75,.95);ruido(w,.05,.08)
        tubo([(*f(.45,.78),.09,.1),(*f(.62,.95),.08,.09),(*f(.80,.86),.045,.05)],.25)
        for u in(-.35,.33):
            for e in(-.1,.1):px,py,_=f(u,0);tubo([(px-e*q,py+e*c,.5,.04,.04),(px-e*q,py+e*c,0,.03,.03)],.15,n=8,sub=0)
    luz((-62,0,-12),1.6,.10);l=bpy.data.lights.new('a','AREA');l.energy=7;l.size=.8;z=bpy.data.objects.new('a',l);z.location=(-.6,-2.8,.9);z.rotation_euler=(Vector((0,-1.80,.08))-z.location).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(z)
    camara((0,-3.0,.34),(0,4,.62),56);saca(O+'patio_bo.png',1200,800,36)
def aldea_by():
    limpia();s=suelo(60,200,((.10,3.),),.07,(0,20,0),.95)
    for v,q,(x,y),rz in((('female_casualsuit01','long01',F,[(.95,.30),(0,.06)]),dict(gender=0.,weight=.6),(-.95,.1),176),(('male_casualsuit04','short02',M,[(1.0,.42),(0,.07)]),{},(.15,.5),185),(('female_casualsuit01','bob01',F,[(.95,.55),(0,.07)]),dict(gender=0.),(1.25,.2),192)):
        b,r,_p=pon(*v,{**AR,'neck01':(-10,0,0),'head':(-20,0,0)},(x,y,0),rz,q)
        if x==.15:alcanza(r,'L',(x-.50,y+.50,1.85),(0,0,-1))
        if x>1:alcanza(r,'R',(x+.10,y+.13,1.52),(1,0,-.4),15)
    casa((5.6,7.5,0),-35,(7,5.5,2.6),.35,.08,6);casa((-6.5,10,0),30,(6,5,2.4),.22,.06)
    for k in range(18):caja((-9+k*1.05,4.6,.55),(.09,.07,1.1),.30)
    for k in range(120):caja((-9.3+k*.155,4.62,.55),(.10,.02,random.uniform(.95,1.1)),.26)
    bosque(-38,38,34,48,90,(7,11),'copa');fondo(52,.004,0,7)
    luz((20,0,10),.55,.05);l=bpy.data.lights.new('a','AREA');l.energy=90;l.size=2;z=bpy.data.objects.new('a',l);z.location=(3.4,-1.2,2.6);z.rotation_euler=(Vector((0,.3,1))-z.location).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(z)
    camara((0,-5.4,1.25),(0,10,4.35),60);saca(O+'aldea_by.png',1200,800,32)
def piernas():
    limpia();b,r,P=pon('male_worksuit01',None,Y,[(0,.16)],{**SEN,'upperleg01.L':(-78,14,0),'upperleg01.R':(-78,-14,0),'lowerleg01.L':(34,0,0),'lowerleg01.R':(38,0,0)},(0,0,0),180)
    luz((40,0,-40),2.4,.7);b.modifiers and None;camara((0,.20,1.50),(0,.95,.35),78);saca(O+'piernas.png',1200,800,24)
for n in sys.argv[1:]:globals()[n]()
