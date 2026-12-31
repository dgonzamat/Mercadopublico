from nieve import *
limpia();Q=float(sys.argv[1])
def gr(X,Y):return .05*((X/3)**2)*.6+.45*np.clip((Y-6)/5,0,1)**1.5
f=lambda t:(.25*math.sin(t*.55)+.10*t-.25,t)
P=camino(f,-2.4,11,.40,.17,.27,'yeti5',.07,1)
P+=camino(lambda t:(1.35+.05*t,t),-2.2,3.2,.62,.24,.30,'bota',.05,3)
o,z=nieve(P,-9,9,-3.2,12.5,.016,gr)
def tienda(x,y,rz,ab=0):
    L,W,H_=2.1,1.5,1.25;vs=[];n=10;h=6
    for i in range(n+1):
        for s in range(-h,h+1):
            t=i/n;q=abs(s)/h;ca=.05*math.sin(math.pi*t)*(1-q);vs.append((W/2*s/h*(1-.10*math.sin(math.pi*q)),-L/2+L*t,(H_-ca)*(1-q)))
    k=2*h+1;fs=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(n) for j in range(2*h)]
    me=bpy.data.meshes.new('t');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('t',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(.30,.9))
    for g in me.polygons:g.use_smooth=True
    ruido(o,.05,.35);O=[o]
    for yy,g in((-L/2+.02,.05 if ab else .24),(L/2-.02,.24)):
        me=bpy.data.meshes.new('p');me.from_pydata([(-W/2,yy,0),(W/2,yy,0),(0,yy,H_)],[],[(0,1,2)]);q=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(q);me.materials.append(mat(g,.9));O.append(q)
        for s in(-1,1):
            O.append(tubo([(0,yy*1.0,H_,.012,.012),(s*.02,yy+(-1.0 if yy<0 else 1.0),0,.008,.008)],.1,n=6,sub=0))
        O.append(tubo([(0,yy,0,.02,.02),(0,yy,H_+.08,.02,.02)],.15,n=8,sub=0))
    if ab:
        for s in(-1,1):O.append(tubo([(0,-L/2-.01,H_-.03,.02,.02),(s*W*.36,-L/2-.10,.5,.05,.02),(s*W*.42,-L/2-.06,.05,.10,.02)],.33,n=10,sub=1))
    e=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(e)
    for q in O:q.parent=e
    e.location=(x,y,z(x,y)-.03);e.rotation_euler=(0,0,math.radians(rz))
tienda(-1.75,2.9,14);tienda(2.15,3.5,-12,1)
b,r,_=pon('male_casualsuit02','short03','middleage_caucasian_male',[(.90,.10),(0,.06)],CUCLI,(1.05,2.0,z(1.05,2.0)),-62,None,'shoes02',-.45)
luz((74,0,-70),2.6,.42);camara((0,-3.4,1.75),(.1,2.0,.48),50);w=int(1920*Q);saca('/tmp/w/r_arun.png',w,int(w*.68),int(30*Q)+10)
fondo('/tmp/w/r_arun.png','/tmp/w/b/mak0.jpg','/tmp/w/g_arun.png',int(w*.68*.34),int(w*.36),.0,1,.25,.98,.85)
