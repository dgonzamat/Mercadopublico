from fot import *;from figura import *
limpia();A=lee('tac',1200,830);T=150;y=np.mgrid[0:830,0:1200][0];sk=nd.gaussian_filter(((nd.gaussian_filter(A,2)>.60)&(y<300)).astype(float),2);A=np.concatenate([np.tile(A[3:4],(T,1)),A])[:900];sk=np.concatenate([np.ones((T,1200)),sk])[:900];cam(1.6,50,(498+T)/900,1200,900);luz((55,0,200),.10,.07);suelo_s()
for x,y,g,t in((-.6,17,.25,'sedan'),(3.0,14.5,.3,'familiar'),(3.4,24,.15,'sedan')):
    a=auto((x,y,0),180,g,t,1980)
    for s in(-1,1):o=caja((x+s*.66,y-2.34,.70),(.26,.04,.14),1,.2);emite(o,5)
for x,y,rz,ro,pe,pi,z,m in((.75,9.0,186,'male_casualsuit03','short02',CAS,[(1,.10),(0,.05)],{}),(-2.0,11.5,165,'female_casualsuit01','bob01','middleage_caucasian_female',[(1,.55),(0,.12)],dict(gender=0.)),(4.9,10.6,196,'male_elegantsuit01','short01',CAS,[(0,.06)],{})):
    pon(ro,pe,pi,z,{**MIRA,'neck01':(-14,0,0),'head':(-20,0,0)} if 0 else {**MIRA,'neck01':(-14,0,0),'head':(-22,0,0)},(x,y,0),rz,m)
foco((1,8,6),50,2.5)
from mathutils import Matrix
C=(-10,112,46);M=Matrix.Translation(C)@Matrix.Rotation(math.radians(-38),4,'X')@Matrix.Rotation(math.radians(-7),4,'Y');LU=[]
for s in(-1,1):                             # bumerán: el vértice hacia quien mira y los brazos hacia atrás
    vs=[(0,-7,0),(s*22,7.5,0),(s*22,10.5,0),(0,-1.5,0)];me=bpy.data.meshes.new('v');me.from_pydata([(*v[:2],z) for z in(-.5,.5) for v in vs],[],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6)]);o=bpy.data.objects.new('v',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.02,.9));o.matrix_world=M
    for k in range(7):
        if s<0 and k==0:continue
        t=k/6.3;LU.append(M@Vector((s*21*t,-5+14*t,-.8)))
y=np.mgrid[0:900,0:1200][0]
A=(A**1.3*.30)*(1-sk)+sk*(.17+.10*y/420)
def fr(R_,a):
    for v in LU:R_=halo(R_,*P(*v),15,.8,.26)
    for x,yy,k in((-.6,17,0),(3.0,14.5,0),(3.4,24,0)):
        for s in(-1,1):p=P(x+s*.66,yy-2.35,.70);R_=halo(R_,*p,300/yy,.6,.15)
    return R_
junta('hudson',A,fr)
