from mios import *
def buzo(k,camaraf,az,giro):
    limpia();b,r,P=humano(('male_worksuit01',),'short02',dict(age=.55),'middleage_caucasian_male')
    tinta(P[0],[(0,.10)])
    pose(r,{'upperleg01.L':(-14,5,0),'lowerleg01.L':(10,0,0),'upperleg01.R':(16,-5,0),'lowerleg01.R':(26,0,0),'foot.L':(50,0,0),'foot.R':(50,0,0),'head':(-30,0,0),'neck01':(-20,0,0),**({'upperarm01.L':(-110,20,-10),'upperarm01.R':(-110,-20,10),'lowerarm01.L':(-10,0,-30),'lowerarm01.R':(-10,0,30)} if camaraf else {'upperarm01.L':(-60,36,0),'upperarm01.R':(20,-30,0),'lowerarm01.L':(-30,0,0)})})
    bpy.context.view_layer.update();S=[]
    S.append(tubo([(0,.165,1.0,.02,.02),(0,.165,1.04,.085,.085),(0,.165,1.48,.085,.085),(0,.165,1.56,.03,.03)],.62,.3,sub=1))
    h=r.matrix_world@r.pose.bones['head'].tail
    for s in('L','R'):
        f=r.matrix_world@r.pose.bones['foot.'+s].head;t=r.matrix_world@r.pose.bones['toe1-1.'+s].tail;d=(t-f).normalized();p=[f+d*q for q in(.10,.22,.45,.62)];S.append(tubo([(*p[0],.05,.035),(*p[1],.07,.03),(*p[2],.11,.012),(*p[3],.12,.006)],.05,sub=1))
    e=r.matrix_world@r.pose.bones['eye.L'].head;o=caja((0,e.y-.07,e.z-.005),(.17,.09,.10),.04,.15,.03,(-50,0,0));S.append(o)
    if camaraf:
        a=(r.matrix_world@r.pose.bones['wrist.L'].tail+r.matrix_world@r.pose.bones['wrist.R'].tail)/2;S.append(caja(a,(.17,.13,.15),.5,.4,.02));S.append(tubo([(a.x,a.y,a.z,.05,.05),(a.x,a.y-.13,a.z+.0,.055,.055)],.1,sub=0))
    # cuerpo en horizontal: se inclina la cámara en vez del cuerpo
    a=math.radians(az);luz((30,30,0),2.6,.8);camara((6*math.sin(a),-6*math.cos(a),1.5),(0,0,.8),31);bpy.context.scene.camera.rotation_euler.rotate_axis('Z',math.radians(giro));saca(f'/tmp/w/p_{k}.png',900,900,24)
buzo('bz1',1,68,-72);buzo('bz2',0,60,-60)
limpia();pon('male_casualsuit02','short02','middleage_caucasian_male',[(.92,.3),(0,.12)],{**BR,'neck01':(-14,0,0),'head':(-22,0,0),'upperleg01.L':(-5,5,0),'upperleg01.R':(5,-5,0)},(0,0,0),0)
luz((40,0,200),2.2,.35);camara((2.2,6.5,1.4),(0,0,.92),18);saca('/tmp/w/p_espalda.png',500,800,24)
