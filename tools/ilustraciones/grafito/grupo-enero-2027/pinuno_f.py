import sys;sys.path.insert(0,'/tmp/ref/bl')
from foto import *
limpia();random.seed(4)
atrapa(200,0)
for i in range(260):
    x=random.uniform(-14,14);y=random.uniform(-9,9);d=random.random()**3*.11+.025
    if (x/6.4)**2+(y/3.1)**2<1:continue
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=d,location=(x,y,0));o=bpy.context.object;o.scale=(1.35,1,.6);o.rotation_euler=(0,0,random.random()*6);o.data.materials.append(mat(random.uniform(.04,.45),.5));bpy.ops.object.shade_smooth()
def al(x,y,t,a):
    V=Vector
    borde_=.42*math.exp(-((t-.90)/.085)**2)*(.35+.65*(math.cos(a+1.0)>-.5))           # reborde enrollado
    joroba=.78*math.exp(-((x-3.3)/1.5)**2-((y-1.35)/.85)**2)+.45*math.exp(-((x+1.2)/1.6)**2-((y-1.3)/.9)**2)
    lomo=.34*math.exp(-((y-.35*x*.3-.2)/.8)**2)
    pl=.30*(1-abs(noise.noise(V((x*.8+y*.5,y*1.9-x*.3,7)))*2))**3+.07*(1-abs(noise.noise(V((x*2.5,y*5,3)))*2))**2
    return max(.0,(.20+borde_+joroba+lomo+pl)*(max(0,1-t**9))**.5-.16)+.01
o=masa(lambda a:1+.10*math.sin(3*a+1)+.08*math.sin(5*a)+.05*math.sin(8*a+2)+.03*math.sin(17*a),al,5.9,2.7,.22,.62,3,60,260,.03);ruido(o,.05,.10);ruido(o,.03,.035)
for i in range(60):   # algas y restos
    x=random.uniform(-9,9);y=random.uniform(-5.5,6)
    if abs(x)<6.6 and abs(y)<3.2:continue
    a=random.random()*6;tubo([(x,y,.02,.03,.02),(x+.3*math.cos(a),y+.3*math.sin(a),.05,.04,.02),(x+.7*math.cos(a+.6),y+.7*math.sin(a+.6),.02,.02,.01)],.08,n=6,sub=1)
# el equipo mide la masa con una cinta
b,r,P=pon('male_casualsuit05','short02',CAS,[(1.0,.12),(0,.20)],MIRA,(-6.9,-.9,0),62);alcanza(r,'R',(-6.35,-.75,.95),(0,-1,-1),40)
b,r,P=pon('female_casualsuit01','bob01','middleage_caucasian_female',[(1.0,.55),(0,.15)],CUCLI,(.6,-3.55,0),172,dict(gender=0.),hz=-.45)
b,r,P=pon('male_casualsuit03','short04',CAS,[(1.0,.25),(0,.5)],MIRA,(3.4,3.25,0),-10)
b,r,P=pon('male_casualsuit01','short01',CAS,[(1.0,.6),(0,.14)],MIRA,(6.9,.5,0),-70);alcanza(r,'L',(6.35,.2,.95),(0,-1,-1),40)
tubo([(-6.35,-.75,.95,.012,.02),(-3,-1.2,1.02,.012,.02),(1,-1.1,1.04,.012,.02),(6.35,.2,.95,.012,.02)],.95,n=6,sub=1)

e=bpy.data.objects.new('todo',None);bpy.context.scene.collection.objects.link(e)
for o in list(bpy.context.scene.objects):
    if o is not e and o.parent is None and not o.is_shadow_catcher:o.parent=e
e.location=(.6,15.4,0);e.rotation_euler=(0,0,math.radians(48))
luz((62,0,150),1.5,.75);cam(3.1,.314,.5,48,1200,720);saca('pinuno.png',1200,720,56,False)
