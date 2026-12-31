from junta2 import *;from grisfuego import fuego
def f(A):
    h=A.shape[0];y=np.arange(h)[:,None];G=A*np.where(y<215,.30,.62)
    for x,y_,s_,k in((735,262,44,3),(800,255,62,5),(860,262,38,6)):G=fuego(G,x,y_,s_,14,k)
    return G
rehace('girardeau',f)
