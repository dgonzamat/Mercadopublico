"""Figuras de la tanda 35 (MPFB, CC0), una por PNG con transparencia: v/bin/python figs.py <nombre> <carpeta>"""
import sys;sys.path.insert(0,'/tmp/ref/bl');N,D=sys.argv[1:3]
from figura import *
limpia();AF='middleage_african_male';AFJ='young_african_male';AS2='middleage_asian_male';C=D+'/'+N+'.png'
def foco(loc,e,sz=.3,hacia=(0,0,1)):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=sz;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(hacia)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(o)
def palo(a,b,r=.018,g=.3):tubo([(*a,r,r),(*b,r*.8,r*.8)],g,n=10,sub=0)
def linterna(m,d):
    m=Vector(m);d=Vector(d).normalized();tubo([(*(m-d*.08),.02,.02),(*(m+d*.07),.02,.02),(*(m+d*.09),.035,.035),(*(m+d*.13),.035,.035)],.35,.3,n=16,sub=0)
def apunta(r,S):          # índice extendido, los otros dedos cerrados
    import figura as F
    n=F._cab(r,'finger2-1.'+S)-F._cab(r,'finger5-1.'+S);w=F._cab(r,'wrist.'+S);t=F._cab(r,'finger3-1.'+S);d=(t-w).normalized();ax=n.normalized();p=ax.cross(d)
    if p.dot(F._cab(r,'finger1-3.'+S,True)-t)<0:p=-p
    sg=1 if ax.cross(d).dot(p)>0 else -1
    for i in(3,4,5):
        for j in(1,2,3):F._gira(r,f'finger{i}-{j}.{S}',Matrix.Rotation(math.radians(75*sg),3,ax).to_quaternion())
ATRAS=180
if N=='salto':           # de perfil, corre en el aire hacia +x; muslo adelantado tapa la cadera
    b,r,P=humano((),'short04',dict(age=.55,muscle=.72,weight=.42,height=.6),AFJ)
    for m in b.data.materials:
        q=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'] if m and m.node_tree else []
        for n in q:
            n.inputs['Roughness'].default_value=.22
            for l in list(n.inputs['Roughness'].links):m.node_tree.links.remove(l)
            n.inputs['Specular IOR Level'].default_value=.9
    pose(r,{'spine05':(16,0,0),'spine03':(8,0,0),'neck01':(-8,0,0),'head':(-8,0,0),'upperleg01.R':(-92,6,0),'lowerleg01.R':(52,0,0),'foot.R':(10,0,0),'upperleg01.L':(48,0,0),'lowerleg01.L':(38,0,0),'foot.L':(35,0,0),
        'upperarm01.L':(-78,38,0),'lowerarm01.L':(-30,0,0),'upperarm01.R':(62,-32,0),'lowerarm01.R':(-50,0,0)})
    r.rotation_euler=(0,0,math.radians(90+12));bpy.context.view_layer.update()
    foco((-1.6,2.2,3.2),260,.5,(0,0,1));foco((2.4,1.8,2.6),150,.4,(0,0,1));foco((.6,-2.5,-1.6),45,.5,(0,0,1));luz((60,0,-60),.15,.05)
    camara((0,-9,-.6),(0,0,1.0),16);saca(C,1100,1100,64,False)
