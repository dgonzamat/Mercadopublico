import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from figura import *
from figura import _cab,_gira
import random,numpy as np
AFR='middleage_african_male'
def cielo(f,centro,w,h,e=1.):
    """Imagen (0..1) como plano luminoso vertical; f(X,Y) con X,Y en -1..1."""
    n=900;Y,X=np.mgrid[-1:1:n*1j,-1:1:n*1j];a=np.clip(f(X,Y),0,1);im=bpy.data.images.new('c',n,n,float_buffer=True);P=np.ones((n,n,4),np.float32);P[...,0]=P[...,1]=P[...,2]=1;P[...,3]=a;im.colorspace_settings.name='Non-Color';im.pixels.foreach_set(P.ravel());im.update();im.pack()
    bpy.ops.mesh.primitive_plane_add(size=1,location=centro,rotation=(math.pi/2,0,0));o=bpy.context.object;o.scale=(w,h,1);m=bpy.data.materials.new('c');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();t=nt.nodes.new('ShaderNodeTexImage');t.image=im;E=nt.nodes.new('ShaderNodeEmission');E.inputs[1].default_value=e;T=nt.nodes.new('ShaderNodeBsdfTransparent');M=nt.nodes.new('ShaderNodeMixShader');O=nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(t.outputs['Alpha'],M.inputs[0]);nt.links.new(T.outputs[0],M.inputs[1]);nt.links.new(E.outputs[0],M.inputs[2]);nt.links.new(M.outputs[0],O.inputs[0]);o.data.materials.append(m);o.visible_shadow=False;return o
def mano(r,s):return r.matrix_world@r.pose.bones['wrist.'+s].tail
def barra(a,b,r,g,r2=None):a,b=Vector(a),Vector(b);return tubo([(*a,r,r),(*((a+b)/2),r,r),(*b,r2 or r,r2 or r)],g,.4,12,0)
def cerros(y,ancho,alto,g,sem=1,z=-1,prof=60):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=260,y_subdivisions=60,size=1,location=(0,y,z));o=bpy.context.object;o.scale=(ancho,prof,1);bpy.ops.object.transform_apply(location=False)
    R=random.Random(sem);K=[(R.uniform(2,9)/ancho*6.28/1.6,R.random()*6.28,R.uniform(.3,1)) for _ in range(7)]
    for v in o.data.vertices:v.co.z=max(0,1-(2*v.co.y/prof)**2)*alto*(.55+.45*sum(c*math.sin(a*v.co.x+b) for a,b,c in K)/2.6)
    ruido(o,alto*.16,alto*.35);ruido(o,alto*.05,alto*.07);o.data.materials.append(mat(g,1));bpy.ops.object.shade_smooth();return o
