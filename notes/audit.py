"""Independent check via actual trips. The index in the outside loop
enumerates all pages up to naming, reading the stamps as each line comes in.
"""
from collections import Counter,defaultdict
from itertools import product
from functools import cache
from hands import *
import sys

def books(n):
    # Assign in order of first appearance. For each end, determine
    # the latest start from the last known letters of the three people.
    def put(w,last,k,z):
        if len(w)==n:
            yield w,z
            return
        for j in range(min(3,k+1)):
            h=last[:j]+(len(w)+1,)+last[j+1:]
            stamps=z+((min(h),len(w)+1),) if min(h)>min(last) else z
            yield from put(w+'ABC'[j],h,max(k,j+1),stamps)
    yield from put('A',(1,0,0),1,())

@cache
def can(m):
    # All shortest stays at the house covering the times m.
    if not m:return [0]
    return [(1<<(m[-1]+1))-(1<<m[0])]+[
        (1<<(a+1))-(1<<m[0])+(1<<(m[-1]+1))-(1<<b)
        for a,b in zip(m,m[1:])]

def together(w):
    return all(a&b&c for a,b,c in product(*(can(tuple(i for i,t in enumerate(w)if t==u))for u in 'ABC')))

def audit(n):
    counts=defaultdict(Counter)
    known={}
    missed=defaultdict(list)
    evidence=defaultdict(set)
    for w,s in books(n):
        if s not in known:
            z,f=ledger(n,s)
            q=question(z)
            known[s]=z,f,q
        z,f,q=known[s]
        c={j for j in f if w[j]!=w[j-1]}
        assert w==write(n,z,f,c)
        t=together(w)
        assert t==answer(q,c),(n,w,z,f,c,q,t)
        counts[s][t]+=1
        if q and t:
            proof=show(w,z)
            assert len(proof)<=2 and all(w[a-1]==w[b-1] for a,b in proof)
            evidence[s].add(proof)
        elif q:missed[s].append(w)
    a,b=1,2
    for _ in range(n-2):a,b=b,3*b-a
    assert len(counts)==a
    cases=Counter()
    for s,k in counts.items():
        z,f,q=known[s]
        assert k.total()==2**len(f)
        assert k[True]==share(q)*k.total()
        if q:
            for proof in evidence[s]:
                # Try those same claims against every page in this ledger
                # compatible with missing one another.
                assert all(any(w[a-1]!=w[b-1] for a,b in proof) for w in missed[s])
        if not q:cases['yes' if q==()else'no']+=1
        else:
            odd=any(t!='some'for t,a,b in q)
            kind='P' if odd else ''
            cases[kind+'S'*(len(q)-int(odd))]+=1
            queries=[i for _,lo,hi in q for i in range(lo,hi+1)]
            assert len(queries)==len(set(queries)) and set(queries)<=set(f)
    pages=sum(k.total() for k in counts.values())
    assert pages==(3**n+3)//6
    print(n,pages,len(counts),*(cases[k] for k in ('no','yes','P','S','PS','SS','PSS')),flush=True)

if __name__=='__main__':
    print('lines books ledgers never always parity some PS SS PSS')
    for n in range(2,int(sys.argv[1] if len(sys.argv)>1 else '14')+1):audit(n)
