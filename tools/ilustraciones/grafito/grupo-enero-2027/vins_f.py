import sys;sys.path.insert(0,'/tmp/ref/bl')
from foto import *
limpia();atrapa(120,0)
# cono de metal mate, punta abajo, 1,5 m x 1 m, con varillas que vibran
x,y=2.2,7.4
torno([(0,1.5),(.22,1.47),(.40,1.38),(.49,1.24),(.50,1.14),(.34,.72),(.15,.25),(.03,.03),(0,0)],(x,y,.05),.36,False,.55)
for k in range(16):
    a=2*math.pi*k/16;r0=.47;
    for h,rr in((1.10,.48),(.80,.36)):
        for dd in(-.035,.035):tubo([(x+rr*math.cos(a),y+rr*math.sin(a),.05+h,.014,.014),(x+(rr+.5)*math.cos(a+dd),y+(rr+.5)*math.sin(a+dd),.10+h,.010,.010)],.02,n=6,sub=0)
# señal de tráfico que se agita: triángulo con tres posiciones superpuestas
import bmesh
def senal(px,py,inc,g,alfa):
    O=[tubo([(0,0,0,.035,.035),(0,0,2.1,.035,.035)],.75,n=10,sub=1)]
    for esc,gg,d in((.48,.10,0),(.36,.92,-.012)):
        m=bmesh.new();V=[m.verts.new((esc*math.cos(a),0,esc*math.sin(a))) for a in(math.pi/2,math.pi*7/6,math.pi*11/6)];m.faces.new(V);me=bpy.data.meshes.new('s');m.to_mesh(me);o=bpy.data.objects.new('s',me);bpy.context.scene.collection.objects.link(o);o.location=(0,-.05+d,2.0);me.materials.append(mat(gg,.5));o.modifiers.new('s','SOLIDIFY').thickness=.02;O.append(o)
    e=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(e)
    for o in O:
        o.parent=e
        if alfa<1:
            for m in o.data.materials:
                b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Alpha'].default_value=alfa
    e.location=(px,py,-.1);e.rotation_euler=(0,math.radians(inc),math.radians(-8))
senal(-.45,6.6,9,.5,1)
# las dos mujeres, lejos (100 m en el relato; aquí más cerca)
b,r,P=pon('female_elegantsuit01','long01','old_caucasian_female',[(0,.10)],BR,(2.9,17,0),4,dict(gender=0.,age=.85));alcanza(r,'R',(2.68,16.75,1.45),(0,-1,-1));alcanza(r,'L',(3.1,16.75,1.45),(0,-1,-1))
b,r,P=pon('female_elegantsuit01','short03','old_caucasian_female',[(0,.05)],BR,(3.8,17.5,0),-6,dict(gender=0.,age=.85))
luz((50,0,-70),2.4,.35);cam(1.55,.537,.273,57,1200,830);saca('vins.png',1200,830,56,False)