ALZA={**BR,'upperleg01.L':(-8,7,0),'upperleg01.R':(8,-6,0)}
def dinsdale():
    limpia();mar(340,(0,195,0),.12,.20);cerros(335,900,95,.10,3);cerros(300,900,34,.05,8)
    s=suelo(60,200,((.5,4.),(.08,.5)),.25,(0,-8,25.6));hierba(s,.40,26000,.2,8)
    for v in s.data.vertices:v.co.z-=max(0,v.co.y-10)*1.2
    caja((0,-3.2,25.72),(60,3.4,.05),.10,.9)
    x,y=-13,150;tubo([(x-2.2,y,-.4,.3,.2),(x-1.4,y,.35,1.2,.9),(x,y,1.0,1.6,1.5),(x+1.4,y,.3,1.2,.9),(x+2.2,y,-.4,.3,.2)],.004,.4)
    vs=[];me=bpy.data.meshes.new('e');fs=[];N=40                     # estela en V, plana sobre el agua
    for sg in(-1,1):
        for i in range(N+1):
            t=i/N;X=x+1.2+62*t;Y=y+7*t+sg*(.6+9*t)+.5*math.sin(t*30);an=.35+1.1*t;vs+=[(X,Y-an,.32),(X,Y+an,.32)]
    for k in range(2):
        for i in range(N):q=k*2*(N+1)+2*i;fs.append((q,q+2,q+3,q+1))
    n=len(vs)
    for i in range(N+1):t=i/N;X=x+1+62*t;Y=y+7*t;vs+=[(X,Y-.5-.5*t,.34),(X,Y+.5+.5*t,.34)]
    for i in range(N):q=n+2*i;fs.append((q,q+2,q+3,q+1))
    me.from_pydata(vs,[],fs);o=bpy.data.objects.new('e',me);bpy.context.scene.collection.objects.link(o);m=mat(1);b=next(k for k in m.node_tree.nodes if k.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=.45;me.materials.append(m)
    b,r,P=pon('male_casualsuit06','short02',CAS,[(1.0,.30),(0,.12)],ALZA,(1.22,.1,25.72),172,dict(age=.5))
    h=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;v=(Vector((x,y,0))-h).normalized();la=v.cross(Vector((0,0,1))).normalized();c=h+v*.20-Vector((0,0,.04))
    rz=math.degrees(math.atan2(v.y,v.x))-90;caja(c,(.07,.20,.15),.05,.3,.012,(0,0,rz));caja(c+Vector((0,0,.12)),(.05,.17,.10),.10,.3,.035,(0,0,rz));barra(c+v*.08,c+v*.24,.032,.15)
    alcanza(r,'R',c+la*.07-v*.06-Vector((0,0,.09)),(.6*la.x,.6*la.y,-1),45);alcanza(r,'L',c-la*.05+v*.02-Vector((0,0,.13)),(-.4*la.x,-.4*la.y,-1),35)
    luz((48,0,-40),2.6,.55);camara((.1,-4.0,27.5),(-.15,20,24.55),40);saca('dinsdale.png',1200,860,56,True)
def barca(x,y,rz,L=2.3,g=.45):
    e=bpy.data.objects.new('b',None);bpy.context.scene.collection.objects.link(e)
    o=tubo([(-L,0,.42,.40,.05),(-L*.8,0,.12,.62,.32),(0,0,.08,.80,.38),(L*.7,0,.14,.55,.36),(L,0,.55,.05,.10)],g,.5)
    import bmesh
    bm=bmesh.new();bm.from_mesh(o.data)
    for v in bm.verts:
        if v.co.z>.32:v.co.z=.42+.10*(v.co.x/L)**2
    bm.to_mesh(o.data);bm.free();o.parent=e
    f=tubo([(-L*.86,0,.44,.33,.02),(0,0,.45,.70,.02),(L*.75,0,.50,.36,.02)],.03,.9);f.parent=e
    for q in(-1.1,.2,1.2):
        t=caja((q,0,.50),(.24,1.3,.04),.5);t.parent=e
    e.location=(x,y,0);e.rotation_euler=(0,0,math.radians(rz));return e
def nessiteras():
    limpia();mar(160,(0,75,0),.10,.05);cerros(150,420,42,.06,5);cerros(190,520,60,.10,9)
    barca(-1.9,3.2,12);barca(3.6,8.0,-14)
    H=[(-2.75,2.95,-60,.45,'short02'),(-1.0,3.35,100,.45,'short04'),(3.0,8.1,-70,.6,'short01'),(4.3,7.8,70,.3,'short03')]
    for k,(x,y,rz,g,p) in enumerate(H):pon('male_casualsuit03',p,CAS,[(1.0,g),(0,.08)],{**SEN,**BR,'upperarm01.L':(-34,30,0),'upperarm01.R':(-34,-30,0),'lowerarm01.L':(-40,0,-10),'lowerarm01.R':(-40,0,10),'neck01':(12,0,0),'head':(14,0,0)},(x,y,-.38),rz,dict(age=.5+.05*k))
    # caja del sonar y farol
    caja((-1.75,3.15,.70),(.42,.34,.36),.5,.4,.03);luzbrillante((-1.75,2.93,.74),.09,6,(1,.3,1),14);luzbrillante((3.6,7.9,.95),.07,9,(1,1,1.3),30)
    def f(X,Y):r=np.hypot(X,Y);return np.clip(1.0*np.exp(-(r/.34)**2)+.40*np.exp(-(r/.75)**2),0,1)*np.clip((1-r)*4,0,1)
    o=cielo(f,(.35,4.0,.10),3.9,3.9,1.0);o.rotation_euler=(0,0,.1);o.visible_glossy=False;barra((-.3,3.6,.55),(.1,3.9,.0),.015,.6)
    l=bpy.data.lights.new('p','POINT');l.energy=90;l.shadow_soft_size=.6;q=bpy.data.objects.new('p',l);q.location=(.4,3.9,.5);q.visible_glossy=False;bpy.context.scene.collection.objects.link(q)
    for x,y,z,a,sg in((1.75,3.0,.30,58,-1),(2.35,4.3,.42,12,1),(1.35,5.1,.36,-38,-1)):
        A=math.radians(a);d=Vector((math.cos(A)*sg,.15,math.sin(A)));u=Vector((-math.sin(A)*sg,0,math.cos(A)));P=lambda k:Vector((x,y,z))+d*k-u*(k*k*.7)
        tubo([(*P(k),w,h) for k,w,h in((-.27,.012,.030),(-.20,.018,.035),(-.05,.042,.075),(.08,.046,.080),(.20,.036,.058),(.27,.018,.028),(.29,.006,.010))],.55,.2,18)
        b=P(-.26);e=u*.10
        for V in([b,b-d*.11+e,b-d*.06,b-d*.11-e],[P(.02)+u*.06,P(-.08)+u*.13,P(-.10)+u*.05]):
            me=bpy.data.meshes.new('a');me.from_pydata(V,[],[tuple(range(len(V)))]);o=bpy.data.objects.new('a',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.4));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.012
        for k in range(9):bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(.008,.022),location=(x+random.uniform(-.25,.25),y+random.uniform(-.2,.2),random.uniform(.05,.35)));bpy.context.object.data.materials.append(mat(.95,.1))
    luz((50,0,35),.45,.10);camara((.6,-3.4,2.7),(.75,4.6,.70),50);saca('nessiteras.png',1200,860,56,True)
