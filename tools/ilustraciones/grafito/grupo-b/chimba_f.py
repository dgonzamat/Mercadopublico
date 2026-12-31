from mios import *
AL=.40;limpia();Q=float(sys.argv[1]) if len(sys.argv)>1 else 1
s=suelo(26,420,((.05,2.5),(.03,.16),(.022,.045)),.36,(0,-4.4,0))
C='/tmp/w/c/'
for f,l,x,y,rz,e,cl in(('cabra12',1.3,-1.9,.5,24,0,.95),('cabra15',1.05,.35,.15,-34,0,1.5),('cabra6',1.25,2.35,1.0,-14,0,1.0),('cabra6',1.15,-3.3,2.0,-24,1,1.3),('cabra12',1.2,.75,2.45,24,0,.8),('cabra15',1.15,3.5,3.2,28,1,.9),('cabra35',1.1,-1.1,3.9,38,0,.7),('cord34',.75,-.75,1.75,-8,0,.9)):
    p=C+f+'.png'
    if os.path.exists(p):
        _i=Image.open(p).convert('RGBA');_i=_i.crop(_i.getchannel('A').point(lambda v:255*(v>90)).getbbox());_i=_i.resize((_i.width,int(_i.height*1.55)),3);p='/tmp/w/c/_t.png';_i.save(p);relieve(p,l*1.25,.06*l,(x*1.05+.5,y*1.3+.9,.09),rz,cl,e)
import random;R=random.Random(4)
b,r,P=pon('female_casualsuit01','ponytail01','middleage_caucasian_female',[(.95,.42),(0,.08)],{**BR,'neck01':(10,0,0),'head':(8,0,-14),'upperleg01.L':(-14,4,0),'lowerleg01.L':(10,0,0),'upperleg01.R':(10,-4,0),'spine03':(6,0,0)},(-1.02,-.9,0),172,dict(gender=0.,age=.6,weight=.55))
for k_ in range(26):
    x_,y_=R.uniform(-5,5),R.uniform(-1,8)
    for q_ in range(16):
        a_=R.random()*6.28;l_=R.uniform(.08,.22);tubo([(x_,y_,0,.004,.004),(x_+.5*l_*math.cos(a_),y_+.5*l_*math.sin(a_),l_*.8,.003,.003),(x_+l_*math.cos(a_),y_+l_*math.sin(a_),l_,.001,.001)],.16,n=4,sub=0)
torno([(.17,.28),(.13,0)],(-1.62,-.45,.02),.6);
for _ in range(420):
    x,y=R.uniform(-6,6),R.uniform(-2,8);q=.02+.07*R.random()**4;bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=q,location=(x,y,.02));o=bpy.context.object;ruido(o,q*.8,q);o.data.materials.append(mat(R.uniform(.25,.5)))
luz((52,0,-48),3.4,.55);camara((.1,-5.0,2.75),(.25,2.2,.50),50)
w=int(1920*Q);saca('/tmp/w/r_chimba.png',w,int(w*.66),int(40*Q)+8)

fondo('/tmp/w/r_chimba.png','/tmp/w/b/chimba.jpg','/tmp/w/g_chimba.png',int(w*.66*AL),int(w*.30),0,1,.0,.178,.9,cielo=None)
