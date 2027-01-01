import sys
from PIL import Image
F=[Image.open(f).convert('RGB') for f in sys.argv[2:]];[i.thumbnail((1000,1000)) for i in F]
S=Image.new('RGB',(2000,750*((len(F)+1)//2)),'white')
for k,i in enumerate(F):S.paste(i,(k%2*1000,k//2*750))
S.save(sys.argv[1])
