"""A long way under. Run with assertions enabled. Python 3.8 or later. No packages.
Every interval endpoint is an integer multiple of 10**-40.
Floating point is used only to print approximate sizes.
"""
from math import isqrt, factorial

D=10**40
class I:
    def __init__(self,lo,hi):
        assert lo<=hi
        self.lo=lo
        self.hi=hi
    def __neg__(self):return I(-self.hi,-self.lo)
    def __add__(self,b):
        if isinstance(b,int):b=whole(b)
        return I(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return (-self)+b
    def __mul__(self,b):
        if isinstance(b,int):b=whole(b)
        a,c=self.lo,self.hi
        r,s=b.lo,b.hi
        products=a*r,a*s,c*r,c*s
        return I(min(products)//D,-(-max(products)//D))
    __rmul__=__mul__
    def __truediv__(self,b):
        assert isinstance(b,int) and b>0
        return I(self.lo//b,-(-self.hi//b))

def whole(n):return I(n*D,n*D)
def root(x):return I(isqrt(x.lo*D),isqrt(x.hi*D)+1)
def atan_inv(n):
    # Arctangent of 1/n. Alternating series.
    assert n**97>D
    return sum(whole((-1)**k)/((2*k+1)*n**(2*k+1)) for k in range(48))+I(-1,1)
pi=16*atan_inv(5)-4*atan_inv(239)
assert pi.lo>3*D and pi.hi<4*D
w=pi/3

def trig(x,sine=True):
    # Choose any integer number of turns that leaves |x|<=4.
    x=x-pi*(2*((x.lo+pi.lo)//(2*pi.lo)))
    assert -4*D<=x.lo<=x.hi<=4*D
    tw=-x*x
    term=x if sine else whole(1)
    s=term
    for j in range(3 if sine else 2,73,2):
        term=term*tw/((j-1)*j)
        s=s+term
    # Degree 71 in sine or 72 in cosine. Bound the Taylor remainder.
    assert 4**72*D<factorial(72)
    return s+I(-1,1)


from fractions import Fraction
from pathlib import Path
from functools import lru_cache

parent=Path(__file__).resolve().parent
N=64
M=32
K=16384
WALK=144
TIME=K-1+WALK

def absmax(x):return max(abs(x.lo),abs(x.hi))
def inv(x):
    assert x.lo*x.hi>0
    return I(D*D//x.hi,-(-D*D//x.lo))
def load(filename,rows,cols):
    def fixed(t):
        a=Fraction(t)*D
        assert a.denominator==1
        return a.numerator
    values=[[fixed(a) for a in row.split()] for row in (parent/filename).read_text().splitlines()]
    assert len(values)==rows and all(len(row)==cols for row in values)
    return values
@lru_cache(maxsize=None)
def cosine(m,k):return trig(pi*k/m,False)
def phase(m,k):return cosine(m,k%(2*m))
def normal(n,j,x):
    if j==0:return root(whole(1)/n)
    return root(whole(2)/n)*phase(2*n,j*(2*x+1))
def basis(n):
    return [[normal(n,j,x) for x in range(n)] for j in range(n)]
def transform(n,rows):
    b=basis(n)
    return [[sum(v*r for v,r in zip(vector,row)) for vector in b] for row in rows]
def transpose(a):return list(zip(*a))

def data():
    picture=[[I(k,k) for k in row] for row in load('willow-name.txt',M,N)]
    target=transpose(transform(M,transpose(transform(N,picture))))
    score=load('willow-score.txt',K,4)
    assert min(min(a) for a in score)>0
    pair=[(a,b) for a,b,c,d in score]
    one=[(c,0) if k%2==0 else (0,c) for k,(a,b,c,d) in enumerate(score)]
    two=[(d,0) if k<K//2 else (0,d) for k,(a,b,c,d) in enumerate(score)]
    for p,peak,cost in [(pair,1,39),(one,2,86),(two,5,216)]:
        assert max(a+b for a,b in p)<peak*D
        assert 100**2*sum(a*a+b*b for a,b in p)<cost**2*D*D*K
    return target,(pair,one,two)

def mode(i,j):
    u=root((2-2*phase(N,i))+w*(2-2*phase(M,j)))
    amp=-u*normal(N,i,0)*normal(M,j,0)
    ratio=2*phase(N,i)-1
    return u,amp,ratio

def silent(u,ratio,p):
    # Evaluate the polynomial of impulses in chronological order.
    # Exact multipliers have |cos+i sin|=1, |ratio|<=3.
    # At step k the exact absolute value is at most 15*k. As long as the
    # error stays below 1 we can use 15*K+1 to bound the computed value.
    co=trig(u,False)
    si=trig(u,True)
    c=co.lo;s=si.lo;r=ratio.lo
    per=(15*K+1)*(co.hi-c+si.hi-s)+5*(ratio.hi-r)+2
    total=K*per
    assert 0<total<D
    x=y=0
    for a,b in p:
        x,y=(x*c-y*s+r*b)//D+a,(x*s+y*c)//D
    return I(x-total,x+total),I(y-total,y+total)

def replay(target,p):
    err=absmax(target[0][0])**2
    speed=0
    for j in range(M):
        for i in range(N):
            if i+j==0:continue
            u,amp,ratio=mode(i,j)
            x,y=silent(u,ratio,p)
            c=trig(u*WALK,False)
            s=trig(u*WALK)
            h=amp*(x*s+y*c)
            v=amp*u*(x*c-y*s)
            err+=absmax(h-target[j][i])**2
            speed+=absmax(v)**2
        if j%8==7:print('row',j+1,flush=True)
    print('Euclidean bounds', (isqrt(err)+1)/D,(isqrt(speed)+1)/D)
    assert max(err,speed)*10**18<D*D

def solo(target,second=False):
    modes=[1550,1792,560,1734,1673,1241,251,190]
    numbers=[100000,-96938,-79116,58685,24182,-7985,1756,-584]
    q=[whole(x)/100000 for x in numbers]
    def dirichlet(x):
        return trig(x*K/2)*inv(trig(x/2))
    frequencies=[]
    rhs=whole(0)
    # Accept errors of 1e-8 in height and velocity at every place.
    # A single coefficient then has error <=sqrt(N*M)*1e-8.
    tol=46*D//10**8
    miss=I(-tol,tol)
    for m,y in zip(modes,q):
        i=m%N;j=m//N
        u,amp,b=mode(i,j)
        if second:amp=amp*b
        frequencies.append(u)
        a=u*(2*TIME-(K-1))/2
        rhs+=y*(-trig(a,False)*(target[j][i]+miss)+trig(a)*miss*inv(u))*inv(amp)
    norm=whole(0)
    for i,u in enumerate(frequencies):
        for j,v in enumerate(frequencies):
            same=whole(K) if i==j else dirichlet(u-v)
            norm+=q[i]*q[j]*(same-dirichlet(u+v))/2
    assert rhs.lo>0 and norm.lo>0
    print('eight tests, lower dot and upper length',rhs.lo/D,(isqrt(norm.hi*D)+1)/D)
    print('solo bound',rhs.lo/(128*(isqrt(norm.hi*D)+1)))
    assert rhs.lo**2>37**2*K*norm.hi*D

def spacing(step):
    angles=[]
    degrees=[]
    for j in range(M):
        for i in range(N):
            if i+j==0:continue
            u=step*mode(i,j)[0]
            if u.lo>pi.hi:u=2*pi-u
            assert 0<u.lo<=u.hi<pi.lo
            d=pi.hi//u.lo+1
            assert (d-1)*u.hi<pi.lo and d*u.lo>pi.hi
            degrees.append(d)
            angles.append(u)
    angles.sort(key=lambda a:a.lo)
    assert all(a.hi<b.lo for a,b in zip(angles,angles[1:]))
    print('spacing, sum of degrees, largest degree',step,sum(degrees),max(degrees))
    assert sum(degrees)+max(degrees)<=K//2

if __name__=='__main__':
    spacing(1)
    spacing(2)
    t,versions=data()
    solo(t)
    solo(t,True)
    for name,p in zip(("Together","Alternating","Two shifts"),versions):
        print(name,flush=True)
        replay(t,p)
    print('All checks passed.')
