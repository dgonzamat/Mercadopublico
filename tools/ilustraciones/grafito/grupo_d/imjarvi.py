import sys;sys.path.insert(0,'/tmp/ref/bl')
from figura import *;from pan import *
limpia();hdri('snowy_forest',.57,.9);sombra()
O=(.75,9.5,3.7);torno([(0,.62),(.45,.60),(.8,.48),(1.05,.25),(1.5,.02),(1.52,-.06),(1.2,-.22),(.42,-.30),(.42,-.52),(.30,-.54),(0,-.5)],O,.22,True,.35)
for a in(-150,-30,90):a=math.radians(a);torno([(0,.05),(.26,.04),(.28,-.05),(.25,-.16),(.15,-.25),(0,-.28)],(O[0]+.98*math.cos(a),O[1]+.98*math.sin(a),O[2]-.15),.30,True,.3)      # tres semiesferas bajo el borde
b,r,P=pon('male_worksuit01',None,'young_caucasian_male',[(0,.05)],{**BR,'upperarm01.L':(-48,30,0),'upperarm01.R':(-48,-30,0),'lowerarm01.L':(-36,0,-26),'lowerarm01.R':(-36,0,26)},(O[0],O[1]-.2,.12),-8,dict(age=.5,weight=.1,muscle=.2))
r.scale=(.53,)*3;bpy.context.view_layer.update();hd=r.matrix_world@r.pose.bones['head'].tail
torno([(0,.17),(.02,.155),(.085,.03),(.10,0),(.092,0)],(hd.x,hd.y+.004,hd.z-.045),.12,True,.4)
a=(r.matrix_world@r.pose.bones['wrist.L'].tail+r.matrix_world@r.pose.bones['wrist.R'].tail)/2;caja((a.x,a.y-.06,a.z),(.17,.13,.13),.005,.4,.008);luzbrillante((a.x-.01,a.y-.135,a.z),.03,14)
def esqui(x,y,rz,pz,ropa,g):
    b,r,P=pon(ropa,'short02',CAS,g,pz,(x,y,.05),rz)
    bpy.context.view_layer.update()
    for s in('L','R'):
        f=r.matrix_world@r.pose.bones['foot.'+s].head;caja((f.x,f.y,.03),(.075,2.05,.022),.05,.4,.004,(0,0,rz))
        w=r.matrix_world@r.pose.bones['wrist.'+s].tail;tubo([(w.x,w.y,w.z+.12,.011,.011),(w.x+(.10 if s=='R' else -.10),w.y-.12,.0,.009,.009)],.03,n=6,sub=0)
    g_=r.matrix_world@r.pose.bones['head'].tail;bpy.ops.mesh.primitive_uv_sphere_add(radius=.125,location=(g_.x,g_.y+.01,g_.z-.06));bpy.context.object.scale=(.95,1.08,.95);bpy.context.object.data.materials.append(mat(.03));bpy.ops.object.shade_smooth()
BA={'upperarm01.L':(-34,34,0),'upperarm01.R':(-34,-34,0),'lowerarm01.L':(-38,0,0),'lowerarm01.R':(-38,0,0),'upperleg01.L':(-8,5,0),'lowerleg01.L':(12,0,0),'upperleg01.R':(8,-5,0),'lowerleg01.R':(6,0,0),'head':(-12,0,0)}
esqui(-2.5,7.2,172,BA,'male_casualsuit05',[(1.0,.04),(0,.09)]);esqui(-1.25,6.7,176,{**BA,'spine05':(8,0,0)},'male_casualsuit03',[(1.0,.12),(0,.03)])
cam(1.6,46,3)
import numpy as np
def fondo(A):   # haz de luz y niebla alrededor del objeto, por detrás de las figuras
    from scipy import ndimage as nd
    h,w=A.shape;f=w/2/math.tan(math.radians(23));p=math.radians(3);y,x=np.mgrid[0:h,0:w]
    def P(X,Y,Z):Z-=1.6;yy=Y*math.cos(p)+Z*math.sin(p);zz=-Y*math.sin(p)+Z*math.cos(p);return w/2+f*X/yy,h/2-f*zz/yy
    A=A**1.25*.80;x0,y0=P(O[0],O[1],O[2]-.5);x1,y1=P(O[0],O[1],0);t=np.clip((y-y0)/(y1-y0),0,1);an=f/O[1]*(.26+t*.62)
    haz=nd.gaussian_filter(((abs(x-x0)<an)&(y>y0)&(y<y1)).astype(float),3);haz=np.maximum(haz,nd.gaussian_filter((((x-x1)/(f/O[1]*.9))**2+((y-y1)/(f/O[1]*.2))**2<1).astype(float),4))
    xo,yo=P(*O);nie=np.exp(-(((x-xo)/(f/O[1]*2.3))**2+((y-yo)/(f/O[1]*.95))**2)**1.5)
    A=A+(1-A)*np.clip(nie*.72,0,1);return np.clip(A+(1.02-A)*haz*.86,0,1)
junta('imjarvi',1200,840,40,fondo)
