from be import *
limpia();hdri('narrow_moonlit_road',.10,.25);piso()
# dos seres cónicos, el doble de altos que un hombre, bajo sábanas translúcidas, con un foco en el abdomen
def cono(x,y,rz,sd):
    import random;random.seed(sd);n=96;m=26;vs=[];fs=[];ph=[random.uniform(0,6.28) for _ in range(5)]
    for i in range(m):
        t=i/(m-1);z=3.5*(1-t);R=.10+.95*t**.85;R=R if t>.05 else .02+R*t/.05*.9
        for k in range(n):
            a=2*math.pi*k/n;p=sum(math.sin(a*f+ph[j])*w for j,(f,w) in enumerate(((5,.4),(9,.32),(13,.24),(3,.2))));r=R*(1+.11*t**1.3*p);vs.append((r*math.cos(a),r*math.sin(a)*.85,z))
    for i in range(m-1):
        for k in range(n):fs.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    fs.append(tuple(range(n)));me=bpy.data.meshes.new('s');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('s',me);bpy.context.scene.collection.objects.link(o)
    for f in me.polygons:f.use_smooth=True
    q=mat(.72,.8);b=next(k for k in q.node_tree.nodes if k.type=='BSDF_PRINCIPLED');b.inputs['Transmission Weight'].default_value=.0;b.inputs['Subsurface Weight'].default_value=.5;me.materials.append(q);o.location=(x,y,0);o.rotation_euler=(0,0,rz)
    emi(bola((x,y-.62,1.75),.13,1),12);punto((x,y-1.0,1.75),90,.12);foco((x,y-.8,1.75),(x+1.5,y-9,0),500,40)
cono(-3.5,11.5,.3,1);cono(-1.55,12.6,1.2,2)
# tres bultos de forma humana ante los faros
S={**BR}
for x,y,rz,pz in((.55,9.3,120,CAMINA),(2.0,8.7,100,BR),(4.9,10.6,70,BR)):
    b,r,P=pon('male_worksuit01','short01',CAS,[(0,.02)],pz,(x,y,0),rz)
    for o in(b,*P):
        o.data.materials.clear();o.data.materials.append(mat(.015,.9))
        for f in o.data.polygons:f.material_index=0
cam(2.6,50,-3);rend('santo',ms=32)
