python3 -c "
import sys;from PIL import Image
ns=sys.argv[1:];s=Image.new('RGB',(1000,685*len(ns)))
for i,n in enumerate(ns):s.paste(Image.open(n+'.jpg').convert('RGB').resize((1000,683)),(0,i*685))
s.save('h.png')" "$@"
