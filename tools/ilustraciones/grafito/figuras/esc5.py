import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from figura import *
from figura import _cab,_gira
from esc4 import cielo,barra,ALZA,cerros,np
import random
def gorra(r,L,g=.10):
    mira(r,L);e=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;v=(Vector(L)-e);v.z=0;v.normalize();h=e-v*.085+Vector((0,0,.105));torno([(0,.075),(.13,.07),(.150,.05),(.112,.0),(.112,-.035)],h,g);caja(h+v*.13+Vector((0,0,-.03)),(.17,.09,.012),.03,.3,.005,(-12,0,math.degrees(math.atan2(v.y,v.x))-90));return e
def arma(r,O,corta=False):
    e=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;v=(Vector(O)-e).normalized();la=v.cross(Vector((0,0,1))).normalized()
    if corta:
        a=e+v*.50-Vector((0,0,.12))+la*.05;barra(a+Vector((0,0,.05)),a+v*.17+Vector((0,0,.05)),.014,.06);barra(a-Vector((0,0,.05)),a+Vector((0,0,.05)),.018,.05);alcanza(r,'R',a-v*.05,(la.x,la.y,-1),50);alcanza(r,'L',a-v*.07-la*.03-Vector((0,0,.02)),(-la.x,-la.y,-1),45);return
    H=_cab(r,'upperarm01.R');g0=H+v*.10-la*.05+Vector((0,0,.06));tubo([(*(g0-v*.02-Vector((0,0,.05))),.016,.06),(*(g0+v*.18-Vector((0,0,.02))),.018,.04),(*(g0+v*.34),.02,.028),(*(g0+v*.62),.02,.022)],.12,.5,12);barra(g0+v*.30+Vector((0,0,.025)),g0+v*1.10+Vector((0,0,.025)),.013,.05)
    alcanza(r,'R',g0+v*.20-Vector((0,0,.06))+la*.05,(la.x,la.y,-.5),45);alcanza(r,'L',g0+v*.50-Vector((0,0,.07))-la*.03,(0,0,-1),40);mira(r,O,.8)
def pose_mono(r,rz,loc,d):
    pose(r,{**d,'spine05':(10,0,0),'spine03':(8,0,0)});r.rotation_euler=(0,0,math.radians(rz));r.location=loc;bpy.context.view_layer.update()
def foco(p,q,w,ang=.8):
    l=bpy.data.lights.new('f','SPOT');l.energy=w;l.spot_size=ang;l.spot_blend=.8;o=bpy.data.objects.new('f',l);o.location=p;o.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(o)
def grupo(O,loc,rz,esc=1):
    e=bpy.data.objects.new('g',None);bpy.context.scene.collection.objects.link(e)
    for o in O:o.parent=e
    e.location=loc;e.rotation_euler=(0,0,math.radians(rz));e.scale=(esc,)*3;bpy.context.view_layer.update();return e
def lakeworth():
    limpia();s=suelo(60,240,((.4,5.),(.07,.4)),.16)
    for v in s.data.vertices:v.co.z+=1.7*(1/(1+math.exp(-(v.co.y-9.3)*2.2)))
    hierba(s,.22,15000,.16,8);bosque(-26,26,16,34,60,(6,10),'copa',sem=5);fondo(40,.01,-4)
    b,r=simio(.30,9000,.30,.05,dict(height=.9,weight=.9,muscle=1.,proportions=.2));mechones(b,.24,.7,.09)
    pose_mono(r,-6,(.55,10.6,1.62),{'upperleg01.L':(-20,8,0),'lowerleg01.L':(22,0,0),'upperleg01.R':(10,-8,0)})
    r.scale=(1.18,1.18,1.06);bpy.context.view_layer.update();W=Vector((1.38,10.10,4.05));alcanza(r,'L',W+Vector((.02,.05,-.33)),(1,0,-.3),45);alcanza(r,'R',W+Vector((-.36,.0,-.05)),(-.4,-1,0),45)
    bpy.ops.mesh.primitive_torus_add(major_radius=.27,minor_radius=.10,location=W,rotation=(1.25,.25,0));o=bpy.context.object;o.data.materials.append(mat(.03));bpy.ops.object.shade_smooth();bpy.ops.mesh.primitive_cylinder_add(radius=.19,depth=.12,location=W,rotation=(1.25,.25,0));bpy.context.object.data.materials.append(mat(.12,.4))
    auto((-3.4,4.6,.0),200,.55,'sedan',1965,0);auto((4.0,5.2,.0),158,.3,'sedan',1968,0)
    for x,y,rz,g,p,k in((-.95,3.1,170,.6,'short02','male_casualsuit03'),(.25,2.5,188,.35,'short04','male_casualsuit01'),(1.55,3.4,205,.75,'short01','male_casualsuit04')):
        b,r,P=pon(k,p,CAS,[(1.0,g),(0,.14)],ALZA,(x,y,0),rz,dict(age=.42));mira(r,W-Vector((0,0,.5)))
        if x<0:h=_cab(r,'upperarm01.L');alcanza(r,'L',h+Vector((-.1,.35,.42)),(-1,0,0),0)
    foco((-2.6,6.6,.8),(.5,10.6,2.6),420);foco((3.2,7.2,.8),(.5,10.6,2.6),260)
    luz((52,0,-30),.6,.10);camara((.35,-3.0,1.75),(.45,9,2.15),36);saca('lakeworth.png',1200,860,56,True)
