import sys;sys.path.insert(0,'/tmp/w/s')
from cab import *
limpia();hdri('satara_night',.90,1.0);sombra()
def lin(r,l,T):
    bpy.context.view_layer.update();m=mano(r,l);d=(Vector(T)-m).normalized();o=cil(m,m+d*.24,.022,.1)
    q=bpy.data.lights.new('f','SPOT');q.energy=900;q.spot_size=math.radians(38);q.spot_blend=.5;k=bpy.data.objects.new('f',q);k.location=m+d*.27;k.rotation_euler=d.to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(k)
AF='middleage_african_male';Z=[(0,.22),(.98,.85)]
T=(0,6.1,0)
b,r,P=pon('male_casualsuit06','short04',AF,Z,MIRA,(-1.25,6.5,0),62);brazo(r,'R',(-.85,6.2,1.15));lin(r,'R',T)
b,r2,P=pon('male_casualsuit06','short01',AF,Z,CUCLI,(1.05,6.4,0),-62,hz=-.45);brazo(r2,'L',(.55,6.1,.5))
b,r3,P=pon('male_casualsuit06','short02',AF,Z,MIRA,(2.4,8.6,0),-38);brazo(r3,'L',(2.0,8.2,1.2));lin(r3,'L',(.9,6.8,0))
# conos numerados de escena: marcadores sin cifra
for x,y in((-.25,5.9),(.35,5.6)):caja((x,y,.09),(.13,.05,.18),.95,.5,.01)
# cinta policial


foco((-1.5,1.5,2.2),1500,1.);foco((2.5,2.5,2.4),900,1);foco((0,5.8,.5),60,.3)
cam(1.5,44,-3)
def f(A):
    A=np.clip(nd.gaussian_filter(A,1.2)*.42,0,1)
    x,y,_=px(.1,5.9,0);e=np.exp(-(((XX-x)/230)**2+((YY-y)/70)**2)**1.5);return np.clip(A+.62*e,0,1)
junta('/tmp/w/s/conyers',1200,820,24,f)
