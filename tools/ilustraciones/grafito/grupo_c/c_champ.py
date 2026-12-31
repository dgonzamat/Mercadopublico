from clib import *;from pan import *
limpia();hdri('lakeside',.80,.8);sombra()
# cuello doblado hacia atrás y lomo, a unos 45 m
with nuevos() as n:
    tubo([(-.55,0,-.8,.55,.45),(-.5,0,0,.42,.36),(-.42,0,.7,.32,.28),(-.2,0,1.35,.26,.23),(.12,0,1.8,.22,.2),(.42,0,1.95,.20,.18),(.80,0,1.84,.24,.19),(1.12,0,1.70,.19,.13),(1.3,0,1.64,.08,.07)],.035,.25,28,2)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(-2.6,0,-.25));o=bpy.context.object;o.scale=(1.55,.7,.95);bpy.ops.object.shade_smooth();o.data.materials.append(mat(.035,.25))
grupo(n.o,(1.6,27,.0),(0,0,170),1.15)
sombra_=[o for o in bpy.data.objects if o.is_shadow_catcher][0];sombra_.location=(0,-44,0);bpy.ops.mesh.primitive_plane_add(size=80,location=(0,55,.0));bpy.context.object.is_holdout=True
b,r,P=pon('female_casualsuit02','long01','young_caucasian_female',[(1.0,.42),(0,.05)],{'upperleg01.L':(-86,4,0),'lowerleg01.L':(88,0,0),'upperleg01.R':(-4,-4,0),'lowerleg01.R':(96,0,0),'foot.R':(-20,0,0),'neck01':(2,0,0),'head':(0,0,0)},(-.75,4.3,-.36),-158,dict(gender=0.,height=.42,age=.5),'shoes01')
fotografo(r,-158,False)
b,r,P=pon('male_casualsuit05','short04',CAS,[(1.0,.32),(0,.45)],{**BR,'upperarm01.R':(0,-30,20),'lowerarm01.R':(0,0,40),'upperleg01.L':(-6,7,0),'upperleg01.R':(5,-6,0)},(-2.6,4.7,-.05),190,dict(age=.55))
cerros(330,900,8,.10,5,-.5)
cam(1.6,46,-1);junta('/tmp/ref/c/champ',1200,820,16,lambda A:A*.95)
