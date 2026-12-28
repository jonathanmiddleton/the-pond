"""The price of a promise. Place beside a-quarter-of-an-eye.py.
Python 3.12, python-flint 0.9.0, assertions enabled.
Geometry in columns, communication in thousandths. No rounding on the way.
"""
import runpy
from pathlib import Path
from flint import arb as A, acb, ctx
ctx.prec=128
if not __debug__:raise RuntimeError("Enable assertions")
def v(n):return A(str(n))
N=4096
tail=v(".071")
W=v("43.5")
def lens(degrees):
    s,c=(A.pi()*v(degrees)/180).sin_cos()
    return s,c,(A(73)/4-12*s).sqrt()
seven=lens("210")
snail=lens("155.95")
daisy=lens("118.5")
D,H,J=(s[2]for s in (seven,snail,daisy))
def time(d,z):return (d*d+(z/1000)*(z/1000)).sqrt()
def light(data,place,hand,short):
    s,c,d=place
    def project(modes):
        x,y=modes[short]
        return 1000*(hand*s*acb(x[0],-x[1])+c*acb(y[0],-y[1]))
    return [project(p)for w,p in data]
def shift(data,b,advance):
    return [x*acb(0,w*advance).exp()for x,(w,_)in zip(b,data)]
def sweep(a):return sum(map(abs,a))+tail
def support(a,b,k):
    return sum(abs(y+k*x)for x,y in zip(a,b))+(1+abs(k))*tail
def high(data,a,hand):
    # Carry a positive X out of the large branch. At X > 43.5,
    # the true height at the first threshold must exceed 33.5.
    b=light(data,daisy,hand,1)
    t=time(D,W-10)-time(J,A(10))
    k=v("1.046")if hand==1 else v("-.905")
    bill=support(a,shift(data,b,t),k)
    gap=abs(k)*(W-10)-bill-10
    assert gap>0
    print("High",hand,gap.str(6))

def above(data,a,b,x,y,k):
    # Exclude the north-east corner [x,infinity) x [y,infinity).
    x=v(x)-10;y=v(y)-10;k=v(k)
    assert k>=0
    val=support(a,shift(data,b,time(D,x)-time(H,y)),k)
    gap=y+k*x-val
    print("Above",(x+10).str(6),(y+10).str(6),gap.str(6))
    assert gap>0

def rising(a,b,z):
    # Minimum on the upper arc at first height z, up to the
    # certified limits for the small waves. Upper means in B.
    R=abs(a[0])
    u=sweep(a[1:])
    m=b[0]/a[0]
    g=abs(m.imag)*R
    assert abs(z)+u<R
    def f(x):
        p=x/R
        return m.real*x+g*(1-p*p).sqrt()
    n=6
    vals=[]
    for i in range(n):
        t=z+(2*i-n)*u/n
        h=2*u/n
        k=(f(t)-f(t+h))/h
        vals.append(f(t)+k*(t-z)-support(a[1:],b[1:],k))
    return min(t.lower()for t in vals)
def below(data,a,b,w,x,y,minimum=0):
    # Exclude sign-adjusted X <= x and minimum <= Y <= y
    # under |X| <= w, for the short lift under test.
    x,y=v(x),v(y)
    l,r=-v(w)-10,x+10
    assert l<r
    limit=y+10
    allowance=v(".18")
    regions=[(l,l,min(A(0),r)+allowance)]
    if r>0:regions.append((r,-allowance,r))
    gaps=[]
    for anchor,lo,hi in regions:
        line=shift(data,b,time(D,anchor)-time(H,limit))
        for z in (lo,hi):
            # Concavity in z handles the whole interval.
            gap=rising(a,line,z)-limit
            gaps.append(gap.lower())
            # The other arc is too low for the reported range.
            assert rising(a,line,-z)>13-minimum
    print("Below",x.str(5),y.str(6),min(gaps).str(6))
    assert all(t>0 for t in gaps)
