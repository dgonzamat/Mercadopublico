from comp import *
G=np.asarray(Image.open(C+'chulu.png').convert('L'),float)/255
P=[(700,95),(785,175),(870,255),(615,175),(530,255),(700,255)]     # triángulo de luces
for i,(x,y) in enumerate(P):G=brillo(G,x+(i*7)%9,y+(i*5)%11,(12,10,13,11,12,10)[i],1.,2.6)
guarda(G,'chulu2')
