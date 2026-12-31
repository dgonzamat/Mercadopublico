from gen import *;import random;from pan import sombra
limpia();Q=float(sys.argv[1]);R=random.Random(5);sombra(60,0,(0,20))
# cuerpo de 6,3 m sin cola, aplastado y deforme, con mechones blancos
S=[(-3.1,0,.12,.10,.08),(-2.9,.02,.24,.42,.22),(-2.2,.05,.42,.78,.42),(-1.3,0,.55,1.0,.55),(-.3,.04,.60,1.05,.62),(.7,-.03,.50,.95,.52),(1.6,.02,.40,.75,.40),(2.4,.05,.30,.52,.29),(2.95,.02,.2,.33,.18),(3.2,0,.12,.12,.08)]
b=tubo(S,.22,.9,48,2)
bpy.context.view_layer.objects.active=b;ruido(b,.45,.9);ruido(b,.18,.25);b.rotation_euler=(0,0,math.radians(-16));b.location=(.1,3.9,-.10)
bpy.ops.object.select_all(action='DESELECT');b.select_set(True)
for m in list(b.modifiers):bpy.ops.object.modifier_apply(modifier=m.name)
b.scale=(.88,.88,.78);p=pelaje(b,.52,6000,.62,22);p.object_align_factor=(-.03,-.05,-.03);p.normal_factor=.045;p.factor_random=.035;p.length_random=.8 if hasattr(p,'length_random') else 0;mechones(b,.42,.9,.12);p.brownian_factor=.03
as_=dict(asian=1.,caucasian=0.,african=0.);M='middleage_asian_male';F='middleage_asian_female'
tapa_={**BR,'neck01':(8,0,0),'head':(12,0,0)}
persona('male_casualsuit04','short02',M,[(.95,.25),(0,.12)],tapa_,(-1.9,5.9,0),8,as_)
persona('female_casualsuit01','ponytail01',F,[(.95,.6),(0,.12)],{**MIRA},(-.6,6.4,0),-6,dict(gender=0.,**as_))
persona('male_casualsuit02','short04',M,[(.92,.5),(0,.2)],{**CADERA},(1.0,6.1,0),-16,as_)
persona('male_casualsuit04','short01',M,[(.95,.12),(0,.3)],{**CUCLI,'lowerarm01.L':(-60,0,0)},(3.0,3.6,-.42),-96,as_)
persona('female_casualsuit02','long01',F,None,{**tapa_},(2.3,6.6,0),-24,dict(gender=0.,**as_))
luz((52,0,52),2.6,.45);camara((0,-3.4,1.65),(0,4,1.17),52);w,h=fin('dinagat',Q,.70)
im=Image.open('/tmp/w/r_dinagat.png');a=np.asarray(im,float)/255;g=a[...,:3]@[.3,.59,.11];A=np.where((g<.01)&(a[...,3]<.97),a[...,3]*.75,a[...,3])
f=np.asarray(Image.open('/tmp/w/b/dinag20.jpg').convert('L').crop((0,48,960,720)).resize((w,h),Image.LANCZOS),float)/255
G=f*(1-A)+g*A;Image.fromarray((G.clip(0,1)*255).astype('uint8')).save('/tmp/w/g_dinagat.png')
