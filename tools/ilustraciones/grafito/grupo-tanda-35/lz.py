"""lapiz.py con otra viñeta: lz.py entrada salida 'cx,cy,rx,ry,borde' (fracciones; por omisión .5,.55,.56,.6,.38)"""
import sys,os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../lapiz.py')).read()
cx,cy,rx,ry,b=sys.argv.pop(3).split(',')
v='rr=np.sqrt(((xx-w*.5)/(w*.56))**2+((yy-h*.55)/(h*.6))**2)';assert v in s and '(1.05-rr)/.38' in s
s=s.replace(v,f'rr=(abs((xx-w*{cx})/(w*{rx}))**3+abs((yy-h*{cy})/(h*{ry}))**3)**(1/3)').replace('(1.05-rr)/.38',f'(1.05-rr)/{b}')
exec(compile(s,'lapiz','exec'))
