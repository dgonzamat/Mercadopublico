from gen import *;import random
from figura import _cab,_gira
limpia();Q=float(sys.argv[1]);R=random.Random(5)
s=suelo(60,300,((.10,2.),(.04,.3)),.34,(0,18,0));mancha(s,.22,.42,2)
# mesa de campaña con los libros
caja((0,1.35,.74),(1.5,.80,.035),.30,.5,.008)
for x in(-.66,.66):
    for y in(1.02,1.68):caja((x,y,.36),(.05,.05,.74),.22,.6)
def libro(x,y,rz,izq,der,esc=.30,z=.762):
    e=bpy.data.objects.new('l',None);bpy.context.scene.collection.objects.link(e)
    t=caja((0,0,.006),(esc*2.06,esc*1.36,.012),.06,.6,.003);t.parent=e
    for s_,png in((-1,izq),(1,der)):
        n=14;vs=[];uv=[];fs=[]
        for i in range(n+1):
            u=i/n;zz=.014+.030*math.sin(math.pi*min(1,u*1.0+.08))*(1-u*.55)
            for v in(0,1):vs.append((s_*u*esc,(v-.5)*esc*1.3,zz));uv.append(((u if s_>0 else 1-u),v))
        for i in range(n):a=2*i;fs.append((a,a+2,a+3,a+1) if s_>0 else (a,a+1,a+3,a+2))
        me=bpy.data.meshes.new('p');me.from_pydata(vs,[],fs);l=me.uv_layers.new();q=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',q);l.data.foreach_set('uv',np.array(uv)[q].ravel());o=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(o)
        for f in me.polygons:f.use_smooth=True
        me.materials.append(textura(np.asarray(Image.open(png).convert('L'),float)/255,'pg'+str(len(bpy.data.images))));o.parent=e
    e.location=(x,y,z);e.rotation_euler=(0,0,math.radians(rz));return e
