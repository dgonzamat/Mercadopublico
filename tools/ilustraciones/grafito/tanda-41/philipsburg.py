"""Philipsburg 1990: la luz difusa delante de las colinas de Great Bay. philipsburg.py <foto> <salida>
Base: «Great Bay (Sint Maarten) 2025 - 1» (Wikimedia Commons)."""
import sys;from noche import *
W,H=1200,800;rng=np.random.default_rng(4);a=abre(sys.argv[1],W,H,(0,60,960,700));Y,X=rejilla(W,H)
k=W/960;lin=np.interp(np.arange(W)/k,[0,95,130,150,200,240,370,405,440,500,540,580,635,700,735,780,830,875,930,960],[426,424,401,401,409,422,424,418,408,393,393,390,367,377,372,358,352,338,349,340]);lin=(lin-60)*k
cielo=Y<lin;mar=Y>(445-60)*k
r=np.where(cielo,.13+.20*(Y/470)**2,np.where(mar,.03+.38*a,.03+.30*a))
bl=(a>.72)&(~cielo)&(Y<(470-60)*k);r=np.where(bl,.33,r)
r=estrellas(r,cielo,150,rng,380)
x0,y0=880,412
t=np.linspace(0,1,2400);xs=1120+(x0-1120)*t+26*np.sin(t*16);ys=418-16*np.cos(t*32)*(1-t)+(y0-418)*t;r=suma(r,.42*trazo(W,H,xs,ys,1.6,.3+.7*t))
r=suma(r,halo(X,Y,x0,y0,11,23,.42))
ref=np.exp(-((X-x0)/20)**2)*mar*np.clip((.4+N.gaussian_filter(rng.standard_normal((H,W)),(1,9))*9),0,1)*np.exp(-(Y-480)/210);r=suma(r,.6*ref)
z=r[190:770,330:];guarda(np.asarray(Image.fromarray(z).resize((1200,800),3)),sys.argv[2])
