"""baja.py nombre=File ... : baja de Commons a 960 px con reintentos."""
import subprocess,sys,time,urllib.parse as u,os
for a in sys.argv[1:]:
    n,f=a.split('=',1);o=f'/tmp/t34/grafito7/bases/{n}.jpg'
    for t in range(3):
        r=subprocess.run(['curl','-sL','-A','Mozilla/5.0 (X11; Linux x86_64) Chrome/120','-o',o,'-w','%{http_code}','https://commons.wikimedia.org/wiki/Special:FilePath/'+u.quote(u.unquote(f))+'?width='+__import__('os').environ.get('AN','960')],capture_output=True,text=True).stdout
        if r=='200':break
        time.sleep(15)
    print(n,r,os.path.getsize(o),flush=True);time.sleep(3)