libro(.02,1.26,-6,'/tmp/w/c/texto.png','/tmp/w/c/pagina.png',.36);b=caja((-.56,1.52,.79),(.26,.34,.05),.10,.5,.006,(0,0,12))
af=dict(african=1.,caucasian=0.,asian=0.);A='middleage_african_male'
SE={**SEN,'spine05':(12,0,0),'neck01':(8,0,0),'head':(10,0,0),'upperarm01.L':(-30,34,0),'lowerarm01.L':(-34,0,-16),'upperarm01.R':(-26,-34,0),'lowerarm01.R':(-36,0,16)}
P_=dict(L={'upperarm01.L':(-52,14,0),'lowerarm01.L':(-6,0,-14)},R={'upperarm01.R':(-40,-18,0),'lowerarm01.R':(-12,0,8)})
I={**BR,'spine05':(16,0,0),'spine03':(8,0,0),'neck01':(2,0,0),'head':(2,0,0)}
def pano(b,r,tipo,g,sem):
    """Ropa de tela suelta sobre el cuerpo ya colocado: manto anudado a un hombro o camisa ancha sin cuello, y paño hasta la pantorrilla."""
    import bmesh
    from mathutils import noise
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(b.evaluated_get(dg));me.transform(b.matrix_world)
    v=lambda h,c=False:_cab(r,h,c)
    cad=(v('upperleg01.L')+v('upperleg01.R'))/2;hL,hR=v('upperarm01.L'),v('upperarm01.R');cu=v('neck01');lat=(hL-hR).normalized();up=(cu-cad).normalized();H=(cu-cad).length;an=(hL-hR).length
    bm=bmesh.new();bm.from_mesh(me);fuera=[];dl=bm.verts.layers.deform.active;gn={g.index:g.name for g in b.vertex_groups}
    malo=('lowerarm','wrist','finger','metacarpal')
    def dom(x):q=[(w,gn.get(k,'')) for k,w in x[dl].items() if gn.get(k,'') in r.pose.bones];return max(q)[1] if q else ''
    mal={x for x in bm.verts if dom(x).startswith(malo)}
    brazo=[(v('upperarm01.'+S),v('lowerarm01.'+S),v('wrist.'+S)) for S in'LR']
    def dist(p,a,c):
        t=max(0,min(1,(p-a).dot(c-a)/(c-a).length_squared));return (p-a-(c-a)*t).length,t
    for f in bm.faces:
        p=f.calc_center_median();h=(p-cad).dot(up)/H;x=(p-cad).dot(lat)/an;ok=p.z>cad.z-.03 and h<.98 and not any(x_ in mal for x_ in f.verts)
        for a,e,w in brazo:
            d1,t1=dist(p,a,e);d2,_=dist(p,e,w)
            if abs(x)>.40 and d2<d1*.98:ok=False
            if tipo=='manto' and abs(x)>.44 and h<.86:ok=False
            if abs(x)>.44 and d1<.10 and t1>.80:ok=False
        if tipo=='manto' and h>.60+.62*(x+.10):ok=False
        if not ok:fuera.append(f)
    bmesh.ops.delete(bm,geom=fuera,context='FACES');bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0015)
    # solo la pieza mayor
    vis=set();mej=[]
    for f0 in bm.faces:
        if f0 in vis:continue
        q=[f0];vis.add(f0);c=[]
        while q:
            f=q.pop();c.append(f)
            for e in f.edges:
                for z in e.link_faces:
                    if z not in vis:vis.add(z);q.append(z)
        if len(c)>len(mej):mej=c
    mej=set(mej);bmesh.ops.delete(bm,geom=[f for f in bm.faces if f not in mej],context='FACES')
    for _ in range(20):bmesh.ops.smooth_vert(bm,verts=bm.verts,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bm.normal_update()
    for x in bm.verts:
        h=(x.co-cad).dot(up)/H;u=x.co.dot(lat);n=noise.noise(Vector((u*16+sem,h*3+u*5,sem)))
        x.co+=x.normal*(.034+.014*n+.03*max(0,.35-h))
    fw=lat.cross(up).normalized();fw=fw if fw.dot(v('eye.L',True)-v('head'))>0 else -fw
    pe=[(x.co-cad).dot(fw) for x in bm.verts if .45<(x.co-cad).dot(up)/H<.8];F0=sorted(pe)[int(len(pe)*.985)]
    for x in bm.verts:      # la tela cuelga recta desde el pecho
        q=x.co-cad;h=q.dot(up)/H;u=q.dot(lat)/an;f=q.dot(fw)
        if f>0 and h<.80:
            t=F0*math.sqrt(max(0,1-(u/.62)**2))*min(1,(.80-h)/.14)+f*(1-min(1,(.80-h)/.14));x.co+=fw*(max(f,t)-f+.006*math.sin(u*22+sem)*min(1,max(0,.75-h)*2))
    m2=bpy.data.meshes.new('t');bm.to_mesh(m2);o=bpy.data.objects.new('t',m2);bpy.context.scene.collection.objects.link(o);m2.materials.append(mat(g,.95))
    for f in m2.polygons:f.use_smooth=True
    d=o.modifiers.new('s','SUBSURF');d.levels=d.render_levels=1;d=o.modifiers.new('g','SOLIDIFY');d.thickness=.006
    # paño de la cintura: anillos con pliegues
    pL,pR=v('foot.L'),v('foot.R');ab=(pL+pR)/2;fr=lat.cross(Vector((0,0,1))).normalized();N=96;vs=[];z0=cad.z+.06;z1=.30
    for a in range(22):
        t=a/21;c=cad.lerp(Vector((ab.x,ab.y,0)),t*.75);
        for q in range(N):
            w=2*math.pi*q/N;pl=.004+.020*t;rx=.185+.055*t+pl*math.sin(w*9+sem)+pl*.7*math.sin(w*17+2*sem);ry=.135+.065*t+pl*math.sin(w*9+sem)
            p=Vector((c.x,c.y,0))+lat*(rx*math.cos(w))+fr*(ry*math.sin(w));vs.append((p.x,p.y,z0+(z1-z0)*t+.012*t*math.sin(w*5+sem)))
    fs=[(a*N+q,a*N+(q+1)%N,(a+1)*N+(q+1)%N,(a+1)*N+q) for a in range(21) for q in range(N)]
    m3=bpy.data.meshes.new('p');m3.from_pydata(vs,[],fs);o=bpy.data.objects.new('p',m3);bpy.context.scene.collection.objects.link(o);m3.materials.append(mat(g*.8 if tipo=='manto' else g*.45,.95))
    for f in m3.polygons:f.use_smooth=True
    d=o.modifiers.new('g','SOLIDIFY');d.thickness=.006
def vecino(piel,pz,loc,rz,edad,**k):
    b,r,P=humano((),'afro01',dict(age=edad,weight=.36,muscle=.55,**af,**k),piel);tinta(P[0],[(0,.03)]);pose(r,pz);r.rotation_euler=(0,0,math.radians(rz));r.location=loc;bpy.context.view_layer.update();return b,r
Y='young_african_male';V='old_african_male'
b1,r1=vecino(V,{**I,**P_['L']},(-.42,2.20,0),12,.8);b2,r2=vecino(A,{**I,**P_['R']},(.50,2.12,0),-14,.5)
b3,r3=vecino(A,{**I,'spine05':(8,0,0)},(.06,2.70,0),0,.6);b4,r4=vecino(Y,{**I,'spine05':(8,0,0)},(1.15,2.35,0),-34,.45)
b,m,P=persona('male_elegantsuit01','short02','middleage_caucasian_male',[(0,.62)],{**I,'spine05':(6,0,0),'upperarm01.L':(-22,30,0),'lowerarm01.L':(-22,0,-12)},(-1.18,1.75,0),58,dict(age=.65),'shoes02')
# salacot
t=en(m,'head');h=torno([(0,.150),(.05,.146),(.095,.115),(.118,.06),(.122,.0),(.150,-.012),(.178,-.036),(.174,-.042),(.12,-.01)],(0,0,0),.6,rug=.9);h.scale=(.98,1.12,1);h.location=(t.x+.012,t.y-.008,t.z-.075);h.rotation_euler=(math.radians(16),0,math.radians(58))
# choza y árboles
def choza(x,y,e=1):
    torno([(1.7*e,1.7*e),(1.7*e,0)],(x,y,0),.38,rug=1);k=torno([(0,3.5*e),(1.2*e,2.6*e),(2.45*e,1.45*e),(2.3*e,1.42*e),(1.2*e,2.4*e)],(x,y,0),.30,rug=1);ruido(k,.12,.10);caja((x+.25*e,y-1.72*e,.72*e),(.75*e,.12,1.45*e),.03)
choza(3.6,11.5);choza(-5.2,16,1)
bosque(-16,16,20,38,46,(6,10),'copa',3,0,lambda x,y:abs(x-3.6)<3 and y<22)
alcanza(r1,'L',(-.14,1.62,.87),puno=22);alcanza(r2,'R',(.33,1.62,.87),puno=22);mira(m,(.1,1.5,.9),.6)
pano(b1,r1,'manto',.62,1);pano(b2,r2,'camisa',.5,2);pano(b3,r3,'camisa',.75,3);pano(b4,r4,'manto',.30,4)
for m in bpy.data.materials:   # piel algo más clara para que la cara se lea a lápiz
    if m.use_nodes:
        for n in m.node_tree.nodes:
            if n.type=='TEX_IMAGE' and n.image and 'african' in (n.image.name+n.image.filepath).lower():
                for l in list(n.outputs['Color'].links):
                    g=m.node_tree.nodes.new('ShaderNodeGamma');g.inputs[1].default_value=.72;t=l.to_socket;m.node_tree.links.new(n.outputs['Color'],g.inputs[0]);m.node_tree.links.new(g.outputs[0],t)
luz((58,0,-34),1.7,.95);camara((.12,-1.25,1.85),(.02,1.75,.98),50);w,h=fin('kongamato',Q,.70)
cieloliso('kongamato',h,w,lambda y:.88+0*y)
