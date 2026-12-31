"""A four-pulse sitting. First sample sheets. Brightness per turn at the end of the exposure."""
from math import pi,cos
import numpy as np
from PIL import Image
R=-cos(6*pi/11)/cos(2*pi/11)
D=1/(2*(1+R))
def arcs(n):
    assert n%11==2 and n!=0
    for j,w in enumerate((1,R,R,1)):
        start=j*2/11
        end=start+n*D/60
        yield min(start,end),max(start,end),60*w/abs(n)
def density(n,x):
    return sum(w*(np.floor(x-a)-np.floor(x-b)) for a,b,w in arcs(n))
def recover(n):
    X=sorted(sum(([u%1,v%1] for u,v,w in arcs(n)),[]))
    assert len(set(X))==8
    x=np.array(X+[X[0]+1])
    centres=(x[1:]+x[:-1])/2
    w=density(n,centres)
    d=np.diff(x)
    assert abs(w@d-1)<1e-11
    assert abs(w@(np.exp(2j*pi*centres)*np.sinc(d)*d))<1e-11
    z=max(abs(w-np.roll(w,1)))
    k=round(60/z)
    assert (k if k%11==2 else -k)==n
    return min(d),min(w),max(w),z
def plate(n,r=170):
    # A simple contact print. Exact angular integral is in recover(), which never uses the picture.
    a=np.arange(-r,r)+.5
    x,y=np.meshgrid(a,a)
    angle=np.arctan2(x,-y)/(2*pi)
    rad=np.hypot(x,y)
    latent=density(n,angle)
    t=rad-r*.77
    l=1-np.exp(-.3*latent*np.exp(-t*t/35))
    return np.array([9,21,37])+l[:,:,None]*np.array([245,206,131])
if __name__=='__main__':
    for t in range(-1000,1001):recover(2+11*t)
    print('2001 identifiable dials')
    order=[2,-9,13,-20,24,-31,35,-42,46,-53,57,145]
    print('turns, least interval, min, max and jump')
    for n in order: print(n,*recover(n))
    im=np.vstack([np.hstack([plate(n) for n in order[k:k+4]]) for k in range(0,len(order),4)])
    Image.fromarray(im.clip(0,255).astype('uint8')).save('the-twelve-sittings.png')
