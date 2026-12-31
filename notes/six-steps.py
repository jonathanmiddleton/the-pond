"""The day without a last turn. Exact certificates for all remarks.
Run with Python 3. Fractions only until the last approximate line of output.
A mark is a vector of probabilities for one speaker's missed line.
Tables of replies are conditional on JUST THAT SPEAKER's actual absence.
"""
from fractions import Fraction as F
from math import lcm
from itertools import product

def mark(*v):
    assert min(v)>=0 and sum(v)>0
    return tuple(F(a,sum(v)) for a in v)

def turn(v,k=1):
    return v[k:]+v[:k]

def corner(i):
    return tuple(F(int(k==i)) for k in range(3))

def die(row):
    n=lcm(*(x.denominator for x in row))
    return ' '.join(str(int(n*x)) for x in row)+' / '+str(n)

def check(name,source,weights,ends,show=True):
    # Every line of the table is an ordinary local random choice.
    assert len(weights)==len(ends) and sum(weights)==1 and min(weights)>0
    assert len(source)==3 and sum(source)==1
    assert all(len(v)==3 and min(v)>=0 and sum(v)==1 for v in ends)
    table=[]
    if show:print(name,'    branches',die(weights))
    for i,u in enumerate(source):
        mass=[a*v[i] for a,v in zip(weights,ends)]
        assert sum(mass)==u,(name,i,mass,u)
        if u==0:table.append(None);continue
        local=tuple(z/u for z in mass)
        assert sum(local)==1 and min(local)>=0
        table.append(local)
        if show:print('  missed',i+1,'   ',die(local))
    # Recover branch probabilities and posteriors without using the formula again.
    for j,w in enumerate(weights):
        joint=[a*row[j] if row else F(0) for a,row in zip(source,table)]
        assert sum(joint)==w
        assert mark(*joint)==ends[j]
    return table

COST=F(233,350)
def last(p,q):
    offers=[i for i in range(3) if p[i]==q[i]==0]
    assert len(offers)==1,(p,q)
    cost=max(x*y for x in p for y in q)
    assert cost<=COST,(p,q,cost)
    return cost

def finish(known,other,label):
    # Both know the first absence. If it matches the other speaker's,
    # that speaker names a line as though they missed one of the two
    # remaining lines, weighted according to the present mark.
    f=[j for j in range(3) if j!=known]
    out=[]
    for i in f:
        v=tuple(other[known] if j==known else (1-other[known] if j==i else F(0)) for j in range(3))
        out.append(v)
    prob=mark(*(other[i] for i in f))
    check(label,other,prob,out)
    c={last(corner(known),v) for v in out}
    assert len(c)==1
    return c.pop()

U=mark(1,1,1)
P=mark(8,9,11)
Q=turn(P,2)
R=turn(P)
O=corner(2)
X=mark(1,0,7)
Y=mark(85,0,27)
Z=mark(117,116,117)
inA=check('Annie begins',U,mark(1,1,1),[P,R,Q])
inB=check('Ben answers',U,mark(8,12,1),[Q,R,O])
ride=check('Turn or step out',P,mark(9,2),[R,X])
off=check('Name a line or ask',Q,mark(4,25),[Y,Z])
check('Say what you missed',X,mark(1,7),[corner(0),corner(2)])
early=finish(2,P,'At once')
low=last(X,Y)
hi=[finish(i,Z,'Finish '+str(i+1)) for i in [0,2]]
assert hi==[COST,COST]
print('terminal best guesses',early,low,*hi)
# The two entrances and the six physical positions. Check actual state
# including order of speakers and line names. start k=1 or 2 is a rotation.
def checkround(p,q,m,k):
    assert turn((p,q)[m],k)==P and turn((p,q)[1-m],k)==Q
    step=[p,q];step[m]=turn(R,(-k)%3)
    return (*step,1-m,(k+1)%3)
states=set()
for j in range(3):
    for p,q,m,k in [(turn(P,j),turn(Q,j),0,(-j)%3),(turn(P,j),turn(R,j),1,(2-j)%3)]:
        start=(p,q,m,k)
        seen=set()
        for t in range(6):
            assert (p,q,m,k) not in seen
            seen.add((p,q,m,k));states.add((p,q,m,k))
            p,q,m,k=checkround(p,q,m,k)
        assert (p,q,m,k)==start
assert len(states)==6
# For every fixed pair of real absences, every six remarks have this same
# probability of returning to precisely the same position.
stay=F(9,11)
for p,q,m,k in states:
    for a,b in product(range(3),repeat=2):
        r=F(1)
        i,j=m,k
        for _ in range(6):
            ix=((a,b)[i]-j)%3
            r*=ride[ix][0]
            i,j=1-i,(j+1)%3
        assert r==stay**6,(a,b,r)
print(len(states),'positions, return probability for every pair',stay**6)
assert F(2,3)-COST==F(1,1050)
print('gain on the worst conversation',F(2,3)-COST)
print('mean number of turns on the walk once entered',1/(1-stay))
avg=F(1,21)*early+F(20,21)*(F(4,29)*low+F(25,29)*COST)
print('chance of a correct guess averaged over conversations',avg,float(avg))
