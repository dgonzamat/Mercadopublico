from be import *
limpia();hdri('gray_pier',.36,.8);piso();foco((-4,1.5,5),(.3,9,1.6),420,40)
# objeto oblongo de 2,4 m de alto, suspendido a 1 m del agua, con abertura en un extremo
Y=13.5;X=.6
o=bola((X,Y,2.35),1,.55,(3.1,1.45,1.22),.28)
d=caja((X-1.95,Y-1.0,2.25),(.95,1.0,1.55),1,.3,.35,(0,0,-28));emi(d,1.6)
for x in(.5,1.5):bola((X+x,Y-1.34+.12*x,2.75),.2,1,(1,.3,1),.2,3)
punto((X-2.1,Y-2.4,2.0),120,.5);punto((X,Y-.5,.7),60,.8)
def ser(x,y,z,rz,s=1.,_m=[]):
    # como en los dibujos hechos con Hickson: cabeza abovedada sin cuello, hombros caídos, conos por nariz y orejas, brazos largos con pinzas, piernas juntas, piel arrugada
    from mathutils import noise
    if not _m:
        T=lambda S,**k:tubo([(a,b,c,ry,rx) for a,b,c,rx,ry in S],.42,.9,sub=1,**k)   # en vertical, tubo() toma primero el radio en Y
        a=[T([(0,0,.74,.17,.12),(0,0,.85,.195,.14),(0,0,1.0,.20,.15),(0,0,1.15,.215,.155),(0,0,1.25,.205,.15),(0,0,1.32,.165,.135),(0,0,1.38,.135,.13),(0,0,1.47,.13,.135),(0,0,1.56,.125,.13),(0,0,1.63,.10,.105),(0,0,1.68,.055,.06),(0,0,1.70,.01,.01)])]
        for q in(-1,1):
            a.append(T([(q*.075,0,.05,.082,.095),(q*.076,0,.35,.085,.09),(q*.082,0,.6,.092,.105),(q*.09,0,.86,.095,.12)]))
            a.append(bola((q*.082,-.02,.06),1,.4,(.084,.115,.07),.9))
            a.append(tubo([(q*.12,0,1.27,.085,.075),(q*.215,0,1.22,.072,.078),(q*.262,0,1.12,.066,.066),(q*.275,-.005,.98,.06,.06),(q*.28,-.02,.84,.056,.056),(q*.28,-.04,.70,.05,.052),(q*.28,-.05,.62,.052,.05)],.42,.9,sub=1))
            for k,L in((-1,.15),(1,.17)):a.append(tubo([(q*.28+k*.02,-.05,.64,.028,.03),(q*.28+k*.048,-.055,.56,.026,.028),(q*.28+k*.03,-.06,.64-L,.012,.014)],.42,.9,sub=1))
            a.append(T([(q*.05,0,1.52,.02,.02),(q*.06,0,1.53,.02,.02)]));a.append(tubo([(q*.08,0,1.52,.036,.036),(q*.16,0,1.52,.024,.024),(q*.25,0,1.52,.005,.005)],.3,sub=1))
        a.append(tubo([(0,-.09,1.52,.032,.032),(0,-.16,1.52,.022,.022),(0,-.235,1.52,.005,.005)],.3,sub=1))
        bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();vs=[];fs=[]
        for o in a:
            me=o.evaluated_get(dg).to_mesh();n=len(vs);vs+=[tuple(o.matrix_world@v.co) for v in me.vertices];fs+=[tuple(n+k for k in p.vertices) for p in me.polygons]
        for o in a:bpy.data.objects.remove(o)
        me=bpy.data.meshes.new('ser');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('ser',me);bpy.context.scene.collection.objects.link(o)
        m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=.007;m=o.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=8
        bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
        N=[v.normal.copy() for v in me.vertices]
        for v,n in zip(me.vertices,N):
            c=v.co;f=noise.noise(c*5);h=abs(n.z)<.8 and c.z<1.42
            if h:v.co=c+n*(-.0085*max(0,math.sin(c.z*150+5*f+3*math.sin(c.x*7)))**3)
            if n.y<-.4 and abs(c.x)<.055 and abs(c.z-1.435)<.007:v.co=c-n*.03    # boca en ranura
        for f in me.polygons:f.use_smooth=True
        me.materials.append(mat(.24,.8));_m.append(me)
    e=bpy.data.objects.new('s',_m[0]);bpy.context.scene.collection.objects.link(e)
    e.location=(x,y,z);e.rotation_euler=(0,0,math.radians(rz));e.scale=(s,)*3
ser(-1.0,8.3,.34,14,1.05);ser(.10,6.9,.25,2,1.05);ser(1.15,8.1,.34,-14,1.05)
foco((-1.2,2.5,3.2),(.1,8,1.2),260,45)
MI={**SEN,'neck01':(-6,0,0),'head':(-10,0,0),'upperarm01.L':(-30,24,0),'upperarm01.R':(-34,-24,0),'lowerarm01.L':(-34,0,-14),'lowerarm01.R':(-40,0,14)}
def pescador(x,y,rz,ropa,pelo,g,ed,pz,hz):
    b,r,P=pon(ropa,pelo,CAS if ed>.55 else 'young_caucasian_male',g,pz,(x,y,.0),rz,dict(age=ed),hz=hz);return r
SUSTO={'upperleg01.L':(-14,8,0),'lowerleg01.L':(16,0,0),'upperleg01.R':(16,-8,0),'lowerleg01.R':(12,0,0),'spine05':(-8,0,0),'upperarm01.L':(-34,18,0),'lowerarm01.L':(-66,0,-20),'upperarm01.R':(-20,-26,0),'lowerarm01.R':(-60,0,20),'neck01':(4,0,0)}
r1=pescador(-1.95,6.1,150,'male_worksuit01','short01',[(1.0,.5),(0,.2)],.68,SUSTO,0);r2=pescador(2.1,5.9,212,'male_casualsuit03','short04',[(1.0,.75),(0,.16)],.5,SUSTO,0)
# cañas caídas y cubo
tubo([(1.55,4.6,.05,.016,.016),(.9,5.6,.06,.012,.012),(.0,6.6,.07,.006,.006)],.75,n=8)
modelo('wooden_bucket_01',(1.35,5.6,0),20,1)
cam(1.7,48,-1);rend('pascagoula')
