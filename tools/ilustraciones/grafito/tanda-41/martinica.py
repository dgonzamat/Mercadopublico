"""Martinica 1965: la bola de luz, su estela ancha y las dos vueltas, sobre el puerto de Fort-de-France. martinica.py <foto> <salida>
Base: «Fort-de-France-baie» (Wikimedia Commons)."""
import sys;from noche import *
W,H=1200,800;rng=np.random.default_rng(6);a=abre(sys.argv[1],W,H,(0,40,960,680));Y,X=rejilla(W,H);f=np.asarray(Image.open(sys.argv[1]).convert('RGB').crop((0,40,960,680)).resize((W,H),3),float)/255
k=W/960;b=lambda y:(y-40)*k
# cielo: todo lo que queda sobre los tejados, más lo azul o blanco que llega hasta ellos
sat=f.max(2)-f.min(2);m=((f[...,2]>=f[...,0]-.015)&(a>.42)|(Y<b(250)))&(Y<b(420));m=N.binary_opening(m,iterations=1);l,n=N.label(m);aguja=(Y>b(250))&(np.abs(X/k-451)<2+(Y-b(250))/b(355)*26);cielo=N.binary_closing(l==l[5,5],iterations=2)|((Y<b(345))&~aguja)|((Y<412)&(X>855)&(X<1000)&(a>.5))
mar=Y>b(528);cs=N.gaussian_filter(cielo.astype(float),1)
r=cs*(.11+.24*(Y/b(400))**2)+(1-cs)*np.where(mar,.04+.55*a,.04+.42*a)
r=suma(r,N.gaussian_filter(((a>.8)&~cielo&~mar&(rng.random((H,W))<.06)).astype(float),2)*10) # ventanas
r=estrellas(r,cielo,120,rng,int(b(330)))
t=np.linspace(0,1,3000);x1,y1=430,95
xs=1130+(x1-1130)*t;ys=y1+10*np.sin(t*2.6)
s=np.linspace(0,1,3000);R=38;xl=x1-235*s-R*np.sin(s*4*np.pi)*1.25;yl=y1+175*s+R*(1-np.cos(s*4*np.pi))
r=suma(r,.34*trazo(W,H,xs,ys,9,.25+.75*t)*cs);r=suma(r,.55*trazo(W,H,xs,ys,2.6,.2+.8*t)*cs)
r=suma(r,.30*trazo(W,H,xl,yl,6)*cs);r=suma(r,.75*trazo(W,H,xl,yl,2.2)*cs)
x0,y0=xl[-1],yl[-1];d=np.hypot(X-x0,Y-y0);r=suma(r,(1.5*np.exp(-(d/17)**2)+.5*np.exp(-((d-40)/6)**2)+.15*np.exp(-d/40))*cs)
ref=np.exp(-((X-x0)/26)**2)*mar*np.clip(.35+N.gaussian_filter(rng.standard_normal((H,W)),(1,9))*9,0,1);r=suma(r,.6*ref)
guarda(r,sys.argv[2])
