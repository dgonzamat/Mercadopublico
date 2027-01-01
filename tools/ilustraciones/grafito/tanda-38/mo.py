import sys;sys.path.insert(0,'/tmp/ref/bl')
from foto import *
from figura import _cab
random.seed(5)
limpia();s=suelo(200,300,((.6,12.),(.10,1.2)),.20,(0,90,-.1));hierba(s,.28,26000,.10,6)
bosque(-75,75,80,110,170,(8,14),'copa',3)
caja((0,112,2),(500,.1,12),.02,1)
def soldado(x,y,rz,pz,mirar,piel='young_asian_male'):
    b,r,P=pon('male_casualsuit05','short02',piel,[(1.02,.17),(.96,.03),(.24,.14),(0,.03)],pz,(x,y,0),rz,zapato='shoes04');mira(r,mirar,.9)
    bpy.context.view_layer.update();c=_cab(r,'head',True);h=_cab(r,'head');u=(c-h).normalized();cen=(_cab(r,'eye.L')+_cab(r,'eye.R'))/2
    back=(h-cen);back=(back-u*back.dot(u)).normalized();p=cen+back*.075+u*.045
    k=torno([(0,.125),(.06,.115),(.105,.075),(.13,.02),(.142,-.03),(.15,-.045)],tuple(p),.14,False,.6);k.rotation_euler=(u+back*.25).to_track_quat('Z','Y').to_euler();k.scale=(.98,1.12,1)
    return r
def fusil(p,q,sub=0):
    """Fusil entre la culata p y la boca q."""
    p,q=Vector(p),Vector(q);d=(q-p);L=d.length;e=bpy.data.objects.new('f',None);bpy.context.scene.collection.objects.link(e)
    O=[caja((0,.13*L,-.01),(.035,.24*L,.085),.10,.5,.008),caja((0,.42*L,.0),(.04,.34*L,.065),.03,.3,.006),caja((0,.66*L,.005),(.04,.18*L,.045),.12,.5,.006),caja((0,.86*L,.01),(.016,.28*L,.016),.03,.3),caja((0,.96*L,.035),(.008,.02,.05),.03,.3),caja((0,.47*L,-.11),(.028,.055,.17),.03,.4,.006,(18,0,0)),caja((0,.32*L,-.07),(.028,.035,.09),.10,.5,.004,(-15,0,0))]
    for o in O:o.parent=e
    e.location=p;e.rotation_euler=d.to_track_quat('Y','Z').to_euler();return e
T=(1.5,60,20)
r=soldado(-1.15,6.2,176,{**BR,'upperleg01.L':(3,5,0),'upperleg01.R':(-4,-5,0)},T);alcanza(r,'L',(-1.42,6.50,1.02),(0,-1,-.3),45);alcanza(r,'R',(-.95,6.42,1.10),(0,-1,-.3),45);fusil((-.66,6.36,1.22),(-1.75,6.66,.86))
r=soldado(.15,6.9,168,{**BR,'upperleg01.L':(-5,5,0),'upperleg01.R':(4,-5,0)},T);alcanza(r,'R',(.52,7.35,2.02),(0,0,-1),12);fusil((.02,6.72,.78),(-.13,6.66,1.72))
r=soldado(1.45,6.0,196,{**BR,'upperleg01.L':(3,6,0),'upperleg01.R':(-4,-6,0)},T);alcanza(r,'L',(1.25,6.34,1.06),(0,-1,-.3),45);alcanza(r,'R',(1.78,6.28,1.12),(0,-1,-.3),45);fusil((2.0,6.18,1.22),(1.02,6.62,.92))
luz((58,0,-38),2.2,.16);cam(1.35,.66,.5,44,1200,820);saca('mo.png',1200,820,48,False)
