from clib import *
import random
limpia();cielo_grad(.045,.025,1.)
suelo(80,220,((.05,1.5),(.02,.25)),.16,(0,25,-.03),.95)
# casa vecina con la puerta trasera de vidrio, a la izquierda
with nuevos() as n:
    caja((0,0,1.6),(5.5,8,3.3),.55,.95);malla([(-3.1,-4.5,3.1),(3.2,-4.5,3.1),(3.2,4.5,3.1),(-3.1,4.5,3.1),(0,-4.5,6),(0,4.5,6)],[(1,2,5,4),(0,4,5,3),(0,1,4),(3,5,2)],.10,.9,False)
    for y in(-2.6,2.7):caja((2.76,y,1.7),(.08,1.1,1.1),.03,.1);caja((2.79,y,1.7),(.06,.05,1.1),.7);caja((2.79,y,1.7),(.06,1.1,.05),.7)
    caja((2.77,.1,1.08),(.10,1.05,2.15),.30,.6);caja((2.83,.1,1.45),(.05,.75,1.0),.03,.08);caja((3.2,.1,.08),(.9,1.5,.16),.4)
grupo(n.o,(-5.4,9.4,0))
for x in(1.8,3.8,5.8,7.8):caja((x,12.5,.6),(.1,.1,1.2),.3)
for z in(.4,.95):caja((5,12.5,z),(7.2,.04,.10),.3)

def abeto(x,y,H,sem):
    q=random.Random(sem);vs=[];fs=[];R=H*.19
    for i in range(int(150*H)):
        t=q.random()**1.25;z=H*(.05+.95*t);L=R*(1-t)**.85*q.uniform(.65,1.12)+.12;a=q.uniform(0,6.283);d=(math.cos(a),math.sin(a));p=(-d[1],d[0]);cai=.28+.25*q.random()
        for f in(.35,.55,.75,1.):
            for s in(-1,1):
                b=(d[0]*L*(f-.3),d[1]*L*(f-.3),z-cai*L*(f-.3)**1.3);l=.26*L*(1.25-f)+.05;w=.05
                e=(d[0]*L*f+p[0]*l*s,d[1]*L*f+p[1]*l*s,z-cai*L*f-.10*l);n=len(vs);vs+=[(x+b[0],y+b[1],b[2]),(x+e[0],y+e[1],e[2]),(x+b[0]+d[0]*w*2,y+b[1]+d[1]*w*2,b[2]-.02-w)];fs.append((n,n+1,n+2))
    malla(vs,fs,.085,.95,False);malla([(x-.12,y,0),(x+.12,y,0),(x,y,H)],[(0,1,2)],.05,.9,False)
q=random.Random(4)
for k in range(15):abeto(q.uniform(3.6,16),q.uniform(16.5,27),q.uniform(8,12),k)
for k in range(5):abeto(q.uniform(-15,-9),q.uniform(18,27),q.uniform(8,12),40+k)

# objeto muy cercano: óvalo apenas visible con cuatro focos al frente
ox,oy,oz=1.0,19,7.6
torno([(0,1.2),(1.6,1.1),(3.1,.75),(4.2,.25),(4.4,0),(4.2,-.3),(3.0,-.8),(1.5,-1.1),(0,-1.2)],(ox,oy,oz),.35,False,.3)
for k in range(4):luzbrillante((ox-2.4+1.6*k,oy-3.85-.35*(1-abs(k-1.5)/1.5),oz-.25),.30,6,(1,.5,1),0)
def ser(x,y,rz,alto,sem):
    b,r,P=humano((),None,dict(gender=1.,age=.32,muscle=.25,weight=.35,height=.4),None);b.data.materials.clear();b.data.materials.append(mat(.42,.8))
    r.pose.bones['head'].scale=(1.45,1.5,1.32);pose(r,{**BR,'neck01':(4,0,0),'upperleg01.L':(-3,6,0),'upperleg01.R':(3,-6,0)})
    e=alto/1.42;r.scale=(e,)*3;r.location=(x,y,0);r.rotation_euler=(0,math.radians(3*sem),math.radians(rz));bpy.context.view_layer.update()
    M=r.matrix_world;h=r.pose.bones['head'];B=h.head;Tt=h.tail
    for l,q in(('L',1),('R',-1)):alcanza(r,l,M@Vector((q*.27,-.12,.44)))
    with nuevos() as n:
        for q in(-1,1):bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=Vector((q*.062,-.155,0))+B+(Tt-B)*.62);o=bpy.context.object;o.scale=(.050,.022,.026);o.rotation_euler=(0,q*.45,q*.3);o.data.materials.append(mat(.008,.06))
        bpy.ops.mesh.primitive_torus_add(major_radius=.022,minor_radius=.008,location=Vector((0,-.150,0))+B+(Tt-B)*.20,rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mat(.05))
        N=72;vs=[];                                                        # gorguera plisada
        for rr,z0,am in((.05,.01,0),(.15,.0,.030),(.225,-.015,.045)):
            for k in range(N):a=2*math.pi*k/N;vs.append((rr*math.cos(a),rr*math.sin(a),z0+am*math.sin(k*math.pi/2.)))
        g=malla(vs,[(i*N+k,i*N+(k+1)%N,(i+1)*N+(k+1)%N,(i+1)*N+k) for i in range(2) for k in range(N)],.9,.8);g.location=B+Vector((0,.0,-.045));q=g.modifiers.new('s','SOLIDIFY');q.thickness=.006
    for o in n.o:o.parent=r
ser(.35,4.5,-30,1.30,1);ser(1.30,5.0,-36,1.10,-1)
# Schäfler, de espaldas a la pared, retrocede hacia la puerta
b,r,P=pon('male_casualsuit05','short02',CAS,[(1.0,.62),(0,.20)],{**BR,'upperleg01.L':(-18,6,0),'upperleg01.R':(20,-6,0),'lowerleg01.R':(14,0,0),'spine05':(-6,0,0),'neck01':(4,0,0),'head':(4,0,0)},(-1.35,6.5,0),72,dict(age=.45))
h=r.matrix_world@r.pose.bones['head'].head;alcanza(r,'L',h+Vector((.45,-.12,-.02)));alcanza(r,'R',h+Vector((.10,-.42,-.45)))
foco((2.3,16.5,7.5),(-.6,6.5,.6),9000,60,.6);foco((2.6,-1,3.2),(.6,4.8,.8),230,40,.6)
camara((.15,-.6,1.55),(.2,9,2.75),50);fin('langen',1200,860,14)