def cirujano():
    limpia();mar(120,(0,61.5,0),.07,.12);cerros(150,420,36,.12,4)
    s=suelo(16,260,((.10,1.2),(.06,.22)),.16,(0,-5.9,.10))
    R=random.Random(4)
    for _ in range(420):
        x=R.uniform(-6,6);y=R.uniform(-3.0,2.25);h=R.uniform(.05,.20);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=h,location=(x,y,.13));o=bpy.context.object;o.scale=(1.3,1,.6);ruido(o,h*.5,h);o.data.materials.append(mat(R.uniform(.05,.34),.9));bpy.ops.object.shade_smooth()
    X,Y=.42,3.0;tubo([(X-.50,Y,.05,.01,.02),(X-.34,Y,.06,.07,.06),(X,Y,.07,.09,.075),(X+.34,Y,.06,.07,.06),(X+.50,Y,.05,.01,.02)],.45,.3,20)
    caja((X+.03,Y,.16),(.20,.09,.08),.4,.3,.02);barra((X+.20,Y,.10),(X+.20,Y,.24),.008,.6)
    tubo([(X+.12,Y,.18,.06,.06),(X+.08,Y,.34,.045,.045),(X+.05,Y,.50,.037,.037),(X+.00,Y,.61,.035,.035),(X-.07,Y,.675,.036,.036),(X-.16,Y,.685,.036,.032),(X-.25,Y,.67,.016,.015)],.04,.5,18)
    b,r,P=pon('male_casualsuit04','short02',CAS,[(1.0,.34),(0,.12)],CUCLI,(-.85,1.05,-.36),150,dict(age=.4));mira(r,(X,Y,.4))
    h=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;v=(Vector((X,Y,.35))-h).normalized();la=v.cross(Vector((0,0,1))).normalized();c=h+v*.17-Vector((0,0,.03));rz=math.degrees(math.atan2(v.y,v.x))-90
    caja(c,(.17,.07,.11),.05,.3,.01,(0,0,rz));barra(c,c+v*.13,.035,.12);alcanza(r,'R',c+la*.13-v*.05-Vector((0,0,.07)),(la.x*.5,la.y*.5,-1),40);alcanza(r,'L',c-la*.13-v*.05-Vector((0,0,.07)),(-la.x*.5,-la.y*.5,-1),40)
    b,r,P=pon('male_casualsuit03','short04',CAS,[(1.0,.62),(0,.12)],CUCLI,(1.45,1.85,-.40),222,dict(age=.8,weight=.7));mira(r,(X,Y,.4));alcanza(r,'R',(X+.62,Y-.12,.16),(.3,0,-1),15);alcanza(r,'L',(1.35,2.45,.35),(1,0,-.4),20)
    luz((52,0,-55),2.2,.55);camara((.2,-2.5,1.75),(.22,3.0,.42),42);saca('cirujano.png',1200,860,56,True)
