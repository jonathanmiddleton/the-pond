"""The street for every-door.cpp. Python 3.10+, standard library. Run with assertions on."""
from itertools import combinations,permutations
from math import gcd
H='ABCDEFGabcdefg'
def sort(it):
    return ''.join(sorted(it))
def street(e):
    return {t:sort(r.replace(t,'') for r in e if t in r)for t in H}
E={H[i]+H[7+(i+j)%7]for i in range(7)for j in (0,1,3)}
near=street(E)
def common(i,j):
    a,=set(near[i])&set(near[j])
    return a
corner={sort([t,i,j])for t in H for i,j in combinations(near[t],2)}
circuit=set()
for a,b,c in combinations(H[:7],3):
    s=sort([a,b,c,common(a,b),common(b,c),common(c,a)])
    if len(set(s))==6:circuit.add(s)
assert len(E)==21 and len(corner)==42 and len(circuit)==28
# Every road's complement is the disjoint union of four corners.
for r in E:
    whole=set(H)-set(r)
    z=next(t for t in circuit if set(t)<=whole and sort(whole-set(t)) in circuit)
    for t in [z,sort(whole-set(z))]:
        assert any(set(c)<=set(t) and sort(set(t)-set(c))in corner for c in corner)
names=['.'+t for t in H]+list(H)+sorted(corner)+sorted(circuit)
def rows(q):
    n,*p=q
    lamps=p[:13]+[n-sum(p[:13])]
    t=p[-1]
    sleep=p[13:26]+[5*t-sum(p[13:26])]
    def get(A,w):
        return sum(A[H.index(j)]for j in w)
    return lamps+sleep+[t+get(lamps,c)-get(sleep,c)for c in sorted(corner)]+[
        get(sleep,z)-2*t for z in sorted(circuit)]
def images():
    who={near[t]:t for t in H[7:]}
    for p in permutations(H[:7]):
        h=dict(zip(H[:7],p))
        lower=[who.get(sort(h[n] for n in near[t]))for t in H[7:]]
        if None in lower:continue
        w=''.join(p)+''.join(lower)
        yield w
        yield ''.join(H[(-H.index(t))%7+(7 if t.isupper() else 0)]for t in w)
def action(w):
    q=dict(zip(H,w))
    assert {sort([q[x],q[y]])for x,y in E}==E
    q['.']='.'
    return [names.index(sort(q[y]for y in x))for x in names]
W=list(zip(*(rows([int(i==j)for i in range(28)])for j in range(28))))
assert len(W)==98 and all(len(r)==28 for r in W)
images14=list(images())
assert len(set(images14))==len(images14)==336
assert all({w[i]for w in images14}==set(H)for i in range(14))
for row in W:print(*row)
for w in images14:
    pi=action(w)
    assert sorted(pi)==list(range(98))
    print(*pi)
# Fold's bill, the 14th lamp and 14th house being implicit.
q=[96, 18,18,0,0,0,0,0,8,0,8,14,2,17, 30,30,0,12,0,12,42,20,21,20,35,35,50, 66]
r=rows(q)
assert min(r)==0 and r.count(0)==27 and gcd(*r)==1
assert min(3*x-q[-1]for x in r[14:28])<0
assert min(3*l-3*x+q[-1]for l,x in zip(r,r[14:28]))<0
print(*(int(x==0)for x in r))
