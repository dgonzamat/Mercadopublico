from figura import *;from pan import *
import numpy as np
from PIL import Image
limpia();hdri('kloppenheim_04',.44,.10);luz((60,0,200),.08,.02)
import bmesh
def estrella(loc,R,rz,ry=0,e=0):              # dos puntas arriba, dos abajo y una en el sentido de la marcha
    A_=[0,62,132,228,298];P=[]
    for i,a in enumerate(A_):
        n=A_[(i+1)%5]+(360 if i==4 else 0);P+=[(R*math.cos(math.radians(a)),R*math.sin(math.radians(a))),(R*.40*math.cos(math.radians((a+n)/2)),R*.40*math.sin(math.radians((a+n)/2)))]
    v=[(x,0,z) for x,z in P]+[(0,-R*.26,0),(0,R*.26,0)];f=[(i,(i+1)%10,10) for i in range(10)]+[((i+1)%10,i,11) for i in range(10)]
    me=bpy.data.meshes.new('e');me.from_pydata(v,[],f);o=bpy.data.objects.new('e',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.9,.5));q=bmesh.new();q.from_mesh(me);bmesh.ops.recalc_face_normals(q,faces=q.faces);q.to_mesh(me);q.free()
    o.location=loc;o.rotation_euler=(0,math.radians(ry),math.radians(rz));return o
C=(4,95);cu=caja((C[0],C[1],17),(9,9,9),.75,.5,.2,(0,0,32));b=next(n for n in cu.data.materials[0].node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=.42
for s in(-2.4,2.4):tubo([(C[0]+s,C[1],0,.45,.45),(C[0]+s,C[1],13,.45,.45)],.12,n=12,sub=0)
E1=(C[0]+2,C[1],37);estrella(E1,9.0,12,-6);E2=(41,150,41);estrella(E2,9.0,10,4);E3=(63,160,52);estrella(E3,9.0,8,2)
def fo(loc,w,rr):l=bpy.data.lights.new('p','POINT');l.energy=w;l.shadow_soft_size=rr;q=bpy.data.objects.new('p',l);q.location=loc;bpy.context.scene.collection.objects.link(q);q.visible_glossy=False
for e in(E1,E2,E3):fo((e[0]-8,e[1]-22,e[2]+10),19000,4);fo((e[0]+10,e[1]-20,e[2]-12),7000,4)
for x,y,rz,ro,g in((-2.0,5.6,168,'male_casualsuit03',.49),(-1.1,6.0,184,'male_casualsuit04',.36)):
    pon(ro,'short04',CAS,[(1.0,g),(0,.30)],{**MIRA,'neck01':(-12,0,0),'head':(-16,0,0),**({'upperarm01.R':(-122,-14,0),'lowerarm01.R':(-4,0,0)} if g<.5 else {})},(x,y,0),rz)
fo((-1.2,1.4,3.0),260,.5);cam(1.6,54,9)
def fondo(A):
    H,W=A.shape;y,x=np.mgrid[0:H,0:W];f=W/2/math.tan(math.radians(27));p=math.radians(9)
    def P(X,Y,Z):Z-=1.6;yy=Y*math.cos(p)+Z*math.sin(p);zz=-Y*math.sin(p)+Z*math.cos(p);return W/2+f*X/yy,H/2-f*zz/yy
    from scipy import ndimage as nd
    g0=nd.gaussian_filter(A,2);B=A**1.15*.52
    for e in(E1,E2,E3):a,b=P(*e);B=B+(1-B)*np.exp(-(np.hypot(x-a,y-b)/(f*17/e[1]))**1.6)*.26
    a,b=P(C[0],C[1],17);B=B+(1-B)*np.exp(-(np.hypot(x-a,y-b)/170)**1.5)*.25;return B
junta('ingolstadt',1200,860,36,fondo)
from ut import halo                         # luces rojas que destellan alrededor
A=np.asarray(Image.open('ingolstadt.png'),float)/255;f=600/math.tan(math.radians(27));p=math.radians(9)
for e in(E1,E2,E3):
    for a in(0,62,132,228,298):
        X,Y,Z=e[0]+10.6*math.cos(math.radians(a)),e[1],e[2]+10.6*math.sin(math.radians(a))-1.6;yy=Y*math.cos(p)+Z*math.sin(p);zz=-Y*math.sin(p)+Z*math.cos(p);A=halo(A,600+f*X/yy,430-f*zz/yy,1500/e[1],1.,.26)
Image.fromarray((np.clip(A,0,1)*255).astype('uint8')).save('ingolstadt.png')
