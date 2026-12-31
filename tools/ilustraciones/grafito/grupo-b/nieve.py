"""Nieve con huellas en relieve de verdad."""
from mios import *
def nieve(pisadas,x0=-8,x1=8,y0=-6,y1=14,paso=.02,base=None,g=.80,sem=1,rug=.004):
    """pisadas: [(x,y,rumbo°,largo,tipo,lado,prof)] tipo: yeti3 (3 dedos y pulgar ancho), yeti5, pata, bota, liebre."""
    xs=np.arange(x0,x1,paso);ys=np.arange(y0,y1,paso);X,Y=np.meshgrid(xs,ys);r=np.random.default_rng(sem);S=lambda s,a:a*(lambda n:n/n.std())(nd.gaussian_filter(r.standard_normal(X.shape),s/paso))
    Z=S(1.6,.07)+S(.35,.012)+S(.05,.0025)+S(.015,rug*.3)
    if base is not None:Z+=base(X,Y)
    Z=np.asarray(Z)
    for px,py,ru,la,ti,la_,pr in pisadas:
        m=la*1.5;I=(abs(X-px)<m)&(abs(Y-py)<m);yy,xx=np.nonzero(I)
        if not len(yy):continue
        a0,a1,b0,b1=yy.min(),yy.max()+1,xx.min(),xx.max()+1;a=math.radians(ru);dx=X[a0:a1,b0:b1]-px;dy=Y[a0:a1,b0:b1]-py;u=(dx*math.cos(a)-dy*math.sin(a))/la*la_;v=(dx*math.sin(a)+dy*math.cos(a))/la   # v hacia adelante, u hacia el lado interno
        E=lambda cu,cv,ru_,rv,an=0:(lambda c,s:1-np.hypot(((u-cu)*c-(v-cv)*s)/ru_,((u-cu)*s+(v-cv)*c)/rv))(math.cos(math.radians(an)),math.sin(math.radians(an)))
        if ti=='yeti3':P=[E(0,-.20,.27,.30),E(.02,.08,.31,.27),E(.33,.17,.13,.18,28),E(-.20,.40,.085,.12,-10),E(-.02,.43,.085,.13,0),E(.13,.40,.075,.11,8)]
        elif ti=='yeti5':P=[E(0,-.27,.21,.23),E(.0,.05,.25,.26),E(.27,.20,.09,.15,26),E(-.21,.33,.05,.075,-14),E(-.11,.40,.055,.085,-6),E(.0,.43,.055,.09),E(.10,.41,.05,.08,6)]
        elif ti=='pie':P=[E(.02,-.34,.13,.15),E(-.04,-.10,.115,.22),E(.0,.12,.17,.17),E(.13,.36,.062,.085,6),E(.03,.375,.042,.062),E(-.05,.35,.038,.056,-6),E(-.115,.31,.035,.05,-12),E(-.165,.255,.032,.046,-18)]
        elif ti=='bota':P=[E(0,-.32,.14,.18),E(0,.15,.18,.34)]
        elif ti=='pata':P=[E(0,-.15,.28,.24),E(-.28,.18,.13,.18),E(-.10,.35,.13,.19),E(.10,.35,.13,.19),E(.28,.18,.13,.18)]
        elif ti=='liebre':P=[E(-.25,.30,.12,.30),E(.25,.30,.12,.30),E(-.02,-.20,.09,.12),E(.03,-.52,.09,.12)]
        else:P=[E(0,0,.38,.46)]
        k=np.max([np.clip(q*2.6,0,1) for q in P],0);k=k*k*(3-2*k);b=np.max([np.clip(1-abs(q+.12)/.16,0,1) for q in P],0)*(k<.02);n=nd.gaussian_filter(r.standard_normal(k.shape),1.5)
        Z[a0:a1,b0:b1]+=-pr*k+pr*.16*b*(1+n)
    ny,nx=X.shape;me=bpy.data.meshes.new('n');V=np.stack([X,Y,Z],-1).reshape(-1,3).astype(np.float32);i=np.arange((ny-1)*(nx-1)).reshape(ny-1,nx-1);ii=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None]).ravel();F=np.stack([ii,ii+1,ii+nx+1,ii+nx],1)
    me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4));me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.update()
    o=bpy.data.objects.new('n',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(g,.8));return o,lambda x,y:float(Z[min(ny-1,max(0,int((y-y0)/paso))),min(nx-1,max(0,int((x-x0)/paso)))])
def camino(f,t0,t1,zancada,ancho,largo,tipo,prof,sem=0):
    """Hilera de pisadas a lo largo de f(t)->(x,y)."""
    r=np.random.default_rng(sem);T=np.linspace(t0,t1,4000);P=np.array([f(t) for t in T]);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];O=[];k=0;q=0.
    while q<s[-1]:
        i=np.searchsorted(s,q);d=P[min(i+20,len(P)-1)]-P[max(i-20,0)];d/=np.hypot(*d);l=1 if k%2 else -1;ru=math.degrees(math.atan2(d[0],d[1]));p=P[i]+np.array([d[1],-d[0]])*ancho/2*l;O.append((p[0]+r.normal(0,.012),p[1],ru+l*5+r.normal(0,3),largo*r.uniform(.96,1.04),tipo,-l,prof*r.uniform(.85,1.1)));k+=1;q+=zancada*r.uniform(.93,1.07)
    return O
def piolet(loc,az=0,incl=8):
    """Piolet de mango de madera de los años cincuenta, clavado."""
    O=[tubo([(0,0,0,.014,.019),(0,0,.82,.014,.019)],.30,.5,12,1),tubo([(-.17,0,.77,.004,.012),(-.10,0,.815,.007,.014),(0,0,.835,.014,.016),(.09,0,.83,.030,.007),(.13,0,.822,.040,.003)],.16,.3,12,1)]
    e=bpy.data.objects.new('p',None);bpy.context.scene.collection.objects.link(e)
    for o in O:o.parent=e
    e.location=loc;e.rotation_euler=(math.radians(incl),math.radians(4),math.radians(az));return e
