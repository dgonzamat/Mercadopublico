import sys;sys.path.insert(0,'/tmp/ref/bl')
from mar2 import *
import random;random.seed(2)
limpia();mar2(24,10,.16,.07,-12,5,.12,5,.9)
def lancha(L,B,H,g,cab,casco=.8):
    """Proa hacia -x; devuelve el vacio padre."""
    n=13;m=11;vs=[];fs=[]
    for j in range(m):
        t=j/(m-1);x=-L/2+L*t;w=B/2*min(1,(1-(1-min(1,t/.55))**2.2))*(1-.10*max(0,t-.7)/.3)+.01;z0=-.35*min(1,t/.25+.2);z1=H+(.35*(1-t/.5)**2 if t<.5 else 0)
        xx=x-(0)
        for i in range(n):
            u=-1+2*i/(n-1);a=abs(u);vs.append((xx-(.35*(a**2)*(1-t)**3),w*(a**.55)*(1 if u>0 else -1),z0+(z1-z0)*a**2.6))
    for j in range(m-1):
        for i in range(n-1):fs.append((j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i))
    fs.append(tuple((m-1)*n+i for i in range(n)))
    P=[];o=malla(vs,fs,casco,.5,1);P.append(caja((.02*L,0,-.9),(.1,.1,.1),.1));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.05;P.append(o)
    for s in(-1,1):
        P.append(tubo([(vs[j*n+(n-1 if s>0 else 0)][0],vs[j*n+(n-1 if s>0 else 0)][1],vs[j*n+(n-1)][2]+.02,.035,.035) for j in range(m)],g,.5,10,1))
    P.append(caja((.05*L,0,.05),(L*.82,B*.80,.05),.35))
    for s in(-1,1):P.append(caja((.30*L,0,.28),(.28,B*.8,.05),.4))
    if cab: # media cabina a proa
        c0,c1=-.30*L,.02*L;h=cab
        for s in(-1,1):P.append(caja(((c0+c1)/2,s*B*.34,H*.5+h/2),(c1-c0,.05,h),.75,.6));
        for s in(-1,1):
            for k in(.28,.68):P.append(caja((c0+(c1-c0)*k,s*(B*.34+.02),H*.5+h*.66),((c1-c0)*.24,.05,h*.28),.03,.1))
        P.append(caja((c0,0,H*.5+h/2),(.05,B*.68,h),.75,.6));P.append(caja((c0-.02,0,H*.5+h*.68),(.06,B*.55,h*.28),.03,.1));P.append(caja(((c0+c1)/2,0,H*.5+h+.03),(c1-c0+.35,B*.82,.06),.6,.6,.02))
    e=bpy.data.objects.new('l',None);bpy.context.scene.collection.objects.link(e)
    for o in P:o.parent=e
    return e
def loc(e,p,rx,ry,rz):e.location=p;e.rotation_euler=[math.radians(v) for v in(rx,ry,rz)];bpy.context.view_layer.update()
E1=lancha(9.0,2.5,.85,.25,1.55);loc(E1,(1.2,2.0,.10),9,1,0)          # Elaine, escorada hacia la pequeña
E2=lancha(6.4,2.0,.62,.3,1.05,.55);loc(E2,(-.35,-.55,-.20),-3,-8.5,0)    # Douyere, hundida de proa
def en(e,p):return e.matrix_world@Vector(p)
# amarras entre las dos
for x in(-1.6,1.9):
    a=en(E2,(x,.95,.62));b=en(E1,(x-1.5,-1.2,.85));tubo([(*a,.03,.03),(*((a+b)/2-Vector((0,0,.05))),.03,.03),(*b,.03,.03)],.75,.8,8,1)
# cadena tensa desde la proa, hacia delante y bajo el agua
a=en(E2,(-3.15,0,.92));d=Vector((-1,-.10,-.17)).normalized()
for i in range(110):
    p=a+d*.053*i
    if p.z<-.2:break
    o=dona(.03,.03,tuple(p),.5,.011);o.scale=(1.5,1,1);o.rotation_euler=(d.to_track_quat('X','Z').to_euler());o.rotation_euler.rotate_axis('X',math.radians(90*(i%2)))
# hombres tirando de la cadena en la proa de la pequeña y en la Elaine
ROP='male_casualsuit04'
JALA={'upperleg01.L':(-38,8,0),'lowerleg01.L':(40,0,0),'upperleg01.R':(20,-8,0),'lowerleg01.R':(14,0,0),'spine05':(-14,0,0),'neck01':(8,0,0)}
def h(p,rz,pz,ropa,z,piel=CAS,sub=0):
    b,r,P=pon(ropa,random.choice(['short01','short02','short04']),piel,z,pz,p,rz,hz=sub);return r
p=en(E2,(-2.45,.05,.15));m=en(E2,(-3.1,0,.95))
# la figura mira a -y: rz=-90 la deja mirando a -x
r=h(tuple(en(E2,(-2.2,-.28,.42))),-90,JALA,'male_casualsuit02',[(1.0,.75),(0,.18)]);
for S,dx in(('L',.25),('R',.45)):alcanza(r,S,en(E2,(-3.0+dx,-.10,1.08)),(0,0,-1),50)
r=h(tuple(en(E2,(.55,.15,.06))),-90,JALA,'male_casualsuit03',[(1.0,.35),(0,.5)])
for S,dx in(('L',0),('R',.2)):alcanza(r,S,en(E2,(-.2+dx,.2,1.2)),(0,0,-1),30)
for (x,y,rz,ro,z) in((.9,-.5,-60,'male_casualsuit04',[(1.0,.8),(0,.25)]),(2.0,-.35,-35,'male_casualsuit05',[(1.0,.2),(0,.45)]),(3.1,.1,-75,'male_casualsuit02',[(1.0,.6),(0,.15)])):
    r=h(tuple(en(E1,(x,y,.08))),rz,{**BR,'spine05':(10,0,0),'neck01':(8,0,0)},ro,z);mira(r,en(E2,(-3.4,0,0)),.7)
# espuma: proa y estela
for k in range(260):
    t=random.random();s=random.choice((-1,1));x=-3.4+t*3.2;y=-.6+s*(.15+t*1.25)+random.gauss(0,.10)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=random.uniform(.015,.05)*(1.25-t),location=(x,y,random.uniform(-.02,.10)*(1-t)));bpy.context.object.scale.z=.5;bpy.context.object.data.materials.append(mat(.95,.5))
luz((50,0,40),3.0,.8);camara((-5.6,-11.6,2.5),(-1.35,0,.55),38);saca('sg.png',1200,800,48,False)
