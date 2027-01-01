"""San Martín 2023: el halo ovalado del Falcon 9 sobre la bahía. san_martin.py <foto> <salida>
Base: «Great Bay (Sint Maarten) 2025 - 1» (Wikimedia Commons), mitad izquierda: otro encuadre que el de Philipsburg."""
import sys;from noche import *
W,H=1200,800;rng=np.random.default_rng(11);a=abre(sys.argv[1],W,H,(0,40,690,500));Y,X=rejilla(W,H)
k=W/690;hz=(424-40)*k
lin=np.interp(np.arange(W)/k,[0,95,112,125,150,180,210,250,258,370,430,480,540,590,620,640,690],[426,424,413,405,407,412,418,420,424,424,414,398,388,386,369,369,378]);lin=(lin-40)*k
cielo=Y<lin;mar=Y>hz+6
r=np.where(cielo,.10+.22*(Y/hz)**2,np.where(mar,.03+.36*a,.03+.28*a))
r=estrellas(r,cielo,170,rng,560)
# nube de gases iluminada por el Sol: óvalo de borde suave, más claro hacia el lado que avanza
cx,cy,g=520,300,-.42
u=(X-cx)*np.cos(g)+(Y-cy)*np.sin(g);v=-(X-cx)*np.sin(g)+(Y-cy)*np.cos(g)
q=np.hypot((u+105)/300,v/200);fr=np.clip((u+330)/420,0,1)
n=1+.35*N.gaussian_filter(rng.standard_normal((H,W)),38)*38*1.8
L=(.12+.27*q**3)*np.exp(-(q/1.0)**11)*(.72+.28*fr)*np.clip(n,.85,1.15)
r=suma(r,L*cielo);r=suma(r,halo(X,Y,cx,cy,10,15,.35)*cielo)
ref=np.exp(-((X-cx+60)/150)**2)*mar*np.clip((.3+N.gaussian_filter(rng.standard_normal((H,W)),(1,9))*9),0,1);r=suma(r,.35*ref)
guarda(r,sys.argv[2])