def tecolutla():
    limpia();o=suelo(12,2,(),.35);tablas(o,.5,.5,.45,.01,.6);caja((0,3.2,1.6),(12,.1,3.2),.75);caja((-1.6,3.13,1.7),(1.5,.08,1.2),.95);caja((-1.6,3.10,1.7),(1.3,.08,1.0),.35);caja((-1.6,3.06,1.7),(.05,.06,1.0),.95);caja((2.6,3.1,1.05),(1.0,.08,2.1),.12)
    # «el pico»: 3,20 m, dos maxilares y premaxilares, corte irregular en la base
    me=bpy.data.meshes.new('p');nx,ny=150,56;vs=[];rr=random.Random(3);corte=[rr.uniform(-.10,.10) for _ in range(ny+1)]
    for i in range(nx+1):
        for k in range(ny+1):
            t=i/nx;v=k/ny*2-1;w=.035+.78*(1-t)**.92;a=abs(v)
            z=.20+.16*math.sin(t*2.6)+(.17*(1-t)**.7+.045)*(1-a**2.4)+.17*(1-t*.6)*math.exp(-((a-.17)/.07)**2)-.17*(1-t*.55)*math.exp(-(v/.07)**2)-.05*math.exp(-((a-.30)/.05)**2)
            vs.append((-1.6+3.2*t+corte[k]*(1-t)**14,v*w,z))
    me.from_pydata(vs,[],[(i*(ny+1)+k,(i+1)*(ny+1)+k,(i+1)*(ny+1)+k+1,i*(ny+1)+k+1) for i in range(nx) for k in range(ny)]);q=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(q);me.materials.append(mat(.6))
    for f in me.polygons:f.use_smooth=True
    m=q.modifiers.new('s','SOLIDIFY');m.thickness=-.09;ruido(q,.05,.16);ruido(q,.018,.025);mancha(q,.16,.50,4);q.location.z=.12
    for x in(-1.0,.6):caja((x,0,.13),(.16,1.5 if x<0 else .8,.26),.18)
    b,r,P=pon('male_casualsuit03','short02',CAS,[(1.0,.9),(0,.12)],CUCLI,(-2.2,-1.0,-.30),120,dict(age=.65));alcanza(r,'R',(-1.66,-.98,.40),(0,0,-1),40);alcanza(r,'L',(-1.70,-.50,.62),(-1,0,-.5),30);mira(r,(-1.3,-.4,.4))
    barra((-1.64,-.98,.40),(1.62,-.30,.40),.014,.98)
    b,r,P=pon('male_casualsuit01','short04','young_asian_male',[(1.0,.4),(0,.2)],CUCLI,(2.15,-.25,-.30),-90,dict(age=.35));alcanza(r,'R',(1.68,-.22,.42),(0,-.4,-1),40);mira(r,(1.4,-.2,.4))
    for x,y,rz,g,p in((-1.7,1.7,-22,.25,'short01'),(-.5,2.1,-5,.55,'short03'),(.6,2.2,10,.15,'short02'),(1.9,1.9,28,.6,'short04')):pon(('male_casualsuit03','male_casualsuit01')[int(x)%2],p,ASI,[(1.0,g),(0,.12)],{**MIRA,'upperarm01.L':(-6,36,0)},(x,y,0),rz,dict(age=.5+x*.05,height=.4))
    luz((40,0,-40),1.6,.7);camara((.45,-4.0,3.25),(.0,.25,.50),58);saca('tecolutla.png',1200,860,56,True)
