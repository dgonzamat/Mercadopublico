"""pag.py File... : página de Commons -> miniaturas, autor, licencia, fecha."""
import subprocess,sys,time,urllib.parse as u,re,html
for a in sys.argv[1:]:
    f=u.unquote(a).replace(' ','_')
    for t in range(5):
        p=subprocess.run(['curl','-sL','-A','Mozilla/5.0 (X11; Linux x86_64) Chrome/120','https://commons.wikimedia.org/wiki/File:'+u.quote(f)],capture_output=True,text=True).stdout
        if 'mw-content' in p:break
        time.sleep(20)
    print('##',f);print('  orig',re.findall(r'([\d,]+ × [\d,]+ pixels)',p)[:1],'thumbs',sorted(set(re.findall(r'https://upload[^"\s]+?/(\d+)px-',p))),re.findall(r'<meta property="og:image" content="([^"]+)"',p)[:1])
    tx=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',p)));tx=re.sub(r'\s+',' ',tx)
    for k in('Description ','Date ','Author '):
        i=tx.find(k,tx.find('Summary'));print('  ',tx[i:i+190])
    print('  LIC',sorted(set(re.findall(r'creativecommons\.org/(?:licenses|publicdomain)/[a-z0-9./-]+',p))),'PD' if 'public domain' in tx else '')
    time.sleep(7)
