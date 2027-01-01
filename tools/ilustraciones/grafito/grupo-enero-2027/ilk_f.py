import sys;sys.path.insert(0,'/tmp/ref/bl')
from foto import *
limpia();atrapa(60,0)
PZ={**BR,'upperarm01.R':(-20,-34,0),'upperarm01.L':(-50,62,0),'lowerarm01.L':(-70,10,0),'upperleg01.L':(-8,4,0),'upperleg01.R':(7,-4,0),'lowerleg01.R':(8,0,0)}
b,r,O=ser(1.2,1.75,.05,.055,None,PZ,(.95,5.3,0),-8,flaco=.0,boca=True,ojos=.01)
for l in 'LR':
    for n,q in(('upperarm01.',1.22),('lowerarm01.',1.30)):r.pose.bones[n+l].scale=(1,q,1)
bpy.context.view_layer.update();alcanza(r,'L',(1.55,5.0,1.05),(1,0,-1))
luz((40,10,30),.9,.9);cam(.95,.45,.50,55,1200,800);saca('ilk.png',1200,800,56,False)
