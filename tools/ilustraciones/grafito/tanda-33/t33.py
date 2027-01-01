"""Recreaciones de la tanda 33: objetos y figuras en volumen (Blender). Uso: python t33.py <escena>"""
from foto import *
from figura import _cab
def sombra(tam=60,loc=(0,10,0)):
    bpy.ops.mesh.primitive_plane_add(size=tam,location=loc);o=bpy.context.object;o.is_shadow_catcher=True;return o
def textura(o,f,rug=.5):
    m=mat(.5,rug);nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f);nt.links.new(t.outputs[0],b.inputs['Base Color']);o.data.materials.clear();o.data.materials.append(m)
def chapa(R,ang,L,n=40,m=60,rot=(0,0,0),loc=(0,0,0),tex=None,borde=.10,sem=1):
    """Trozo de cilindro (cofia) con borde roto; L a lo largo de x."""
    r=random.Random(sem);J=[borde*(.9*math.sin(j*.35+sem)+.6*math.sin(j*.93+2*sem)+.5*r.uniform(-1,1)*(j%4==0)) for j in range(m+1)];K=[r.uniform(-borde,borde) for _ in range(n+1)];vs=[];uv=[];fs=[]
    for i in range(n+1):
        for j in range(m+1):
            u=i/n;v=j/m;a=math.radians(ang)*(v-.5)*(1+J[j]*0+(.10*K[i] if j in(0,m) else 0));x=L*(u-.5)+(J[j]*1.6 if i in(0,n) else 0);vs.append((x,-R*math.sin(a)*-1,R*math.cos(a)-R));uv.append((u,v))
    for i in range(n):
        for j in range(m):a=i*(m+1)+j;fs.append((a,a+1,a+m+2,a+m+1))
    me=bpy.data.meshes.new('c');me.from_pydata(vs,[],fs);U=me.uv_layers.new()
    for f in me.polygons:
        f.use_smooth=True
        for l in f.loop_indices:U.data[l].uv=uv[me.loops[l].vertex_index]
    o=bpy.data.objects.new('c',me);bpy.context.scene.collection.objects.link(o);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.05
    o.location=loc;o.rotation_euler=[math.radians(v) for v in rot];textura(o,tex) if tex else o.data.materials.append(mat(.3));return o
def tobago():
    limpia();cam(4,.134,.5,44);luz((48,0,-35),3.2,.7);sombra()
    chapa(1.9,62,4.6,rot=(44,-3,-12),loc=(1.15,10.4,.62),tex='/tmp/g33/ave.png')
    caja((-1.5,9.0,.10),(1.3,.10,.10),.75,.6,0,(0,8,-20));chapa(1.9,24,1.5,rot=(4,3,35),loc=(2.6,8.0,.12),sem=5,borde=.12)
    pon('male_casualsuit04','short02',CAS,[(1.0,.75),(0,.25)],MIRA,(-1.75,9.9,0),118,dict(age=.45))
    pon('female_casualsuit01','ponytail01','middleage_caucasian_female',[(1.0,.25),(0,.12)],CADERA,(-2.75,10.9,0),135,dict(gender=0.,age=.45,height=.45))
    saca('tobago.png',1200,800,70)
def panel(c,rx,ry,rz,W=1.9,H=1.05):
    o=caja(c,(W,H,.04),.03,.15,0,(rx,ry,rz));m=o.data.materials[0];nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');t=nt.nodes.new('ShaderNodeTexBrick');k=nt.nodes.new('ShaderNodeTexCoord');t.offset=0;nt.links.new(k.outputs['Object'],t.inputs['Vector'])
    for a in('Color1','Color2'):t.inputs[a].default_value=(.025,)*3+(1,)
    t.inputs['Mortar'].default_value=(.75,)*3+(1,);t.inputs['Scale'].default_value=1;t.inputs['Mortar Size'].default_value=.008;t.inputs['Brick Width'].default_value=.19;t.inputs['Row Height'].default_value=.175;nt.links.new(t.outputs[0],b.inputs['Base Color'])
    M=Euler([math.radians(v) for v in(rx,ry,rz)]).to_matrix()
    for s in(-1,1):caja(Vector(c)+M@Vector((0,s*H/2,0)),(W,.05,.07),.8,.4,0,(rx,ry,rz));caja(Vector(c)+M@Vector((s*W/2,0,0)),(.05,H,.07),.8,.4,0,(rx,ry,rz))