def mapinguari():
    limpia();s=suelo(50,260,((.4,4.),(.08,.4)),.14);hierba(s,.30,12000,.14,8);bosque(-24,24,10,30,60,(13,22),'copa',sem=12);fondo(36,.02,-4)
    def palma(x,y,H,n=15,caida=0,sem=1):
        R=random.Random(sem);T=Vector((x+caida*H,y,H*(1-caida*.35)));tubo([(x,y,-.2,.17,.17),(x+caida*H*.4,y,H*.5*(1-caida*.1),.12,.12),(*T,.10,.10)],.16)
        for i in range(n):
            a=6.283*i/n+R.uniform(-.2,.2);L=R.uniform(2.0,2.9);d=Vector((math.cos(a),math.sin(a),0));P=lambda t:T+d*L*t+Vector((0,0,.9*t-1.9*t*t));barra(P(0),P(.5),.022,.10);barra(P(.5),P(1),.014,.10,.006)
            vs=[];fs=[];u=d.cross(Vector((0,0,1)))
            for k in range(1,24):
                t=k/24;w=.62*math.sin(math.pi*min(1,t*1.05+.05))
                for sg in(-1,1):q=P(t);n0=len(vs);vs+=[q,q+d*.05,q+u*sg*w+d*.22-Vector((0,0,.22*w+.1))];fs.append((n0,n0+1,n0+2))
            me=bpy.data.meshes.new('h');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('h',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(R.uniform(.10,.28)))
    palma(2.0,6.6,3.0,14,.30,4);palma(-4.6,9.5,6.2,16,.02,2);palma(5.6,11,7.0,16,-.02,7);palma(-7.5,12,5.2,14,0,9)
    b,r=simio(.34,9000,.12,.05,dict(height=.72,weight=1.,muscle=1.,proportions=.1));mechones(b,.11,.7,.09)
    pose(r,{'upperleg01.L':(-22,10,0),'lowerleg01.L':(26,0,0),'upperleg01.R':(6,-10,0),'lowerleg01.R':(10,0,0),'spine05':(8,0,0)})
    for S in 'LR':_gira(r,'foot.'+S,Matrix.Rotation(math.radians(165),3,'Z').to_quaternion())            # pies «vueltos hacia atrás»
    r.rotation_euler=(0,0,math.radians(20));r.location=(-.15,5.6,.02);bpy.context.view_layer.update()
    A=Vector((1.35,5.95,1.95));alcanza(r,'L',A,(.6,0,-1),35);alcanza(r,'R',_cab(r,'upperarm01.R')+Vector((-.10,-.42,-.30)),(-1,0,-.6),30)
    for S in 'LR':
        w=_cab(r,'wrist.'+S);f=_cab(r,'finger3-1.'+S);d=(f-w).normalized();u=(_cab(r,'finger2-1.'+S)-_cab(r,'finger5-1.'+S)).normalized()
        for k in(-1,0,1):q=f+u*k*.035;tubo([(*q,.016,.016),(*(q+d*.10-Vector((0,0,.015))),.013,.013),(*(q+d*.19-Vector((0,0,.07))),.002,.002)],.7,.3,10)
    luz((44,0,-48),2.4,.20);camara((.65,-.9,1.35),(.62,5.6,1.28),42);saca('mapinguari.png',1200,860,56,True)
