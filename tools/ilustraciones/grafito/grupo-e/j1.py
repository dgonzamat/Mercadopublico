from ce import *
import sys
def quarouble():
    G=recorte('bloem_train_track_clear',.595,54,1200,820,3);m=mcielo(G,.50,480);G=noche(G,m,440,.16,.40,.42,.1,120)
    halo(G,470,440,150,120,.45);capa(G,'quarouble-o.png');return G
def pascagoula():
    G=recorte('gray_pier',.36,58,1200,820,3);m=mcielo(G,.45,470);G=noche(G,m,420,.16,.36,.95,.3,60)
    halo(G,600,380,330,120,.22);capa(G,'pascagoula-o.png');return G
def schirmer():
    G=recorte('rural_asphalt_road',.50,58,1200,820,2);m=mcielo(G,.52,470);G=noche(G,m,430,.13,.34,.52,.04,150)
    halo(G,560,430,330,130,.4);capa(G,'schirmer-o.png');halo(G,560,455,70,60,.6);halo(G,560,540,120,34,.35)
    sombra(G,800,745,300,45,.6)
    pega(G,CG+'pf1-r.png',845,640,640,.62,1.1,borra=[[(440,80),(960,80),(960,264),(850,254),(780,257),(766,260),(715,196),(600,188),(440,190)]],pinta=[([(100,335),(165,345),(165,382),(100,374)],.80),([(204,358),(304,376),(300,420),(204,403)],.78),([(736,276),(772,276),(772,364),(736,364)],.06),([(168,440),(216,455),(216,494),(168,476)],.35)]);halo(G,900,545,34,26,.9);return G
def luzhum(G,f,xm):
    # la figura emisora se vuelve resplandor: borde difuso, sin ropa ni rasgos
    O=np.asarray(Image.open(f).convert('RGBA').resize(G.shape[::-1],3),float)/255;g=O[...,:3]@[.3,.59,.11];a=O[...,3];e=(g>.985)&(a>.9);e[:,xm:]=False;e=nd.binary_opening(e,iterations=3)
    a2=np.where(nd.binary_dilation(e,iterations=3),0,a);a2=np.where((g<.004)&(a2<.97),a2*.5,a2);m=e.astype(float)
    G+=(1-G)*np.clip(.55*nd.gaussian_filter(m,34)*1.5+.5*nd.gaussian_filter(m,13),0,.8);G[:]=G*(1-a2)+g*a2;c=np.clip(nd.gaussian_filter(m,5)*1.5-.25,0,1);G[:]=G*(1-c)+c
def pampa():
    G=recorte('nowhere_road',.275,50,1200,820,3);m=mcielo(G,.05,440);G=noche(G,m,440,.12,.30,.8,.1,260)
    halo(G,300,430,260,110,.25);halo(G,745,432,46,22,.95);halo(G,745,436,150,40,.35);luzhum(G,'pampa-o.png',480);sombra(G,860,735,280,40,.6)
    pega(G,CG+'vo2-r.png',860,640,560,.75,1.,borra=[[(290,95),(375,95),(330,156),(290,170)],[(90,382),(195,410),(205,465),(90,430)]],pinta=[([(430,108),(522,108),(500,170),(428,168)],.30),([(520,155),(598,162),(592,184),(520,176)],.25)]);return G
def port():
    G=recorte('rural_asphalt_road',.93,52,1200,820,6);G+=.20*np.clip((np.mgrid[0:820,0:1200][0]-560)/40,0,1);capa(G,'port-o.png');Y,X=np.mgrid[0:820,0:1200].astype(float);u,v=(X-529)/59,(Y-166)/59;q=u*u+v*v;m=nd.gaussian_filter((q<1).astype(float),.8);t=np.where(v<.12+.05*np.sin(u*5),.98-.18*(1+v)*.5-.25*np.clip(q-.6,0,1),.20+.30*np.clip(v-.1,0,1)-.1*np.clip(q-.7,0,1));t=nd.gaussian_filter(t,1.5);G[:]=G*(1-m)+t*m;return G
def santo():
    G=recorte('narrow_moonlit_road',.10,50,1200,820,-3);m=mcielo(G,.45,420);G=noche(G,m,380,.20,.40,.85,.05,90)
    O=Image.open('santo-o.png').convert('RGBA');A=np.asarray(O,float).copy();b=A[...,:3].mean(2)<26;A[...,3]=np.where(b&(np.mgrid[0:820,0:1200][1]>560),A[...,3],A[...,3]);capa(G,'santo-o.png');sombra(G,905,560,190,30,.6);pega(G,CG+'vo2-r.png',905,500,350,.62,1.,borra=[[(290,95),(375,95),(330,156),(290,170)],[(90,382),(195,410),(205,465),(90,430)]],pinta=[([(430,108),(522,108),(500,170),(428,168)],.20),([(520,155),(598,162),(592,184),(520,176)],.2)])
    for x,y in((767,497),(849,522)):halo(G,x,y,16,16,1.);halo(G,x,y,40,34,.6)
    halo(G,700,590,190,36,.6);capa(G,'santo-o.png',som=.2);return G
def rs33():
    G=recorte('small_hangar_01',.47,54,1200,820,2);capa(G,'rs33-o.png');return G
def shirleys():
    G=np.zeros((820,1200));capa(G,'shirleys-o.png');return G
def samudra():
    G=foto('ch4.jpg',cy=.9);capa(G,'samudra-o.png');return G
if __name__=='__main__':
    for n in sys.argv[1:]:fin(globals()[n](),n)
