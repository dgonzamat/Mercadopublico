"""Ayudas para escenas con varias personas (grupo B)."""
from mios import *
def persona(ropa,pelo,piel,zonas,pz,loc,rz,macro=None,zapato='shoes03',gorro=None,tz=None):
    r_=(ropa,)+((zapato,) if zapato else ())+((gorro,) if gorro else ())
    b,r,P=humano(r_,pelo,{**dict(age=.6),**(macro or{})},piel)
    if zonas:tinta(P[0],zonas)
    if zapato:tinta(P[1],[(0,.03)])
    if gorro:tinta(P[1+bool(zapato)],[(0,tz or .2)])
    pose(r,pz);r.rotation_euler=(0,0,math.radians(rz));r.location=loc;bpy.context.view_layer.update();return b,r,P
def en(r,h,punta=1):b=r.pose.bones[h];return r.matrix_world@(b.tail if punta else b.head)
def quieto(objs):
    """Congela personas en mallas para repetirlas con copias enlazadas."""
    dg=bpy.context.evaluated_depsgraph_get();O=[]
    for o in objs:
        if o.type!='MESH':continue
        e=o.evaluated_get(dg);m=bpy.data.meshes.new_from_object(e);m.transform(o.matrix_world);O.append(m)
    return O
def copia(M,loc,rz,s=1):
    e=bpy.data.objects.new('e',None);C=bpy.context.scene.collection;C.objects.link(e)
    for m in M:o=bpy.data.objects.new('c',m);C.objects.link(o);o.parent=e
    e.location=loc;e.rotation_euler=(0,0,math.radians(rz));e.scale=(s,)*3;return e
def gorra(r,g=.03,visera=1,rz=0):
    """Gorra de plato de policía sobre la cabeza."""
    p=en(r,'head');q=en(r,'eye.L',0);d=0
    e=bpy.data.objects.new('g',None);bpy.context.scene.collection.objects.link(e)
    O=[torno([(0,.075),(.10,.072),(.142,.055),(.135,.035),(.105,.0),(.102,-.035),(0,-.035)],(0,0,0),g,rug=.8),torno([(.108,.004),(.108,-.03)],(0,0,0),.10)]
    v=tubo([(0,-.09,-.030,.085,.004),(0,-.13,-.042,.075,.004),(0,-.165,-.055,.035,.003)],.02,.2,sub=1);O.append(v)
    for o in O:o.parent=e
    e.rotation_euler=(math.radians(-6),0,math.radians(rz));return e
def fin(n,Q,rel=.68,mu=40):w=int(1920*Q);saca(f'/tmp/w/r_{n}.png',w,int(w*rel),int(mu*Q)+10);return w,int(w*rel)
def arbustos(P,H=2,g=.09,sem=3):
    import random;R=random.Random(sem)
    for x,y,h in P:
        for _ in range(7):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=h*R.uniform(.25,.42),location=(x+R.uniform(-.5,.5)*h,y+R.uniform(-.3,.3)*h,h*R.uniform(.15,.55)));o=bpy.context.object;ruido(o,h*.35,h*.10);ruido(o,h*.18,h*.035);o.data.materials.append(mat(R.uniform(g*.6,g*2),1))
def mochila(r,g=.4,rz=0,esc=1.,rollo=0):
    """Mochila de lona con solapa y rollo, ajustada a la espalda (mira a -y si rz=0)."""
    h=en(r,'spine02',0);e=bpy.data.objects.new('m',None);bpy.context.scene.collection.objects.link(e)
    a=tubo([(0,.02,-.26,.10,.06),(0,.03,-.24,.17,.10),(0,.03,-.05,.185,.12),(0,.02,.14,.16,.10),(0,.0,.20,.09,.06)],g,.9);b=tubo([(0,.0,.225,.05,.05),(0,.05,.20,.15,.09),(0,.11,.10,.14,.04),(0,.13,.0,.10,.015)],g*.8,.9);c=tubo([(-.2,.05,-.30,.06,.06),(.2,.05,-.30,.06,.06)],g*1.15,.9,sub=1)
    for o in(a,b,c):o.parent=e
    d=math.radians(rz);e.rotation_euler=(math.radians(-12),0,d);e.location=(h.x-math.sin(d)*.17,h.y+math.cos(d)*.17,h.z-.06);e.scale=(esc,)*3;return e
def selva(x0,x1,y,alto,n=700,sem=2,g=.07,fondo_=25,esc=1.,troncos=1):
    """Pared de selva: copas de hojas finas repetidas, de la orilla hacia atrás."""
    import random;R=random.Random(sem);M=[];S=bpy.context.scene.collection
    for k in range(6):
        me=[];a=set(bpy.data.objects)
        for _ in range(9):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=R.uniform(.5,1.),location=(R.uniform(-1,1),R.uniform(-.6,.6),R.uniform(-.6,.7)));o=bpy.context.object;ruido(o,.55,.28);ruido(o,.28,.07);o.data.materials.append(mat(R.uniform(g*.5,g*1.9),1))
        c=bpy.data.collections.new('s')
        for o in set(bpy.data.objects)-a:
            for u in list(o.users_collection):u.objects.unlink(o)
            c.objects.link(o)
        M.append(c)
    perf=lambda x:alto*(.72+.16*math.sin(x*.11+sem)+.12*math.sin(x*.29+1)+.08*math.sin(x*.7))
    for _ in range(n):
        x=R.uniform(x0,x1);p=R.random();yy=y+p*fondo_;z=perf(x)*R.uniform(.02,1)*(.45+.55*p);s=R.uniform(1.2,2.4)*esc
        e=bpy.data.objects.new('i',None);e.instance_type='COLLECTION';e.instance_collection=R.choice(M);e.scale=(s,s,s*R.uniform(.7,1.));e.location=(x,yy,z);e.rotation_euler=(0,0,R.random()*6.28);S.objects.link(e)
    for _ in range(int(n/9)*troncos):
        x=R.uniform(x0,x1);h=perf(x)*R.uniform(.4,.85);w=R.uniform(-1.5,1.5);tubo([(x,y+3,-1,.22,.22),(x+w*.4,y+3,h*.5,.16,.16),(x+w,y+3,h,.08,.08)],.22,n=6,sub=0)
    caja(((x0+x1)/2,y+fondo_+1,alto*.25),(x1-x0,.5,alto*.5),.02)
def cieloliso(n,h,w,S):
    im=Image.open(f'/tmp/w/r_{n}.png').convert('RGBA');a=np.asarray(im,float)/255;y=np.mgrid[0:h,0:w][0]/h;g=S(y)*(1-a[...,3])+(a[...,:3]@[.3,.59,.11])*a[...,3];Image.fromarray((g.clip(0,1)*255).astype('uint8')).save(f'/tmp/w/g_{n}.png')