def loveland():
    limpia();s=suelo(60,240,((.35,5.),(.06,.4)),.14);caja((-1.0,20,.10),(6.2,70,.10),.09,.75)
    for y in range(1,40,3):caja((-1.0,y,.156),(.12,1.4,.004),.8)
    for v in s.data.vertices:
        if v.co.x>4.2:v.co.z-=(v.co.x-4.2)*.45
    hierba(s,.30,14000,.15,8);bosque(6,24,8,40,40,(8,13),'seco',sem=3);bosque(-24,-7,10,40,40,(8,13),'copa',sem=6);fondo(48,.01,-4)
    for y in range(2,34,3):caja((3.0,y+5,.45),(.14,.14,.95),.35)
    caja((2.9,22,.72),(.05,40,.30),.65,.4)
    # animal escamoso sin cola, 60 a 90 cm, con la lengua fuera
    O=[tubo([(.36,0,.22,.02,.03),(.33,0,.21,.09,.08),(.18,0,.19,.135,.105),(.0,0,.19,.145,.11),(-.18,0,.23,.11,.10),(-.30,0,.29,.075,.08),(-.40,0,.33,.075,.075),(-.50,0,.33,.055,.050),(-.56,0,.32,.02,.02)],.13,.35,40)]
    ruido(O[0],.022,.018,'VORONOI');ruido(O[0],.02,.06)
    O.append(tubo([(-.30,0,.25,.02,.05),(-.38,0,.23,.02,.07),(-.46,0,.27,.015,.03)],.18,.5,14))
    for i in range(15):x=.30-i*.045;z=.30+(.10*max(0,(-x-.05)/.35) if x<-.05 else -.02*max(0,x)*4);h=.045 if x<0 else .03;bpy.ops.mesh.primitive_cone_add(vertices=8,radius1=.012,depth=h*2,location=(x,0,z+h*.7),rotation=(0,.35,0));q=bpy.context.object;q.data.materials.append(mat(.3));O.append(q)
    for sx,sg in((-.16,1),(-.16,-1),(.22,1),(.22,-1)):
        O.append(tubo([(sx,sg*.10,.19,.045,.045),(sx+(.05 if sx>0 else .02),sg*.20,.17,.036,.036),(sx-.04,sg*.24,.05,.024,.024),(sx-.09,sg*.26,.012,.030,.012)],.14,.4,14))
        for k in(-1,0,1):O.append(tubo([(sx-.09,sg*.26+k*.018,.012,.008,.008),(sx-.16,sg*(.26)+k*.045,.006,.004,.004)],.12,.4,8,1))
    for sg in(-1,1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.018,location=(-.435,sg*.066,.355));q=bpy.context.object;q.data.materials.append(mat(.9,.05));O.append(q);O.append(tubo([(-.55,0,.31,.007,.004),(-.66,sg*.004,.295,.006,.003),(-.72,sg*.028,.30,.002,.002)],.75,.3,8))
    e=grupo(O,(.55,4.6,.15),62,1.12)
    auto((-2.9,10.6,.15),14,.75,'sedan',1970,650);caja((-2.9,10.8,1.72),(1.1,.28,.14),.6,.2,.04)
    A=Vector((.55,4.6,.35));b,r,P=pon('male_casualsuit04','short02',CAS,[(1.0,.32),(0,.10)],ALZA,(-1.05,8.6,.15),-28,dict(age=.3));gorra(r,A,.10);arma(r,A,True)
    foco((-1.6,-1.5,2.4),(.55,4.6,.2),60,.5);luz((55,0,40),.7,.10);camara((1.25,1.15,.85),(-.35,7,.82),52);saca('loveland.png',1200,860,56,True)
