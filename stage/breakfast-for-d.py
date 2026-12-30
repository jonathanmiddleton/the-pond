"""The porters' books. No network or extra packages. Run with assertions on.
Every possible order with at most two rings by D and no ties at the clock.
These are slots between indivisible events, inc. 7 and 8. More rings in the
same slot have exactly the same effect as one.
"""
from itertools import product,combinations_with_replacement
from collections import Counter
FIRST = dict(A=(15,110), B=(70,), C=(40,90))
PAPER = ('AC','AD','BC','BD')
SLOTS = (5,25,50,65,80,100,115)
HOURS = (0,60)

def allowed():
    return [w for w in product(HOURS,repeat=4) if all(
        sorted(v for p,v in zip(PAPER,w) if r in p)==list(HOURS)
        for r in 'ABCD')]
BOOKS=allowed()
assert BOOKS==[(0,60,60,0),(60,0,0,60)]

def play(dog):
    dawn={**FIRST,'D':dog}
    assert not any(t in HOURS or t in set().union(*FIRST.values()) for t in dog)
    return [''.join(min((t,b) for b in p for t in dawn[b] if t>hour)[1]
          for p,hour in zip(PAPER,starts)) for starts in BOOKS]

def sweep(dog):
    events=[(t,b)for b,lst in {**FIRST,'D':dog}.items() for t in lst]
    papers=[]
    for starts in BOOKS:
        lines={}
        for t,b in sorted(events):
            for p,h in zip(PAPER,starts):
                if h<t and b in p:lines.setdefault(p,b)
        papers.append(''.join(lines[p]for p in PAPER))
    assert papers==play(dog)
    return papers

def scores(cards):
    return [sum(b in 'AB' for b in r) for r in cards]

def answer(room):
    return tuple(next(t for t in SLOTS if t>j)for j in FIRST[room])

if __name__=='__main__':
    print('labels',PAPER,'starts',BOOKS)
    totals=Counter()
    for count in range(3):
        for rings in combinations_with_replacement(SLOTS,count):
            cards=sweep(rings)
            a,b=scores(cards)
            opposed=sum(i!=j for i,j in zip(*cards))
            totals[count,a,b]+=1
            assert a>=b
            if a==b:print('agreed',rings,*cards,a,b,opposed,'opposite')
            ok=count==2 and 15<rings[0]<60 and 70<rings[1]<110
            assert (a==b)==ok
            if ok:assert opposed==4 and cards==['ADBD','CACB']
    print('quiet',sweep(()),scores(sweep(())))
    print('orders by (rings,red in one,red in other)',sorted(totals.items()))
    for r in FIRST:
        d=answer(r);cards=sweep(d);a,b=scores(cards)
        print('after',r,'every time',d,*cards,'red',a,b)
        assert (a==b)==(r=='C')
    print('counterexample to converse',sweep((5,)),scores(sweep((5,))))
    # No limit on rings. Collapse each slot to occupied/empty.
    equal=oppose=0
    for mask in product((False,True),repeat=7):
        times=tuple(t for t,k in zip(SLOTS,mask) if k)
        cards=sweep(times)
        a,b=scores(cards)
        same=a==b
        opposite=all(j!=k for j,k in zip(*cards))
        early=min(times,default=120)
        late=min((i for i in times if i>60),default=120)
        assert same==(15<early<60 and 70<late<110)
        assert a-b==2+int(early<15)-int(early<70)+int(late<70)-int(late<110)
        if same:assert opposite and cards==['ADBD','CACB']
        equal+=same;oppose+=opposite
    print('128 sets of slots. Equal total',equal,'opposite everywhere',oppose)