elif N[:3]=='ron':        # ronda, de espaldas y mirando arriba
    k=int(N[3]);ropas=[('male_casualsuit03','short02',AS2,[(.95,.62),(0,.12)]),('male_casualsuit04','short03',AF,[(.95,.30),(0,.38)]),('male_casualsuit05','afro01',AFJ,[(.95,.75),(0,.16)]),('male_casualsuit02','short01',AS2,[(.95,.42),(0,.10)])][k]
    b,r,P=pon(*ropas[:3],None,{**BR,'upperleg01.L':(-6+k*3,6,0),'upperleg01.R':(5-k*2,-7,0),'spine03':(-5,0,0),'neck01':(-10,0,0),'head':(-16,0,0)},(0,0,0),ATRAS+[-22,10,20,-8][k],dict(height=[.5,.42,.56,.5][k],weight=[.55,.5,.42,.62][k]),'shoes02')
    if k in(0,2):    # linterna en alto; en reposo el brazo derecho de espaldas queda a +x
        s='R';T=Vector((.42,.34,1.78));alcanza(r,s,T,(1,0,-1),50);linterna(T+Vector((.0,.05,.06)),(.1,.4,.9) if k==0 else (-.1,.4,.9))
        alcanza(r,'L',(-.34,.16,.95),(-1,-.3,-.2),50)
        if k==2:palo((-.34,.22,.05),(-.35,.2,1.55))
    elif k==1:       # palo al hombro
        alcanza(r,'R',(.33,.20,1.28),(1,0,-1),60);palo((.33,.27,1.05),(.25,-.25,2.0),.02);alcanza(r,'L',(-.36,.05,.86),(-1,-.3,0),25)
    else:            # palo empuñado en alto
        alcanza(r,'R',(.46,.20,1.62),(1,0,-1),60);palo((.50,.24,1.36),(.34,.30,2.35),.02);alcanza(r,'L',(-.30,.24,1.1),(-1,0,-.3),50)
    foco((1.4,3.4,2.9),190,.6,(0,0,1.2));foco((-2.2,2.6,2.6),70,.5,(0,0,1.2));luz((62,0,35),.28,.10)
    camara((0,-9,1.2),(0,0,1.15),17);saca(C,800,1100,56,False)
elif N[:3]=='jub':        # vecinos de Juba de espaldas; 0 y 2 señalan
    k=int(N[3]);R_=[('male_casualsuit02','short04',AF,[(.95,.66),(0,.13)]),('female_casualsuit01','bob02','middleage_african_female',None),('male_casualsuit04','short03',AFJ,[(.95,.22),(0,.45)])][k]
    M=dict(height=[.55,.45,.6][k],weight=[.5,.5,.4][k])
    if k==1:M['gender']=0.
    b,r,P=pon(*R_[:3],None,{**BR,'upperleg01.L':(-5,5,0),'upperleg01.R':(6,-5,0),'spine03':(-6,0,0),'neck01':(-16,0,0),'head':(-26,0,0)},(0,0,0),ATRAS+[-14,6,16][k],M,'shoes04' if k!=1 else 'shoes01')
    if k==1:tinta(P[-1],[(0,.02)])
    if k==0:
        alcanza(r,'R',(.50,.46,2.02),(1,-.3,-.6),0)
        apunta(r,'R')
    elif k==2:alcanza(r,'L',(-.36,.52,2.05),(-1,-.3,-.6),0);apunta(r,'L');alcanza(r,'R',(.34,.02,1.0),(1,-.5,0),30)
    else:alcanza(r,'R',(.14,.30,1.62),(1,0,-.4),20)     # mano de visera
    luz((52,0,-62),3.2,.65);camara((0,-9,1.3),(0,0,1.18),17);saca(C,800,1100,56,False)
elif N[:3]=='mar':        # dos hombres sentados en la bañera, mirando la luz; se cortan por la borda
    k=int(N[3]);b,r,P=pon(['male_casualsuit04','male_casualsuit03'][k],['short02','short01'][k],CAS,None,{**SEN,**BR,'spine05':(10,0,0),'neck01':(0,0,0)},(0,0,0),[75,48][k],dict(height=.5),'shoes03')
    if k==0:alcanza(r,'R',(.55,-.30,.98),(0,-1,-1),40);pose(r,{'head':(8,0,25)})
    else:alcanza(r,'L',(.52,-.05,.98),(0,0,-1),40);alcanza(r,'R',(.15,-.42,.95),(-1,-.5,-1),40);pose(r,{'head':(8,0,20)})
    foco((1.2,-1.8,-.8),150,1.2,(0,0,1.1));luz((60,0,20),.12,.05)
    camara((0,-9,1.3),(0,0,.95),14);saca(C,800,800,56,False)