def espiral():
    limpia();mar(260,(0,150,-.6),.08,.05)
    c=cerros(330,900,95,.05,6);cerros(420,1100,130,.03,2)
    s=suelo(60,200,((.25,5.),(.04,.4)),.65,(0,-6,0))
    for v in s.data.vertices:v.co.z-=max(0,v.co.y-16)*.25
    for x,y,rz,d in((-9,15,24,(7,5.5,2.8)),(-15,21,14,(8,6,3)),(10.5,19,-28,(7.5,6,2.9)),(17,24,-20,(8,6,2.9))):casa((x,y,-.3),rz,d,.35,.75,3)
    for x,y in((-4.6,13),(5.6,17)):barra((x,y,-1),(x,y,6),.07,.2);luzbrillante((x+.5,y,5.9),.14,12,(1,1,.6),120)
    def f(X,Y):
        r=np.hypot(X,Y);t=np.arctan2(Y,X);a=np.zeros_like(X)
        fase=(r/.155-t/(2*np.pi))%1.;a+=(np.exp(-((fase-.5)/.17)**2)+.16)*np.clip((.97-r)*4,0,1)*(.30+.75*np.exp(-r/.5));return a*(r>.03)+1.3*np.exp(-(r/.055)**2)
    cielo(f,(26,300,128),138,138,1.0)
    def h(X,Y):                                           # haz azul que sube en curva y en tirabuzón hasta el centro
        u=(Y+1)/2;cx=.80-1.35*u**1.5*.9;k=(1-u)*.8+.2;return (.9*np.exp(-((X-cx-.030*np.sin(u*95)*k)/(.014+.018*(1-u)))**2)+.35*np.exp(-((X-cx)/.07)**2))*np.clip(u*4,0,1)
    cielo(h,(62,298,80),120,96,.9)
    b,r,P=pon('male_casualsuit04','short02',CAS,[(1.0,.75),(0,.30)],CAMINA,(-1.0,3.6,0),165,dict(age=.45));mira(r,(26,300,128));luzbrillante((-6,-2,4),.1,1,(1,1,1),260)
    luz((62,0,-30),.35,.07);camara((.5,-3.8,1.6),(1.9,30,9.6),62);saca('espiral.png',1200,860,56,True)
