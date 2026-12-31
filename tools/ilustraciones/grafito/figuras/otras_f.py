import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from figura import *
import random
AR={'neck01':(-14,0,0),'head':(-24,0,0)}
SENALA={'upperarm01.L':(-55,-38,0),'lowerarm01.L':(-12,0,0),'upperarm01.R':(0,-38,0),'lowerarm01.R':(-12,0,0)}
MANO={'upperarm01.R':(-40,-10,0),'lowerarm01.R':(-120,0,25),'upperarm01.L':(0,38,0),'lowerarm01.L':(-14,0,0)}
CAD={'upperarm01.L':(10,30,0),'lowerarm01.L':(-50,70,0),'upperarm01.R':(10,-30,0),'lowerarm01.R':(-50,-70,0)}
PIE=[{'upperleg01.L':(-6,7,0),'upperleg01.R':(5,-5,0)},{'upperleg01.L':(4,4,0),'upperleg01.R':(-3,-6,0)},{'upperleg01.L':(-16,8,0),'lowerleg01.L':(8,0,0),'upperleg01.R':(12,-7,0),'lowerleg01.R':(10,0,0)}]
BRZ=[BR,SENALA,MANO,CAD]
def jugador(k,brz,pie,az,camis,pant,pelo):
    limpia();b,r,P=humano(('male_casualsuit06','shoes03'),pelo,dict(age=.5,muscle=.7,weight=.45),'young_caucasian_male')
    recorta(P[0],b,.62);tinta(P[0],[(1.0,camis),(0,pant)]);tinta(P[1],[(.09,camis),(0,.04)])
    pose(r,{**BRZ[brz],**PIE[pie],**AR});a=math.radians(az)
    luz((55,0,-50),3,.6);camara((7*math.sin(a),7*math.cos(a),1.5),(0,0,1.05),19);saca(k+'.png',500,700,32)
if 'j' in sys.argv:
    for i,(b_,p,az,c,pa,pe) in enumerate([(0,0,15,.10,.75,'short01'),(1,1,-25,.8,.10,'short02'),(2,2,40,.10,.75,'short04'),(3,0,-10,.8,.10,'short01'),(1,2,-50,.10,.75,'short02'),(2,1,20,.8,.10,'short04')]):jugador(f'j{i}',b_,p,az,c,pa,pe)
def ser(k,casco,brazos,pie,az,cab=(0,0,0)):
    limpia();b,r,P=humano(('male_casualsuit01','shoes03'),None,dict(age=.55,weight=.6,height=.3,proportions=.4),'middleage_caucasian_male')
    tinta(P[0],[(0,.33)]);tinta(P[1],[(0,.015)])
    if casco:
        h=r.matrix_world@r.pose.bones['head'].tail;bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,radius=1,location=(h.x,h.y+.015,h.z-.095));o=bpy.context.object;o.scale=(.092,.115,.128);bpy.ops.object.shade_smooth();o.data.materials.append(mat(.015,.7))
        import bmesh
        bpy.context.view_layer.update();m=bmesh.new();m.from_mesh(o.data);bmesh.ops.delete(m,geom=[v for v in m.verts if v.co.y<-.30 and v.co.z<.42],context='VERTS');m.to_mesh(o.data);m.free()
        w=o.matrix_world.copy();o.parent=r;o.parent_type='BONE';o.parent_bone='head';bpy.context.view_layer.update();o.matrix_world=w
    pose(r,{**brazos,**PIE[pie],'head':cab});a=math.radians(az)
    luz((50,0,-40),2.8,.6);camara((6*math.sin(a),6*math.cos(a),1.7),(0,0,.86),18);saca(k+'.png',500,700,40)
if 's' in sys.argv:
    ser('c0',1,{'upperarm01.L':(-48,30,0),'lowerarm01.L':(-30,0,-15),'upperarm01.R':(-6,-38,0),'lowerarm01.R':(-18,0,0)},2,160,(0,0,-8))
    ser('c1',1,BR,1,200,(6,0,8))
    ser('v0',0,BR,0,150)
def vecino(k,ropa,pelo,piel,g,brz,pie,az,gen=1.):
    limpia();b,r,P=humano((ropa,'shoes03'),pelo,dict(age=.6,gender=gen),piel);tinta(P[0],g);tinta(P[1],[(0,.06)])
    pose(r,{**BRZ[brz],**PIE[pie],**AR});a=math.radians(az);luz((60,0,160),2,.35);camara((7*math.sin(a),7*math.cos(a),2.6),(0,0,.95),19);saca(k+'.png',400,560,24)
if 't' in sys.argv:
    M='middleage_african_male';F='middleage_african_female'
    vecino('t0','male_elegantsuit01','short01',M,[(0,.5)],1,0,20);vecino('t1','female_elegantsuit01','braid01',F,[(1.0,.6),(0,.3)],0,1,-20,0.)
    vecino('t2','male_casualsuit01','short01',M,[(1.0,.65),(0,.2)],2,2,-35);vecino('t3','male_casualsuit03','short01',M,[(1.0,.7),(0,.25)],3,1,10)
