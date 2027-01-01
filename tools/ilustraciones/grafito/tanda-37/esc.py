from h import *
W=sys.argv[1]
import random;random.seed(3)
def arbusto(x,y,z,r,g=.10):
    for _ in range(3):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=r*random.uniform(.6,1),location=(x+random.uniform(-r,r)*.6,y+random.uniform(-r,r)*.5,z+r*.45));o=bpy.context.object;ruido(o,r*.9,r*.28);ruido(o,r*.5,r*.10);ruido(o,r*.28,r*.035);o.data.materials.append(mat(random.uniform(g*.6,g*1.5),1))
if W=='balakan':
    limpia()
    mar(28,(0,7.5,0),.10,.05)
    for x0,z in((-3.6,.25),(3.4,.22)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=260,ring_count=130,location=(x0,9.6,-.35));q=bpy.context.object;q.scale=(2.3,2.2,.75);ruido(q,.28,.5);ruido(q,.16,.10);ruido(q,.07,.03);q.data.materials.append(mat(.16))
    s=suelo(60,200,((.35,3.),(.08,.4)),.14,(0,41.0,.12))
    for x,y,r in((-3.8,10.2,.9),(-2.6,11.2,.8),(-5.2,9.4,1.1),(3.2,10.4,.9),(4.6,9.7,1.2),(2.3,11.5,.8),(-6.6,11,1.5),(6.4,11,1.5),(0.2,13,.9),(-1.4,13.4,1.2),(1.9,13.8,1.2)):arbusto(x,y,.25,r)
    b,r=simio(.075,14000,.72,.45,dict(height=.45,weight=.0,muscle=.25,proportions=.3));mechones(b,.62,.9,.06)
    pose(r,{'upperarm01.L':(-30,38,0),'upperarm01.R':(-14,-40,0),'lowerarm01.L':(-34,0,0),'lowerarm01.R':(-30,0,0),'upperleg01.L':(-26,2,0),'lowerleg01.L':(28,0,0),'upperleg01.R':(6,-5,0),'lowerleg01.R':(14,0,0),'spine05':(18,0,0),'spine03':(18,0,0),'neck01':(6,0,0),'head':(4,0,0)})
    r.location=(.35,8.3,-.22);r.rotation_euler=(0,0,math.radians(18));bpy.context.view_layer.update()
    # melena mojada que tapa la cara
    h=r.matrix_world@r.pose.bones['head'].tail;random.seed(5)
    for i in range(170):
        a=random.uniform(-2.2,2.2)+math.radians(18);R=.088+random.random()*.02;dx,dy=math.sin(a),-math.cos(a);L=random.uniform(.30,.5)
        P=[(h.x+dx*.03,h.y+dy*.03,h.z+.005),(h.x+dx*R,h.y+dy*R,h.z-.06),(h.x+dx*R*1.25,h.y+dy*R*1.35,h.z-.22),(h.x+dx*R*1.2+random.uniform(-.03,.03),h.y+dy*R*1.4,h.z-L)]
        tubo([(*p,w,w) for p,w in zip(P,(.006,.008,.007,.002))],random.uniform(.5,.85),.35,6,1)
    for i in range(3):dona(.42+.22*i,.35,(.35,8.3,.02),.2,.005)
    luz((52,0,-38),2.2,.12);punto((2.5,5.5,4.5),55,.5);punto((-3,11.5,3),60,.4)
    camara((0,0,1.55),(0,10,.95),38);saca('e_balakan.png',1200,800,48,False)
if W=='tirador':
    limpia();b,r,P=pon('male_casualsuit05','short04',CAS,[(0,.13)],{**BR,'spine03':(3,0,0)},(0,0,0),172)
    alcanza(r,'R',(.16,.52,1.42),(1,0,-1),45);alcanza(r,'L',(-.30,.18,1.02),(-1,0,-1),20)
    caja((.16,.60,1.47),(.025,.05,.10),.03,.3,.005);tubo([(.16,.60,1.51,.02,.02),(.16,.82,1.515,.013,.013)],.05,.3,12,0)
    luz((52,0,-38),2.4,.15);camara((.5,-3.2,1.65),(.0,0,1.25),30);saca('f_tirador.png',800,900,40,False)