def perro(loc,rz,esc=1,g=.14):
    """Perro flaco y pequeño, de cabeza grande y hocico puntiagudo, a la carrera."""
    O=[tubo([(.40,0,.47,.03,.04),(.33,0,.46,.095,.115),(.14,0,.43,.085,.10),(-.08,0,.43,.105,.145),(-.26,0,.46,.10,.14),(-.38,0,.53,.085,.105),(-.47,0,.57,.08,.09)],g,.6,28),
       tubo([(-.36,0,.58,.06,.07),(-.45,0,.62,.112,.112),(-.56,0,.61,.098,.090),(-.66,0,.57,.052,.050),(-.79,0,.545,.032,.028),(-.83,0,.545,.012,.012)],g,.6,24),
       tubo([(.38,0,.48,.028,.028),(.52,0,.50,.024,.024),(.68,0,.44,.016,.016),(.80,0,.45,.004,.004)],g,.7,12)]
    for sg in(-1,1):O.append(tubo([(-.44,sg*.065,.69,.040,.016),(-.42,sg*.10,.77,.034,.012),(-.40,sg*.13,.83,.006,.004)],g*.7,.7,12));O.append(caja((-.60,sg*.070,.635),(.022,.014,.020),1,.05,.006))
    for x,sg,a,b in((-.26,1,-.20,-.36),(-.24,-1,.08,.02),(.30,1,.16,.36),(.28,-1,-.08,-.14)):
        z=.40;q=.075 if x>0 else .045;O.append(tubo([(x,sg*.07,z,q,q*1.4),(x+a*.6,sg*.08,z*.62,.038,.042),(x+(a+b)/2,sg*.08,z*.32,.022,.022),(x+b,sg*.08,.035,.020,.020),(x+b-.06,sg*.08,.02,.028,.016)],g,.7,14))
    for q in O[:2]:ruido(q,.012,.05)
    pelaje(O[0],.03,3000,g,8);return grupo(O,loc,rz,esc)
def oveja(loc,rz,sem=1,g=.65):
    c=tubo([(.50,0,.62,.05,.06),(.42,0,.62,.20,.20),(.05,0,.60,.25,.25),(-.35,0,.64,.21,.22),(-.50,0,.74,.10,.12)],g*.8,.9,24);pelaje(c,.075,5000,g,12);mechones(c,g*.8,.9,.03)
    O=[c,tubo([(-.46,0,.78,.09,.10),(-.60,0,.88,.085,.095),(-.72,0,.83,.060,.065),(-.82,0,.76,.040,.040),(-.84,0,.755,.015,.015)],.20,.7,20)]
    for sg in(-1,1):
        O.append(tubo([(-.58,sg*.07,.92,.02,.03),(-.57,sg*.16,.91,.012,.032),(-.58,sg*.21,.87,.003,.006)],.20,.7,10))
        for x in(-.33,.33):O.append(tubo([(x,sg*.11,.42,.045,.045),(x+.01,sg*.11,.22,.024,.024),(x,sg*.11,.02,.028,.028)],.18,.7,10))
    return grupo(O,loc,rz)
def leonf():
    limpia();O=Vector((1.6,4.9,.0))
    b,r,P=pon('male_casualsuit03','short02',ASI,[(1.0,.75),(0,.14)],{**ALZA,'spine05':(4,0,0)},(-1.25,2.4,0),214,dict(age=.6,height=.4));arma(r,O)
    h=_cab(r,'head',True);torno([(0,.09),(.08,.085),(.10,.05),(.105,.0),(.22,-.012),(.225,-.02)],h+Vector((0,0,-.02)),.55)
    luz((55,0,-60),1.6,.25);camara((-1.25,-1.6,1.5),(-1.25,2.4,.95),30);saca('leonf.png',900,1200,56)
def eclipsef():
    limpia()
    L=Vector((40,298,106));b,r,P=pon('male_casualsuit04','short04',ASI,[(1.0,.62),(0,.16)],ALZA,(.25,2.0,0),186,dict(age=.45,height=.4));e=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;mira(r,L)
    e=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;v=(L-e).normalized();la=v.cross(Vector((0,0,1))).normalized();u=la.cross(v);c=e+v*.16+la*.03;Rr=Matrix((la,v,u)).transposed().to_euler();G=[math.degrees(k) for k in Rr]
    caja(c+v*.05,(.10,.34,.15),.06,.35,.02,G);barra(c+v*.20,c+v*.34,.045,.10);caja(c-la*.075+u*.01,(.05,.20,.10),.12,.4,.015,G);barra(c+u*.09-v*.05,c+u*.09+v*.14,.018,.1)
    alcanza(r,'R',c+la*.10-u*.06+v*.06,(la.x,la.y,-1),45);alcanza(r,'L',c-la*.07-u*.12+v*.18,(-la.x,-la.y,-1),35)
    luz((50,0,20),.5,.12);camara((.25,-1.6,1.6),(.25,2.0,1.35),34);saca('eclipsef.png',1000,1000,56)
