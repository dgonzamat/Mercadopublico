"""Mar en calma con el haz bajo el agua, y barco.png como plano que se refleja: bpy. mar.py barco.png salida.png [escala]"""
import sys;sys.path.insert(0,'/tmp/ref/bl');B,O=sys.argv[1:3];S=float(sys.argv[3]) if len(sys.argv)>3 else 1
from figura import *
limpia();F=1100;D=23.;HZ=610;Hc=2.9;pm=F/D
def nodo(m,t):return m.node_tree.nodes.new(t)
def bsdf(m):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
# plano del barco
me=bpy.data.meshes.new('b');X=lambda p:(p-480)/pm;Z=lambda p:(HZ+Hc*pm-p)/pm
me.from_pydata([(X(0),D,Z(900)),(X(960),D,Z(900)),(X(960),D,Z(0)),(X(0),D,Z(0))],[],[(0,1,2,3)]);uv=me.uv_layers.new();[setattr(uv.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]
o=bpy.data.objects.new('b',me);bpy.context.scene.collection.objects.link(o)
m=bpy.data.materials.new('b');m.use_nodes=True;nt=m.node_tree;i=nodo(m,'ShaderNodeTexImage');i.image=bpy.data.images.load(B);i.image.colorspace_settings.name='sRGB'
e=nodo(m,'ShaderNodeEmission');t=nodo(m,'ShaderNodeBsdfTransparent');x=nodo(m,'ShaderNodeMixShader');out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL')
nt.links.new(i.outputs[0],e.inputs[0]);nt.links.new(i.outputs[1],x.inputs[0]);nt.links.new(t.outputs[0],x.inputs[1]);nt.links.new(e.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],out.inputs[0]);me.materials.append(m)
# agua
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,400,0));w=bpy.context.object;w.scale=(1600,810,1);m=bpy.data.materials.new('a');m.use_nodes=True;nt=m.node_tree;out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL')
g=nodo(m,'ShaderNodeBsdfGlass');g.inputs['IOR'].default_value=1.33;g.inputs['Roughness'].default_value=.03;geo=nodo(m,'ShaderNodeNewGeometry');prev=None
for esc,f,dist in((.45,(1,1.9,1),.10),(2.2,(1,1.6,1),.030),(7,(1,1.4,1),.008)):
    mp=nodo(m,'ShaderNodeMapping');mp.inputs['Scale'].default_value=f;n=nodo(m,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=esc;n.inputs['Detail'].default_value=3;b=nodo(m,'ShaderNodeBump');b.inputs['Distance'].default_value=dist*3.2;b.inputs['Strength'].default_value=1
    nt.links.new(geo.outputs['Position'],mp.inputs[0]);nt.links.new(mp.outputs[0],n.inputs['Vector']);nt.links.new(n.outputs[0],b.inputs['Height'])
    if prev:nt.links.new(prev.outputs[0],b.inputs['Normal'])
    prev=b
nt.links.new(prev.outputs[0],g.inputs['Normal']);nt.links.new(g.outputs[0],out.inputs[0]);w.data.materials.append(m)
# fondo oscuro y haz
caja((0,400,-9),(1600,810,.1),.004,1)
me=bpy.data.meshes.new('h');A=math.atan((900-480)/F);d=Vector((math.sin(A),math.cos(A),0));n=Vector((d.y,-d.x,0));c=Vector(((585-480)/pm,D,-3.2));An=4.6
P=[c-d*60-n*An,c-d*60+n*An,c+d*700+n*An,c+d*700-n*An];me.from_pydata([tuple(p) for p in P],[],[(0,1,2,3)]);uv=me.uv_layers.new();[setattr(uv.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]
o=bpy.data.objects.new('h',me);bpy.context.scene.collection.objects.link(o);m=bpy.data.materials.new('h');m.use_nodes=True;nt=m.node_tree;out=next(n_ for n_ in nt.nodes if n_.type=='OUTPUT_MATERIAL')
tc=nodo(m,'ShaderNodeTexCoord');sp=nodo(m,'ShaderNodeSeparateXYZ');r=nodo(m,'ShaderNodeValToRGB');e=nodo(m,'ShaderNodeEmission');k=r.color_ramp;k.elements[0].position=0;k.elements[0].color=(0,0,0,1);k.elements[1].position=1;k.elements[1].color=(0,0,0,1)
for p_,v in((.10,.05),(.17,.85),(.5,1.),(.83,.85),(.90,.05)):q=k.elements.new(p_);q.color=(v,v,v,1)
nt.links.new(tc.outputs['UV'],sp.inputs[0]);nt.links.new(sp.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],e.inputs[0]);e.inputs[1].default_value=1.25;nt.links.new(e.outputs[0],out.inputs[0]);me.materials.append(m)
wd=bpy.data.worlds.new('w');bpy.context.scene.world=wd;wd.use_nodes=True;bg=next(n_ for n_ in wd.node_tree.nodes if n_.type=='BACKGROUND');bg.inputs[0].default_value=(1,1,1,1);bg.inputs[1].default_value=.035
c=bpy.data.cameras.new('c');q=bpy.data.objects.new('c',c);q.location=(0,0,Hc);q.rotation_euler=(math.pi/2,0,0);c.sensor_fit='HORIZONTAL';c.angle=2*math.atan(480/F);c.shift_y=(HZ-450)/960;c.clip_end=3000
bpy.context.scene.collection.objects.link(q);bpy.context.scene.camera=q;bpy.context.scene.cycles.max_bounces=8;bpy.context.scene.cycles.transparent_max_bounces=8
saca(O,int(1920*S),int(1800*S),int(96 if S==1 else 24),False)
