import sys;sys.path.insert(0,'/tmp/ref/bl')
from figura import *
from mathutils import noise
from figura import _cab
AF='middleage_african_male'
def manta(o_loc,rz,g,sem,largo=1.0):
    """Manta de lana sobre los hombros, con pliegues; abierta por delante."""
    vs=[];fs=[];N=90;R=34
    for j in range(R+1):
        t=j/R
        for i in range(N):
            a=2*math.pi*i/N
            z=1.50-largo*t+ .03*math.sin(3*a+sem)*t
            hx=.085+.15*min(1,t/.16)**.6+.085*t; hy=.08+.10*min(1,t/.13)**.55+.09*t
            p=1+(.10*math.sin(9*a+sem*2+2*t)+.06*math.sin(5*a+sem))*t
            vs.append((hx*p*math.cos(a),hy*p*math.sin(a)+.02,z))
    for j in range(R):
        for i in range(N):fs.append((j*N+i,(j+1)*N+i,(j+1)*N+(i+1)%N,j*N+(i+1)%N))
    me=bpy.data.meshes.new('m');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('m',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(g,.95))
    for f in me.polygons:f.use_smooth=True
    # franjas de la manta
    me.materials.append(mat(min(1,g*2.6),.95))
    for f in me.polygons:
        k=f.index//N/R
        if .80<k<.84 or .88<k<.90:f.material_index=1
    o.location=o_loc;o.rotation_euler=(0,0,math.radians(rz));return o
if 'les' in sys.argv:
    limpia()
    pon('male_casualsuit03','afro01',AF,[(1.0,.3),(0,.10)],{**BR,'upperleg01.L':(-6,6,0),'upperleg01.R':(5,-6,0)},(-.95,0,0),176);manta((-.95,0,0),176,.16,1.)
    b,r,P=pon('male_casualsuit05','short01',AF,[(1.0,.34),(0,.12)],{**BR,'upperleg01.L':(4,6,0),'upperleg01.R':(-7,-6,0)},(.05,.5,0),188)
    alcanza(r,'R',(-.05,.95,1.72),(1,0,-.4)) # se cubre la cara del calor
    pon('male_casualsuit01','short02',AF,[(1.0,.22),(0,.14)],{**BR,'upperleg01.L':(-12,6,0),'upperleg01.R':(10,-6,0),'lowerleg01.R':(10,0,0)},(1.05,-.25,0),168);manta((1.05,-.25,0),168,.24,2.4,.85)
    luz((-62,0,-8),4.2,.22);camara((0,-9,1.9),(0,0,.95),20);saca('les.png',1100,800,64)
if 'pol' in sys.argv:
    limpia()
    b,r,P=pon('male_casualsuit03','short01','middleage_african_male',[(.90,.20),(0,.05)],{**BR,'upperleg01.L':(-20,6,0),'upperleg01.R':(16,-6,0),'lowerleg01.R':(16,0,0),'spine05':(5,0,0)},(0,0,0),152)
    T=(.34,.52,1.22);alcanza(r,'R',T,(.5,0,-1),50);mira(r,(3,3,1.0),.8)
    h=_cab(r,'finger3-1.R');d=Vector((.86,.5,-.10)).normalized()
    bpy.ops.mesh.primitive_cylinder_add(radius=.024,depth=.20,location=h+d*.05);o=bpy.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(mat(.06,.5))
    bpy.ops.mesh.primitive_cone_add(radius1=.026,radius2=.042,depth=.07,location=h+d*.18);o=bpy.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(mat(.08,.5))
    luz((-70,0,-50),1.6,.28);camara((-.6,-4.2,1.75),(.15,0,1.05),32);saca('pol.png',900,1100,64)
    from bpy_extras.object_utils import world_to_camera_view as W
    print('LENTE',W(bpy.context.scene,bpy.context.scene.camera,h+d*.22))

import random,numpy as np
def terron(loc,r,g,k=3,esc=(1,1,1)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=k,radius=r,location=loc,rotation=[random.uniform(0,6) for _ in range(3)]);o=bpy.context.object
    s0=random.uniform(0,99)
    for v in o.data.vertices:v.co*=1+.55*noise.noise(v.co/r*1.1+Vector((s0,0,0)))
    o.scale=esc;o.data.materials.append(mat(g,.95));return o
