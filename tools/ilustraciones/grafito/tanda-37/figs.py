from h import *
# figuras sueltas, de espaldas; cada una a PNG transparente
W=sys.argv[1]
def una(n,ropa,pelo,zonas,pz,rz,w=500,h=1000,macro=None,obj=None,piel=CAS,ojo=(0,-7,1.5),mira_=(0,0,.95),fov=18,sol=(50,10,40),e=2.5,c=.6):
    limpia();b,r,P=pon(ropa,pelo,piel,zonas,pz,(0,0,0),rz,macro)
    if obj:obj(b,r,P)
    atrapa(20,0);luz(sol,e,c);camara(ojo,mira_,fov);saca(n,w,h,40,False)
OSC=[(1.0,.16),(0,.10)];CLA=[(1.0,.7),(0,.25)]
if W=='camara':   # hombre de espaldas levanta una camara de los 50
    def o(b,r,P):
        for l,s in(('L',1),('R',-1)):alcanza(r,l,(s*-.085,.30,1.60),(s*-1,.3,-1),45)
        caja((0,.32,1.62),(.15,.07,.10),.06,.4,.01);tubo([(0,.35,1.62,.035,.035),(0,.43,1.62,.035,.035)],.1,n=16,sub=0)
    una('f_camara.png','male_casualsuit04','short02',[(1.0,.80),(0,.30)],{**BR,'head':(-10,0,0)},180,obj=o)
if W=='mochila':
    def o(b,r,P):
        q=caja((0,-.25,1.28),(.30,.18,.44),.30,.9,.07);caja((0,-.34,1.18),(.20,.06,.18),.24,.9,.03);tubo([(-.17,-.25,1.52,.05,.05),(.17,-.25,1.52,.05,.05)],.45,n=16,sub=1)
        alcanza(r,'L',(-.16,.34,1.12),(-1,.2,-1),20);caja((-.05,.36,1.14),(.16,.22,.02),.85,.8,.003,(25,0,0))
    una('f_mochila.png','male_worksuit01','short03',[(1.0,.36),(0,.22)],{**BR},176,obj=o)
if W=='grupo':
    for i,(ro,pe,z,rz,pz) in enumerate((('male_casualsuit05','short01',[(0,.12)],172,BR),('male_casualsuit02','short04',[(.95,.78),(0,.2)],196,CADERA),('male_casualsuit04','short02',[(1.0,.5),(0,.15)],160,{**BR,'upperarm01.R':(-95,-20,0)}),('male_casualsuit06','short03',[(.9,.85),(0,.3)],188,CAMINA),('male_elegantsuit01','short01',[(0,.10)],205,MIRA))):una(f'f_g{i}.png',ro,pe,z,pz,rz)
if W=='video':
    def o(b,r,P):
        alcanza(r,'R',(.10,.30,1.58),(1,.2,-1),45);caja((.10,.36,1.62),(.09,.26,.12),.07,.4,.02);tubo([(.10,.48,1.62,.045,.045),(.10,.56,1.62,.05,.05)],.1,n=16,sub=0)
    una('f_video.png','male_casualsuit03','short01',[(.9,.24),(0,.12)],BR,178,obj=o)
if W=='mayor':una('f_mayor.png','male_worksuit01','short04',[(0,.45)],{**BR,'head':(6,0,0),'spine03':(6,0,0)},165,macro=dict(age=.95,weight=.7))

if W=='cria':
    limpia();b,r=simio(.05,9000,.05,.1,dict(height=.7,proportions=.2));pose(r,{'upperarm01.L':(-22,34,0),'upperarm01.R':(-10,-36,0),'upperleg01.L':(-16,16,0),'upperleg01.R':(10,-18,0),'lowerleg01.R':(16,0,0),'spine05':(16,0,0),'spine03':(16,0,0),'neck01':(8,0,0)})
    for l in 'LR':r.pose.bones['lowerarm01.'+l].scale=(1,1.25,1);r.pose.bones['upperarm01.'+l].scale=(1,1.15,1)
    r.rotation_euler=(0,0,math.radians(35));luz((50,10,40),2.5,.6);camara((0,-7,1.2),(0,0,.95),18);saca('f_cria.png',400,800,24,False)
