from clib import *;from pan import *
import numpy as np
limpia();hdri('spaichingen_hill',.42,.55);sombra()
def esfera(R=.24):
    import bmesh
    with nuevos() as n:
        m=bmesh.new();bmesh.ops.create_uvsphere(m,u_segments=128,v_segments=80,radius=R);me=bpy.data.meshes.new('e');m.to_mesh(me);o=bpy.data.objects.new('e',me);bpy.context.scene.collection.objects.link(o)
        for f in me.polygons:f.use_smooth=True
        me.materials.append(metal(.62,.22))
        def P(d,u,w,a,t):return (d*math.cos(a)+(u*math.cos(t)+w*math.sin(t))*math.sin(a))*R*1.002
        def raya(ps,g=.004):tubo([(*p,g,g) for p in ps],.025,n=6,sub=0)
        rd=math.radians
        for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):      # medallones: aros, signos y rayos
            d=Vector(d);u=d.orthogonal().normalized();w=d.cross(u)
            for a,g in((33,.0055),(29.5,.0035),(17.5,.003),(5,.004),(2.5,.004)):raya([P(d,u,w,rd(a),2*math.pi*k/48) for k in range(49)],g)
            for k in range(16):t=2*math.pi*k/16;L=13.5 if k%2 else 10.5;raya([P(d,u,w,rd(6.5),t),P(d,u,w,rd(L),t)],.003);raya([P(d,u,w,rd(L),t-.10),P(d,u,w,rd(L+1),t),P(d,u,w,rd(L),t+.10)],.003)
            Q=random.Random(3)
            for k in range(22):
                t=2*math.pi*k/22;f=Q.random();raya([P(d,u,w,rd(20.5),t-.05),P(d,u,w,rd(26.5),t+(.05 if f<.5 else -.05))],.003)
                if f<.7:raya([P(d,u,w,rd(23.5 if f<.35 else 26.5),t-.05),P(d,u,w,rd(23.5 if f<.35 else 26.5),t+.07)],.003)
        for a in(-1,1):                                                      # triángulos de lados cóncavos con un círculo
            for b in(-1,1):
                for c in(-1,1):
                    d=Vector((a,b,c)).normalized();V=[Vector((0,b,c)).normalized(),Vector((a,0,c)).normalized(),Vector((a,b,0)).normalized()];V=[(d*.42+v*.62).normalized() for v in V]
                    for k in range(3):
                        A,B=V[k],V[(k+1)%3];M=((A+B)/2*.72+d*.28).normalized();raya([((A*(1-t)**2+M*2*t*(1-t)+B*t*t).normalized())*R*1.002 for t in np.linspace(0,1,10)],.005)
                    u=d.orthogonal().normalized();w=d.cross(u);raya([P(d,u,w,rd(4.5),2*math.pi*k/20) for k in range(21)],.0035)
    return n.o
grupo(esfera(),(.22,3.35,2.00),(26,8,14),1.12)
b,r,P=pon('male_casualsuit05','short02','middleage_caucasian_male',[(1.0,.68),(0,.18)],{**BR,'upperarm01.R':(-20,-28,0),'lowerarm01.R':(-62,0,10),'upperarm01.L':(-34,34,0),'lowerarm01.L':(-40,0,0),'upperleg01.L':(-12,6,0),'upperleg01.R':(10,-6,0),'lowerleg01.R':(10,0,0),'neck01':(-12,0,0),'head':(-16,0,0)},(-.95,4.5,0),40,dict(age=.72))
h=mano(r);d=Vector((math.sin(math.radians(40)),-math.cos(math.radians(40)),0));p=Vector((h.x,h.y,0))+d*.75       # detector de metales
hilo(h+Vector((0,0,.12))-d*.22,p+Vector((0,0,.05)),.014,.06);torno([(.0,.03),(.13,.03),(.15,.015),(.13,0),(0,0)],p+Vector((0,0,.03)),.08);caja(h+Vector((0,0,.05))+d*.08,(.10,.16,.09),.10,.4,.02)
b,r,P=pon('male_casualsuit03','short04',CAS,[(1.0,.35),(0,.12)],{**ARRIBA,'head':(-12,0,0),'neck01':(-8,0,0)},(1.75,5.5,0),-48,dict(age=.5));fotografo(r,-48,True,.05,.36)
# tendido eléctrico
for x,y in((-9,13),(9,17)):caja((x,y,3.6),(.22,.22,7.4),.4,.9);caja((x,y,6.9),(2.2,.12,.14),.4,.9)
for k in(-.9,0,.9):hilo((-9,13+k*.1,6.95+abs(k)*.02),(9,17+k,6.95),.014,.03,.55,30);hilo((-30,8,6.9),(-9,13,6.95),.014,.03,.5,10)
s=bpy.data.lights.new('s','SUN');s.energy=2.;q=bpy.data.objects.new('s',s);q.rotation_euler=(math.radians(42),0,math.radians(-40));bpy.context.scene.collection.objects.link(q)
cam(1.55,48,3);junta('/tmp/ref/c/buga',1200,820,16,lambda A:A*.95)