def leon():
    limpia();s=suelo(50,240,((.25,5.),(.05,.4)),.22);hierba(s,.10,9000,.2,8);bosque(-24,24,17,34,40,(6,11),'copa',sem=15);fondo(40,.01,-4)
    for i in range(-6,7):barra((i*1.15,8.2+.10*math.sin(i*3),-.1),(i*1.15,8.2,1.35),.055,.35)
    for z in(.45,.85,1.2):barra((-7,8.2,z),(7,8.2,z+.03),.035,.45)
    for x,y,rz,k in((-2.3,9.5,25,1),(-1.0,9.9,-20,2),(.5,9.6,170,3),(1.9,10.0,200,4),(3.2,9.4,155,5)):oveja((x,y,0),rz,k)
    O=Vector((1.0,4.9,.45))
    b,r,P=pon('male_casualsuit03','short02',ASI,[(1.0,.75),(0,.14)],{**ALZA,'spine05':(4,0,0)},(-1.25,2.4,0),214,dict(age=.6,height=.4));arma(r,O)
    h=_cab(r,'head',True);torno([(0,.09),(.08,.085),(.10,.05),(.105,.0),(.22,-.012),(.225,-.02)],h+Vector((0,0,-.02)),.55)
    foco((3.6,.2,2.6),(.4,6.4,.5),420,1.0);luz((50,0,-35),.8,.09);camara((-.35,-1.7,1.55),(-.05,6.4,.62),46);saca('leon.png',1200,860,56,True)
def eclipse():
    limpia();o=suelo(20,2,(),.30,(0,-5.2,0));caja((0,4.8,.45),(20,.22,.9),.35);R=random.Random(8)
    for k in range(70):
        x=R.uniform(-90,90);y=R.uniform(50,170);h=R.uniform(4,15) if R.random()<.85 else R.uniform(16,30);caja((x,y,h/2-12),(R.uniform(6,14),8,h),R.uniform(.03,.12),.9)
    caja((-38,120,8),(9,9,40),.05);caja((-38,120,31),(6,6,8),.05);barra((-38,120,34),(-38,120,46),.5,.05);cerros(260,700,36,.03,4,-12)
    for x,y in((-6.8,7),(6.4,8)):caja((x,y,1.6),(1.3,1.3,1.9),.15,.8,.1)
    def f(X,Y):
        r=np.hypot(X,Y);t=np.arctan2(Y,X);c=np.exp(-(r-.27)/.09)*(r>.27)*1.1+np.exp(-(r-.27)/(.10+.13*np.abs(np.cos(t-.4))**3))*(r>.27)*.6;return .8*c*np.clip((1-r)*4,0,1)
    cielo(f,(-24,300,132),66,66,1.);bpy.ops.mesh.primitive_circle_add(vertices=96,radius=9.0,fill_type='NGON',location=(-24,299,132),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mat(.0,1))
    # objeto inmóvil: medio disco brillante con base oscura
    def ob(X,Y):r=np.hypot(X/.52,Y/.46);return np.where((r<1)&(Y>-.05),1.3,0)+0*r+.0*np.exp(-(np.hypot(X,Y)/.6)**2)*np.clip((1-np.hypot(X,Y))*4,0,1)*((r>=1)|(Y<-.24))
    cielo(ob,(40,298,106),20,20,1.);bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(40,297,104.6));o=bpy.context.object;o.scale=(5.4,1,1.5);o.data.materials.append(mat(0,1))
    L=Vector((40,298,106));b,r,P=pon('male_casualsuit04','short04',ASI,[(1.0,.62),(0,.16)],ALZA,(.25,2.0,0),186,dict(age=.45,height=.4));e=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;mira(r,L)
    e=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;v=(L-e).normalized();la=v.cross(Vector((0,0,1))).normalized();u=la.cross(v);c=e+v*.16+la*.03;Rr=Matrix((la,v,u)).transposed().to_euler();G=[math.degrees(k) for k in Rr]
    caja(c+v*.05,(.10,.34,.15),.06,.35,.02,G);barra(c+v*.20,c+v*.34,.045,.10);caja(c-la*.075+u*.01,(.05,.20,.10),.12,.4,.015,G);barra(c+u*.09-v*.05,c+u*.09+v*.14,.018,.1)
    alcanza(r,'R',c+la*.10-u*.06+v*.06,(la.x,la.y,-1),45);alcanza(r,'L',c-la*.07-u*.12+v*.18,(-la.x,-la.y,-1),35)
    for x,y,rz,g,p,k,pz in((-2.0,3.2,168,.75,'short02','male_casualsuit03',{}),(2.5,3.3,196,.4,'short01','male_casualsuit01',{})):
        b,r,P=pon(k,p,ASI,[(1.0,g),(0,.18)],ALZA,(x,y,0),rz,dict(age=.55,height=.35));mira(r,L)
        if x>0:h=_cab(r,'upperarm01.R');alcanza(r,'R',h+(L-h).normalized()*.50,(1,0,-1),30)
    luzbrillante((-5,-5,5),.1,1,(1,1,1),300);luz((50,0,20),.35,.045);camara((.1,-3.3,1.75),(1.0,30,8.6),58);saca('eclipse.png',1200,860,56,True)
