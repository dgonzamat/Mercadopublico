from fot import *;from figura import *
from ut import pol,pon_
limpia();w,h=1200,860;A=lee('ilo',w,900)[:860];cam(1.62,46,.47,w,h);luz((50,0,215),2.6,.8)
H2=np.asarray(Image.open('/tmp/w/b/ilo2.jpg').convert('L'),float)/255;hh,ww=H2.shape;q=lambda P:[(a/650*ww,b/433*hh) for a,b in P]
m=pol(hh,ww,q([(6,48),(20,44),(322,92),(394,90),(394,96),(588,118),(588,123),(400,106),(345,112),(345,160),(392,176),(420,192),(432,262),(448,272),(440,312),(420,322),(385,318),(300,300),(295,310),(250,316),(240,310),(280,290),(240,295),(200,275),(195,248),(266,244),(235,215),(222,166),(246,160),(262,235),(266,186),(290,176),(318,160),(318,108),(270,102)]),1.6)
A=pon_(A,H2,m,820,478,250,0,0,lambda c:c*.9);A=pon_(A,H2,m,1050,500,300,1,0,lambda c:c*.9)      # dos helicópteros en la losa
# el militar que dispara la foto desde el segundo piso
b,r,Q=pon('male_casualsuit05','short02',CAS,[(1.0,.24),(0,.18)],{**BR,**OJO,'head':(2,0,0)},(-1.02,3.1,-.12),172,dict(age=.55))
bpy.context.view_layer.update();h_=r.matrix_world@r.pose.bones['head'].tail;torno([(0,.055),(.07,.05),(.112,.01),(.118,-.05),(.116,-.07)],(h_.x,h_.y,h_.z-.015),.2)
tubo([(-4,3.75,.92,.03,.03),(4,3.75,.92,.03,.03)],.25,.4,14,0);tubo([(-4,3.75,.50,.018,.018),(4,3.75,.50,.018,.018)],.25,.4,12,0)
for i in range(-3,4):tubo([(i*1.1+.3,3.75,-.4,.022,.022),(i*1.1+.3,3.75,.92,.022,.022)],.25,.4,12,0)
y,x=np.mgrid[0:h,0:w]
X,Y=905,190;a=math.radians(-7);u=(x-X)*math.cos(a)+(y-Y)*math.sin(a);n=-(x-X)*math.sin(a)+(y-Y)*math.cos(a)
A=A+(.86-A)*.75*np.exp(-(((x-X)/120)**2+((y-Y)/60)**2));A=A*(1-.86*np.exp(-((u/24)**2+(n/6.5)**2)**2))
junta('ilopango',A)
