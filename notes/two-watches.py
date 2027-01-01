"""At the pond, a little before noon. Python 3.8 or later. No packages.
Every interval endpoint is an integer multiple of 10**-40.
Floating point is used only to print approximate sizes at the end.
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

def pond(n):
    cosine=[trig(pi*j/n,False) for j in range(2*n)]
    a=[whole(0)]+[2-cosine[j]*2 for j in range(1,n)]
    # Product of one normalised cosine at the corner and at coordinate k.
    def row(j,k):
        if j==0:return whole(1)/n
        return (cosine[(j*k)%(2*n)]+cosine[(j*(k+1))%(2*n)])/n
    curves=[]
    for j in range(n):
        for i in range(n):
            if i+j==0:continue
            mu=a[i]+w*a[j]
            both=[row(i,k)*row(j,l) for l in range(n) for k in range(n)]
            curves.append((mu,both))
    return curves
glyphs=dict(zip('GRENCLA',[0x78b7,0xe9e9,0xfe8f,0x9db9,0x7887,0x888f,0x69f9]))
def margin(letter,x):
    diffs=[v.lo if glyphs[letter]&(1<<(15-i)) else -v.hi for i,v in enumerate(x)]
    assert len(x)==16 and min(diffs)>0
    return min(diffs)

def watches():
    delta,t1,t2,t3,t4,t5=[2303715,16306087,108623227,274046153,276770304,283769972]
    curves=pond(8)
    gaps=[]
    for word,lag in [('GREEN',0),('CLEAR',delta)]:
        for letter,t in zip(word,(t1,t2,t3,t4,t5)):
            now=t+lag
            table=[whole(0)]*64
            for mu,b in curves:
                u=root(mu)
                s=-u*trig(u*now/8)
                table=[v+s*c for v,c in zip(table,b)]
            assert max(v.hi-v.lo for v in table)<D//10**25
            pane=[table[x+8*y] for y in (0,3,4,7) for x in (0,3,4,7)]
            gap=margin(letter,pane)
            gaps.append(gap)
            print(now,letter,'margin',round(gap/D,10))
    assert min(gaps)*10**6>388*D

signs=[["+--+----+++--++",[-264,119,37,38,37,-37,-37,-158,37,-208,62,298,-37,37,37,39 ]],
["---+-----++++-+",[71,91,151,-71,71,-71,-485,115,428,538,228,-928,188,-597,-184,455 ]],
["-+-+-+--+-+-+-+",[100,100,100,100,100,100,100,-100,100,-448,-522,-484,100,100,454,100 ]],
["++--++-+-+---+-",[32,32,32,150,600,32,32,-1008,32,-253,-207,-174,32,32,32,604 ]],
["-----++-++---++",[190,-428,-376,172,65,346,-65,65,65,-101,737,107,65,-65,-840,63]]]
def short_gap():
    curves=pond(4)
    for a,b,(choice,nums) in zip('GREEN','CLEAR',signs):
        assert len(nums)==16 and sum(nums)==0 and max(map(abs,nums))<2000
        assert len(choice)==15 and set(choice)=={'+','-'}
        p=[whole(z)/1000 for z in nums]
        g=margin(a,p)
        r=p
        for sign,(mu,both) in zip(choice,curves):
            s=-mu if sign=='+' else mu
            r=[x+s*y for x,y in zip(r,both)]
        h=margin(b,r)
        print(a+b,round(g/D,6),round(h/D,6))
        assert min(g,h)*1000>29*D

if __name__=='__main__':
    watches()
    short_gap()
