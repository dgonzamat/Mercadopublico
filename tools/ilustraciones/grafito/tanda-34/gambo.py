from base import *
limpia();random=__import__('random');random.seed(3);atrapa(120)
# animal de 4,75 m: cabeza 1,27 (hocico 0,46), cuerpo 1,95, cola 1,5 sin palas; cabeza a la izquierda
e=bpy.data.objects.new('bicho',None);bpy.context.scene.collection.objects.link(e);N0=set(bpy.data.objects)
S=[(0,.05,.028,.026),(.03,.055,.042,.036),(.20,.066,.052,.046),(.40,.082,.068,.060),(.47,.11,.10,.085),(.56,.17,.155,.155),(.72,.215,.20,.205),(.95,.225,.215,.22),(1.15,.222,.208,.212),(1.27,.222,.208,.212),(1.45,.24,.24,.24),(1.8,.275,.30,.275),(2.25,.29,.33,.29),(2.7,.27,.30,.27),(3.05,.22,.235,.22),(3.25,.175,.185,.175),(3.6,.13,.13,.13),(4.0,.088,.085,.085),(4.4,.05,.046,.046),(4.68,.022,.018,.018),(4.75,.012,.006,.006)]
o=tubo([(x,.10*math.sin(max(0,x-3.1)*1.3),z,a,b) for x,z,a,b in S],.12,.42,48,2);ruido(o,.012,.05);ruido(o,.02,.35)
m=o.data.materials[0];nt=m.node_tree;B=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
k=nt.nodes.new('ShaderNodeTexCoord');sx=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(k.outputs['Object'],sx.inputs[0])
ns=nt.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=7;ns.inputs['Detail'].default_value=9
ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';nt.links.new(ns.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=.05;nt.links.new(sx.outputs['Z'],ad.inputs[2])
r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.185;r.color_ramp.elements[1].position=.215;r.color_ramp.elements[0].color=(.50,)*3+(1,);r.color_ramp.elements[1].color=(.15,)*3+(1,)

def clampx(a,b,k):
    q=nt.nodes.new('ShaderNodeMapRange');nt.links.new(sx.outputs['X'],q.inputs['Value']);q.inputs['From Min'].default_value=a;q.inputs['From Max'].default_value=b;q.inputs['To Min'].default_value=0;q.inputs['To Max'].default_value=k;return q.outputs[0]
s1=nt.nodes.new('ShaderNodeMath');nt.links.new(ad.outputs[0],s1.inputs[0]);nt.links.new(clampx(2.8,4.1,.22),s1.inputs[1]);s2=nt.nodes.new('ShaderNodeMath');nt.links.new(s1.outputs[0],s2.inputs[0]);nt.links.new(clampx(.75,.42,.13),s2.inputs[1]);nt.links.new(s2.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],B.inputs['Base Color'])
# boca cerrada, ojo, dos aberturas en la punta
for s in(-1,1):
    tubo([(.01,s*.030,.045,.004,.004),(.20,s*.050,.060,.005,.005),(.40,s*.066,.075,.005,.005),(.52,s*.128,.10,.006,.006),(.62,s*.178,.135,.004,.004)],.01,n=6,sub=1)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.020,location=(.70,s*.192,.235));q=bpy.context.object;q.data.materials.append(mat(.01,.08));q.scale=(1.3,.7,.9)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.009,location=(.022,s*.013,.075));q=bpy.context.object;q.data.materials.append(mat(.01));q.scale=(1.6,.8,.6)
# aletas ovaladas de 46 cm, macizas
def aleta(x,s,z,a,L=.46,g=.12,w=.095):
    d=Vector((math.sin(a)*.55+.25,s*1.0,0)).normalized();p=Vector((x,s*.20,z));R=[]
    for t,k_ in((0,.55),(.12,.72),(.35,1.0),(.62,1.05),(.85,.80),(.96,.48),(1,.15)):
        q=p+d*(L*t);zz=max(.022,z*(1-t*1.7));R.append((q.x,q.y,zz,w*k_,.030*(1-.45*t)))
    u=tubo(R,g,.35,20,2);ruido(u,.01,.06);return u
aleta(1.36,-1,.13,.35);aleta(1.36,1,.13,.35);aleta(3.02,-1,.10,.5,.40,.13,.085);aleta(3.0,1,.10,.5,.16,.3,.07)
for q in set(bpy.data.objects)-N0:
    if q.parent is None:q.parent=e
ANG=23;OX,OY=-2.05,6.0;e.location=(OX,OY,-.035);e.rotation_euler=(0,0,math.radians(ANG))
# arena amontonada contra el cuerpo y raya con cinta de medir paralela
def loc(x,y):a=math.radians(ANG);return(OX+x*math.cos(a)-y*math.sin(a),OY+x*math.sin(a)+y*math.cos(a))
pts=[(x,-.80+.008*math.sin(x*5)) for x in [i*.25 for i in range(20)]]
v=[];f=[]
for i,(x,y) in enumerate(pts):
    for d in(-.022,.022):X,Y=loc(x,y+d);v.append((X,Y,.018))
    if i:f.append((2*i-2,2*i-1,2*i+1,2*i))
me=bpy.data.meshes.new('c');me.from_pydata(v,[],f);q=bpy.data.objects.new('c',me);bpy.context.scene.collection.objects.link(q);me.materials.append(mat(.95,.6));q.modifiers.new('s','SOLIDIFY').thickness=.006
for i in range(1,48):X,Y=loc(i*.1,-.80+.008*math.sin(i*.5));caja((X,Y,.027),(.008 if i%10 else .018,.044,.004),.03,.9,0,(0,0,ANG))
X,Y=loc(4.82,-.80);bpy.ops.mesh.primitive_cylinder_add(radius=.075,depth=.05,location=(X,Y,.028));bpy.context.object.data.materials.append(mat(.08,.4))
# dos pescadores adultos, de espaldas y lejos
pon('male_casualsuit05','short02',AFR,[(1.0,.72),(0,.16)],CAMINA,(3.6,25,0),176);pon('male_casualsuit03','short04',AFR,[(1.0,.25),(0,.5)],BR,(4.9,26,0),186)
luz((50,0,48),2.6,.50);cam(1.6,50,431/889,1200,889);saca(O+'gambo.png',1200,889,64)
