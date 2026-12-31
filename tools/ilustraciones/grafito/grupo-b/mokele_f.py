from gen import *
limpia();Q=float(sys.argv[1])
bpy.ops.mesh.primitive_grid_add(x_subdivisions=700,y_subdivisions=700,size=1000,location=(0,480,0));o=bpy.context.object;ruido(o,.22,2.2);ruido(o,.10,.9);o.data.materials.append(mat(.10,.12));bpy.ops.object.shade_smooth()
Y=265
# animal: lomo ancho, cuello largo, cabeza pequeña (cinco metros a la vista)
c=[(-2.3,0,-.35,.4,.3),(-1.7,0,.12,.8,.55),(-.8,0,.38,1.05,.75),(.2,0,.42,1.0,.75),(1.0,0,.25,.75,.65),(1.5,0,.25,.48,.5),(1.85,0,.65,.33,.36),(2.1,0,1.3,.24,.26),(2.22,0,2.0,.20,.21),(2.35,0,2.55,.18,.18),(2.62,0,2.80,.18,.17),(2.95,0,2.78,.15,.12),(3.22,0,2.70,.08,.07)]
t=tubo([(x+3,Y+y,z,a,b) for x,y,z,a,b in c] ,.018,.5)
F=[('male_casualsuit04','short01',[(.95,.45),(0,.15)],-2.4,80,{**BR,'upperarm01.R':(-96,-10,0),'lowerarm01.R':(-6,0,0)},182),('male_casualsuit04','afro01',[(.95,.2),(0,.2)],.0,77,{**BR,'neck01':(-4,0,0)},176),('male_casualsuit04','short01',[(.95,.65),(0,.3)],2.7,81,{**BR},172)]
for k,(ro,pe,zo,x,y,pz,rz) in enumerate(F):
    b,r,P=persona(ro,pe,'middleage_african_male',zo,pz,(x-1.5,y,-.86),rz,dict(african=1.,caucasian=0.,asian=0.))
selva(-105,105,900,23,620,2,.13,40,2.3,0)
luz((48,0,-30),3.0,.75);bpy.context.scene.world.node_tree.nodes;camara((0,0,4.6),(0,265,1.9),9.2);bpy.context.scene.camera.data.clip_end=3000
w,h=fin('mokele',Q,.66)
cieloliso('mokele',h,w,lambda y:.80+0*y)
