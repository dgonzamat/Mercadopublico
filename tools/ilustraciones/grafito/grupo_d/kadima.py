from figura import *;from pan import *
import numpy as np
limpia();hdri('suburban_garden',.40,.10);sombra();luz((55,0,130),.12,.03);bpy.context.scene.world=bpy.context.scene.world
S=(-1.9,15.5,0);torno([(0,5.6),(.4,5.57),(.8,5.45),(1.15,5.22),(1.42,4.9),(1.6,4.5),(1.7,4.1),(1.7,.5),(1.55,.35),(0,.35)],S,.55,True,.42)
for z in(1.3,2.2,3.1,4.0):torno([(1.72,z+.05),(1.76,z),(1.72,z-.05)],S,.3,True,.4)
for k in range(4):a=k*math.pi/2+.6;tubo([(S[0]+1.3*math.cos(a),S[1]+1.3*math.sin(a),.6,.07,.07),(S[0]+1.6*math.cos(a),S[1]+1.6*math.sin(a),0,.06,.06)],.3,n=8,sub=0)
o=caja((S[0]+.35,S[1]-1.62,1.55),(.85,.10,1.9),.9,.3,.05,(0,0,12));b_=next(n for n in o.data.materials[0].node_tree.nodes if n.type=='BSDF_PRINCIPLED');b_.inputs['Emission Color'].default_value=(1,1,1,1);b_.inputs['Emission Strength'].default_value=2.2
b,r,Q=pon('male_worksuit01',None,'middleage_caucasian_male',None,{**BR,'upperarm01.L':(0,30,0),'upperarm01.R':(0,-30,0)},(1.15,9.4,0),4,dict(weight=.6,muscle=.6),'shoes03')
for q in Q+[b]:q.data.materials.clear();q.data.materials.append(metal(.62,.42))
r.scale=(1.2,)*3;bpy.context.view_layer.update();h=r.matrix_world@r.pose.bones['head'].tail
torno([(0,.10),(.13,.08),(.16,.02),(.17,-.05),(.36,-.09),(.37,-.105),(.17,-.09)],(h.x,h.y,h.z),.6,True,.4);torno([(.27,-.08),(.26,-.30),(.21,-.44)],(h.x,h.y,h.z),.12)
pon('female_casualsuit02','long01','middleage_caucasian_female',[(0,.5)],{**BR,'upperarm01.R':(-50,-20,0),'lowerarm01.R':(-95,0,46),'neck01':(4,0,0)},(-.45,3.7,0),190,dict(gender=0.,age=.62),'shoes01')
def fo(loc,w,rr):
    l=bpy.data.lights.new('p','POINT');l.energy=w;l.shadow_soft_size=rr;q=bpy.data.objects.new('p',l);q.location=loc;bpy.context.scene.collection.objects.link(q);q.visible_glossy=False
fo((S[0]+.6,S[1]-2.6,2.2),150,.8);fo((3.2,6.5,3.6),70,1);fo((-1.2,1.2,2.4),14,.5)
for o in bpy.data.objects:
    if o.type=='LIGHT':o.visible_glossy=False
cam(1.55,48,3)
def fondo(A):
    H,W=A.shape;y,x=np.mgrid[0:H,0:W];f=W/2/math.tan(math.radians(24));xs=W/2+f*S[0]/S[1];g=np.exp(-(((x-xs)/330)**2+((y-H*.55)/230)**2));return np.clip(A,0,1)**1.35*(.30+.95*g)
junta('kadima',1200,820,36,fondo)
