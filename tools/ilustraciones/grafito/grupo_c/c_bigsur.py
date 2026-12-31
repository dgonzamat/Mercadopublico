from clib import *
import sys
limpia()
if sys.argv[-1]=='pelicula':     # lo que Jacobs dice que se veía en la película
    with nuevos() as n:
        tubo([(0,-2.3,0,.10,.10),(0,-2.1,0,.22,.22),(0,-1.0,0,.52,.52),(0,.8,0,.88,.88),(0,1.25,0,1.0,1.0),(0,1.6,0,1.0,1.0),(0,1.62,0,.2,.2)],.72,.4,48,1);torno([(1.03,.06),(1.03,-.06)],(0,1.25,0),.2).rotation_euler=(math.pi/2,0,0)
    grupo(n.o,(2.5,0,-1.0),(0,14,62),1.15)
    with nuevos() as n:
        torno([(0,1.05),(.35,1.0),(.7,.82),(.95,.52),(1.1,.40),(2.2,.16),(2.6,.0),(2.2,-.16),(1.1,-.36),(0,-.42)],(0,0,0),.75,False,.3)
        for k in range(9):a=2*math.pi*k/9;bpy.ops.mesh.primitive_cylinder_add(radius=.10,depth=.05,location=(.86*math.cos(a),.86*math.sin(a),.66),rotation=(0,math.radians(62),a));bpy.context.object.data.materials.append(mat(.03))
    grupo(n.o,(-2.9,0,1.55),(16,14,0));cono_luz((-1.0,-.3,1.0),.05,(1.7,-.3,-.55),.34,.75,1.4);luzbrillante((-.95,-.35,1.02),.13,30)
    luz((50,0,-50),2.2,.06);camara((0,-17,.4),(0,0,.15),40);saca('/tmp/ref/c/big_peli.png',900,600,24,False)
else:
    caja((0,9,2.2),(16,.2,5.4),.10,.95);caja((0,3,-.05),(16,16,.1),.12,.6);caja((-7,4,2.2),(.2,12,5.4),.09);caja((7,4,2.2),(.2,12,5.4),.09)
    o=caja((0,8.85,2.55),(5.1,.05,3.4),1);o.data.materials.clear();o.data.materials.append(emisor(1.));caja((0,8.80,4.31),(5.3,.08,.10),.03);caja((0,8.80,.79),(5.3,.08,.10),.03)
    # proyector de 16 mm sobre una mesa
    caja((1.9,3.5,.92),(.9,.7,.05),.25)
    for x in(1.52,2.28):
        for y in(3.2,3.8):caja((x,y,.45),(.05,.05,.9),.15)
    with nuevos() as n:
        caja((0,0,.17),(.22,.42,.34),.30,.4,.03);tubo([(0,.2,.20,.045,.045),(0,.36,.20,.05,.05)],.1,.2,20,0)
        for y,z in((-.18,.52),(.20,.56)):
            for q in(-.03,.03):bpy.ops.mesh.primitive_torus_add(major_radius=.165,minor_radius=.012,location=(q,y,z),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(mat(.5,.2))
            bpy.ops.mesh.primitive_cylinder_add(radius=.11,depth=.04,location=(0,y,z),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(mat(.05,.4))
            for k in range(3):a=2*math.pi*k/3;caja((.032,y+.08*math.cos(a),z+.08*math.sin(a)),(.01,.17,.025),.5,.3,0,(math.degrees(a),0,0))
        caja((0,0,.42),(.05,.12,.28),.2,.4)
    grupo(n.o,(1.9,3.45,.945));cono_luz((1.9,3.85,1.15),.05,(0.,8.7,2.55),2.6,.16)
    pon('male_elegantsuit01','short02',CAS,[(0,.17)],{**BR,'upperleg01.L':(-4,6,0),'upperleg01.R':(4,-6,0)},(-.95,4.9,0),176,dict(age=.42))       # teniente
    pon('male_elegantsuit01','short04',CAS,[(0,.22)],{**CADERA,'head':(0,14,0),'neck01':(0,0,0)},(.35,5.2,0),186,dict(age=.66))                    # mayor
    pon('male_elegantsuit01','short02',CAS,[(0,.06)],{**BR,'head':(0,-10,0)},(-3.0,5.9,0),160,dict(age=.6));pon('male_elegantsuit01','short01',CAS,[(0,.07)],{**BR},(-2.25,6.4,0),168,dict(age=.55))
    punto((0,7.6,2.6),200,1.6);foco((3,-2,4),(0,5,1.2),300,50,1.)
    luz((60,0,0),.0,.02);camara((.45,-.6,1.72),(.1,8,2.05),48);fin('bigsur',1200,820,24)
