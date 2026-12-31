from gen import *;import random
Q=float(sys.argv[1]);R=random.Random(11);B='/tmp/w/b/angel21.jpg'
# fondo: cielo y columna del Ángel recortados de la foto (sin torres, vallas ni adornos actuales)
from PIL import ImageDraw,ImageFilter
def fondo_calle(w,h,hz):
    im=Image.open('/tmp/w/b/angel23.jpg').convert('L');m=Image.new('L',im.size,0);ImageDraw.Draw(m).polygon([(465,473),(488,476),(488,466),(500,466),(507,484),(522,481),(562,473),(554,494),(543,506),(552,552),(546,562),(553,574),(573,602),(572,632),(553,655),(560,790),(569,850),(566,942),(584,995),(616,1018),(634,1040),(622,1058),(636,1120),(668,1140),(700,1150),(700,1192),(355,1192),(360,1145),(385,1138),(376,1110),(385,1072),(410,1085),(412,1125),(440,1118),(455,1050),(447,1030),(464,1005),(462,955),(476,955),(480,985),(502,960),(499,935),(512,925),(508,850),(510,655),(487,632),(487,592),(506,588),(508,565),(516,556),(508,515),(480,494)],fill=255)
    e=(hz*.93)/(1192-466);q=lambda a:a.crop((340,440,720,1192)).resize((int(380*e),int(752*e)),Image.LANCZOS);A=np.asarray(q(im),float)/255;M=np.asarray(q(m.filter(ImageFilter.GaussianBlur(.8))),float)/255;H,W=A.shape
    c=np.asarray(im.crop((570,360,960,900)).resize((w,h),Image.LANCZOS),float)/255;c=nd.gaussian_filter(c,w/300);G=.62+.34*(c-c.min())/(np.ptp(c));x0=int(w*.5-W*.5);y0=hz-H;a=max(0,-y0)
    G[y0+a:hz,x0:x0+W]=G[y0+a:hz,x0:x0+W]*(1-M[a:])+np.clip(A[a:]*1.05,0,1)*M[a:];G[hz:]=.5;return G
limpia();as_=dict(asian=.45,caucasian=.55,african=.0);M='middleage_caucasian_male';Fm='middleage_caucasian_female'
UP={**BR,'neck01':(-14,0,0),'head':(-24,0,0),'spine03':(-6,0,0)}
S={'a':{**UP,'upperarm01.R':(-150,-14,0),'lowerarm01.R':(-8,0,0)},'b':{**UP,'upperarm01.L':(-135,10,0),'lowerarm01.L':(-6,0,0)},'c':UP,'d':{**UP,'upperarm01.L':(12,30,0),'lowerarm01.L':(-40,85,0),'upperarm01.R':(12,-30,0),'lowerarm01.R':(-40,-85,0)}}
T=[('male_casualsuit02','short02',M,[(.92,.75),(0,.10)],'a',.45,1),('male_elegantsuit01','short02',M,[(0,.10)],'c',.6,1),('female_elegantsuit01','bob02',Fm,None,'c',.5,0),('male_casualsuit04','short01',M,[(.95,.8),(0,.16)],'b',.35,1),('male_elegantsuit01','short04',M,[(0,.35)],'d',.75,1),('male_casualsuit02','short03',M,[(.92,.2),(0,.4)],'c',.35,1),('female_elegantsuit01','ponytail01',Fm,None,'b',.35,0)]
G_=[]
for k,(ro,pe,pi,zo,po,ed,ge) in enumerate(T):
    a=set(bpy.data.objects);b,r,P=persona(ro,pe,pi,zo or [(0,(.3,.6)[k%2])],S[po],(0,0,0),0,dict(age=ed,gender=float(ge),**as_));N=[o for o in bpy.data.objects if o not in a];G_.append(quieto(N))
    for o in N:bpy.data.objects.remove(o)
# granadero: uniforme oscuro, casco y tolete
a=set(bpy.data.objects);b,r,P=persona('male_worksuit01',None,M,[(0,.05)],{**S['c'],'upperarm01.R':(-6,-30,0),'lowerarm01.L':(-14,0,0)},(0,0,0),0,dict(age=.5,**as_));h=en(r,'head');e=torno([(0,.135),(.06,.125),(.105,.08),(.125,.02),(.13,-.02),(.15,-.035),(.147,-.04),(.12,-.02)],(0,0,0),.10,rug=.35);e.location=(h.x,h.y+.02,h.z-.075);e.rotation_euler=(math.radians(-34),0,0);p=en(r,'wrist.R');tubo([(p.x,p.y-.02,p.z+.12,.016,.016),(p.x,p.y-.05,p.z-.50,.016,.016)],.03,n=8,sub=0);bpy.context.view_layer.update()
N=[o for o in bpy.data.objects if o not in a];GR=quieto(N)
for o in N:bpy.data.objects.remove(o)
# primera fila de granaderos dentro del gentío; todos miran arriba, hacia la cámara o a un lado
P_=[]
def libre(x,y,d=.52):return all((x-a)**2+(y-b)**2>d*d for a,b in P_)
for x,y,rz in((-1.55,2.5,24),(.95,2.35,-30)):copia(GR,(x,y,0),rz,1.03);P_.append((x,y))
F1=[(-.45,2.15,10,0),(.25,2.7,-14,4),(1.75,2.7,-24,3),(-2.35,3.0,30,6),(-1.0,3.1,8,1),(2.6,3.2,-34,0)]
for x,y,rz,k in F1:copia(G_[k],(x,y,0),rz,R.uniform(.95,1.03));P_.append((x,y))
n=0
for _ in range(9000):
    y=3.2+24*R.random()**1.5;x=R.uniform(-1,1)*(1.6+.62*y)
    if libre(x,y,.50+.01*y):
        P_.append((x,y));copia(GR if R.random()<.07 else R.choice(G_),(x,y,0),R.gauss(0,38)+(180 if R.random()<.12 else 0),R.uniform(.92,1.05));n+=1
    if n>330:break
for x,y,rz in((-3.7,8.5,18),(3.9,9.5,-160)):auto((x,y,0),rz,.45,'sedan',1962)
selva(-46,-8.5,30,10.5,260,2,.10,14,1.1,0);selva(8.5,46,30,10.5,260,4,.10,14,1.1,0)
caja((0,30,-.05),(80,70,.1),.4)
luz((52,0,-36),3.0,.8);camara((0,-1.6,2.55),(0,6,1.95),50);w,h=fin('mexico',Q,.72)
im2=Image.open('/tmp/w/r_mexico.png').convert('RGBA');a=np.asarray(im2,float)/255;hz=int(np.argmax(a[:,int(w*.44):int(w*.56),3].mean(1)>.5)+h*.02)
G=fondo_calle(w,h,hz);G=G*(1-a[...,3])+(a[...,:3]@[.3,.59,.11])*a[...,3];Image.fromarray((G.clip(0,1)*255).astype('uint8')).save('/tmp/w/g_mexico.png')
