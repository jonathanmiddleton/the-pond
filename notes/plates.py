"""Count all labelled menus for up to five puddings. No pruning."""
from itertools import combinations,permutations
from math import factorial
from collections import Counter

def check(n):
    dishes=set(range(n))
    pairs=list(combinations(range(n),2))
    # For each possible set of comparisons the other woman made,
    # can I travel from one of tonight's puddings to the other?
    m=len(pairs)
    forbidden=[];touched=[]
    for mask in range(2**m):
        others=[pairs[b] for b in range(m) if (mask>>b)&1]
        t=set().union(*others)
        x=0
        for k,(a,b) in enumerate(pairs):
            walk={a}
            while True:
                s=len(walk)
                for p,q in others:
                    if p in walk or q in walk:walk.update((p,q))
                if s==len(walk):break
            x|=(b in walk)<<k
        forbidden.append(x)
        touched.append(sum((1<<k) for k,(a,b) in enumerate(pairs) if a in t and b in t))
    allmenus=Counter();allowed=Counter();simple=Counter()
    again=[[int(not set(a).isdisjoint(b))for b in pairs] for a in pairs]
    for p in permutations(range(m)):
        r=sum(again[a][b] for a,b in zip(p,p[1:]))
        allmenus[r]+=1
        me=her=0
        basic=True
        for dinner in p:
            k=1<<dinner
            if forbidden[her]&k:break
            if touched[her]&k:basic=False
            me,her=her,me|k
        else:
            allowed[r]+=1
            if basic:simple[r]+=1
    assert sum(allmenus.values())==factorial(m)
    print('puddings',n,'pairs',m,'menus',sum(allmenus.values()))
    print('adjacencies all safe fresh')
    for r in sorted(allmenus): print(r,allmenus[r],allowed[r],simple[r])
    assert min(allowed)==min(simple)=={2:0,3:2,4:3,5:2}[n]
if __name__=='__main__':
    for n in range(2,6):check(n)
