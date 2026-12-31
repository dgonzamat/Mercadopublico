import sys;sys.path.insert(0,'/tmp/ref/bl')
from figura import *
def esc(r,d):
    bpy.context.view_layer.update()
    for h,s in d.items():
        for p in r.pose.bones:
            if p.name==h:p.scale=(s,s,s) if not isinstance(s,tuple) else s
    bpy.context.view_layer.update()
def piel_(b,g):
    b.data.materials.clear();b.data.materials.append(mat(g,.7))
    for f in b.data.polygons:f.material_index=0
if sys.argv[-1]=='bones':
    b,r,_=humano();print([p.name for p in r.pose.bones]);sys.exit()
import numpy as np,random
def cono(p,d,L,r,g):
    bpy.ops.mesh.primitive_cone_add(vertices=10,radius1=r,radius2=.0008,depth=L,location=Vector(p)+Vector(d).normalized()*L*.5);o=bpy.context.object;o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler();o.data.materials.append(mat(g,.6));return o
def bola(p,s,g,rug=.05,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=1,location=p,rotation=[math.radians(v) for v in rot]);o=bpy.context.object;o.scale=s;o.data.materials.append(mat(g,rug));bpy.ops.object.shade_smooth();return o
limpia()
if sys.argv[-1]=='pr':     # croquis de Tolentino: cabeza ovalada, ojos grandes y oscuros, brazos delgados doblados, tres dedos, puas en la espalda
    b,r,_=humano((),None,dict(gender=1.,age=.62,muscle=.42,weight=.10,height=.3,proportions=.1));piel_(b,.32);mancha(b,.10,.36,14)
    pose(r,{'upperleg01.L':(-38,10,0),'lowerleg01.L':(62,0,0),'foot.L':(-24,0,0),'upperleg01.R':(-20,-12,0),'lowerleg01.R':(52,0,0),'foot.R':(-30,0,0),'spine05':(16,0,0),'spine03':(12,0,0),'neck01':(-8,0,0),'head':(-10,0,0)})
    pose(r,{'upperarm01.L':(-18,46,0),'upperarm01.R':(-26,-46,0)});pose(r,{'lowerarm01.L':(-74,0,-24),'lowerarm01.R':(-70,0,24)});pose(r,{'wrist.L':(42,0,0),'wrist.R':(42,0,0)})
    esc(r,{'head':1.42,**{f'finger{i}-1.{s}':(.02,.02,.02) for i in(1,5) for s in 'LR'},**{f'toe{i}-1.{s}':(.05,.05,.05) for i in(1,5) for s in 'LR'},**{f'toe{i}-1.{s}':(1.7,2.0,1.7) for i in(2,3,4) for s in 'LR'},**{f'finger{i}-1.{s}':(1.25,1.55,1.25) for i in(2,3,4) for s in 'LR'}})
    M=r.matrix_world;H=lambda n:M@r.pose.bones[n].head;T_=lambda n:M@r.pose.bones[n].tail
    for q in 'LR':
        e=H('eye.'+q);s=1 if q=='L' else -1;bola(e+Vector((s*.016,-.012,.006)),(.040,.022,.060),.006,.04,(0,s*32,s*22))
        for i in(2,3,4):t=T_(f'finger{i}-3.{q}');u=(t-H(f'finger{i}-3.{q}')).normalized();cono(t-u*.006,u+Vector((0,-.1,-.3)),.045,.008,.05)
    L=[T_('head')+Vector((0,.05,-.02)),H('head')+Vector((0,.13,.07)),H('neck01')+Vector((0,.07,0)),H('spine01')+Vector((0,.10,0)),H('spine03')+Vector((0,.10,0)),H('spine05')+Vector((0,.11,0))]
    R=random.Random(3);dep=bpy.context.evaluated_depsgraph_get();be=b.evaluated_get(dep);inv=be.matrix_world.inverted()
    for k in range(30):
        t=k/29*(len(L)-1);i=min(int(t),len(L)-2);p=L[i].lerp(L[i+1],t-i)
        for s in((0,) if k%2 else (-.022,.022)):
            o=p+Vector((s,.35,.10));ok,c,n,_i=be.ray_cast(inv@o,inv.to_3x3()@Vector((0,-1,-.28)))
            if ok:c=be.matrix_world@c;cono(c-Vector((0,.012,0)),(s*4,.85,.55-.5*k/29),R.uniform(.10,.17),.0085,.06)
    z=min((be.matrix_world@v.co).z for v in be.data.vertices);print('Z',z)
    bpy.ops.object.empty_add();
    luz((38,0,-52),4.2,.45);camara((-2.6,-3.4,1.25),(0,-.02,.78),24);saca('/tmp/ref/out/pr_g.png',760,1000,40)
if sys.argv[-1]=='mot':    # cuerpo gris de hombre, erguido en el aire, cabeza hundida entre los hombros
    b,r,_=humano((),None,dict(gender=1.,age=.6,muscle=.6,weight=.72,height=.55,proportions=.4));piel_(b,.20)
    pose(r,{'upperleg01.L':(12,11,0),'upperleg01.R':(5,-11,0),'lowerleg01.L':(26,0,0),'lowerleg01.R':(34,0,0),'foot.L':(40,0,0),'foot.R':(40,0,0),'head':(10,0,0),'neck01':(16,0,0),'upperarm01.L':(20,30,0),'upperarm01.R':(20,-30,0)});esc(r,{'neck01':(1,.45,1),**{f'upperarm01.{q}':(.8,.8,.8) for q in 'LR'},**{f'lowerarm01.{q}':(.03,.03,.03) for q in 'LR'}})
    pelaje(b,.055,16000,.20,12);p=(r.matrix_world@r.pose.bones['eye.L'].head);print('OJO',p)
    luz((62,0,0),2.6,.35);camara((0,-7,.2),(0,0,.95),19);saca('/tmp/ref/out/mot_g.png',700,1100,40)
