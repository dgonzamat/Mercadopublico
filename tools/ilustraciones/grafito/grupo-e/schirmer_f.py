from be import *
limpia();hdri('rural_evening_road',.54,.35);piso()
# objeto ovalado de metal pulido, 6 m, pasarela y ojos de buey, suspendido a unos 2 m de la vía
Y=17;X=-.4;Z=3.6
o=bola((X,Y,Z),1,.75,(3.0,3.0,1.35),.18);o.data.materials.clear();o.data.materials.append(metal(.75,.16))
torno([(2.85,.10),(3.65,.10),(3.68,.03),(3.65,-.04),(2.85,-.04)],(X,Y,Z-.12),.35,True,.4)
for i in range(40):
    a=2*math.pi*i/40;tubo([(X+3.6*math.cos(a),Y+3.6*math.sin(a),Z-.1,.018,.018),(X+3.6*math.cos(a),Y+3.6*math.sin(a),Z+.32,.018,.018)],.3,n=6,sub=0)
bpy.ops.mesh.primitive_torus_add(major_radius=3.6,minor_radius=.025,location=(X,Y,Z+.34));bpy.context.object.data.materials.append(mat(.3))
for i in range(16):
    a=2*math.pi*(i+.5)/16;t=math.radians(30);p=Vector((X+3*math.cos(t)*math.cos(a),Y+3*math.cos(t)*math.sin(a),Z+1.35*math.sin(t)));n=Vector((math.cos(t)*math.cos(a)/3,math.cos(t)*math.sin(a)/3,math.sin(t)/1.35)).normalized()
    for R,h,gg,e in((.27,.05,.10,0),(.20,.065,1,2.2)):
        bpy.ops.mesh.primitive_cylinder_add(radius=R,depth=h,location=p,vertices=40);k=bpy.context.object;k.rotation_euler=n.to_track_quat('Z','Y').to_euler();k.data.materials.append(mat(gg,.3));e and emi(k,e)
punto((X,Y,Z-1.75),420,.5);ll=torno([(0,-1.0),(.10,-.8),(.28,-.35),(.42,0),(0,.05)],(X,Y,Z-1.3),1,False,.4);emi(ll,2.5);punto((X-1,Y-4,Z+.4),90,.6)
cam(1.6,52,4);rend('schirmer')
