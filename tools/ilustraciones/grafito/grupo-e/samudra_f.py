from be import *
limpia();luz((58,0,62),1.9,.75);piso(200)
# objeto blanco de poco más de un metro, con «piernas» y globos (uno rojo y el resto blancos), a pocos cm del suelo
X,Y=.9,21
c=tubo([(X,Y,.38,.16,.14),(X,Y,.55,.24,.20),(X,Y,.85,.27,.22),(X,Y,1.05,.20,.17),(X,Y,1.18,.07,.07)],.62,.5)
for q in(-1,1):tubo([(X+q*.11,Y,.46,.075,.07),(X+q*.13,Y-.03,.24,.055,.05),(X+q*.13,Y-.05,.08,.05,.04)],.6,.5)
import random;random.seed(3)
for i,(dx,dz,g) in enumerate(((-.30,1.72,.66),(.28,1.78,.66),(0,1.98,.16),(-.12,1.62,.66),(.42,1.55,.62),(.12,1.60,.66))):
    bola((X+dx,Y+(i%3-1)*.12,dz),.21,g,(1,1,1.18),.25);tubo([(X,Y,1.18,.006,.006),(X+dx*.8,Y,dz-.24,.006,.006)],.3,n=6,sub=0)
# carpa del campamento
def carpa(x,y,rz,g):
    me=bpy.data.meshes.new('c');L,W,H=2.6,1.05,1.5;n=9;vs=[];fs=[]
    for i in range(n):
        t=i/(n-1);yy=-L/2+L*t;s=1+.05*math.sin(t*math.pi*4);h=H*(1-.06*math.sin(t*math.pi))
        vs+=[(-W*s,yy,0),(-W*.52,yy,h*.52),(0,yy,h),(W*.52,yy,h*.52),(W*s,yy,0)]
    for i in range(n-1):
        for k in range(4):fs.append((i*5+k,i*5+k+1,(i+1)*5+k+1,(i+1)*5+k))
    fs+=[(0,1,2,3,4),tuple(range((n-1)*5,n*5))];me.from_pydata(vs,[],fs);o=bpy.data.objects.new('c',me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat(g,.8));o.location=(x,y,0);o.rotation_euler=(0,0,math.radians(rz));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.02
    c_,s_=math.cos(math.radians(rz)),math.sin(math.radians(rz));w=lambda a,b,z:(x+a*c_-b*s_,y+a*s_+b*c_,z)
    for a in(-1.9,1.9):tubo([(*w(0,-L/2 if a<0 else L/2,H),.012,.012),(*w(a*.2,a*1.5,0),.012,.012)],.1,n=6,sub=0)
    for a in(-1,1):tubo([(*w(0,a*L/2*1.01,0),.025,.025),(*w(0,a*L/2*1.01,H),.025,.025)],.15,n=8,sub=0)
carpa(-4.6,12.5,58,.42);carpa(4.9,13.5,-38,.36)
M='middleage_asian_male';ab={'age':.6,'weight':.72}
P1={**BR,'neck01':(4,0,0),'upperleg01.L':(-14,5,0),'lowerleg01.L':(8,0,0),'upperleg01.R':(12,-5,0),'lowerleg01.R':(10,0,0)}
FOTO={**P1,'upperarm01.L':(-46,10,0),'lowerarm01.L':(-86,0,30),'upperarm01.R':(-46,-10,0),'lowerarm01.R':(-86,0,-30)}
SEN2={**P1,'upperarm01.R':(-80,-8,0),'lowerarm01.R':(-6,0,0)}
def abrigado(t,pz,loc,rz,g,gorro,ded=40):
    b,r,P=pon('male_casualsuit03','short01',M,[(1.0,t),(0,.10)],pz,loc,rz,ab,dedos=ded)
    m=P[0].modifiers.new('plumas','DISPLACE');m.strength=.035;m.mid_level=0   # ropa de abrigo, como en la foto de la expedición
    c=cab(r);bola((c.x,c.y,c.z-.075),.112,gorro,(1,1.08,.82),.9);return r
r=abrigado(.16,FOTO,(-1.75,6.0,0),146,ab,.35);camara(r)
abrigado(.45,SEN2,(-2.75,7.4,0),126,ab,.12,12)
abrigado(.28,P1,(2.75,6.9,0),214,ab,.55)
cam(1.6,46,3);rend('samudra')
