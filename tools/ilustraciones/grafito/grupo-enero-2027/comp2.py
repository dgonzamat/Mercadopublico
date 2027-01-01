from pega import *
P=sys.argv[1];B='/tmp/w/b2/'
pega(B+'rd71.jpg',P+'vins.png','/tmp/ref/bl/c_vins.png',crop=(.12,.22,1,1),pre=lambda f:np.where(np.arange(f.shape[0])[:,None]/f.shape[0]>.655,np.clip(f*1.35+.10,0,1),f))
def t(f):
    h,w=f.shape;y=np.arange(h)[:,None]/h;return np.where(y>.5,np.clip(f*1.25+.06,0,1),f)
pega(B+'lb2.jpg',P+'tasma.png','/tmp/ref/bl/c_tasma.png',pre=t,crop=(.04,.0,1,1))
