"""Recorta con GrabCut un auto de una foto de dominio público: Clio II (M 93, PD) y Morris Minor (CC0)."""
import cv2,numpy as np
from scipy import ndimage as nd
def corta(src,out,rect,fg=(),bg=(),tapa=()):
    im=cv2.imread(f'/tmp/ref/b/{src}.jpg');m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8);x0,y0,x1,y1=rect;m[y0:y1,x0:x1]=cv2.GC_PR_FGD
    for p in fg:cv2.fillPoly(m,[np.int32(p)],cv2.GC_FGD)
    for p in bg:cv2.fillPoly(m,[np.int32(p)],cv2.GC_BGD)
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),7,cv2.GC_INIT_WITH_MASK);a=(m==1)|(m==3);a=nd.binary_opening(a,iterations=2);l,n=nd.label(a);a=l==1+np.argmax(nd.sum(a,l,range(1,n+1)));a=nd.binary_fill_holes(nd.binary_closing(a,iterations=5));a=nd.gaussian_filter(nd.gaussian_filter(a.astype(float),2.5)>.55,.8,output=float)
    g=im.copy()
    for p,v in tapa:cv2.fillPoly(g,[np.int32(p)],(v,)*3)
    g=cv2.cvtColor(g,cv2.COLOR_BGR2GRAY);cv2.imwrite(f'/tmp/ref/c/{out}.png',np.dstack([g,g,g,a*255]).astype('uint8'))
corta('cl','clio',(38,40,922,600),fg=[[(250,120),(460,70),(780,110),(880,240),(890,450),(560,500),(420,420),(80,310),(60,230)],[(400,470),(470,420),(500,540),(450,580),(400,540)],[(50,300),(100,300),(110,380),(60,380)]])
corta('mm5','morris',(112,250,716,520),fg=[[(250,330),(300,268),(440,262),(520,320),(660,350),(700,420),(500,440),(200,450),(150,420)],[(185,430),(260,430),(255,500),(190,500)],[(490,410),(560,410),(560,480),(490,480)],[(620,450),(680,450),(670,475),(620,475)]],bg=[[(640,300),(674,300),(674,334),(662,336),(640,318)],[(571,474),(596,466),(612,484),(600,492),(571,492)],[(112,466),(140,466),(168,480),(182,505),(200,520),(112,520)],[(112,250),(225,250),(228,330),(160,395),(112,415)],[(225,508),(480,480),(480,520),(225,520)]],tapa=[([(240,345),(262,298),(325,284),(325,345)],22),([(334,284),(395,284),(432,328),(432,340),(334,345)],22),([(668,398),(702,392),(702,416),(668,424)],60)])
