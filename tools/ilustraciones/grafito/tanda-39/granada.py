import sys;sys.path.insert(0,'/tmp/w/s')
from cab import *
limpia();hdri('red_hill_curve',.53,.30);sombra()
auto((1.9,10.5,0),196,.42,'sedan',1968,2500)
cam(1.9,62,6)
def f(A):
    sky=nd.gaussian_filter((A>.42).astype(float),1.5)*(YY<520)
    A=oscuro(A,.30,.42,520);x,y=760,215
    A=halo(A,x,y,120,.45);A=halo(A,x,y,26,.8,1.5,1);return np.where(np.hypot((XX-x)/1.6,YY-y)<17,1,A)
junta('/tmp/w/s/granada',1200,820,24,f)
