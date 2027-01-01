from ser import *
def mar2(tam=40,n=7,ola=.15,g=.05,y0=-10,sem=2,rug=.10,viento=5,chop=.8):
    bpy.ops.mesh.primitive_plane_add(size=1,location=(-tam*n/2,y0,0));o=bpy.context.object;m=o.modifiers.new('o','OCEAN');m.geometry_mode='GENERATE';m.repeat_x=m.repeat_y=n;m.resolution=m.viewport_resolution=13;m.spatial_size=int(tam);m.wave_scale=ola;m.choppiness=chop;m.wind_velocity=viento;m.random_seed=sem;o.data.materials.append(mat(g,rug));bpy.ops.object.shade_smooth()
    f=caja((0,2000,-.6),(6000,4000-2*(y0+tam*n*.5),.1),g,.3);return o
