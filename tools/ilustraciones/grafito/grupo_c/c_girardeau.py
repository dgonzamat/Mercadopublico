from clib import *;from pan import *
limpia();hdri('kloppenheim_02',.12,.35);sombra()
# trozo grande de la nave: redondeado, sin costuras, partido por un lado; dentro, asiento y panel
import bmesh
m=bmesh.new();bmesh.ops.create_uvsphere(m,u_segments=260,v_segments=150,radius=1);
for v in m.verts:
    x,y,z=v.co;n=noise_(x*2.2,y*2.2,z*2.2)*.5+noise_(x*6,y*6,z*6)*.10;v.co=Vector((x*2.9,y*2.1,z*1.45));v.tag=(x*.75-y*.72+n>.62)
bmesh.ops.delete(m,geom=[v for v in m.verts if v.tag],context='VERTS');
for _ in range(14):
    B=[v for v in m.verts if v.is_boundary];N={v:sum((e.other_vert(v).co for e in v.link_edges if e.is_boundary),Vector())/2 for v in B if sum(e.is_boundary for e in v.link_edges)==2}
    for v,c in N.items():v.co=c
me=bpy.data.meshes.new('w');m.to_mesh(me);o=bpy.data.objects.new('w',me);bpy.context.scene.collection.objects.link(o)
for f in me.polygons:f.use_smooth=True
me.materials.append(metal(.75,.28));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.09;nave=o
with nuevos() as n:
    caja((1.0,-.7,-.25),(.75,.65,.10),.45,.3,.04);caja((.72,-.62,.12),(.10,.6,.72),.45,.3,.04,(0,-12,0));caja((-.45,-.35,.30),(1.5,.10,.85),.10,.4,.02,(0,0,0))
    for i in range(7):
        for j in range(4):bpy.ops.mesh.primitive_cylinder_add(radius=.075,depth=.05,location=(-1.05+.2*i,-.42,.02+.19*j),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mat(.85,.2))
g=grupo([nave]+n.o,(-2.0,9.6,1.0),(6,-7,18))
random.seed(5)
for i in range(46):                                          # restos dispersos
    a=random.uniform(-6,5);y=random.uniform(5.2,12);s=random.uniform(.08,.34)
    if abs(a-.8)<1.7 and y<8:continue
    bpy.ops.mesh.primitive_plane_add(size=s,location=(a,y,s*.18),rotation=(random.uniform(-.7,.7),random.uniform(-.7,.7),random.uniform(0,3)));o=bpy.context.object;ruido(o,.1,.2);bpy.ops.object.modifier_add(type='SUBSURF');o.data.materials.append(metal(.7,.3));q=o.modifiers.new('t','SOLIDIFY');q.thickness=.01
# tres cuerpos tendidos: cabeza grande, brazos largos, ojos ovalados, cubiertos por un material brillante
for x,y,rz,k in((-.75,5.0,34,0),(.55,5.3,-20,1),(1.75,5.0,-48,2)):
    b,r,P=humano(('male_worksuit01',),None,dict(gender=.5,age=.32,muscle=.35,weight=.22,height=.35),None)
    r.pose.bones['head'].scale=(1.5,1.42,1.5);pose(r,{**BR,'upperleg01.L':(0,7,0),'upperleg01.R':(0,-5,0),'head':(0,14*(k-1),0)})
    b.data.materials.clear();b.data.materials.append(metal(.72,.34));P[0].data.materials.clear();P[0].data.materials.append(metal(.70,.36));ruido(P[0],.022,.06)
    for m in b.modifiers:
        if m.type=='SUBSURF':m.levels=m.render_levels=1
    h=r.pose.bones['head']
    with nuevos() as n:
        for s in(-1,1):bpy.ops.mesh.primitive_uv_sphere_add(radius=1);o=bpy.context.object;o.scale=(.060,.026,.042);o.rotation_euler=(0,s*.45,s*.25);o.data.materials.append(mat(.008,.06));o.location=Vector((s*.058,-.155,0))+(h.head+(h.tail-h.head)*.52)
    for o in n.o:o.parent=r
    r.rotation_euler=(math.radians(-90),0,math.radians(rz));e=1.0;r.scale=(e,)*3;r.location=(x,y-.6,.14);bpy.context.view_layer.update()
    for l,q in(('L',1),('R',-1)):alcanza(r,l,r.matrix_world@Vector((q*(.30+.05*k),.03,.52)))
NE='shoes03'
pon('male_elegantsuit01','short01',CAS,[(0,.04)],{**BR,'spine03':(8,0,0),'spine01':(8,0,0),'neck01':(16,0,0),'head':(18,0,0),'upperarm01.L':(-12,32,0),'lowerarm01.L':(-78,0,-42),'upperarm01.R':(-12,-32,0),'lowerarm01.R':(-78,0,42)},(.55,7.6,0),4,dict(age=.8))
b,r,P=pon('male_worksuit01','short02',CAS,[(0,.13)],{**MIRA},(2.7,9.6,0),-20);gorra(r)
b,r,P=pon('male_worksuit01','short02',CAS,[(0,.13)],{**MIRA},(3.3,8.2,0),-55);gorra(r)
pon('male_casualsuit03','short04',CAS,[(1.0,.4),(0,.1)],{**MIRA,**CAMINA},(4.9,11.5,0),30)
auto((6.6,17,0),35,.05,'sedan',1940,900)
punto((3.2,13,1.6),320,.5);punto((-.4,13,1.6),260,.5)
foco((8,3.0,3.2),(.6,6.8,.3),900,46,.3)
cam(2.2,58,-10);junta('/tmp/ref/c/girardeau',1200,820,16,lambda A:A*.62)