if 'disco' in sys.argv:
    random.seed(3);limpia()
    P=[(9*math.sin(a),1.5*math.copysign(abs(math.cos(a))**1.2,math.cos(a))) for a in [math.pi*k/60 for k in range(61)]]
    o=torno(P,(0,0,1.15),.40,False,.5,160);o.rotation_euler=(math.radians(-5),math.radians(6),0);mancha(o,.30,.48,.5)
    # tierra removida: lomo irregular alrededor del disco
    vs=[];fs=[];N=420;R=130
    for j in range(R+1):
        for i in range(N):
            a=2*math.pi*i/N;t=j/R;rr=14.5*t;x,y=rr*math.cos(a),rr*math.sin(a)*.95
            u=rr/9.3;z=1.5*math.exp(-((u-1.0)/.16)**2)*(.35+.9*max(0,noise.noise(Vector((x*.45,y*.45,2)))+.35))+.35*noise.noise(Vector((x*1.2,y*1.2,7)))+.22*noise.noise(Vector((x*2.6,y*2.6,1)))+.13*noise.noise(Vector((x*6,y*6,4)))-.3*max(0,(t-.8)/.2)**2*6
            if y<0:z*=.62
            vs.append((x,y,z))
    for j in range(R):
        for i in range(N):fs.append((j*N+i,(j+1)*N+i,(j+1)*N+(i+1)%N,j*N+(i+1)%N))
    me=bpy.data.meshes.new('t');me.from_pydata(vs,[],fs);q=bpy.data.objects.new('t',me);bpy.context.scene.collection.objects.link(q);me.materials.append(mat(.13,1))
    for p_ in me.polygons:p_.use_smooth=True
    for i in range(420):
        a=random.uniform(0,6.28);rr=random.gauss(9.6,1.5)
        if rr<8:continue
        terron((rr*math.cos(a),rr*math.sin(a)*.95,random.uniform(.0,.7)*(1 if abs(rr-9.6)<1 else .3)),abs(random.gauss(.2,.16))+.08,random.uniform(.10,.24),2)
    for x,y,w in((-15,-7,2600),(15,-5,2600),(0,13,1500),(-14,7,1200)):
        l=bpy.data.lights.new('p','POINT');l.energy=w;l.shadow_soft_size=1;q=bpy.data.objects.new('p',l);q.location=(x,y,2);bpy.context.scene.collection.objects.link(q)
    luz((35,0,30),.5,.14);camara((0,-70,11),(0,0,.8),25);saca('disco.png',1400,520,96)
if 'escombro' in sys.argv:
    random.seed(12);limpia()
    # piedras que salen del muro hacia la izquierda y arriba; en metros, la bola mide 3,6
    for i in range(200):
        an=math.radians(random.gauss(140,52));d=1.5+abs(random.gauss(0,2.1));r=max(.04,random.gauss(.13,.10)*(1.25-d*.08))
        terron((math.cos(an)*d*1.35,random.uniform(-1.4,1.2),math.sin(an)*d*.95+.1),r,random.uniform(.10,.38),1,(1.5,1,.8))
    for i in range(300): # montón en el suelo
        x=random.gauss(.2,3.);terron((x,-1,-2.0+max(0,.9-abs(x)*.2)*random.random()-abs(random.gauss(0,.55))),max(.05,random.gauss(.13,.08)),random.uniform(.10,.36),1,(1.3,1,.8))
    # chapas del techo que vuelan, onduladas y dobladas
    for (x,y,z),ro,L in(((-3.3,-.6,2.6),(60,25,20),1.9),((-1.1,-.2,3.5),(35,-38,-30),1.7),((1.9,.2,2.9),(70,40,10),1.5)):
        vs=[];fs=[];A=70;B=14
        for i in range(A+1):
            for j in range(B+1):u=i/A-.5;v=j/B-.5;vs.append((u*L,v*L*.62,.016*math.sin(u*85)+.55*v*v*L+.25*u*v))
        for i in range(A):
            for j in range(B):fs.append((i*(B+1)+j,(i+1)*(B+1)+j,(i+1)*(B+1)+j+1,i*(B+1)+j+1))
        me=bpy.data.meshes.new('c');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('c',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.30,.4));o.location=(x,y,z);o.rotation_euler=[math.radians(v) for v in ro]
    luz((48,-35,0),3.4,.45);camara((0,-60,3),(0,0,.6),14);saca('escombro.png',1300,1000,64)
