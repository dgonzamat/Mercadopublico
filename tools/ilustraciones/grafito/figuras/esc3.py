import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from figura import *
import random
def allagash():
    limpia();mar(120,(0,40,0),.12,.05)
    s=suelo(120,120,((3.,14.),),.08,(0,95,-.6));bosque(-70,70,42,60,260,(9,15),sem=4)
    # canoa con cuatro hombres
    can=tubo([(-2.6,0,.34,.02,.02),(-2.4,0,.20,.10,.16),(-1.6,0,.12,.33,.20),(0,0,.10,.43,.22),(1.6,0,.12,.33,.20),(2.4,0,.20,.10,.16),(2.6,0,.34,.02,.02)],.5,.4)
    for k,(x,rz,z) in enumerate(((-1.55,80,[(1.0,.6),(0,.1)]),(-.55,100,[(1.0,.25),(0,.1)]),(.5,84,[(1.0,.7),(0,.15)]),(1.5,96,[(1.0,.4),(0,.1)]))):
        b,r,P=pon(('male_casualsuit03','male_casualsuit01')[k%2],('short02','short04','short01','short03')[k],CAS,z,{**SEN,**BR,'lowerarm01.L':(-50,0,-10),'lowerarm01.R':(-50,0,10),'neck01':(-8,0,(-1)**k*10),'head':(-12,0,(-1)**k*30)},(x,0,-.38),rz,dict(age=.45))
        for q in (b,*P):pass
    luzbrillante((3.2,27,8.6),2.6,9,(1.25,1,.8),16000)
    bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=3.2,radius2=.8,depth=22,location=(1.4,13.5,4.4));c=bpy.context.object;c.rotation_euler=(Vector((3.2,27,8.6))-Vector((0,0,.2))).to_track_quat('Z','Y').to_euler();m=mat(1);b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Alpha'].default_value=.16;b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=.9;c.data.materials.append(m);c.visible_shadow=False
    luzbrillante((-11,41,.8),.6,14,(1,1,1.4),500)
    luz((40,0,150),.9,.10);camara((-2.4,-8.2,1.9),(.6,6,2.7),50);saca('allagash.png',1200,860,48,True)
def nancy():
    limpia();s=suelo(40,220,((.06,3.),),.22);hierba(s,.10,26000,.24,10)
    casa((-4.6,7.5,0),0,(9,6,3.4),.75,.18);
    for i in range(16):                                             # amarantos junto al muro
        x=1.2+(i%8)*.33;y=5.4+(i//8)*.4;tubo([(x,y,0,.012,.012),(x+random.uniform(-.06,.06),y,.75,.01,.01)],.12,n=6,sub=1);tubo([(x,y,.6,.05,.05),(x,y,.85,.07,.07),(x+.05,y-.03,1.1,.02,.02)],.10,n=8)
        for k in range(5):a=k*1.3+i;z=.2+k*.1;tubo([(x,y,z,.015,.006),(x+.12*math.cos(a),y+.12*math.sin(a),z+.02,.045,.006),(x+.24*math.cos(a),y+.24*math.sin(a),z-.05,.004,.004)],.18,n=6,sub=1)
    for i in range(30):x=-9+i*.62;caja((x+8.2,11,.6),(.10,.04,1.2),.8,.7)
    bosque(-14,16,14,24,26,(7,10),'copa',sem=6)
    P=[(0,.40)]+[(.75*math.cos(a),.40*math.sin(a)) for a in [math.pi/2-k*math.pi/40 for k in range(1,40)]]+[(0,-.40)]
    o=torno(P,(.55,1.0,1.42),.55,True,.10);o.data.materials.append(metal(.95,.03))
    for f in o.data.polygons:f.material_index=1 if f.center.z>0 else 0
    pon('male_casualsuit03','short04',CAS,[(1.0,.75),(0,.10)],{**BR,'upperarm01.R':(-42,-30,0),'lowerarm01.R':(-46,0,0),'neck01':(8,0,0),'upperleg01.L':(-8,6,0),'upperleg01.R':(9,-6,0)},(-1.05,1.05,0),78,dict(age=.55))
    luz((42,0,-35),3,.55);camara((-.7,-4.0,1.45),(-.1,1.5,1.12),50);saca('nancy.png',1200,860,56,True)
def bigmuddy():
    limpia();s=suelo(60,300,((.35,6.),(.08,.5)),.14);mancha(s,.06,.22,1.)
    bosque(-26,26,9,34,120,(9,15),'seco',sem=9);bosque(-26,26,14,34,60,(9,15),'copa',sem=11)
    auto((3.0,1.1,.02),204,.5,'sedan',1968,0)
    b,r=simio(.13,22000,.42,.20,dict(height=.78))
    pose(r,{**CAMINA,'spine03':(8,0,0),'upperarm01.L':(-34,24,0),'lowerarm01.L':(-40,0,-10),'upperarm01.R':(-16,-34,0),'head':(-8,0,0),'jaw':(18,0,0)});r.rotation_euler=(0,0,math.radians(32));r.location=(-1.6,5.2,0)
    for k,(x,y) in enumerate(((-1.4,7.0),(-1.9,6.3),(-1.2,4.5))):pass
    # faros del auto como única luz
    for x in(1.95,3.1):
        l=bpy.data.lights.new('f','SPOT');l.energy=2600;l.spot_size=1.1;l.spot_blend=.7;q=bpy.data.objects.new('f',l);q.location=(x-.9,-3.0,.9);q.rotation_euler=(Vector((-1.6,5.2,1.2))-q.location).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(q)
    luz((55,0,140),.5,.10);camara((1.0,-3.4,1.55),(-.1,4,1.35),58);saca('bigmuddy.png',1200,860,48,True)
def nullarbor():
    limpia();s=suelo(400,200,((.4,20.),),.16,(0,150,-.25));caja((0,150,-.02),(7,340,.04),.05,.9);caja((0,150,.005),(.14,340,.01),.8)
    for i in range(500):
        x=random.choice((-1,1))*random.uniform(4.4,45);y=random.uniform(-3,70);h=random.uniform(.15,.5);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=h,location=(x,y,h*.3-.1));o=bpy.context.object;o.scale=(1.2,1,.8);ruido(o,h*.9,h*.35);o.data.materials.append(mat(random.uniform(.10,.25),1))
    a=auto((-1.7,8,.34),0,.55,'sedan',1985,900);a.rotation_euler=(math.radians(3),0,0)
    luzbrillante((-1.7,8.2,2.55),.62,14,(1,1,1.15),900);torno([(.62,.0),(.66,-.25),(.50,-.52),(.30,-.62)],(-1.7,8.2,2.45),.7)
    luz((60,0,160),.25,.055);camara((3.4,-1.6,1.55),(-1.1,8,1.45),42);saca('nullarbor.png',1200,860,48,True)
globals()[sys.argv[1]]()