def kelso():
    limpia();s=suelo(70,240,((.5,7.),(.06,.5)),.40);hierba(s,.10,9000,.35,8);cerros(170,500,34,.20,3);cerros(120,420,14,.30,9)
    casa((-7.2,16,0),18,(9.5,6,3.3),.72,.16);e=caja((-3.3,15.4,5.2),(.9,.9,1.3),.7);torno([(0,.9),(.7,0),(.72,-.05)],(-3.3,15.4,5.9),.15);barra((9.2,22,0),(9.2,22,7),.07,.8)
    for i in range(20):caja((-9+i*1.1,9.6,.5),(.09,.05,1.0),.85)
    for z in(.35,.8):caja((1.4,9.6,z),(21,.04,.08),.8)
    # nave negra con forma de barco: mástil corto, pontón encima, dos velas por lado, caja debajo y hélice en la popa
    O=[tubo([(-4.6,0,.55,.05,.10),(-4.0,0,.30,.38,.42),(-2.0,0,.0,.82,.70),(.6,0,-.05,.90,.75),(2.8,0,.10,.62,.56),(4.1,0,.40,.20,.28),(4.3,0,.45,.05,.08)],.05,.5,28),tubo([(-2.4,0,1.15,.05,.05),(-2.0,0,1.15,.26,.22),(1.2,0,1.15,.28,.24),(1.7,0,1.15,.05,.05)],.10,.5,20),barra((-.3,0,1.2),(-.3,0,3.0),.06,.05),caja((-.2,0,-1.15),(1.5,.8,.6),.07)]
    for a in(-.7,.4):O.append(barra((a,0,-.9),(a,0,-.4),.05,.05))
    for sg in(-1,1):
        for x in(-1.7,1.2):
            me=bpy.data.meshes.new('v');me.from_pydata([(x-.7,sg*.7,.45),(x+.7,sg*.7,.45),(x+.45,sg*3.0,1.0),(x-.55,sg*2.8,1.0)],[],[(0,1,2,3)]);o=bpy.data.objects.new('v',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.18));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.05;O.append(o)
    O.append(barra((4.2,0,.45),(4.7,0,.45),.06,.05))
    for k in range(4):a=k*math.pi/2+.4;O.append(tubo([(4.65,0,.45,.05,.05),(4.65,.55*math.cos(a),.45+.55*math.sin(a),.14,.03),(4.68,1.05*math.cos(a),.45+1.05*math.sin(a),.05,.02)],.08,.5,10,1))
    q=grupo(O,(3.0,25,10.6),158,1.05);q.rotation_euler=(math.radians(-10),math.radians(5),math.radians(158));L=Vector((3.0,25,10.6))
    b,r,P=pon('female_elegantsuit01','ponytail01' if os.path.isdir(AS+'hair/ponytail01') else 'short03','middleage_caucasian_female',None,ALZA,(.1,4.2,0),188,dict(gender=0.,age=.55,height=.45),None)
    z=torno([(.165,1.10),(.20,1.02),(.24,.85),(.30,.50),(.40,.05),(.38,.03)],(.1,4.2,0),.16,False,.95);tinta(P[0],[(0,.30)]);mira(r,L);e=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;v=(L-e).normalized();alcanza(r,'R',e+v*.12+Vector((.10,0,.05)),(1,0,-.5),0)
    luz((48,0,-35),2.6,.75);camara((-.2,-1.4,1.6),(1.1,20,5.1),54);saca('kelso.png',1200,860,56,True)
if __name__=='__main__':globals()[sys.argv[1]]()