def soumankoi():
    limpia();cam(1.65,.44,.5,58);luz((50,0,-40),3.3,.8);S=sombra(90,(0,20,0))
    X,Y,Z=-1.6,18.5,2.9
    for sx in(-1,1):
        for sy in(-1,1):panel((X+sx*1.02,Y+sy*.58*.5,Z+.62-sy*.36),38,sx*-6,4)
    b=caja((X,Y,Z-.15),(1.05,.9,.75),.8,.3,.06,(0,10,20));b.data.materials.clear();b.data.materials.append(metal(.85,.25));b.modifiers.new('u','SUBSURF').levels=4;b.modifiers['u'].render_levels=5;b.modifiers['u'].subdivision_type='SIMPLE';ruido(b,.16,.10)
    for s in(-1,1):
        caja((X+s*.42,Y-.1,Z-.95),(.24,.5,.85),.5,.5,.06,(0,s*-10,0));tubo([(X+s*.5,Y,Z+.3,.03,.03),(X+s*.1,Y,Z+1.3,.03,.03)],.7,n=8,sub=0)
    caja((X,Y,Z-.55),(1.2,.7,.08),.85,.4)
    for k in range(4):tubo([(X-.3+.2*k,Y,Z-.5,.012,.012),(X-.5+.33*k,Y-.1,Z-1.1,.012,.012),(X-.2+.1*k,Y,Z-1.5-.1*k,.010,.010)],.1,n=6,sub=1)
    # paracaídas
    R=1.9;H=Z+4.5;n=16;vs=[];fs=[];q=10
    for i in range(q+1):
        a=i/q*1.45
        for k in range(n*6):
            t=2*math.pi*k/(n*6);w=1-.07*abs(math.cos(n/2*t))*math.sin(a);vs.append((X+.5+R*math.sin(a)*math.cos(t)*w,Y+R*math.sin(a)*math.sin(t)*w,H+R*.75*(math.cos(a)-1)+.05*math.sin(5*t)*(i/q)))
    N=n*6
    for i in range(q):
        for k in range(N):fs.append((i*N+k,(i+1)*N+k,(i+1)*N+(k+1)%N,i*N+(k+1)%N))
    me=bpy.data.meshes.new('p');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.20,.8));me.materials.append(mat(.34,.8));[setattr(f,'use_smooth',True) for f in me.polygons]
    for f in me.polygons:f.material_index=((f.index%N)//6)%2
    for k in range(n):
        v=vs[q*N+k*6];tubo([(*v,.011,.011),(X+.06,Y,Z+1.35,.011,.011)],.05,n=5,sub=0)
    pon('male_casualsuit02','short02','middleage_african_male',[(1.0,.78),(0,.18)],{**MIRA,'neck01':(-8,0,0),'head':(-12,0,0)},(1.45,6.3,0),150,dict(age=.55))
    saca('soumankoi.png',1200,800,70)
def kudah():
    limpia();cam(14,.53,.5,60);luz((55,0,60),3.0,.9);P=[]
    def t(sec,g,rug=.3,sub=2):o=tubo(sec,g,rug,sub=sub);P.append(o);return o
    L=12.5;t([(-L,0,.9,.15,.2),(-L+1.5,0,.75,.55,.6),(-L+5,0,.25,1.25,1.3),(-4,0,0,1.5,1.55),(5,0,0,1.5,1.55),(L-3.4,0,-.05,1.42,1.45),(L-1.3,0,-.28,.95,.95),(L-.2,0,-.5,.3,.3)],.92)
    for s in(-1,1):
        o=t([(0,0,.5,1.5,.22),(-.3,s*6,.75,1.1,.16),(-.8,s*12.5,1.1,.6,.08)],.72)
        t([(-L+1.3,0,1.0,.8,.10),(-L+.7,s*4.3,1.15,.45,.06)],.8)
    def placa(V,g,w=.16):
        me=bpy.data.meshes.new('f');me.from_pydata([(x,s*w,z) for s in(-1,1) for x,z in V],[],[tuple(range(len(V))),tuple(range(2*len(V)-1,len(V)-1,-1))]+[(i,i+len(V),(i+1)%len(V)+len(V),(i+1)%len(V)) for i in range(len(V))]);o=bpy.data.objects.new('f',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(g,.3));P.append(o)
    placa([(-L+3.2,1.3),(-L+1.1,5.0),(-L-.5,5.0),(-L+.1,1.0)],.55)
    for s in(-1,1):
        for a,b in((-7.6,8.6),):P.append(caja(((a+b)/2,s*1.47,.10),(b-a,.16,.34),.06,.4))   # franja recta
    for k in range(19):P.append(caja((-6.6+.72*k,-1.42,.62),(.26,.14,.34),.10,.2))
    e=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(e)
    for o in P:o.parent=e
    e.location=(0,60,23.5);e.rotation_euler=(math.radians(-13),math.radians(2),math.radians(-30));bpy.context.view_layer.update()
    saca('kudah.png',1200,800,70)
def hewaheta():
    limpia();cam(1.7,.72,.5,50);noche(.10,.10,(50,0,30))
    s=suelo(160,400,((.35,5.),(.05,.5)),.10,(0,80,-.05));s.data.materials.clear();s.data.materials.append(mat(.04))
    c=bpy.context;me=s.data
    r=caja((-.4,14,.0),(4.2,60,.10),.22,1,0,(0,0,4));r.modifiers.new('u','SUBSURF').render_levels=5;r.modifiers['u'].subdivision_type='SIMPLE';ruido(r,.10,.5)
    l=bpy.data.lights.new('o','POINT');l.energy=26000;l.shadow_soft_size=3;q=bpy.data.objects.new('o',l);q.location=(6,45,22);bpy.context.scene.collection.objects.link(q)
    l=bpy.data.lights.new('f','SPOT');l.energy=220;l.spot_size=math.radians(50);l.spot_blend=.7;q=bpy.data.objects.new('f',l);q.location=(-1.2,13,.8);q.rotation_euler=Vector((.25,1,-.03)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(q)
    for k,(x,y,rz,g,h) in enumerate([(.55,9.4,172,.80,.5),(1.55,10.2,188,.35,.42),(2.5,9.2,196,.62,.55)]):
        b,r,P=pon(['male_casualsuit04','male_casualsuit03','male_casualsuit02'][k],'short0%d'%(2+k%2*2),'middleage_asian_male',[(1.0,g),(0,[.14,.55,.2][k])],[BR,MIRA,CADERA][k],(x,y,.05),rz,dict(age=.5,height=h));mira(r,(6,90,30),.8)
    R=random.Random(3)
    for k in range(330):                                       # matas de té
        x=R.choice((-1,1))*R.uniform(3.2,17);y=R.choice((R.uniform(7,18),R.uniform(7,42)))
        if x<0 and y<14 and x>-5.2:continue
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=R.uniform(.45,.7),location=(x,y,.15));o=bpy.context.object;o.scale=(1.2,1,.75);ruido(o,.22,.30);ruido(o,.14,.035);o.data.materials.append(mat(R.uniform(.10,.20),1))
    saca('hewaheta.png',1200,800,80)
def kwaj():
    limpia();cam(5,.89,.5,55);noche(.5,.25,(50,0,40))
    X,Y=17,62;a,b,h=11,6.5,11;vs=[(X+sx*w,Y+sy*w,z) for w,z in((a,0),(b,h)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
    me=bpy.data.meshes.new('r');me.from_pydata(vs,[],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)]);o=bpy.data.objects.new('r',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.42,.9));o.rotation_euler=(0,0,0)
    t=math.atan2(a-b,h);N=Vector((0,-math.cos(t),math.sin(t)))
    for rr,g,d in((3.9,.75,.25),(3.5,.16,.4)):bpy.ops.mesh.primitive_cylinder_add(radius=rr,depth=d,vertices=64,location=Vector((X,Y-(a+b)/2,h*.52)),rotation=N.to_track_quat('Z','Y').to_euler());bpy.context.object.data.materials.append(mat(g,.6))
    caja((X-17,Y+4,2),(14,9,4),.35,.9);caja((X+18,Y+3,2.3),(12,9,4.6),.35,.9)
    saca('kwaj.png',1200,800,60)
