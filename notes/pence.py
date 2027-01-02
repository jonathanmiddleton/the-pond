"""A second count, this time with different prices for the three tasks.
The only input is the dances and their questions."""
from itertools import combinations,product
from collections import Counter,defaultdict
from almost import L,R,strip,bag,card,row,left,both

groups=defaultdict(list)
for t,guests,real in bag:
    groups[t].append((guests,real))
tasks=set()
for t,people in groups.items():
    if t[0]==t[1]:
        assert len(people)==len(set(people))==4
        for guests,real in people:
            z, = real
            tasks.add((3,1,real,(frozenset().union(*(r for g,r in people))-real,)))
    else:
        for guests,real in people:
            if len(real)==1: tasks.add((8,1,real,()))
            else:
                z, = real&set(L)
                a = {r for g,r in people if z in r}
                assert len(a)==2 and len({g for g,r in people if r in a})==2
                # Two different cards across the two different breakfasts.
                tasks.add((4,2,card(z),tuple(sorted(a,key=row))))

def value(c,t):
    p,n,r,a = t
    if p==3: ok = r<=c and len(c^r)<=1 and not (c&a[0])
    if p==8: ok = r<=c and len(c^r)<=1
    if p==4: ok = any(len(c^rr)<=1 and not c.isdisjoint(rr) for rr in a)
    return p if ok else 0
def earner(c):
    return sum(value(c,t) for t in tasks)

if __name__=='__main__':
    print('Jobs, minimum cards each, points each')
    for (p,n),m in sorted(Counter((p,n) for p,n,g,q in tasks).items()):
        print(m,n,p)
    assert sum(p*n for p,n,g,q in tasks)==156
    cards = [card(*q) for k in range(12) for q in combinations(strip,k)]
    count = Counter(earner(c) for c in cards)
    print('By points:',dict(sorted(count.items())))
    assert max(count)==20
    top = {c for c in cards if earner(c)>=16}
    expected = left|{both}|{card(h) for h in R[2:]}|{card(z,h) for z in L for h in R}
    assert top==expected
    print('Eligible cards:',len(top))
    # At least one left card per number. A second would waste 12 points.
    choices = [tuple(c for c in top if z in c) for z in L]
    right = {c for c in top if c.isdisjoint(L)}
    offerings = {q:{t for t in tasks if value(q,t)} for q in top}
    prices = {c:earner(c) for c in top}
    sols = set()
    for five in product(*choices):
        points = sum(prices[c] for c in five)
        if points<96: continue
        for three in combinations(right,3):
            if points+sum(prices[c] for c in three)<156: continue
            rack=frozenset(five+three)
            if all(sum(t in offerings[c] for c in rack)>=t[1] for t in tasks):
                sols.add(rack)
    assert sols=={frozenset(left|{card(x),card(y),both})
                  for x,y in product(('BK','CK'),('BW','CW'))}
    for r in sorted(sols,key=lambda r:tuple(sorted(map(row,r)))):
        print(' | '.join(sorted(map(row,r))))
