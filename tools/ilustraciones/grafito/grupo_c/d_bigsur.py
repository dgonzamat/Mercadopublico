from comp import *
R=np.asarray(Image.open(C+'bigsur.png').convert('L'),float)/255;h,w=R.shape
g,a=png('big_peli');H,W=g.shape;r=np.random.default_rng(2);F=(.36+.05*nubes(H,W,4)+.03*r.standard_normal((H,W)))*(1-a)+np.clip(g*.80+.05,0,1)*a
yy,xx=np.mgrid[0:H,0:W];F*=1-.25*(((xx-W/2)/W)**2+((yy-H/2)/H)**2)*2
for x0,s in((130,1),(610,2),(420,3)):F[:,x0:x0+1]+=.12          # rayas de la película
M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),np.float32([[233,106],[955,99],[961,588],[228,588]]));P=cv2.warpPerspective(F,M,(w,h),flags=cv2.INTER_AREA)
m=np.clip((R-.55)/.35,0,1)*((xx:=np.mgrid[0:h,0:w][1])>225)*(xx<965);guarda(R*(1-m)+P*m,'bigsur2')
