from gen import *;import random;from pan import sombra
limpia();Q=float(sys.argv[1]);R=random.Random(5)
# mesa baja tallada
caja((0,1.45,.36),(1.9,.75,.72),.13,.6,.01);caja((0,1.45,.75),(2.05,.88,.06),.20,.4,.012)
for x in(-.62,0,.62):caja((x,1.06,.38),(.5,.03,.46),.28,.6,.01);caja((x,1.045,.38),(.38,.03,.34),.10,.6,.01)
# reliquia envuelta en tela, atada
b=tubo([(-.30,1.36,.80,.02,.01),(-.26,1.37,.83,.09,.05),(-.10,1.40,.86,.13,.085),(.08,1.40,.86,.12,.08),(.22,1.38,.83,.07,.05),(.30,1.37,.80,.03,.015)],.82,.95,36,2);ruido(b,.045,.09);ruido(b,.012,.02)
for x in(-.12,.10):tubo([(x+.0,1.40+.13*math.cos(a),.862+.092*math.sin(a),.008,.008) for a in np.linspace(0,6.28,18)],.10,n=6,sub=0)
p=suelo(1,60,((.03,.12),),.75,(0,0,0));p.scale=(.95,.55,1);p.location=(0,1.40,.785)
for x,y in((-.72,1.32),(-.55,1.58),(.62,1.30),(.80,1.52)):   # lámparas de manteca
    torno([(.055,.09),(.05,.055),(.018,.04),(.018,.02),(.045,0),(0,0)],(x,y,.78),.65,rug=.3);torno([(.0,.078),(.05,.078)],(x,y,.78),.9);luzbrillante((x,y,.905),.012,60,(1,1,2.4),5)
def tunica(r,g):
    h=en(r,'spine05',0);o=tubo([(h.x,h.y,1.06,.20,.155),(h.x,h.y,.95,.225,.18),(h.x,h.y,.55,.25,.20),(h.x,h.y,.10,.30,.24),(h.x,h.y,.05,.30,.24)],g,.95,64,1);m=o.modifiers.new('f','DISPLACE');t=bpy.data.textures.new('w','WOOD');t.noise_scale=.10;m.texture=t;m.strength=.035;return o
as_=dict(asian=1.,caucasian=0.,african=0.)
D={**BR,'upperarm01.L':(-16,34,0),'lowerarm01.L':(-34,0,-20),'upperarm01.R':(-16,-34,0),'lowerarm01.R':(-34,0,20),'neck01':(8,0,0),'head':(12,0,0)}
b,l,P=persona('male_casualsuit02',None,'middleage_asian_male',[(0,.12)],D,(-.98,2.0,0),62,dict(age=.8,**as_));tunica(l,.12)
b,k,P=persona('male_casualsuit02','short02','middleage_caucasian_male',[(.92,.30),(0,.10)],D,(1.0,2.05,0),-60,dict(age=.5,height=.62))
sombra(30,0,(0,8))
alcanza(l,'R',(-.42,1.42,.93),puno=12);alcanza(l,'L',(-.40,1.70,.95),puno=15);mira(l,(0,1.4,.9));alcanza(k,'L',(.40,1.42,.95),puno=12);alcanza(k,'R',(.46,1.72,1.0),puno=20);mira(k,(0,1.4,.9))
luz((40,0,-20),.5,.30);camara((0,-2.0,1.5),(0,1.8,1.02),46);w,h=fin('pangboche',Q,.70,60)
im=Image.open('/tmp/w/r_pangboche.png');a=np.asarray(im,float)/255;g=a[...,:3]@[.3,.59,.11];A=np.where((g<.01)&(a[...,3]<.97),a[...,3]*.5,a[...,3])
F=Image.open('/tmp/w/b/mon0.jpg').convert('L').crop((150,60,880,571+0)).resize((w,h),Image.LANCZOS);f=np.asarray(F,float)/255*.72
G=f*(1-A)+g**.8*A;Image.fromarray((G.clip(0,1)*255).astype('uint8')).save('/tmp/w/g_pangboche.png')
