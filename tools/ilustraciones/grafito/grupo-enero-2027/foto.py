from ser import *
from masa import masa
from mathutils import noise
import random
def cam(h,hf,vx,fov,w=1200,hh=800):
    """Camara nivelada que mira a +y; hf,vx = horizonte y punto de fuga en fraccion de la foto."""
    camara((0,0,h),(0,10,h),fov);c=bpy.context.scene.camera.data;c.sensor_fit='HORIZONTAL';c.shift_y=(hf-.5)*hh/w;c.shift_x=.5-vx