if 'jaula' in sys.argv:
    # jaula de barrotes de 10 x 2 x 1,5 m, puerta de guillotina levantada en el extremo izquierdo; z=0 es el nivel del agua
    limpia();L,A,H=10,2,1.5
    def barra(a,b,r):
        a,b=Vector(a),Vector(b);d=b-a;bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,location=(a+b)/2,vertices=10);o=bpy.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(M)
    M=mat(.07,.6);z0,z1=-.45,H-.45
    for y in(-A/2,A/2):
        for z in(z0,0.28,z1):barra((-L/2,y,z),(L/2,y,z),.035)
        for i in range(56):x=-L/2+L*i/55;barra((x,y,z0),(x,y,z1),.030 if i%11==0 else .014)
    for i in range(0,56,3):x=-L/2+L*i/55;barra((x,-A/2,z1),(x,A/2,z1),.016)
    for y in(-.5,0,.5):barra((-L/2,y,z1),(L/2,y,z1),.014)
    for i in range(9):y=-A/2+A*i/8;barra((L/2,y,z0),(L/2,y,z1),.016)
    for y in(-A/2,A/2):barra((-L/2,y,z0),(-L/2,y,z1+1.55),.04)
    barra((-L/2,-A/2,z1+1.55),(-L/2,A/2,z1+1.55),.04)
    for i in range(9):y=-A/2+A*i/8;barra((-L/2,y,z1+.1),(-L/2,y,z1+1.45),.018)
    for z in(.1,.75,1.45):barra((-L/2,-A/2,z1+z),(-L/2,A/2,z1+z),.03)
    luz((45,0,-35),3,.7)
    o=bpy.data.objects.new('p',None)
    camara((-9.5,-19,3.0),(0,0,.45),36);saca('jaula.png',1400,800,64)
    from bpy_extras.object_utils import world_to_camera_view as W
    for n,p in dict(izqf=(-5,-1,0),derf=(5,-1,0),izqt=(-5,1,0),dert=(5,1,0),cabra=(1.2,0,0),cab2=(1.2,0,.65)).items():
        v=W(bpy.context.scene,bpy.context.scene.camera,Vector(p));print('PT',n,round(v.x*1400),round((1-v.y)*800))
if 'bell' in sys.argv:
    # cámara a 1,1 m, a la altura de quien mira la tortuga tendida
    limpia()
    def loc_(P,rz,v):return tuple(Vector(P)+Matrix.Rotation(math.radians(rz),3,'Z')@Vector(v))
    def viga(a,b,r1,r2,g):
        a,b=Vector(a),Vector(b);d=b-a;bpy.ops.mesh.primitive_cone_add(radius1=r1,radius2=r2,depth=d.length,location=(a+b)/2,vertices=16);o=bpy.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(mat(g,.5))
    P=(0,0,0);rz=-24
    b,r,Q=pon('male_casualsuit03','short02',CAS,[(.95,.50),(.46,.42),(0,.10)],{**BR,'upperleg01.L':(-24,4,0),'lowerleg01.L':(10,0,0),'upperleg01.R':(15,-4,0),'lowerleg01.R':(20,0,0),'spine05':(4,0,0)},P,rz)
    D,I=loc_(P,rz,(-.17,-.30,.98)),loc_(P,rz,(.20,-.36,1.16));alcanza(r,'R',D,(-1,.4,-.6),45);alcanza(r,'L',I,(1,.3,-.8),45);mira(r,(-.8,-3.5,.2),.8)
    u=(Vector(I)-Vector(D)).normalized();D2=Vector(D)+Vector((0,-.05,.02));viga(D2-u*.33+Vector((0,0,-.05)),D2-u*.0,.040,.021,.12);viga(D2-u*.05,D2+u*.48,.021,.016,.14);viga(D2+u*.40,D2+u*.86,.012,.010,.05)
    h=_cab(r,'head',True);f=(r.matrix_world.to_3x3()@Vector((0,-1,0))).normalized()
    prof=[(0,.155),(.045,.150),(.085,.128),(.108,.09),(.118,.04),(.120,.012),(.150,-.004),(.178,-.030),(.176,-.036),(.115,-.006)]
    c=torno(prof,(0,0,0),.50,False,.95);c.scale=(.9,1.1,.92);c.location=h+Vector((0,.012,-.085));c.rotation_euler=(math.radians(10),0,math.radians(rz))
    # ayudante: kanzu, la túnica larga de Uganda
    P=(1.35,2.3,0);rz=-38
    b,r,Q=pon('male_casualsuit05','short01','middleage_african_male',[(0,.74)],{**BR,'upperleg01.L':(3,5,0),'upperleg01.R':(-4,-5,0),'spine05':(-5,0,0),'spine03':(-3,0,0)},P,rz)
    alcanza(r,'R',loc_(P,rz,(-.08,-.27,1.22)),(-1,.1,-1),20);mira(r,(-1.2,-3.5,.2),.8)
    vs=[];fs=[];N=120;R=50
    for j in range(R+1):
        t=j/R
        for i in range(N):
            a=2*math.pi*i/N;z=1.36-1.27*t;hx=.185+.09*t+.03*math.sin(math.pi*t);hy=.135+.085*t;p=1+(.06*math.sin(8*a+1+1.5*t)+.045*math.sin(5*a+2))*t**.8
            vs.append((hx*p*math.cos(a),hy*p*math.sin(a)+.05*(1-t)+.01,z))
    for j in range(R):
        for i in range(N):fs.append((j*N+i,(j+1)*N+i,(j+1)*N+(i+1)%N,j*N+(i+1)%N))
    me=bpy.data.meshes.new('k');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('k',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.74,.95));o.location=P;o.rotation_euler=(0,0,math.radians(rz))
    for p_ in me.polygons:p_.use_smooth=True
    luz((48,0,-50),3.2,.45);camara((-.3,-10,1.1),(.7,0,.95),19);saca('bell.png',1100,900,64)
