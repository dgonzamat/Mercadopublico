from be import *
limpia();hdri('small_hangar_01',.47,1.);piso()
# aparato metálico dañado sobre caballetes, a medio cubrir con una lona
X,Y=.35,10.5
o=tubo([(X-3.15,Y,1.72,.30,.30),(X-3.05,Y,1.72,.42,.42),(X-2.35,Y,1.72,.80,.80),(X-1.4,Y,1.72,.84,.84),(X+.6,Y,1.72,.84,.84),(X+.9,Y,1.72,.82,.82),(X+1.6,Y,1.72,.55,.55),(X+2.15,Y,1.72,.36,.36),(X+2.55,Y,1.72,.52,.52),(X+3.05,Y,1.72,.80,.80),(X+3.12,Y,1.72,.74,.74)],.45,.35,n=48);o.data.materials.clear();o.data.materials.append(metal(.55,.38));ruido(o,.03,.6)
for q in range(4):
    x=X-1.95+q*.68;caja((x,Y-.80,1.86),(.46,.10,.26),.03,.3,.03);caja((x,Y-.835,1.86),(.38,.06,.19),.30,.1,.02)
for q in(.72,.82,.92):
    bpy.ops.mesh.primitive_torus_add(major_radius=.835,minor_radius=.018,major_segments=64,location=(X+q,Y,1.72),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(mat(.08))
for a in(-60,-25,10,45):
    a=math.radians(a);bola((X+2.72,Y-.60*math.cos(a),1.72+.60*math.sin(a)),.075,.03)
for x in(-1.9,.1):
    for y in(-1.2,1.2):
        caja((X+x,Y+y*.55,.80),(1.1,.16,.14),.35)
        for q in(-.42,.42):k=caja((X+x+q,Y+y*.55,.40),(.09,.12,.80),.32);k.rotation_euler=(0,math.radians(-9 if q>0 else 9),0)
C={**BR,'upperleg01.L':(-6,6,0),'upperleg01.R':(6,-6,0)}
AT={**C,'upperarm01.L':(18,26,0),'lowerarm01.L':(-34,40,0),'upperarm01.R':(18,-26,0),'lowerarm01.R':(-34,-40,0),'neck01':(6,0,0)}
SN={**C,'upperarm01.R':(-66,-12,0),'lowerarm01.R':(-14,0,0)}
CU={**C,'upperarm01.L':(-44,8,0),'lowerarm01.L':(-52,0,24),'upperarm01.R':(-40,-10,0),'lowerarm01.R':(-66,0,-22),'neck01':(16,0,0),'head':(12,0,0)}
pon('male_elegantsuit01','fedora01' if 0 else 'short02',CAS,[(0,.09)],SN,(-2.75,6.0,0),160,dict(age=.62,weight=.6))
pon('male_elegantsuit01','short01',CAS,[(0,.20)],CU,(-3.3,7.4,0),150,dict(age=.6))
pon('male_elegantsuit01','short04',CAS,[(0,.05)],AT,(3.05,6.6,0),208,dict(age=.68,weight=.68))
caja((X+2.7,Y,.72),(.14,.9,.55),.35);caja((X+2.7,Y,.24),(.9,.9,.5),.3);foco((-3,2,5.5),(X,Y,1.7),1100,45);
cam(1.65,54,2);rend('rs33',ms=36)
