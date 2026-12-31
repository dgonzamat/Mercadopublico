from junta2 import *
from scipy import ndimage as nd
def f(R):
    h,w=R.shape;y,x=np.mgrid[0:h,0:w];O=np.asarray(Image.open(C+'champ-obj.png'))[...,3]>128;O=O&(y<505)&(x>560)&(x<1010)
    ys,xs=np.nonzero(O);b=ys.max();L,Rr=xs.min(),xs.max();n=nd.gaussian_filter(np.random.default_rng(1).standard_normal((h,w)),(1.2,9));n/=n.std()
    # reflejo quebrado bajo el cuerpo y ondas concéntricas alrededor de cada parte
    col=np.zeros_like(R)
    m=np.zeros_like(R);k=np.arange(b,min(h,b+70))
    for i in k:m[i]=O[max(0,2*b-i)]*(1-(i-b)/70)
    G=R*(1-.55*m*(n>-.1)*(y>b))
    X=x[b-3][O[b-3]]
    for c,a in((X[X<X.mean()].mean(),X[X<X.mean()].size/2),(X[X>=X.mean()].mean(),X[X>=X.mean()].size/2)):
        d=np.hypot((x-c)/1.,(y-b)*5.5);p=(d-a)/17.;z=np.exp(-np.clip(d-a,0,None)/75.)*(d>a)*(y>b-9)
        G=G+z*(.20*np.sin(p*2*np.pi+n*.7))
        e=np.exp(-((d-a-3)/6)**2)*(y>b-3);G=G+(1-G)*.75*e*(n>-.6)
    return np.clip(G,0,1)
rehace('champ',som=0.,delante=f)
