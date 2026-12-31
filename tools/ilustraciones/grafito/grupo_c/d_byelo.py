from comp import *
G=np.asarray(Image.open(C+'byelo.png').convert('L'),float)/255;r=np.random.default_rng(8)
def P(t):return 330+560*t,(120+150*np.sin(np.pi*t)**1.1)      # guirnalda colgante
for i,t in enumerate(np.linspace(0,1,15)):
    x,y=P(t);G=brillo(G,x+r.uniform(-9,9),y+r.uniform(-9,9),(8,5,10,6)[i%4],1.,2.5)
guarda(G,'byelo2')
