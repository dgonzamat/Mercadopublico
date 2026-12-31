from gen import *;import random
limpia();Q=float(sys.argv[1]);R=random.Random(5);C='/tmp/w/c/'
# animal: más grande que una hiena, orejas grandes, franja clara en los cuartos traseros
im=Image.open(C+'hiena0.png').convert('RGBA');a=np.asarray(im,float).copy();h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w];u=x/w;v=y/h
g=a[...,:3]@[.3,.59,.11];g=40+(g-g.min())*.55;fr=np.exp(-((u-(.83+.05*np.sin(v*5)))/.030)**2)*np.clip((.60-v)/.12,0,1)*np.clip((v-.12)/.1,0,1);n=nd.gaussian_filter(np.random.default_rng(1).standard_normal((h,w)),(6,1));n/=n.std();g=g+(150-g)*np.clip(fr*(.62+.35*n),0,1);a[...,:3]=g[...,None];Image.fromarray(a.clip(0,255).astype('uint8')).save(C+'nandi.png')
# cauce: el arroyo viene hacia la cámara
s=suelo(30,500,((.10,1.8),(.05,.35)),.28,(0,9,0));me=s.data
for vt in me.vertices:
    X,Y=vt.co.x,vt.co.y+9;cx=-.15+.45*math.sin(Y*.35);d=abs(X-cx);vt.co.z+=-.50*max(0,1-(d/1.0)**4)+.25*min(1,max(0,(d-1.05)/2.5))
bpy.ops.mesh.primitive_grid_add(x_subdivisions=260,y_subdivisions=400,size=26,location=(0,9,-.20));o=bpy.context.object;ruido(o,.03,.5);ruido(o,.012,.14);o.data.materials.append(mat(.14,.08))
relieve(C+'nandi.png',1.85,.24,(1.18,1.95,-.16),-4,1.0,0,1.15,.008,1)
b,r,P=persona('male_casualsuit02','short02','middleage_caucasian_male',[(.92,.55),(0,.26)],{**BR,'spine05':(-6,0,0),'neck01':(4,0,0),'head':(8,0,0),'upperleg01.L':(-12,5,0),'upperleg01.R':(10,-6,0),'upperarm01.R':(-18,-34,0),'lowerarm01.R':(-58,0,20),'upperarm01.L':(-10,42,0),'lowerarm01.L':(-20,0,0)},(-1.35,2.25,.04),76,dict(age=.55),'shoes02','fedora01',.35)
alcanza(r,'R',(-1.02,2.02,1.12),puno=48);alcanza(r,'L',(-1.06,2.36,.86),puno=30)
p=(en(r,'finger3-1.R')+en(r,'finger3-3.R',1))/2;d=Vector((-.10,-.25,.95)).normalized()
q=tubo([(*(p-d*.35),.013,.013),(*(p+d*.6),.011,.011),(*(p+d*1.8+Vector((0,0,.02))),.007,.007),(*(p+d*2.3+Vector((.05,0,-.06))),.003,.003)],.06,n=8,sub=1)
# orillas con pasto y arbustos
MT=[]
for q_ in range(6):
    V=[];F_=[];n=84;H=.42
    for i in range(n):
        an=6.28*i/n+R.uniform(-.3,.3);l=H*R.uniform(.45,1.2);c=math.cos(an);s_=math.sin(an);vv=len(V);w_=.0032;u_=R.uniform(.3,1.)
        for r_,z_,k_ in((.02,0,1),(.22*u_,.62,1),(.55*u_,.92,.7),(.9*u_,.80,.1)):V+=[(l*r_*c-w_*k_*s_,l*r_*s_+w_*k_*c,l*z_),(l*r_*c+w_*k_*s_,l*r_*s_-w_*k_*c,l*z_)]
        F_+=[(vv+2*e,vv+2*e+1,vv+2*e+3,vv+2*e+2) for e in range(3)]
    m=bpy.data.meshes.new('t');m.from_pydata(V,[],F_)
    for g_ in(.12,.24,.38):m.materials.append(mat(g_,.9))
    for f_ in m.polygons:f_.material_index=(f_.index//3)%3
    MT.append(m)
for k in range(2600):
    y=-.2+17*R.random()**1.3;x=R.uniform(-1,1)*(2.4+.8*(y+1.5));cx=-.15+.45*math.sin(y*.35);d=abs(x-cx)
    if d<.95 or (abs(x+1.35)<.4 and abs(y-2.3)<.5) or (.2<x<2.3 and 1.0<y<2.2):continue
    o=bpy.data.objects.new('t',R.choice(MT));bpy.context.scene.collection.objects.link(o);e=R.uniform(.6,1.5);o.scale=(e,e,e);o.location=(x,y,.25*min(1,max(0,(d-1.05)/2.5))-.02);o.rotation_euler=(0,0,R.random()*6.28)
def arbustos2(L):
    M=[]
    for q_ in range(5):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=.5,location=(0,-80,0));o=bpy.context.object;ruido(o,.30,.22);ruido(o,.16,.05);o.data.materials.append(mat(R.uniform(.06,.2),1));M.append(o)
    for x,y,h in L:
        for _ in range(9):
            o=R.choice(M).copy();bpy.context.scene.collection.objects.link(o);e=h*R.uniform(.5,.85);o.scale=(e,e,e);o.location=(x+R.uniform(-.5,.5)*h,y+R.uniform(-.3,.3)*h,h*R.uniform(.12,.6));o.rotation_euler=(R.random()*3,R.random()*3,R.random()*6)
arbustos2([(2.9,4.2,1.9),(4.6,3.6,1.7),(1.9,6.0,1.6),(-3.6,5.0,1.8),(-5.2,4.2,1.6),(-2.4,8,1.6),(5.5,6.5,2.4),(3.2,9,2.2)])
bosque(-14,14,15,26,26,(5,8),'copa',3,0,lambda x,y:abs(x)<1.5)
luz((46,0,-30),3.2,.7);camara((-.1,-2.5,1.5),(.1,2.2,.62),52);w,h=fin('nandi',Q,.68);cieloliso('nandi',h,w,lambda y:.88+0*y)
