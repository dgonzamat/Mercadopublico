from gen import *;import random
limpia();Q=float(sys.argv[1]);R=random.Random(5);C='/tmp/w/c/'
s=suelo(34,360,((.22,3.),(.10,.6)),.26,(0,10,0));mancha(s,.18,.34,2)
# matas de tussock
MT=[]
for q_ in range(6):
    V=[];F_=[];n=90;H=.38
    for i in range(n):
        a=6.28*i/n+R.uniform(-.3,.3);l=H*R.uniform(.45,1.2);c=math.cos(a);s_=math.sin(a);v=len(V);w=.0036;u=R.uniform(.5,1.3)
        for r_,z_,k_ in((.02,0,1),(.22*u,.62,1),(.55*u,.92,.7),(.9*u,.80,.1)):V+=[(l*r_*c-w*k_*s_,l*r_*s_+w*k_*c,l*z_),(l*r_*c+w*k_*s_,l*r_*s_-w*k_*c,l*z_)]
        F_+=[(v+2*e,v+2*e+1,v+2*e+3,v+2*e+2) for e in range(3)]
    me=bpy.data.meshes.new('t');me.from_pydata(V,[],F_)
    for g_ in(.14,.26,.42):me.materials.append(mat(g_,.9))
    for f_ in me.polygons:f_.material_index=(f_.index//3)%3
    MT.append(me)
for k in range(1500):
    y=-1.4+17*R.random()**1.4;x=R.uniform(-1,1)*(2.2+.75*(y+2))
    if (x+.3)**2/2.9+(y-2.3)**2/1.7<1 or (abs(x+.25)<1.3 and .35<y<1.6):continue
    o=bpy.data.objects.new('t',R.choice(MT));bpy.context.scene.collection.objects.link(o);e=R.uniform(.6,1.45);o.scale=(e,e,e);o.location=(x,y,0);o.rotation_euler=(0,0,R.random()*6.28)
def carton(png,L,x,y,flip,k):
    """Ave recortada de la foto, plana y sin luz de la escena: conserva pico, ojo y plumaje."""
    im=Image.open(png).convert('RGBA');im=im.crop(im.getchannel('A').point(lambda v:255*(v>120)).getbbox())
    if flip:im=im.transpose(Image.FLIP_LEFT_RIGHT)
    a=np.asarray(im,float)/255;g=a[...,:3]@[.45,.35,.20];p=a[...,3]>.6;lo,hi=np.percentile(g[p],(2,98));g=np.clip((g-lo)/(hi-lo),0,1)**1.9*k*1.1+.035;H_,W_=g.shape
    B=np.dstack([g,g,g,(a[...,3]>.5).astype(float)])[::-1];t=bpy.data.images.new('c',W_,H_,alpha=True);t.colorspace_settings.name='Non-Color';t.pixels=B.astype('f').ravel();t.pack()
    h_=L*H_/W_;me=bpy.data.meshes.new('c');me.from_pydata([(-L/2,0,0),(L/2,0,0),(L/2,0,h_),(-L/2,0,h_)],[],[(0,1,2,3)]);u=me.uv_layers.new()
    for q,c in enumerate(((0,0),(1,0),(1,1),(0,1))):u.data[q].uv=c
    m=bpy.data.materials.new('c');m.use_nodes=True;n=m.node_tree;n.nodes.clear();T=n.nodes.new('ShaderNodeTexImage');T.image=t;E=n.nodes.new('ShaderNodeEmission');X=n.nodes.new('ShaderNodeBsdfTransparent');M=n.nodes.new('ShaderNodeMixShader');O=n.nodes.new('ShaderNodeOutputMaterial')
    n.links.new(T.outputs[0],E.inputs[0]);n.links.new(T.outputs[1],M.inputs[0]);n.links.new(X.outputs[0],M.inputs[1]);n.links.new(E.outputs[0],M.inputs[2]);n.links.new(M.outputs[0],O.inputs[0]);me.materials.append(m)
    o=bpy.data.objects.new('c',me);bpy.context.scene.collection.objects.link(o);o.location=(x,y,-.01);o.rotation_euler=(math.radians(-8),0,0)
carton(C+'tak35.png',.84,-.72,2.08,0,.55);carton(C+'tak0.png',.84,.24,2.22,1,.55)
#relieve(C+'tak47.png' if 0 else C+'tak9.png',.60,.12,(2.05,1.75,.0),-8,1.25,1,1.1,.005,1)
# red caída sobre las dos aves
nx,ny=62,40;vs=[];fs=[]
for j in range(ny):
    for i in range(nx):
        x=-1.65+3.0*i/(nx-1);y=1.55+1.6*j/(ny-1);d1=math.hypot((x+.72)/.42,(y-2.25)/.34);d2=math.hypot((x-.18)/.42,(y-2.40)/.34)
        z=.05+.58*math.exp(-min(d1,d2)**2*.9)+.02*math.sin(i*1.3)*math.cos(j*1.7);vs.append((x+R.uniform(-.006,.006),y,z))
for j in range(ny-1):
    for i in range(nx-1):a=j*nx+i;fs.append((a,a+1,a+nx+1,a+nx))
me=bpy.data.meshes.new('red');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('red',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.62,.9));m=o.modifiers.new('w','WIREFRAME');m.thickness=.0036;m.use_even_offset=False
ca='middleage_caucasian_male'
AG={**CUCLI,'upperarm01.L':(-30,34,0),'lowerarm01.L':(-10,0,0),'upperarm01.R':(-30,-34,0),'lowerarm01.R':(-10,0,0),'neck01':(6,0,0),'head':(4,0,0)}
persona('male_casualsuit02','short02',ca,[(.92,.20),(0,.35)],AG,(-1.75,2.85,-.42),62,dict(age=.65),'shoes02','fedora01',.16)
persona('male_casualsuit02','short04',ca,[(.92,.45),(0,.12)],AG,(1.25,3.15,-.42),-58,dict(age=.5),'shoes02','fedora01',.3)
persona('male_worksuit01','short03',ca,[(0,.16)],{**CAMINA,'spine05':(12,0,0),'upperarm01.L':(-46,20,0),'upperarm01.R':(-46,-20,0),'lowerarm01.L':(-10,0,0),'lowerarm01.R':(-10,0,0)},(2.55,3.6,0),-14,dict(age=.45),'shoes02')
persona('female_casualsuit01','bob01','middleage_caucasian_female',[(.95,.6),(0,.15)],{**MIRA},(-.65,4.3,0),4,dict(gender=0.,age=.4),'shoes02')
# agua del lago
a=caja((0,24,.10),(60,13,.12),.30,.15)
luz((50,0,-38),3.0,.6);camara((0,-1.9,1.55),(.22,2.7,.62),50);w,h=fin('takahe',Q,.68)
fondo('/tmp/w/r_takahe.png','/tmp/w/b/takahe-1948-murchison.jpg','/tmp/w/g_takahe.png',int(h*.31),int(h*.36),.0,1,.02,.66,1.35)
