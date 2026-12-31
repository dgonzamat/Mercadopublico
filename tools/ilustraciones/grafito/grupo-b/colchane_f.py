from gen import *;import random
limpia();Q=float(sys.argv[1]);R=random.Random(3)
s=suelo(30,420,((.07,2.),(.05,.3),(.02,.06)),.26,(0,3,0));mancha(s,.16,.30,3)
M=[]
for k in range(7):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=.2);o=bpy.context.object;ruido(o,.13,.16);ruido(o,.04,.04);o.data.materials.append(mat(R.uniform(.18,.42)));M.append(o);o.location=(0,-60,0)
def muro(x0,y0,x1,y1,H=1.15):
    L=math.hypot(x1-x0,y1-y0);z=.08;f=0
    while z<H:
        t=0
        while t<L:
            q=R.uniform(.8,1.35)*(1-.25*z/H);t+=.27*q;p=t/L;o=R.choice(M).copy();bpy.context.scene.collection.objects.link(o);o.location=(x0+(x1-x0)*p+R.gauss(0,.04),y0+(y1-y0)*p+R.gauss(0,.05),z+R.gauss(0,.02));o.scale=(q*1.05,q*.95,q*.62);o.rotation_euler=(0,0,R.random()*6.28)
        z+=.17
muro(-6.5,6.6,6.5,6.2);muro(-4.6,1.6,-6.5,6.6);muro(6.3,6.2,4.9,1.4)
C='/tmp/w/c/'
for f,l,x,y,rz,e,cl in(('ll25',1.7,-2.7,4.4,10,0,.8),('ll13',1.7,-.4,5.1,-8,1,.9),('ll0',1.5,1.7,4.8,12,0,.8),('ll15',1.7,3.4,3.9,-14,1,.75),('ll0',1.4,-4.2,5.4,-10,1,.7)):
    if os.path.exists(C+f+'.png'):relieve(C+f+'.png',l,.17,(x,y,-.04),rz,cl,e,depie=1)
# cría tumbada, con el orificio en el costado
def echada(f,l,x,y,rz,cl,e):
    i=Image.open(C+f+'.png').convert('RGBA');i=i.crop(i.getchannel('A').point(lambda v:255*(v>90)).getbbox());i=i.resize((i.width,int(i.height*1.35)),3);q=C+'_'+f+'.png';i.save(q);relieve(q,l,.06*l,(x,y,.05),rz,cl,e)
echada('ll13',1.25,.15,.95,20,1.7,1);echada('ll0',.95,-1.8,2.1,-24,1.2,0)
# ganadero con linterna, agachado
b,r,P=persona('male_casualsuit02','short02','middleage_asian_male',[(.92,.22),(0,.07)],{**CUCLI,'neck01':(4,0,0),'head':(-4,0,0)},(1.55,1.75,-.44),-62,None,'shoes03','fedora01',.10)
a=en(r,'wrist.L');tubo([(a.x-.02,a.y-.05,a.z,.022,.022),(a.x-.14,a.y-.09,a.z-.05,.022,.022),(a.x-.17,a.y-.10,a.z-.06,.034,.034)],.05,.3,sub=0)
l=bpy.data.lights.new('f','SPOT');l.energy=170;l.spot_size=1.2;l.use_shadow=False;l.spot_blend=.6;l.shadow_soft_size=.03;q=bpy.data.objects.new('f',l);q.location=(a.x-.2,a.y-.11,a.z+.03);q.rotation_euler=(Vector((.25,1.0,.05))-q.location).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(q)
# farol del corral
tubo([(-5.3,3.6,0,.05,.05),(-5.3,3.6,3.0,.04,.04)],.2,n=10,sub=0);l=bpy.data.lights.new('p','POINT');l.energy=260;l.shadow_soft_size=.1;q=bpy.data.objects.new('p',l);q.location=(-5.1,3.4,2.9);bpy.context.scene.collection.objects.link(q)
luz((55,0,-35),.55,.14);camara((.1,-3.0,2.35),(.1,2.45,.72),52);w,h=fin('colchane',Q,.67)
fondo('/tmp/w/r_colchane.png','/tmp/w/b/enquelga.jpg','/tmp/w/g_colchane.png',int(h*.30),int(h*.24),0,1,.22,.52,.45,0,.15)
g=np.asarray(Image.open('/tmp/w/g_colchane.png'),float)/255
Image.fromarray((np.clip(g**.72,0,1)*255).astype('uint8')).save('/tmp/w/g_colchane.png')
