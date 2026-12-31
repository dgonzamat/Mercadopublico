from clib import *;from pan import *
import numpy as np
limpia();hdri('spaichingen_hill',.42,.55);sombra()
def esfera(R=.24):
    import bmesh
    with nuevos() as n:
        m=bmesh.new();bmesh.ops.create_uvsphere(m,u_segments=128,v_segments=80,radius=R);me=bpy.data.meshes.new('e');m.to_mesh(me);o=bpy.data.objects.new('e',me);bpy.context.scene.collection.objects.link(o)
        for f in me.polygons:f.use_smooth=True
        me.materials.append(metal(.62,.22))
        def aro(z,a0=0,a1=360,g=.006):
            r=math.sqrt(R*R-z*z)*1.002;k=int(abs(a1-a0)/6)+2;tubo([(r*math.cos(math.radians(a)),r*math.sin(math.radians(a)),z,g,g) for a in np.linspace(a0,a1,k)],.03,n=6,sub=0)
        aro(0);aro(.035);aro(-.035)
        for lat in(28,52):
            for k in range(8):aro(R*math.sin(math.radians(lat)),k*45+6,k*45+34,.005);aro(-R*math.sin(math.radians(lat)),k*45+6,k*45+34,.005)
        for k in range(24):a=math.radians(15*k+5);c=math.radians(14);bpy.ops.mesh.primitive_cylinder_add(radius=.008,depth=.01,location=(R*math.cos(c)*math.cos(a),R*math.cos(c)*math.sin(a),R*math.sin(c)),rotation=(0,math.pi/2-c,a));bpy.context.object.data.materials.append(mat(.02))
        for k in range(8):a=math.radians(45*k);tubo([(R*1.002*math.cos(t)*math.cos(a),R*1.002*math.cos(t)*math.sin(a),R*1.002*math.sin(t),.004,.004) for t in np.linspace(.62,1.25,8)],.03,n=6,sub=0)
    return n.o
grupo(esfera(),(.22,3.35,2.02),(24,10,0),1.0)
b,r,P=pon('male_casualsuit05','short02','middleage_caucasian_male',[(1.0,.68),(0,.18)],{**BR,'upperarm01.R':(-20,-28,0),'lowerarm01.R':(-62,0,10),'upperarm01.L':(-34,34,0),'lowerarm01.L':(-40,0,0),'upperleg01.L':(-12,6,0),'upperleg01.R':(10,-6,0),'lowerleg01.R':(10,0,0),'neck01':(-12,0,0),'head':(-16,0,0)},(-.95,4.5,0),40,dict(age=.72))
h=mano(r);d=Vector((math.sin(math.radians(40)),-math.cos(math.radians(40)),0));p=Vector((h.x,h.y,0))+d*.75       # detector de metales
hilo(h+Vector((0,0,.12))-d*.22,p+Vector((0,0,.05)),.014,.06);torno([(.0,.03),(.13,.03),(.15,.015),(.13,0),(0,0)],p+Vector((0,0,.03)),.08);caja(h+Vector((0,0,.05))+d*.08,(.10,.16,.09),.10,.4,.02)
b,r,P=pon('male_casualsuit03','short04',CAS,[(1.0,.35),(0,.12)],{**ARRIBA,'head':(-12,0,0),'neck01':(-8,0,0)},(1.75,5.5,0),-48,dict(age=.5));fotografo(r,-48,True,.05,.36)
# tendido eléctrico
for x,y in((-9,13),(9,17)):caja((x,y,3.6),(.22,.22,7.4),.4,.9);caja((x,y,6.9),(2.2,.12,.14),.4,.9)
for k in(-.9,0,.9):hilo((-9,13+k*.1,6.95+abs(k)*.02),(9,17+k,6.95),.014,.03,.55,30);hilo((-30,8,6.9),(-9,13,6.95),.014,.03,.5,10)
s=bpy.data.lights.new('s','SUN');s.energy=2.;q=bpy.data.objects.new('s',s);q.rotation_euler=(math.radians(42),0,math.radians(-40));bpy.context.scene.collection.objects.link(q)
cam(1.55,48,3);junta('/tmp/ref/c/buga',1200,820,16,lambda A:A*.95)
