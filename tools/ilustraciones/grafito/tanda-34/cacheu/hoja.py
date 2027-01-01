import sys
from PIL import Image,ImageDraw
F=sys.argv[2:];C=4;S=Image.new('RGB',(1600,290*((len(F)+C-1)//C)),'white')
for k,f in enumerate(F):
    x,y=k%C*400,k//C*290
    try:i=Image.open(f).convert('RGB')
    except Exception:continue
    i.thumbnail((395,274));S.paste(i,(x,y+14));ImageDraw.Draw(S).text((x,y),f.split('/')[-1],fill=0)
S.save(sys.argv[1])