def beira():
    limpia();camara((.05,-1.25,1.52),(.0,2,1.62),62);luz((70,0,40),.35,.10)
    for x in(-.55,.55):
        l=bpy.data.lights.new('o','AREA');l.energy=3;l.size=.6;q=bpy.data.objects.new('o',l);q.location=(x*1.6,1.2,1.9);q.rotation_euler=(Vector((x,.2,1.1))-Vector(q.location)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(q)
    for x,g,k in((-.56,.82,0),(.56,.82,1)):
        b,r,P=pon('male_elegantsuit01' if 0 else 'male_casualsuit03','short02','middleage_african_male',[(0,g)],SEN,(x,.28,.0),180,dict(age=.6),None,-.02);mira(r,(-2.3,6,3.6),.8)
        if k==0:alcanza(r,'R' if 0 else 'L',(-.30,.72,1.18),(-1,0,-1),40);alcanza(r,'R',(-.22,.80,1.36),(1,0,-1),30)
        else:alcanza(r,'L',(.35,.72,1.15),(-1,0,-1),40);alcanza(r,'R',(.85,.66,1.15),(1,0,-1),40)
        c=_cab(r,'head');z=c.z+.10
        tubo([(c.x+.105*math.cos(a),c.y+.02,z+.115*math.sin(a)+.02,.012,.02) for a in [math.pi*i/12 for i in range(13)]],.03,.4,8,1)
        for s in(-1,1):bpy.ops.mesh.primitive_cylinder_add(radius=.045,depth=.05,location=(c.x+s*.10,c.y+.01,z+.02),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(mat(.05,.4))
        caja((x,.02,.75),(.52,.14,.95),.16,.9,.07)
        tubo([(x,.72,.75,.022,.022),(x,.74,1.05,.022,.022)],.1);tubo([(x-.20,.74,1.20,.02,.02),(x-.17,.74,1.07,.022,.022),(x,.74,1.05,.03,.03),(x+.17,.74,1.07,.022,.022),(x+.20,.74,1.20,.02,.02)],.08)
    # tablero
    caja((0,1.18,1.02),(2.5,.10,.52),.10,.8,.02,(-12,0,0));caja((0,1.12,1.33),(2.6,.42,.05),.05,.9,.02)
    R=random.Random(4)
    for x in(-.95,-.74,-.53,-.32,.32,.53,.74,.95):
        for z in(.90,1.10,1.25)[:3]:
            for rr,g,d in((.075,.5,.02),(.064,.03,.03)):bpy.ops.mesh.primitive_cylinder_add(radius=rr,depth=d,location=(x,1.115+(1.02-z)*-.2,z-.03),rotation=(math.radians(78),0,0));bpy.context.object.data.materials.append(mat(g,.4))
            a=R.random()*6;caja((x+.02*math.cos(a),1.09+(1.02-z)*-.2,z-.03+.02*math.sin(a)),(.07,.01,.008),.9,.5,0,(0,math.degrees(-a),0))
    for z in(.85,1.0,1.15):
        for x in(-.15,-.05,.05,.15):bpy.ops.mesh.primitive_cylinder_add(radius=.034,depth=.03,location=(x,1.10,z),rotation=(math.radians(78),0,0));bpy.context.object.data.materials.append(mat(.35,.4))
    caja((0,.62,.72),(.36,.9,.24),.14,.8,.03)
    for x in(-.06,.0,.06):tubo([(x,.62,.84,.012,.012),(x,.66,1.02,.014,.014)],.5,n=8)
    # marco de ventanas
    Y=1.36;G=.05
    caja((0,Y,2.24),(3.6,.2,.34),G,.9,.03)
    for x in(0,):caja((x,Y,1.72),(.09,.16,.95),G,.9,.02)
    for s in(-1,1):caja((s*.98,Y-.06,1.72),(.10,.20,1.0),G,.9,.02,(0,s*9,0));caja((s*1.62,Y-.55,1.72),(.12,.4,1.0),G,.9,.02,(0,0,s*-30));caja((s*1.5,.5,1.28),(.10,1.8,.14),G,.9)
    caja((0,.75,2.22),(1.0,1.2,.10),.07,.9,.03)
    for i in range(6):
        for j in range(5):caja((-.38+.15*i,.45+.14*j,2.15),(.04,.03,.05),.5,.4)
    saca('beira.png',1200,800,90)
if __name__=='__main__':globals()[sys.argv[1]]()
