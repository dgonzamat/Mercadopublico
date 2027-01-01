import sys;sys.path.insert(0,'/tmp/ref/bl')
from figura import *
W,HH=520,820
def bino(r,d=.13):
    bpy.context.view_layer.update();L=r.matrix_world@r.pose.bones['eye.L'].head;R=r.matrix_world@r.pose.bones['eye.R'].head;e=(L+R)/2
    q=(r.matrix_world@r.pose.bones['eye.L'].tail)-L;q.normalize();lado=(L-R).normalized()
    for s in(-1,1):
        a=e+lado*s*.034+q*.03;b=a+q*.15;tubo([(*a,.02,.02),(*(a+q*.05),.022,.022),(*(a+q*.07),.032,.032),(*b,.034,.034)],.03,.4,20,1)
    return e+q*.09,lado
def conbino(r):
    e,l=bino(r);alcanza(r,'L',tuple(e+l*.10+Vector((0,0,-.05))),(0,0,-1),35);alcanza(r,'R',tuple(e-l*.10+Vector((0,0,-.05))),(0,0,-1),35)
AR={**BR,'upperleg01.L':(-4,6,0),'upperleg01.R':(4,-6,0),'neck01':(-6,0,0),'head':(-10,0,0)}
def esc(n,f,rz=180,cam=(0,-5.2,1.35),mz=.95,noc=False,fov=24):
    limpia();r=f(rz)
    luz((55,0,-50 if not noc else 30),2.6 if not noc else 1.5,.5 if not noc else .25);camara(cam,(0,0,mz),fov);saca(f'/tmp/t36/graf/figuras/{n}.png',W,HH,40)
Y='young_caucasian_male';M='middleage_caucasian_male';F='middleage_caucasian_female'
def g1(rz):
    b,r,P=pon('male_worksuit01','short02',Y,[(0,.20)],{**AR,'head':(-3,0,0),'neck01':(-2,0,0)},(0,0,0),rz);conbino(r);return r
def g2(rz):
    b,r,P=pon('male_worksuit01','short01',M,[(0,.16)],AR,(0,0,0),rz);alcanza(r,'R',(.55,.45,1.55),(0,0,-1));return r
def a1(rz):
    b,r,P=pon('male_elegantsuit01','short02',M,[(0,.13)],AR,(0,0,0),rz);conbino(r);return r
def a2(rz):
    b,r,P=pon('female_elegantsuit01','bob01',F,[(0,.55)],AR,(0,0,0),rz,dict(gender=0.));alcanza(r,'R',(.14,.16,1.62),(1,0,-.3),15);return r
def a3(rz):
    b,r,P=pon('male_casualsuit02','short02',Y,[(1.0,.62),(0,.15)],{**BR,'spine05':(22,0,0),'spine03':(14,0,0),'neck01':(-22,0,0),'head':(-24,0,0),'upperleg01.L':(-6,8,0),'upperleg01.R':(8,-6,0)},(0,0,0),rz)
    e=_cab(r,'eye.L');q=Vector((.10,1,.55)).normalized();A=e+q*.05;tubo([(*(A+q*t),s,s) for t,s in((0,.022),(.10,.022),(.12,.04),(.75,.042),(.78,.055),(.98,.055))],.75,.35,24,0)
    c=A+q*.45;tubo([(*c,.03,.03),(c.x,c.y,c.z-.16,.03,.03)],.1,n=12,sub=0)
    for k in range(3):
        t=math.radians(120*k+30);tubo([(c.x,c.y,c.z-.14,.022,.022),(c.x+.42*math.cos(t),c.y+.42*math.sin(t),0,.018,.018)],.25,n=10,sub=0)
    alcanza(r,'R',tuple(A+q*.22+Vector((.07,0,-.02))),(1,0,-1),40);return r
def r1(rz):
    b,r,P=pon('male_worksuit01','short01',M,[(0,.30)],{**AR,**{'upperleg01.L':(-30,8,0),'lowerleg01.L':(34,0,0)}},(0,0,0),rz);alcanza(r,'L',(-.52,.25,1.85),(0,0,-1));return r
def r2(rz):
    b,r,P=pon('male_casualsuit04','short02',Y,[(1.02,.75),(0,.16)],AR,(0,0,0),rz);alcanza(r,'R',(.13,.15,1.68),(1,0,-.3),10);return r
def v1(rz):
    b,r,P=pon('female_casualsuit01','long01',F,[(.95,.55),(0,.2)],{**AR,'head':(-18,0,0)},(0,0,0),rz,dict(gender=0.,weight=.6));return r
def v2(rz):
    b,r,P=pon('male_casualsuit04','short02',M,[(1.0,.6),(0,.15)],{**AR,'head':(-18,0,0)},(0,0,0),rz);alcanza(r,'R',(.45,.45,1.75),(0,0,-1));return r
def v3(rz):
    b,r,P=pon('female_casualsuit02','ponytail01',F,[(.9,.35),(0,.5)],{**AR,'head':(-18,0,0)},(0,0,0),rz,dict(gender=0.,age=.5));return r
from figura import _cab
RZ=dict(g1=205,g2=170,a1=165,a2=190,a3=215,r1=190,r2=165,v1=170,v2=180,v3=200)
for n in (sys.argv[1:] if "t36_f" in sys.argv[0] else []):
    try:esc(n,globals()[n],RZ[n],noc=n[0] in 'gv')
    except Exception as e:print('ERR',n,repr(e))
