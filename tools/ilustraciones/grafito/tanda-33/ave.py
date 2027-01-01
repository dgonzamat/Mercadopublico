from PIL import Image,ImageDraw,ImageFilter
import random
W,H=1800,700;r=random.Random(2);a=Image.new('L',(W,H),205);d=ImageDraw.Draw(a)
# mancha oscura dentada
P=[(620,0)]
for i in range(26):P.append((560+i*26+r.randint(-10,10),150+ (i%2)*70+r.randint(-25,25)))
P+=[(1260,0)];d.polygon(P,fill=70)
for i in range(30):x=560+r.random()*640;d.polygon([(x,300+r.random()*40),(x+18,300),(x+30,420+r.random()*80)],fill=90)
# ave boca abajo (ibis): cuerpo, cuello en S, pico curvo, patas hacia arriba
b=Image.new('L',(W,H),0);e=ImageDraw.Draw(b)
e.ellipse((860,210,1180,390),fill=255);e.polygon([(1150,250),(1330,180),(1300,320),(1150,360)],fill=255)
Q=[(900,330),(850,400),(830,460),(850,520),(890,560)]
for i in range(len(Q)-1):
    for k in range(40):t=k/40;x=Q[i][0]*(1-t)+Q[i+1][0]*t;y=Q[i][1]*(1-t)+Q[i+1][1]*t;e.ellipse((x-30,y-30,x+30,y+30),fill=255)
e.ellipse((855,520,945,610),fill=255)
for k in range(60):t=k/60;x=870-150*t;y=575-10*t-95*t*t;w=15*(1-t)+3;e.ellipse((x-w,y-w,x+w,y+w),fill=255)
e.line([(1000,230),(990,90),(1040,40)],fill=255,width=16);e.line([(1060,230),(1075,80),(1120,40)],fill=255,width=16)
a.paste(120,(0,0),b);d=ImageDraw.Draw(a);d.arc((900,240,1160,360),190,350,fill=70,width=10);d.ellipse((888,560,904,576),fill=20)
# follaje y suciedad, remaches
for i in range(16):x=1180+i*16;d.line([(x,690),(x-30+r.randint(-30,40),520+r.randint(0,60))],fill=90,width=9)
for i in range(60):x,y=r.random()*W,r.random()*H;s=r.randint(5,40);d.ellipse((x,y,x+s*2,y+s*.6),fill=r.randint(140,185)) if x<520 or x>1400 else 0
for x in range(40,W,90):
    for y in(24,H-24):d.ellipse((x-7,y-7,x+7,y+7),fill=60)
d.line([(430,0),(440,H)],fill=150,width=8);d.line([(1420,0),(1410,H)],fill=150,width=8)
a.filter(ImageFilter.GaussianBlur(1.5)).convert('RGB').save('ave.png')