def petrozavodsk():
    limpia();mar(200,(0,112,-1.4),.10,.05)
    R=random.Random(2)
    def bloque(x,y,w,d,h,rz=0):
        caja((x,y,h/2-1),(w,d,h),.10,.9,0,(0,0,rz))
        for i in range(int(w/3)):
            for k in range(int(h/3)):
                X=-w/2+1.7+i*3;c,s=math.cos(math.radians(rz)),math.sin(math.radians(rz));lx=R.random()<.14;o=caja((x+X*c+(d/2)*s,y+X*s-(d/2)*c,.7+k*3),(1.3,.12,1.4),.03 if not lx else 1,.2,0,(0,0,rz))
                if lx:b=next(n for n in o.data.materials[0].node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=2
    for x,y,w,h in((-62,150,36,16),(-24,160,33,13),(12,158,42,16),(55,150,36,13),(88,160,40,28),(-98,160,38,25)):bloque(x,y,w,12,h)
    # muelle, grúas y estibadores
    o=suelo(60,2,(),.25,(0,-14,0));o.scale=(1,.62,1);caja((0,4.7,-.6),(60,.5,1.3),.3)
    for gx in():
        for a in(-2,2):
            for b in(8,12):barra((gx+a,b-4,0),(gx+a*.5,b-3.5,11),.18,.05)
        caja((gx,6.3,12),(4,4,3),.06);barra((gx,6,13),(gx+(9 if gx<0 else -10),14,25),.22,.05);barra((gx+(9 if gx<0 else -10),14,25),(gx+(9 if gx<0 else -10),14,14),.04,.05)
    for x,y,rz,g,p,pz in((-2.3,2.4,172,.55,'short02',{}),(-1.0,3.1,190,.80,'short04',{'upperarm01.R':(-125,-14,0),'lowerarm01.R':(-6,0,0)}),(2.4,2.2,160,.65,'short01',{'upperarm01.L':(-30,60,0),'lowerarm01.L':(-95,0,-60)})):pon('male_casualsuit03',p,CAS,[(1.0,g),(0,.28)],{**ALZA,'neck01':(-16,0,0),'head':(-18,0,0),**pz},(x,y,0),rz,dict(age=.55))
    def f(X,Y):
        r=np.hypot(X,(Y-.45)*1.25);cam=np.exp(-((r-.30)/.05)**2)*(Y>.40)*.55+np.clip(1-r/.31,0,1)**.5*.38*(Y>.38);nuc=1.3*np.exp(-((X/.075)**2+((Y-.47)/.06)**2))+.4*np.exp(-((X/.2)**2+((Y-.47)/.14)**2))
        t=np.zeros_like(X);q=np.random.default_rng(5)
        for k in range(46):
            x0=q.uniform(-.29,.29);L=q.uniform(.7,1.35)*(1-.5*abs(x0)/.29);d=np.clip((.42-Y)/L,0,1);t+=q.uniform(.25,.75)*np.exp(-((X-x0*(1+.75*d)-.012*np.sin(9*Y+k))/(.005+.006*d))**2)*(Y<.42)*(1-d)**.8
        return cam+nuc+t
    cielo(f,(4,240,96),150,150,1.0)
    luzbrillante((-5,-6,5),.1,1,(1,1,1),420);luz((40,0,170),.5,.07);camara((.2,-4.4,1.7),(1.0,30,10.6),62);saca('petrozavodsk.png',1200,860,56,True)
def argelia():
    limpia();mar(300,(0,180,-14),.12,.07);cerros(150,300,18,.05,7,-14).location.x=-190
    s=suelo(50,240,((.5,5.),(.06,.4)),.32,(0,-6,0))
    for v in s.data.vertices:v.co.z-=max(0,v.co.y-13)*1.0
    # antena de radar de vigilancia sobre remolque
    x,y=4.4,7.5;caja((x,y,1.15),(4.2,2.2,1.5),.28,.6,.05,(0,0,12))
    for a in(-1.4,1.4):
        for b in(-1,1):bpy.ops.mesh.primitive_cylinder_add(radius=.45,depth=.25,location=(x+a,y+b*1.0,.42),rotation=(math.pi/2,0,.2));bpy.context.object.data.materials.append(mat(.03))
    barra((x,y,1.9),(x,y,3.3),.16,.2);n=16
    def pt(i,k):u=(i/n-.5)*5.2;w=k*.42;d=.10*u*u+.18*(w-.9)**2;a=math.radians(28);return Vector((x+u*math.cos(a)+d*math.sin(a),y+u*math.sin(a)-d*math.cos(a),3.2+w))
    for k in range(6):
        for i in range(n):barra(pt(i,k),pt(i+1,k),.028,.75)
    for i in range(0,n+1,1):
        for k in range(5):barra(pt(i,k),pt(i,k+1),.022,.7)
    f0=Vector((x+math.sin(math.radians(28))*2.0,y-math.cos(math.radians(28))*2.0,3.9));barra(Vector((x,y,3.2)),f0,.05,.6);caja(f0,(.2,.2,.5),.5)
    A='male_worksuit01' if os.path.isdir(AS+'clothes/male_worksuit01') else 'male_casualsuit03'
    for X,Y,rz,g,pz in((-.55,3.0,176,.34,{}),(-1.75,3.5,168,.30,{})):
        b,r,P=pon(A,'short02','middleage_african_male' if os.path.isdir(AS+'skins/middleage_african_male') else CAS,[(0,g)],{**ALZA,**pz},(X,Y,0),rz,dict(age=.5));L=Vector((-10,150,17));mira(r,L);e=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;v=(L-e).normalized();la=v.cross(Vector((0,0,1))).normalized();h=e-v*.085+Vector((0,0,.105));k=torno([(0,.075),(.13,.07),(.150,.05),(.112,.0),(.112,-.035)],h,.16);k.scale=(.95,1.05,1);caja(h+v*.13+Vector((0,0,-.03)),(.17,.09,.012),.04,.3,.005,(-12,0,math.degrees(math.atan2(v.y,v.x))-90))
        if rz==168:
            for sg,S in((1,'R'),(-1,'L')):c=e+la*sg*.034+v*.05;barra(c,c+v*.13,.026,.05,.032);alcanza(r,S,c+la*sg*.075+v*.02-Vector((0,0,.06)),(la.x*sg*.6,la.y*sg*.6,-1),45)
        else:alcanza(r,'R',e+v*.50+la*.34-Vector((0,0,.16)),(la.x,la.y,-1),0)
    def f(X,Y):r=np.hypot(X,Y);t=np.arctan2(Y,X);return (1.6*np.exp(-(r/.10)**2)+.55*np.exp(-(r/.34)**2))*np.clip((1-r)*3,0,1)
    cielo(f,(-10,150,17),46,46,1.);
    luz((62,0,40),.75,.12);camara((-.2,-2.6,1.75),(.6,20,3.9),56);saca('argelia.png',1200,860,56,True)
def nanay():
    limpia();s=suelo(60,300,((.3,5.),(.06,.4)),.16);hierba(s,.16,16000,.14,8)
    bosque(-34,34,17,40,64,(11,19),'copa',sem=8);fondo(46,.012,-4)
    def choza(x,y,rz):
        e=bpy.data.objects.new('c',None);bpy.context.scene.collection.objects.link(e);O=[]
        for a in(-2.4,0,2.4):
            for b in(-1.7,1.7):O.append(barra((a,b,0),(a,b,3.2),.09,.2))
        O.append(caja((0,0,1.0),(5.4,4,.14),.35));O.append(caja((0,1.7,1.9),(5.0,.08,1.7),.30));O.append(caja((-1.3,-1.6,1.9),(2.4,.08,1.7),.35))
        me=bpy.data.meshes.new('t');me.from_pydata([(s*3.3,t*2.7,2.8) for s in(-1,1) for t in(-1,1)]+[(s*2.9,0,4.9) for s in(-1,1)],[],[(0,2,5,4),(1,4,5,3),(0,4,1),(2,3,5)]);t=bpy.data.objects.new('t',me);bpy.context.scene.collection.objects.link(t);me.materials.append(mat(.3,1));m=t.modifiers.new('s','SOLIDIFY');m.thickness=.2;bpy.context.view_layer.objects.active=t;m=t.modifiers.new('u','SUBSURF');m.subdivision_type='SIMPLE';m.levels=m.render_levels=5;ruido(t,.18,.12);O.append(t)
        for o in O:o.parent=e
        e.location=(x,y,0);e.rotation_euler=(0,0,math.radians(rz))
    choza(-6.8,12.5,22);choza(8.0,14,-20)
    # encapuchado de unos 2 m, a 1 m del suelo, calzado redondo con luz en el talón
    b,r,P=pon('male_casualsuit04',None,CAS,[(0,.03)],{**BR,'upperleg01.L':(6,4,0),'upperleg01.R':(-4,-4,0),'lowerleg01.L':(16,0,0)},(1.15,6.0,1.0),8,dict(height=.95,weight=.55),None)
    e=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;F=(Vector((-.6,-1,1.6))-e);F.z=0;F.normalize();la=F.cross(Vector((0,0,1)))
    me=bpy.data.meshes.new('cap');vs=[];fs=[];n=48                     # túnica con capucha puntiaguda, abierta al frente
    PR=[(.02,.30,0),(.07,.24,0),(.125,.12,.55),(.150,.0,.62),(.155,-.12,.55),(.165,-.22,.2),(.25,-.31,0),(.29,-.42,0),(.29,-.75,0),(.30,-1.05,0),(.36,-1.40,0)]
    for k,(R_,z,ab) in enumerate(PR):
        for i in range(n):a=2*math.pi*i/n;p=1+.07*math.sin(9*a)*max(0,(k-6)/4);cc=e-F*(.075+(.05 if k<2 else 0));vs.append(cc+(F*math.cos(a)*(.80 if k>5 else 1)+la*math.sin(a))*R_*p+Vector((0,0,z)))
    for k in range(len(PR)-1):
        for i in range(n):
            a=abs(((i+.5)/n*2+1)%2-1)
            if a<.26 and 2<=k<=4:continue
            fs.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    me.from_pydata(vs,[],fs);o=bpy.data.objects.new('cap',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.02,.9));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.015;m=o.modifiers.new('u','SUBSURF');m.levels=m.render_levels=2
    for f in me.polygons:f.use_smooth=True
    k=tubo([(*(e+F*.045+Vector((0,0,.10))),.055,.03),(*(e+F*.075+Vector((0,0,.02))),.085,.04),(*(e+F*.085-Vector((0,0,.10))),.070,.045),(*(e+F*.080-Vector((0,0,.22))),.045,.035),(*(e+F*.06-Vector((0,0,.31))),.015,.015)],.38,.4,24)
    for s_ in(-1,1):o=luzbrillante(e+F*.118+la*s_*.036+Vector((0,0,.005)),.017,10,(1.3,.7,.6))
    alcanza(r,'L',e-la*.42+F*.18-Vector((0,0,.62)),(0,0,-1),25);alcanza(r,'R',e+la*.42+F*.18-Vector((0,0,.62)),(0,0,-1),25)
    for S in 'LR':
        q=_cab(r,'foot.'+S,True);torno([(0,.06),(.11,.055),(.16,.02),(.16,-.02),(.11,-.055),(0,-.06)],q+Vector((0,.03,-.04)),.10);w=q+Vector((-.12 if S=='R' else .12,.12,-.03));luzbrillante(w,.035,14,(1,1,1),2)
    O=Vector((1.15,6.0,2.1))
    b,r,P=pon('male_casualsuit03','short02',ASI,[(1.0,.7),(0,.14)],ALZA,(-.75,1.9,0),190,dict(age=.6,height=.35))
    e=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2;v=(O-e).normalized();la=v.cross(Vector((0,0,1))).normalized();H=_cab(r,'upperarm01.R');g0=H+v*.10-la*.05+Vector((0,0,.06))
    k=tubo([(*(g0-v*.02-Vector((0,0,.05))),.016,.06),(*(g0+v*.18-Vector((0,0,.02))),.018,.04),(*(g0+v*.34),.02,.028),(*(g0+v*.62),.02,.022)],.12,.5,12);barra(g0+v*.30+Vector((0,0,.025)),g0+v*1.10+Vector((0,0,.025)),.013,.05)
    alcanza(r,'R',g0+v*.20-Vector((0,0,.06))+la*.05,(la.x,la.y,-.5),45);alcanza(r,'L',g0+v*.50-Vector((0,0,.07))-la*.03,(0,0,-1),40);mira(r,O,.8)
    b,r,P=pon('male_casualsuit01','short04',ASI,[(1.0,.45),(0,.2)],ALZA,(-1.95,2.5,0),205,dict(age=.4,height=.3));e=_cab(r,'upperarm01.R');v=(O-e).normalized();a=e+v*.46;alcanza(r,'R',a-v*.05,(0,0,-1),50);mira(r,O);barra(a-v*.02,a+v*.17,.022,.7)
    l=bpy.data.lights.new('f','SPOT');l.energy=170;l.spot_size=.5;l.spot_blend=.8;q=bpy.data.objects.new('f',l);q.location=a+v*.2;q.rotation_euler=v.to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(q)
    luz((50,0,-30),.55,.10);camara((-.7,-2.0,1.65),(-.05,6,1.75),50);saca('nanay.png',1200,860,56,True)
if __name__=='__main__':globals()[sys.argv[1]]()
