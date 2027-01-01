"""Rehearse every construction in The missing time with rational watches.
Then make a separate census of short walks, without assuming the proof.
"""
from fractions import Fraction as F
from itertools import accumulate, product
from collections import defaultdict

def shift(v,s):
    return tuple(u+s for u in v)

def drop(v,j):
    return v[:j]+v[j+1:]

def start(d,p,m,l):
    # Start at (0,0), then move everything so both books begin at 0.
    t=tuple(accumulate(d,initial=F(0)))
    x=tuple(accumulate(p,initial=F(0)))
    a=drop(tuple(i+j for i,j in zip(t,x)),m)
    b=drop(tuple(i-j for i,j in zip(t,x)),l)
    moment=-(a[0]+b[0])/2
    pos=-(a[0]-b[0])/2
    return (shift(a,-a[0]),shift(b,-b[0])),moment,pos

def trial(n,v,fast):
    k=n-1
    straight=[v]*k
    if fast:
        w=2*v-1
        roles=[(k,1,straight,0),(0,1,straight,-(1+v)/2),
               (0,k,[w]+straight[1:],-v)]
        if n==3:roles.append((k,0,straight[:-1]+[w],-(1-v)/2))
    else:
        roles=[(0,0,straight,-1),(k,k,straight,0),
               (0,k,straight,-(1+v)/2),(k,0,straight,-(1-v)/2)]
    times=set()
    records=set()
    road=F(4*n)
    before=after=road/v
    for m,l,steps,dt in roles:
        obs,t,x=start([1]*k,steps,m,l)
        assert t==dt
        t+=before
        x+=road/2
        assert 0<x/t<=v
        assert 0<(road-x-sum(steps))/(after+n-dt-k)<=v
        assert 0<min(steps)<=max(steps)<=v<1
        tx=[(t,x)]
        for p in steps:
            t+=1
            x+=p
            tx.append((t,x))
        a=tuple(t+x for i,(t,x) in enumerate(tx) if i!=m)
        b=tuple(t+road-x for i,(t,x) in enumerate(tx) if i!=l)
        assert a==shift(obs[0],before+road/2) and b==shift(obs[1],before+road/2)
        times.add(tx[0][0])
        records.add((a,b))
    assert len(records)==1 and len(times)==len(roles)

def census(n,cap,allowed):
    high=0
    for gaps in product((2,3,4),repeat=n-1):
        d=defaultdict(dict)
        for steps in product(*(range(1,int(g*cap)+1) for g in gaps)):
            for i,j in product(range(n),repeat=2):
                if not allowed and i==j:continue
                books,t,_=start(gaps,steps,i,j)
                key=d[books]
                assert key.setdefault(t,(i,j))==(i,j)
                high=max(high,len(key))
    ceiling=4 if allowed or (n==3 and cap>F(1,2)) else (2 if cap<=F(1,2) else 3)
    assert high<=ceiling
    return high

for n in [*range(3,24),60,100,1000]:
    for v in [F(1,340),F(1,2),F(500001,1000000),F(2,3),F(999,1000)]:
        trial(n,v,False)
        if v>F(1,2):trial(n,v,True)
print('Rational casts fit. n=3 through 23, 60, 100, 1000.')
print('Small independent census. Gaps in {2,3,4}, positive integer steps.')
for n in [3,4,5]:
    for cap in [F(1,2),F(2,3)]:
        print(n,'strokes. Limit',cap,'different lapses',census(n,cap,False),
            'either kind',census(n,cap,True),flush=True)
