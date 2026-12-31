import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from figura import *
from figura import _cab,_gira
from esc4 import cielo,barra,np
import random
def allagash():
    limpia();mar(120,(0,40,0),.12,.05)
    s=suelo(120,120,((3.,14.),),.08,(0,95,-.6));bosque(-70,70,42,60,260,(9,15),sem=4)
    # canoa con cuatro hombres
    can=tubo([(-2.6,0,.34,.02,.02),(-2.4,0,.20,.10,.16),(-1.6,0,.12,.33,.20),(0,0,.10,.43,.22),(1.6,0,.12,.33,.20),(2.4,0,.20,.10,.16),(2.6,0,.34,.02,.02)],.5,.4)
    for k,(x,rz,z) in enumerate(((-1.55,80,[(.9,.85),(0,.25)]),(-.55,100,[(.9,.45),(0,.2)]),(.5,84,[(.9,.9),(0,.25)]),(1.5,96,[(.9,.55),(0,.2)]))):
        b,r,P=pon(('male_casualsuit03','male_casualsuit01')[k%2],('short02','short04','short01','short03')[k],CAS,z,{**SEN,**BR,'lowerarm01.L':(-50,0,-10),'lowerarm01.R':(-50,0,10),'neck01':(-8,0,(-1)**k*10),'head':(-12,0,(-1)**k*30)},(x,0,-.62),rz,dict(age=.45))
        a=(x-.05,-.46,.62) if k%2 else (x+.05,.46,.62)
        if k in(0,3):p=Vector((x+.12,-.46,.66));alcanza(r,'R' if k==3 else 'L',p,(0,0,-1),50);alcanza(r,'L' if k==3 else 'R',p+Vector((-.10,.12,.46)),(0,0,-1),50);barra(p+Vector((-.12,.14,.55)),p+Vector((.10,-.12,-.42)),.018,.75);caja(p+Vector((.15,-.18,-.62)),(.16,.03,.44),.75,.5,.01,(14,12,0))
        else:mira(r,(3.2,27,8.6))
    luzbrillante((3.2,27,8.6),2.6,9,(1.25,1,.8),16000)
    cielo(lambda X,Y:.62*np.exp(-((X+.62*(1-Y)/2)/(.07+.10*(1-Y)/2))**2)*np.clip((1-Y)*3,0,1)*np.clip((Y+1)*5,0,1),(1.13,14,3.1),9,6.6,.9)
    luzbrillante((-11,41,.6),.28,14,(1,1,1.6),500)
    luz((52,0,-25),1.6,.13);camara((-2.4,-8.2,1.9),(.6,6,2.7),50);saca('allagash.png',1200,860,48,True)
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
    bosque(-26,26,9,34,120,(9,15),'seco',sem=9);bosque(-26,26,14,34,60,(9,15),'copa',sem=11);fondo(38,.01,-4)
    auto((2.75,1.5,.02),204,.5,'sedan',1968,0)
    b,r=simio(.16,7000,.16,.07,dict(height=.85,weight=1.,muscle=1.,proportions=.1))
    mechones(b,.16)


    pose(r,{'upperleg01.L':(-34,3,0),'lowerleg01.L':(30,0,0),'upperleg01.R':(12,-3,0),'lowerleg01.R':(38,0,0),'spine05':(12,0,0),'spine03':(12,0,0),'spine01':(8,0,0),'neck01':(14,0,0),'head':(-26,0,0)})
    r.rotation_euler=(0,0,math.radians(48));r.location=(-1.1,3.7,0);bpy.context.view_layer.update()
    c=r.matrix_world@Vector((0,-1,0))-r.matrix_world@Vector((0,0,0));H=_cab(r,'upperarm01.L');alcanza(r,'L',H-c*.22-Vector((0,0,.74)),(0,0,-1),45);H=_cab(r,'upperarm01.R');alcanza(r,'R',H+c*.40-Vector((0,0,.64)),(0,0,-1),45)
    for k,(x,y) in enumerate(((-1.4,7.0),(-1.9,6.3),(-1.2,4.5))):pass
    # faros del auto como única luz
    for x in(1.95,3.1):
        l=bpy.data.lights.new('f','SPOT');l.energy=110;l.spot_size=1.1;l.spot_blend=.7;q=bpy.data.objects.new('f',l);q.location=(x-.9,-3.0,.9);q.rotation_euler=(Vector((-1.2,3.9,1.2))-q.location).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(q)
    luz((48,0,52),1.5,.10);camara((1.0,-3.4,1.55),(-.35,4,1.1),36);saca('bigmuddy.png',1200,860,48,True)
def nullarbor():
    limpia();s=suelo(400,200,((.4,20.),),.16,(0,150,-.25));caja((0,150,-.02),(7,340,.04),.05,.9);caja((0,150,.005),(.14,340,.01),.8)
    for i in range(500):
        x=random.choice((-1,1))*random.uniform(4.4,45);y=random.uniform(-3,70);h=random.uniform(.15,.5);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=h,location=(x,y,h*.3-.1));o=bpy.context.object;o.scale=(1.2,1,.8);ruido(o,h*.8,h*.7);o.data.materials.append(mat(random.uniform(.10,.25),1))
    a=auto((-1.7,8,.34),0,.55,'sedan',1985,900);a.rotation_euler=(math.radians(3),0,0)
    m=luzbrillante((0,-50,0),.1,9).data.materials[0]
    torno([(.0,.98),(.12,.94),(.27,.80),(.38,.58),(.42,.30),(.40,.02),(.34,-.18)],(-1.7,8.2,2.62),.9).data.materials[0]=m
    torno([(.36,-.16),(.35,-.22),(.27,-.42),(.16,-.60),(.10,-.72),(.11,-.80),(.17,-.86)],(-1.7,8.2,2.62),.42);q=[n for n in bpy.context.scene.objects if n.type=='MESH'][-1].data.materials[0];b=next(n for n in q.node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=.32
    l=bpy.data.lights.new('p','POINT');l.energy=700;l.shadow_soft_size=.5;q=bpy.data.objects.new('p',l);q.location=(-1.7,8.2,3.3);bpy.context.scene.collection.objects.link(q)
    cielo(lambda X,Y:.30*np.exp(-(np.hypot(X,Y)/.45)**2)*np.clip((1-np.hypot(X,Y))*4,0,1),(-2.43,9.6,3.2),4.4,5.0,.75)
    luz((60,0,160),.25,.055);camara((3.4,-1.6,1.55),(-1.1,8,1.45),42);saca('nullarbor.png',1200,860,48,True)
globals()[sys.argv[1]]()
