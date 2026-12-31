"""Twelve replies in Both Ends. One extra turn for Pip.
No access to the original conversations required. Python 3.10 or later.
"""
from collections import Counter
from itertools import permutations,combinations,product
from functools import cache
from string import ascii_uppercase
printed='WDUDUWUDWUWD'
parts='WDU'
def letters(names):return ''.join(names)
def rename(w):
    code={}
    return letters(code.setdefault(t,ascii_uppercase[len(code)]) for t in w)
@cache
def visits(w,c):
    S=[i for i,x in enumerate(w,1)if x==c]
    whole=(1<<S[-1])-(1<<(S[0]-1))
    options=[(0,whole)]
    for i,j in zip(S,S[1:]):
        if i+1<j:options.append((i,whole^((1<<(j-1))-(1<<i))))
    return options
def days(w):
    for t in product(*(visits(w,c) for c in sorted(set(w)))):
        s=(1<<len(w))-1
        for _,m in t:s&=m
        yield tuple(a for a,_ in t),s
@cache
def meetings(w):
    return {x for _,x in days(w)}
def at(s):return tuple(i+1 for i in range(s.bit_length())if s>>i&1)
def forced(w):return 0 not in meetings(w)
def photos(G,n):
    if 0 in G:return []
    for k in range(1,n+1):
        a=[t for t in combinations(range(1,n+1),k)if covers(t,G)]
        if a:return a
def covers(t,G):
    m=sum(1<<(j-1)for j in t)
    return all(h&m for h in G)
def small(G):return sorted(at(s)for s in G if not any(t!=s and s&t==t for t in G))
def stamps(w):return {i+1 for i in range(len(w)-2)if len(set(w[i:i+3]))==3}
def switches(w):
    return stamps(w)>={1,2,4,5,6,8,9}
def orders():
    for a,b,c in product(permutations((1,2,3)),permutations((4,5,6)),permutations((7,8))):
        yield a+b+c+(9,10,11,12)
def play(q):return letters((printed+'D')[i-1]for i in q)
def one_more():
    return [p[:9]+(13,)+p[9:]for p in orders()]
def drop(w,ij):return letters(c for k,c in enumerate(w,1)if k not in ij)
def cycle(w):
    # Original 12 replies, in rounds. Both orders of the two voices
    # must occur as subsequences before the last D of the middle.
    t=w[2:10].rsplit('D',1)[0].replace('D','')
    return 'WU'in t and 'UW'in t
def all_days():
    print('Printed order',printed,photos(meetings(printed),12))
    assert photos(meetings(printed),12)==[(3,7,10)]
    print('Minimal joint appearances',small(meetings(printed)))
    changed=printed[:6]+printed[6:8][::-1]+printed[8:]
    print('Exchange the ribbon letters',changed,'breaks after D,U,W',next(t for t,g in days(changed) if not g))
    orig=list(map(play,orders()))
    assert len(set(orig))==72
    print('Before inserting',Counter(map(forced,orig)))
    assert all(forced(w)==cycle(w) for w in orig)
    choices=Counter({(j,c):sum(forced(w[:j]+c+w[j:])for w in orig)for j,c in product(range(13),parts)})
    print('Placements by number of orders with forced meeting',sorted(Counter(choices.values()).items()))
    fits=[v for v,r in choices.items() if r==72]
    print('Works every time',fits)
    assert fits==[(9,'D')]
    right=one_more()
    G=set();B=set()
    for q in right:
        for g in meetings(play(q)):
            G.add(g)
            B.add(sum(1<<(q[k-1]-1)for k in at(g)))
    print('Camera at fixed positions in running order',photos(G,13))
    print('Camera fixed to particular letters',photos(B,13))
    print('Minimal joint appearances by letter',small(B))
    print('All options if order is known when choosing',Counter(len(photos(meetings(play(t)),13)[0])for t in right))
    assert photos(B,13)==[(4,5,6,9,10)]
    print('Cases with four letters needed even forewarned')
    print(next(play(t)for t in right if len(photos(meetings(play(t)),13)[0])==4))
def drop_two():
    w=['ABC'+letters(s) for s in product('ABC',repeat=8) if switches('ABC'+letters(s))]
    print('Two blanks at three and seven')
    for s in w:
        S=stamps(s)
        print(s,3 in S,7 in S,forced(s),photos(meetings(s),11))
        assert forced(s)==((3 in S)==(7 in S))
    assert len(w)==4
    P=list(map(play,one_more()))
    works=[]
    for ij in combinations(range(1,14),2):
        if set(w)<={rename(drop(s,ij))for s in P}:works.append(ij)
    print('Ways to get all four arrangements with two fixed omissions',works)
    assert works==[(i,13)for i in range(4,9)]
    print('Leaving out turns 8 and 13')
    for a,x in product('UD',[True,False]):
        b='UD'.replace(a,'')
        s=a+('W'+b if x else b+'W')+a+'W'+b+a+b+'WDUWD'
        assert s in P
        u=drop(s,(8,13))
        assert switches(u) and forced(u)==(x==(a=='U'))
        print(s,u,rename(u),forced(u))
if __name__=='__main__':
    all_days()
    drop_two()
