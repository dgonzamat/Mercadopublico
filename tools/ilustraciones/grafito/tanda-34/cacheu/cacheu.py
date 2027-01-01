from base import *
limpia()
# canoa monoxila de 6,5 m, vista desde atras; dos pescadores adultos de espaldas
L=6.5;v=[];f=[];n=26;m=9
def sec(t):
    w=.40*max(0,1-abs(2*t-1)**3.0)**.6+.02;k=.10+.42*abs(2*t-1)**3;return w,k
for esc,dz in((1,0),(.84,.05)):
    for i in range(n+1):
        t=i/n;w,k=sec(t);y=(t-.5)*L*(1 if esc==1 else .955)
        for j in range(m+1):a=math.pi*j/m;v.append((-w*esc*math.cos(a),y,.40+k-(math.sin(a)**.7)*(.40+.25*k)*(1 if esc==1 else .86)))
N=(n+1)*(m+1)
for s in(0,1):
    for i in range(n):
        for j in range(m):a=s*N+i*(m+1)+j;f.append((a,a+1,a+m+2,a+m+1))
for i in range(n):
    for j in(0,m):a=i*(m+1)+j;f.append((a,a+m+1,a+m+1+N,a+N))
me=bpy.data.meshes.new('c');me.from_pydata(v,[],f);o=bpy.data.objects.new('canoa',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.13,.8))
for p in me.polygons:p.use_smooth=True
o.data.materials.clear();o.data.materials.append(mat(.16,.85));ruido(o,.02,.15)
e=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(e);o.parent=e
AF='middleage_african_male'
def sube(r):r.parent=e
b,r,P=pon('male_casualsuit05','short02',AF,[(1.0,.80),(0,.30)],{**BR,'upperleg01.L':(-4,10,0),'upperleg01.R':(4,-10,0),'head':(8,0,0)},(0,1.45,.14),180,None,None)
alcanza(r,'R',(.30,1.75,1.55),(1,-.5,-1),45);alcanza(r,'L',(.28,1.72,1.10),(-1,-.5,-1),45);sube(r)
q=tubo([(.52,1.95,3.1,.02,.02),(.30,1.75,1.55,.02,.02),(.10,1.55,.1,.02,.02)],.35,n=8,sub=1) if 0 else tubo([(.16,1.84,2.9,.02,.02),(.28,1.76,1.45,.02,.02),(.58,1.60,-.5,.02,.02)],.35,n=8,sub=1);q.parent=e
b,r,P=pon('male_casualsuit03','short04',AF,[(1.0,.60),(0,.22)],{**BR,**SEN},(0,-1.35,.42-.80),180,None,None)
alcanza(r,'R',(.52,-1.0,.80),(1,-.5,-1),45);alcanza(r,'L',(.10,-.85,1.05),(-1,-.5,-.6),45);sube(r)
q=tubo([(-.02,-.80,1.20,.018,.018),(.52,-1.0,.80,.018,.018),(.86,-1.12,.50,.02,.02),(.98,-1.17,.38,.09,.02),(1.22,-1.26,.10,.07,.015)],.35,n=10,sub=1);q.parent=e
e.location=(.55,16.5,-.10);e.rotation_euler=(0,0,math.radians(-52))
# el agua tapa lo que queda por debajo
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,100,0));w=bpy.context.object;w.is_holdout=True
luz((48,0,30),1.3,.75);cam(2.45,53,326/800,1200,800);saca(O+'canoa.png',1200,800,56)
