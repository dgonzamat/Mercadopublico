from gen import *;import random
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
b,r1,P=persona('male_casualsuit02','short01',A,[(.92,.55),(0,.22)],{**I,**P_['L']},(-.42,2.20,0),12,dict(age=.65,**af),None)
b,r2,P=persona('male_casualsuit04','short01',A,[(.95,.35),(0,.12)],{**I,**P_['R']},(.50,2.12,0),-14,dict(age=.5,**af),None)
SK=[]
b,r,P=persona('male_casualsuit04','afro01',A,[(.95,.7),(0,.3)],{**I,'spine05':(8,0,0)},(.06,2.70,0),0,dict(age=.8,**af),None)
b,r,P=persona('male_casualsuit02','short01',A,[(.92,.18),(0,.35)],{**I,'spine05':(8,0,0)},(1.15,2.35,0),-34,dict(age=.55,**af),None)
b,m,P=persona('male_elegantsuit01','short02','middleage_caucasian_male',[(0,.62)],{**I,'spine05':(6,0,0),'upperarm01.L':(-22,30,0),'lowerarm01.L':(-22,0,-12)},(-1.18,1.75,0),58,dict(age=.65),'shoes02')
# salacot
t=en(m,'head');h=torno([(0,.150),(.05,.146),(.095,.115),(.118,.06),(.122,.0),(.150,-.012),(.178,-.036),(.174,-.042),(.12,-.01)],(0,0,0),.6,rug=.9);h.scale=(.98,1.12,1);h.location=(t.x+.012,t.y-.008,t.z-.075);h.rotation_euler=(math.radians(16),0,math.radians(58))
# choza y árboles
def choza(x,y,e=1):
    torno([(1.7*e,1.7*e),(1.7*e,0)],(x,y,0),.38,rug=1);k=torno([(0,3.5*e),(1.2*e,2.6*e),(2.45*e,1.45*e),(2.3*e,1.42*e),(1.2*e,2.4*e)],(x,y,0),.30,rug=1);ruido(k,.12,.10);caja((x+.25*e,y-1.72*e,.72*e),(.75*e,.12,1.45*e),.03)
choza(3.6,11.5);choza(-5.2,16,1)
bosque(-16,16,20,38,46,(6,10),'copa',3,0,lambda x,y:abs(x-3.6)<3 and y<22)
alcanza(r1,'L',(-.14,1.62,.87),puno=22);alcanza(r2,'R',(.33,1.62,.87),puno=22);mira(m,(.1,1.5,.9),.6)
for m in bpy.data.materials:   # piel algo más clara para que la cara se lea a lápiz
    if m.use_nodes:
        for n in m.node_tree.nodes:
            if n.type=='TEX_IMAGE' and n.image and 'african' in (n.image.name+n.image.filepath).lower():
                for l in list(n.outputs['Color'].links):
                    g=m.node_tree.nodes.new('ShaderNodeGamma');g.inputs[1].default_value=.42;t=l.to_socket;m.node_tree.links.new(n.outputs['Color'],g.inputs[0]);m.node_tree.links.new(g.outputs[0],t)
luz((62,0,-30),1.9,.95);camara((.12,-1.25,1.85),(.02,1.75,.98),50);w,h=fin('kongamato',Q,.70)
cieloliso('kongamato',h,w,lambda y:.88+0*y)
