from clib import *
limpia();cielo_grad(.16,.03,1.)
suelo(260,260,((.5,14.),(.05,.6)),.10,(0,60,-.25));malla([(-3.6,-6,.02),(3.6,-6,.02),(3.0,140,.02),(-3.0,140,.02)],[(0,1,2,3)],.17,.8)
bosque(-46,-6.5,6,90,150,(9,15),'pino',3);bosque(6.5,46,6,90,150,(9,15),'pino',8)
def bus():               # autobús soviético tipo PAZ-672: redondeado, faros redondos, frente hacia -y
    with nuevos() as n:
        L=7.1;caja((0,0,1.0),(2.4,L,1.35),.62,.3,.28);caja((0,.05,2.05),(2.3,L-.25,1.25),.62,.3,.42)
        for s in(-1,1):
            for k in range(6):o=caja((s*1.13,-2.45+1.03*k,1.98),(.12,.84,.62),1,.1,.05);o.data.materials.clear();o.data.materials.append(emisor(1.1,.9))
            o=caja((s*.55,-3.40,1.98),(.98,.16,.74),.02,.05,.06);bpy.ops.mesh.primitive_cylinder_add(radius=.15,depth=.08,location=(s*.86,-3.57,.95),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(emisor(14))
            for y in(-2.1,2.0):bpy.ops.mesh.primitive_cylinder_add(radius=.46,depth=.3,location=(s*1.06,y,.46),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(mat(.02));bpy.ops.mesh.primitive_cylinder_add(radius=.22,depth=.32,location=(s*1.07,y,.46),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(mat(.4))
        caja((0,-3.62,.50),(2.3,.12,.18),.4,.3,.04);caja((0,-3.56,1.0),(.9,.06,.32),.12,.4,.03)
    return n.o
grupo(bus(),(-1.7,13.5,0),(0,0,8));foco((-.6,9.6,.95),(2.2,0,.2),500,50);foco((-2.4,9.6,.95),(-1,0,.2),500,50)
U='male_worksuit01'
for x,y,rz,P in((1.15,7.0,172,{**SEN_}),(2.35,7.6,200,{**ARRIBA}),(-.35,7.6,188,{**ARRIBA,'upperarm01.R':(0,-30,20)}),(3.3,9.2,215,{**ARRIBA})):b,r,q=pon('male_elegantsuit01','short02',CAS,[(0,.10)],P,(x,y,0),rz,dict(age=.6),'shoes03');gorra(r,.12)
luz((50,0,160),.10,None) if 0 else None
foco((-6,-3,5),(1,8,1),1100,40,1.)
camara((.6,-2.2,1.5),(.35,10,3.7),58);fin('byelo',1200,860,14)
