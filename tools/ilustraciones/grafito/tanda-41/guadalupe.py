"""Guadalupe 1959: cuatro luces en fila junto a la polar y dos bolas de fuego hacia el noreste. guadalupe.py <foto> <salida>
Base: «Ancienne maison du gereur» (antigua casa del capataz, Le Moule; Wikimedia Commons)."""
import sys;from noche import *
W,H=1200,800;rng=np.random.default_rng(9);a=abre(sys.argv[1],W,H,(0,60,810,600));Y,X=rejilla(W,H);f=np.asarray(Image.open(sys.argv[1]).convert('RGB').crop((0,60,810,600)).resize((W,H),3),float)/255
# cielo: azul o nube, conectado con el borde de arriba
m=((f[...,2]>f[...,1]-.01)&(a>.38)&(Y<520));m=N.binary_opening(m,iterations=1);l,n=N.label(m);top=set(np.unique(l[0]))-{0};cielo=np.isin(l,list(top));cielo=N.binary_closing(cielo,iterations=2)
# las copas quedan bajas: por encima de una línea suave todo es cielo, para que se vean las luces
copa=np.interp(np.arange(W),[0,120,230,330,480,620,780,900,1010,1110,1200],[250,262,300,290,262,236,232,262,300,280,262])+10*np.sin(np.arange(W)/9.)+6*np.sin(np.arange(W)/3.7)
cielo=(cielo&(Y<330))|(Y<copa);cs=N.gaussian_filter(cielo.astype(float),1.1)
noche=.12+.20*(Y/330)**2;tierra=.03+.52*a**1.15;r=cs*noche+(1-cs)*tierra
px,py=300,150;r=suma(r,halo(X,Y,px,py,3.2,5,.3)*cs) # la polar, sola: la Luna borra las demás
for i in range(4):r=suma(r,halo(X,Y,470+i*50,172-i*27,5.5,11,.4)*cs)
def bola(x0,y0,x1,y1,c,g):
    t=np.linspace(0,1,1500);xs=x0+(x1-x0)*t;ys=y0+(y1-y0)*t**2-c*np.sin(np.pi*t)
    global r
    r=suma(r,.9*trazo(W,H,xs,ys,1.5,t**1.3)*cs);r=suma(r,.35*trazo(W,H,xs,ys,5,t**2)*cs);r=suma(r,halo(X,Y,x1,y1,g,g*2,.45)*cs)
bola(650,92,1085,215,22,12);bola(668,70,985,128,20,8)
guarda(r,sys.argv[2])
