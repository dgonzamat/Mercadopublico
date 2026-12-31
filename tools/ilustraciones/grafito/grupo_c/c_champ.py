from clib import *;from pan import *
limpia();hdri('lakeside',.80,.8);sombra()
# cuello doblado hacia atrás y lomo, a unos 45 m
with nuevos() as n:
    q=tubo([(-.75,0,-1.2,.95,.75),(-.70,0,-.3,.80,.62),(-.62,0,.25,.60,.48),(-.50,0,.75,.47,.39),(-.30,0,1.22,.39,.34),(.0,0,1.60,.34,.30),(.30,0,1.80,.31,.27),(.55,0,1.86,.32,.28),(.82,0,1.80,.40,.33),(1.10,0,1.66,.37,.29),(1.38,0,1.50,.27,.20),(1.62,0,1.38,.20,.13),(1.76,0,1.32,.09,.07)],.05,.75,40,3);ruido(q,.07,.22);ruido(q,.03,.07)
    for s in(-1,1):bpy.ops.mesh.primitive_uv_sphere_add(radius=.05,location=(1.10,s*.27,1.80));bpy.context.object.data.materials.append(mat(.6,.1))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=96,ring_count=64,location=(-2.9,0,-.30));o=bpy.context.object;o.scale=(1.9,.8,1.0);bpy.ops.object.shade_smooth();ruido(o,.10,.5);ruido(o,.035,.12);o.data.materials.append(mat(.05,.75))
grupo(n.o,(1.6,27,.0),(0,0,170),1.5)
sombra_=[o for o in bpy.data.objects if o.is_shadow_catcher][0];sombra_.location=(0,-44,0);bpy.ops.mesh.primitive_plane_add(size=80,location=(0,55,.0));bpy.context.object.is_holdout=True
b,r,P=pon('female_casualsuit02','long01','young_caucasian_female',[(1.0,.42),(0,.05)],{'upperleg01.L':(-86,4,0),'lowerleg01.L':(88,0,0),'upperleg01.R':(-4,-4,0),'lowerleg01.R':(96,0,0),'foot.R':(-20,0,0),'neck01':(2,0,0),'head':(0,0,0)},(-.75,4.3,-.36),-158,dict(gender=0.,height=.42,age=.5),'shoes01')
fotografo(r,-158,False)
b,r,P=pon('male_casualsuit05','short04',CAS,[(1.0,.32),(0,.45)],{**BR,'upperarm01.R':(0,-30,20),'lowerarm01.R':(0,0,40),'upperleg01.L':(-6,7,0),'upperleg01.R':(5,-6,0)},(-2.6,4.7,-.05),190,dict(age=.55))
cerros(330,900,8,.10,5,-.5)
cam(1.6,46,-1);junta('/tmp/ref/c/champ',1200,820,16,lambda A:A*.95)