def proof(data):
    assert len(data)==N
    assert A(290)/(N-1)<tail
    assert 580*(v(".0535")**2)/(2*D)<v(".18")
    assert 580*(v(".18")**2)/(2*H)<3
    for hand in (1,-1):
        a=light(data,seven,hand,0)
        b=light(data,snail,hand,0)
        assert sweep(a)+10<29
        assert sweep(b)+10<v("27.1")
        # Long lift. Four upper corners, with one slope per bow.
        for x,y,s,t in [
          ("25.9","15.2","1.63","1.29"),
          ("23.2","18.1","1.16",".96"),
          ("20.3","20.7",".97",".795"),
          ("16.2","23.4",".74",".55")]:
            above(data,a,b,x,y,s if hand==1 else t)
        # The four snails. A positive arrival of at least 23 paired
        # with X >= 17 or -X >= 22 is excluded on the long lift.
        above(data,a,b,"17","23",".78" if hand==1 else ".595")
        above(data,[-x for x in a],b,"22","23",".875" if hand==1 else ".756")
    for hand in (1,-1):
        a=light(data,seven,hand,1)
        high(data,a,hand)
        b=light(data,snail,hand,1)
        if hand==1:
            below(data,a,b,"43.5","22","120")
            for x,y in [("43.5","106.8"),("-1","130"),("-33","136.45")]:
                below(data,a,b,"43.5",x,y)
        else:
            above(data,a,b,"-17","119",".72")
            below(data,a,b,"43.5","17","24",23)
            for x,y,k in [("-1","106.8",".77"),("-33","130",".68"),
                          ("-43.5","136.45",".64")]:
                above(data,a,b,x,y,k)
            for x,y in [("29","15.2"),("25.9","18.1"),("23.2","20.7"),
                        ("20.3","23.4"),("16.2","27.1")]:
                below(data,a,b,"29",x,y)
    photographs(data)
    print("The penny there and sixteen messages home.")

# Each row is one allowed photograph. Lifts 0 and 1 are long,
# 2 goes to eleven, 3 to one. X and the two options B and C follow.
cards=[
    (3,"29.101",-40,119,-50),
    (0,"147.971",0,-23,0),
    (2,"44.481",40,119,-50),
    (2,"439.202",0,150,0),
    (3,"256.653",0,74,0),
    (2,"235.680",100,-140,-100),
    (3,"598.537",100,-140,100),
    (2,"557.055",-100,140,100),
    (3,"164.734",-100,140,-100),
    (0,"545.711",0,0,0),
    (3,"455.373",40,12,50),
    (3,"96.525",-40,-16,-50),
    (0,"45.839",0,16,0),
    (0,"147.954",0,-19,0),
    (1,"335.636",0,19,0),
    (1,"233.539",0,-21,0),
    (0,"45.836",0,21,0),
    (3,"436.667",-40,-25,-50),
    (3,"172.930",40,25,50),
    (2,"213.112",-40,-116,50),
    (2,"44.487",40,116,-50),
    (2,"449.436",-40,-133,50),
    (2,"430.686",40,133,-50),
    (3,"321.650",40,-116,50)
]
def returned(y):
    if -24<=y<=-23 or 119<=y<=120:return 0
    r=abs(y)
    # The sixteen returns, treating S as zero and D as one.
    for edge,n in [(1520,1),(1810,2),(2070,4),(2340,6),
                   (2710,8),(10680,14),(13000,10),(13645,12)]:
        if r*100<=edge:return n+int(y>0 and n in (2,4,6,8,10,12))
    return 15
def receive(x,n):
    if n==0:return 3 if x<-17 else 2 if x>22 else 0
    if n==1:return 0 if abs(x)<=29 else 3
    if n==14:return 3
    if n==15:return 2
    z=x if n%2 else -x
    k=n//2
    if k<5:return 0 if abs(x)<=29 and z*10<=[0,259,232,203,162][k] else 3
    return 3 if z<=(-1 if k==5 else -33)else 2
def photographs(data):
    names=set()
    out={}
    places=[seven,snail,daisy]
    for idx in range(4):
        for j,place in enumerate(places):
            out[idx,j]=light(data,place,1 if idx%2==0 else -1,idx//2)
    top=A(0)
    for idx,T,x,y,h in cards:
        for j,z in enumerate((x,y,h)):
            d=places[j][2]
            b=out[idx,j]
            # Evaluate at flight time for the printed height.
            u=shift(data,b,v(T)-time(d,A(z)))
            error=(abs(A(z)-sum(t.real for t in u))+tail)/(1-v(".58")*v(".18")/d)
            assert error<10
            top=top.max(error)
        if abs(x)>43.5:
            ans=2 if x*h<0 else 3
        else:
            n=returned(y)
            names.add(n)
            ans=receive(x,n)
        assert ans==(idx if idx>=2 else 0)
    assert names==set(range(16))
    print("All 24 prints, worst allowance",top.str(8))

def solve(base):
    rows=list(base['modes'](N))
    waves=list(base['table'](rows))
    base['tail']()
    base['direction'](rows,waves[:512])
    base['bounded'](waves[:512])
    proof([(r[2],p)for r,p in zip(rows,waves)])
if __name__=='__main__':
    solve(runpy.run_path(str(Path(__file__).with_name("a-quarter-of-an-eye.py"))))
