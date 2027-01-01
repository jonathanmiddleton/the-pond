"""Two listeners with perfect clocks. No external libraries.

Compute in milliseconds, using 1 ms of sound as the unit of distance.
A straight walk at constant speed on each piece between listed events.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter

road, finish = 3600, 810000
unit = F(34,100)   # metres, sound moves 340 m/s in this example
N = 13
ids = list(range(N))
steps = [i*1000 + F(i*i,4) for i in ids]  # gaps alone give these offsets
def changes(a):
    return [y-x for x,y in zip(a,a[1:])]
def valid(w):
    t,x = zip(*([(0,0)]+w+[(finish,road)]))
    rates=[340*d/s for s,d in zip(changes(t),changes(x))]
    assert min(changes(t))>0 and min(rates)>=1 and max(rates)<=2
    return [float(a) for a in rates]
def possible(first):
    return [(400000+int(not first)*4+dt,
             (1274+F(15*i,4)) if first else (2274+F(17*i,4)))
            for i,dt in enumerate(steps)]
def heard(w,miss):
    return ([t+x for i,(t,x) in enumerate(w) if i!=miss[0]],
            [t+road-x for i,(t,x) in enumerate(w) if i!=miss[1]])
def labels(m):
    return [i for i in ids if i!=m]
def entries(m,n):
    return [(labels(m).index(i)+1,labels(n).index(i)+1)
            for i in ids if i not in (m,n)]

def recover(a,b):
    # Exhaust all locations of the two lapses, including a common lapse.
    # Work from observations, gap list and road only. Do not assume a tempo,
    # a place to begin ringing, or a constant walking speed.
    reject=Counter()
    solutions={}
    for m,n in product(ids,repeat=2):
        aa=dict(zip(labels(m),a))
        bb=dict(zip(labels(n),b))
        moments={(aa[i]+bb[i]-road)/2-steps[i] for i in aa.keys() & bb.keys()}
        if len(moments)!=1:
            reject['inconsistent start times']+=1
            continue
        t0=moments.pop()
        assert m!=n, 'a doubly missed stroke needs its own position test'
        w=[]
        for i,s in enumerate(steps):
            t=t0+s
            xs=[]
            if i in aa:xs.append(aa[i]-t)
            if i in bb:xs.append(t+road-bb[i])
            assert len(set(xs))==1
            w.append((t,xs[0]))
        assert heard(w,(m,n))==(a,b)
        valid(w)
        solutions[m,n]=w
    print('rejected',dict(reject))
    assert sum(reject.values())+len(solutions)==N*N
    return solutions

def main():
    x,y=possible(True),possible(False)
    a,b=heard(x,(0,12))
    assert (a,b)==heard(y,(12,0))
    assert len(set(changes(a)+changes(b)+changes(steps)))==34
    assert all(changes(u)==changes(steps) for u in [[t for t,z in x],[t for t,z in y]])
    print('gaps of the bell (ms)',*map(float,changes(steps)))
    print('entry | A ms | B ms | A minus B (ms)')
    for i,(h,k) in enumerate(zip(a,b)):
        print('%2d    %9.2f   %9.2f  %+5.1f'%(i+1,h,k,h-k))
    assert set(a)&set(b)=={F(816625,2)} and a[6]==b[6]
    guesses=recover(a,b)
    assert guesses=={(0,12):x,(12,0):y}
    for pair,w in guesses.items():
        print('missed (one-based)',*(j+1 for j in pair))
        print('matched entries',entries(*pair))
        print('metres/second with approach and exit',*(round(v,6)for v in valid(w)))
        print('seventh entries caused by strokes',*(labels(k)[6]+1 for k in pair))
        print('at times',*(float(w[labels(k)[6]][0]) for k in pair))
        print('first time',float(w[0][0]),'first position m',float(w[0][1]*unit))
        print('last time',float(w[-1][0]),'last position m',float(w[-1][1]*unit))
    assert not set(entries(0,12)) & set(entries(12,0))
    print('11 common strokes, 0 certain pairs. All 34 gaps different.')

if __name__=='__main__':main()
