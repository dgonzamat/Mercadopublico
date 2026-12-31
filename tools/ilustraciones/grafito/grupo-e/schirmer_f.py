from be import *
limpia();hdri('rural_evening_road',.54,.35);piso()
# objeto ovalado de metal pulido, 6 m, pasarela y ojos de buey, suspendido a unos 2 m de la vía
Y=17;X=-.4;Z=3.6
o=bola((X,Y,Z),1,.75,(3.45,3.45,1.05),.18);o.data.materials.clear();o.data.materials.append(metal(.75,.16))
bpy.ops.mesh.primitive_torus_add(major_radius=3.5,minor_radius=.06,major_segments=120,location=(X,Y,Z-.02));bpy.context.object.data.materials.append(metal(.5,.3))
torno([(3.3,.03),(3.95,.02),(3.95,-.05),(3.3,-.06)],(X,Y,Z-.05),.45,True,.35)
tubo([(X,Y,Z+1.0,.05,.05),(X,Y,Z+1.75,.025,.025)],.3,n=10,sub=0);bola((X,Y,Z+1.78),.07,.6)
for i in range(26):
    a=2*math.pi*(i+.5)/26;t=math.radians(17);p=Vector((X+3.45*math.cos(t)*math.cos(a),Y+3.45*math.cos(t)*math.sin(a),Z+1.05*math.sin(t)));n=Vector((math.cos(t)*math.cos(a)/3.45,math.cos(t)*math.sin(a)/3.45,math.sin(t)/1.05)).normalized()
    for R,h,gg,e in((.235,.05,.08,0),(.17,.065,1,2.2)):
        bpy.ops.mesh.primitive_cylinder_add(radius=R,depth=h,location=p,vertices=40);k=bpy.context.object;k.rotation_euler=n.to_track_quat('Z','Y').to_euler();k.data.materials.append(mat(gg,.3));e and emi(k,e)
punto((X,Y,Z-1.75),420,.5);bola((X,Y,Z-1.06),1,.3,(.55,.55,.10),.4);punto((X-1,Y-4,Z+.4),90,.6)
cam(1.6,52,4);rend('schirmer')
