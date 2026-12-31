from be import *
limpia();hdri('gray_pier',.36,.8);piso();foco((-4,1.5,5),(.3,10,1.6),170,40)
# objeto oblongo de 2,4 m de alto, suspendido a 1 m del agua, con abertura en un extremo
Y=13.5;X=.6
o=bola((X,Y,2.35),1,.55,(3.1,1.45,1.22),.28)
d=caja((X-1.95,Y-1.0,2.25),(.95,1.0,1.55),1,.3,.35,(0,0,-28));emi(d,1.6)
for x in(.5,1.5):bola((X+x,Y-1.34+.12*x,2.75),.2,1,(1,.3,1),.2,3)
punto((X-2.1,Y-2.4,2.0),120,.5);punto((X,Y-.5,.7),60,.8)
def ser(x,y,z,rz,s=1.):
    a=[]
    P=[(0,.17),(.10,.165),(.45,.19),(.78,.215),(1.0,.245),(1.16,.265),(1.27,.225),(1.34,.175),(1.44,.17),(1.54,.125),(1.60,.04)];S=[]
    for k in range(0,54):
        zz=.03*k;w=np.interp(zz,[p[0] for p in P],[p[1] for p in P])*(1+(.035 if k%2 else -.035));S.append((0,0,zz,w,w*.8))
    c=tubo(S,.34,.9);ruido(c,.035,.05);a.append(c)
    a.append(tubo([(0,-.12,1.44,.03,.03),(0,-.19,1.44,.02,.02),(0,-.24,1.44,.004,.004)],.34))
    for q in(-1,1):
        a.append(tubo([(q*.14,0,1.42,.035,.035),(q*.20,0,1.415,.022,.022),(q*.26,0,1.41,.004,.004)],.34))
        b=tubo([(q*.17,0,1.20,.09,.09),(q*.29,-.02,1.08,.085,.085),(q*.33,-.06,.92,.065,.065),(q*.31,-.22,.82,.058,.055),(q*.28,-.38,.84,.05,.045)],.34,.9);ruido(b,.02,.05);a.append(b)
        for k in(-1,1):a.append(tubo([(q*.25+k*.012,-.36,.84,.034,.03),(q*.25+k*.055,-.45,.84,.026,.026),(q*.25+k*.012,-.55,.84,.008,.008)],.30))
    e=bpy.data.objects.new('s',None);bpy.context.scene.collection.objects.link(e)
    for k in a:k.parent=e
    e.location=(x,y,z);e.rotation_euler=(0,0,math.radians(rz));e.scale=(s,)*3
ser(-1.0,8.9,.40,10,1.15);ser(.1,7.6,.30,-2,1.15);ser(1.15,8.7,.40,-12,1.15)
MI={**SEN,'neck01':(-6,0,0),'head':(-10,0,0),'upperarm01.L':(-30,24,0),'upperarm01.R':(-34,-24,0),'lowerarm01.L':(-34,0,-14),'lowerarm01.R':(-40,0,14)}
def pescador(x,y,rz,ropa,pelo,g,ed,pz,hz):
    b,r,P=pon(ropa,pelo,CAS if ed>.55 else 'young_caucasian_male',g,pz,(x,y,.0),rz,dict(age=ed),hz=hz);return r
SUSTO={'upperleg01.L':(-14,8,0),'lowerleg01.L':(16,0,0),'upperleg01.R':(16,-8,0),'lowerleg01.R':(12,0,0),'spine05':(-8,0,0),'upperarm01.L':(-34,18,0),'lowerarm01.L':(-66,0,-20),'upperarm01.R':(-20,-26,0),'lowerarm01.R':(-60,0,20),'neck01':(4,0,0)}
r1=pescador(-1.95,6.1,150,'male_worksuit01','short01',[(1.0,.5),(0,.2)],.68,SUSTO,0);r2=pescador(2.1,5.9,212,'male_casualsuit03','short04',[(1.0,.75),(0,.16)],.5,SUSTO,0)
# cañas caídas y cubo
tubo([(1.55,4.6,.05,.016,.016),(.9,5.6,.06,.012,.012),(.0,6.6,.07,.006,.006)],.75,n=8)
modelo('wooden_bucket_01',(1.35,5.6,0),20,1)
cam(1.7,48,-1);rend('pascagoula')