if W=='lancha':
    limpia();pass
    # casco: secciones transversales de popa a proa
    S_=[(-3.9,1.15,.95,.0),(-2,1.3,.95,-.05),(0,1.3,1.0,-.05),(2,1.05,1.12,.0),(3.4,.5,1.3,.2),(4.2,.05,1.45,.9)];V=[];F=[]
    for y,w,z,q in S_:V+=[(-w,y,z),(-w*.78,y,q+.25),(0,y,q),(w*.78,y,q+.25),(w,y,z)]
    for i in range(5):
        for k in range(4):a=i*5+k;F.append((a,a+1,a+6,a+5))
        a=i*5;F.append((a,a+5,a+9,a+4))
    F.append((0,1,2,3,4));malla(V,F,.72,.4)
    caja((0,.3,1.45),(1.7,2.0,1.0),.66,.4,.06);caja((0,.3,1.62),(1.74,1.7,.42),.03,.1,.02);caja((0,.3,2.0),(1.95,2.3,.08),.7,.4,.03);tubo([(0,.3,2.0,.02,.02),(0,.3,3.2,.015,.015)],.2,n=8,sub=0)
    for x in(-.5,.5):emis(luzq(x) if 0 else torno([(0,.2),(.1,.16),(.12,0)],(x,.3,2.05),.9),5)
    for x,y,rz,pz in((-.55,-1.7,176,BR),(.45,-2.3,190,{**BR,'upperarm01.R':(-95,-10,0)})):pon('male_worksuit01','short01',ASI,[(0,.20)],pz,(x,y,.62),rz)
    luz((55,0,50),1.6,.35);camara((-7.5,-13,3.1),(0,0,1.2),24);saca('f_lancha.png',1000,800,40,False)
if W=='mi8':
    limpia()
    tubo([(0,-5.6,1.75,.25,.25),(0,-5.2,1.75,.85,.8),(0,-4.3,1.85,1.2,1.15),(0,-2,1.95,1.25,1.25),(0,2,1.95,1.25,1.25),(0,4,2.1,1.1,1.05),(0,5.6,2.5,.6,.6),(0,11,3.0,.28,.3),(0,11.8,3.2,.2,.25)],.62,.35)
    tubo([(0,-2.6,3.25,.3,.2),(0,-1.9,3.35,.75,.42),(0,1.8,3.4,.75,.45),(0,3.4,3.2,.3,.25)],.55,.4)
    malla([(-.1,11.2,3.1),(.1,11.2,3.1),(.1,12.9,5.4),(-.1,12.9,5.4),(-.08,12.0,3.1),(.08,12.0,3.1),(.08,13.5,5.3),(-.08,13.5,5.3)],[(0,1,2,3),(4,5,6,7),(0,3,7,4),(1,2,6,5),(3,2,6,7),(0,1,5,4)],.5)
    for s in(-1,1):
        tubo([(s*1.25,-.9,1.0,.32,.35),(s*1.25,1.9,1.0,.32,.35)],.5);tubo([(s*.9,1.9,1.1,.06,.06),(s*2.1,1.9,.45,.06,.06)],.3,n=8,sub=0)
        bpy.ops.mesh.primitive_cylinder_add(radius=.43,depth=.25,location=(s*2.15,1.9,.43),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(mat(.03))
        for y in(-2.6,-1.7,-.8,.1,1.0,1.9):
            bpy.ops.mesh.primitive_cylinder_add(radius=.23,depth=.06,location=(s*1.235,y,2.2),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(mat(.02,.1))
        caja((s*.42,-5.0,2.05),(.72,.55,.55),.02,.05,.1,(-28,0,s*20))
    caja((-1.24,-3.5,1.75),(.1,.95,1.5),.05,.6,.02)
    tubo([(0,-4.1,1,.06,.06),(0,-4.1,.4,.06,.06)],.3,n=8,sub=0);bpy.ops.mesh.primitive_cylinder_add(radius=.3,depth=.35,location=(0,-4.1,.3),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(mat(.03))
    tubo([(0,-.3,3.6,.16,.16),(0,-.3,4.5,.14,.14)],.2,n=12,sub=0)
    for k in range(5):
        a=6.283*k/5+.35;c,s=math.cos(a),math.sin(a);tubo([(0,-.3,4.45,.1,.04),(c*5,-.3+s*5,4.45,.27,.03),(c*10.6,-.3+s*10.6,4.05,.27,.03)],.15,n=8,sub=1)
    for k in range(3):a=6.283*k/3+.3;tubo([(-.3,13.1,5.1,.06,.03),(-.3,13.1+1.9*math.cos(a),5.1+1.9*math.sin(a),.03,.12)],.15,n=8,sub=0)
    atrapa(60,0);luz((48,0,35),3,.7);camara((-19,-21,2.1),(0,3.2,2.9),34);saca('f_mi8.png',1400,700,40,False)
