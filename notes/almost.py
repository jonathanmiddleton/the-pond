"""Run from beside creases.py on Python 3.9+ with assertions enabled."""
from collections import Counter
from itertools import combinations, product
from creases import book

L = '0A 1A 2A 3A 4A'.split()
R = 'AW AK BW BK CW CK'.split()
strip = L + R
def card(*marks):
    return frozenset(marks)

def row(q):
    return ' '.join(x for x in strip if x in q)

red, blue = book(1), book(-1)
assert red.keys() == blue.keys()
bag = []
for w,k,g in sorted(red):
    u,v = sorted((red[w,k,g],blue[w,k,g]))
    real = card(*g,w+'W',k+'K') & set(strip)
    bag.append(((u,v),card(w,k),real))
plain = set(r for _,_,r in bag)
assert len(plain)==27

def mid(u,v):
    return str((3*(u+v))%5)

def offers(t):
    u,v = t
    return ('AW','BK','CK') if v-u in (1,4) else ('AK','BW','CW')

def instruction(t, rule, tenant):
    # The boy has the tickets. This is the list of places to stay for
    # Yes. The woman has the same list with the names to give there.
    u,v = t
    if u==v:
        return {c:card(str(u),mid(u,i)) for i,c in enumerate(L)}
    N = mid(*t)
    a,b,c = offers(t)
    if rule == 'first':
        return {h:card(N,h[0]) for h in R}
    if rule == 'home':
        return {h:card(N,h[0]) for h in (a,b,c)}
    assert rule == 'away'
    h,j = (b,c) if b in tenant else (c,b)
    return {a:card(N,'A'),h:card(N,h[0]),L[u]:card(N,j[0]),L[v]:card(N,j[0])}

def stops(marked, guide):
    # All eleven starts. We don't let the boy look at any other reply.
    return {q for i,q in enumerate(strip)
            if (q if q in marked and q in guide else strip[(i+1)%11])==q}

def try_rack(rack, budget, rule, tenant=()):
    seen, edits, faults = set(),Counter(),Counter()
    transcript = []
    for t,guests,real in bag:
        guide = instruction(t,rule,tenant)
        opts = []
        for marked in rack:
            if len(marked^real)>budget: continue
            land = stops(marked,guide)
            if len(land)!=1: continue
            q, = land
            if q in real and guide[q]==guests:
                opts.append(marked)
        assert opts, (t,guests,row(real))
        chosen = min(opts, key=lambda m:(len(m^real),row(m)))
        seen.add(chosen)
        q, = stops(chosen,guide)
        transcript.append((q,'Yes',t,guide[q]))
        edits[len(chosen-real),len(real-chosen)] += 1
        live = stops(real,guide)
        if len(live)!=1 or guide[next(iter(live))]!=guests:
            faults[len(live)]+=1
    assert seen == set(rack)
    assert faults==({2:20} if rule=='away' else {})
    print(f'{rule:5s} {len(rack):2d} cards. Budget {budget}.',
          'Added, omitted:',dict(sorted(edits.items())), 'Double stops:',faults[2])
    return transcript

def ties(*right):
    # One bird mark per card. Also put one left mark on each of the first five.
    return {card(L[i],h) if i<len(L) else card(h)
            for i,h in enumerate(right)}

left = {card(q) for q in L}
both = card('AW','AK')
four = {card(h) for h in R[2:]}
nine = ties('AW','AK') | {card(q) for q in L[2:]} | four
ten = left | {both} | four
five = {card('0A','AW','AK')} | {card(L[i],h) for i,h in enumerate(R[2:],1)}

# The 42 demands, each listed as (true yeses, required stop, other forced yeses).
demands = [(card(z),z,set(L)-{z,L[m]}) for z in L for m in range(5) if L[m]!=z]
demands += [(card(a),a,set()) for a in R[:2]]
demands += [(card(z,h),h,set()) for z in L for h in R[2:]]
def weight(c):
    return sum(len(c^actual)<=1 and q in c and not (extra&c)
               for actual,q,extra in demands)

if __name__=='__main__':
    assert len(bag)==80 and len(demands)==42
    for rule in ('first','home'):
        try_rack(plain,0,rule)
        try_rack(nine,1,rule)
        try_rack(ties(*R) if rule=='first' else five,2,rule)
    try_rack(ten,1,'home')
    for tenant in product(('BK','CK'),('BW','CW')):
        eight = left | {both} | {card(h) for h in tenant}
        try_rack(eight,1,'away',tenant)
        assert len(eight&nine)==5 and eight<ten
    prices = Counter(weight(card(*p)) for k in range(12) for p in combinations(strip,k))
    print('Cards by number of demands met at most:',dict(sorted(prices.items())))
    assert max(prices)==5 and sum(prices.values())==2048
    assert {weight(c) for c in left}=={4} and weight(both)==2
