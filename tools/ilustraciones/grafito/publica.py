"""publica.py <repo> <carpeta con jpg a grafito y fichas.json>
fichas.json: {id: {"jpg": "x.jpg", "title": "Recreación · …", "title_en": "Recreation · …", opcional: description, description_en, base: {"autor","licencia","file"}}}
Hace el WebP, cambia el -esquema.png por la recreación en la ficha (o la agrega primera) y borra los -esquema*.png."""
import json,sys,os,re,glob
from PIL import Image
R,C=sys.argv[1:3];F=json.load(open(C+'/fichas.json'))
for i,f in F.items():
    a=Image.open(C+'/'+f['jpg']).convert('L');a=a.resize((960,round(a.height*960/a.width)),3);o=f'{R}/web/public/pursue/{i}-recreacion.webp'
    for q in range(50,24,-5):
        a.save(o,quality=q,method=6)
        if os.path.getsize(o)<110000:break
    e=dict(src=f'/pursue/{i}-recreacion.webp',type='image',role='contexto',title=f['title'],title_en=f['title_en'])
    for k in('description','description_en'):
        if f.get(k):e[k]=f[k]
    b=f.get('base')
    e['source']='Dibujo de UAP Codex'+(f" a partir de una foto de {b['autor']}, Wikimedia Commons" if b else '');e['source_en']='UAP Codex drawing'+(f" based on a photo by {b['autor']}, Wikimedia Commons" if b else '')
    if b:e['license']=b['licencia'];e['fallbackUrl']='https://commons.wikimedia.org/wiki/File:'+b['file']
    p=f'{R}/web/data/cases/{i}.json';s=open(p).read();d=json.loads(s);docs=d.get('documents') or []
    k=next((n for n,x in enumerate(docs) if '-esquema' in x['src'] or '-recreacion' in x['src']),None)
    assert e['title'].startswith('Recreación · ') and e['title_en'].startswith('Recreation · ')
    ind=re.search(r'\n( +)"id"',s).group(1);bl=lambda x,n:('\n'+ind*n).join(json.dumps(x,ensure_ascii=False,indent=len(ind)).split('\n'))
    if k is not None and bl(docs[k],2) in s:s=s.replace(bl(docs[k],2),bl(e,2))
    elif k is not None:docs[k]=e;d['documents']=docs;s=json.dumps(d,ensure_ascii=False,indent=len(ind))+'\n';print('REESCRITA',i)
    elif docs:s=re.sub(r'"documents": \[\n',lambda m:m.group(0)+ind*2+bl(e,2)+',\n',s,count=1)
    else:s=s.rstrip()[:-1].rstrip()+',\n'+ind+'"documents": [\n'+ind*2+bl(e,2)+'\n'+ind+']\n}\n'
    json.loads(s);open(p,'w').write(s)
    for x in glob.glob(f'{R}/web/public/pursue/{i}-esquema*.png'):os.remove(x)
    print(i,q,os.path.getsize(o)//1000,'KB')
