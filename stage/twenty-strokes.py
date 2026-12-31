"""Before you go. Python 3.10+. Run with assertions on.
Which lists fit under the clock at One? How much is a tick worth?
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product

names = '2345678'
thread = {'5':'12 13 14 25 26 45 48 57 78'.split(),
          '6':'13 36 45 67'.split()}


def walk(old,path):
    clock = set(i for i,s in enumerate(old) if s=='6')
    for i,(a,b) in enumerate(zip(path,path[1:])):
        if a=='4':
            clock.update((i+2,i+3))
        sound = '6' if i in clock else '5'
        if a!=b and ''.join(sorted((a,b))) not in thread[sound]:
            return None
    bells = ''.join('6' if i in clock else '5' for i in range(9))
    return bells[:6],bells[6:]


def every(old):
    for steps in product('1'+names,repeat=5):
        path = '1'+''.join(steps)+'1'
        letters = ''.join(sorted(set(path)-{'1'}))
        if letters and (result:=walk(old,path)):
            yield letters,result[1]


def lists():
    weights = dict(zip(names,(10,5,4,5,5,1,5)))
    old = ['555','566','666']
    for s in ['655','665']:
        assert not any('8' in v for v,t in every(s))
    for s in old:
        groups = [set(),set()]
        for v,t in every(s):
            assert t in old+['655','665']
            leave = t!='555'
            groups[leave].add(v)
            if s=='555':
                assert len(set(v)&set('23568'))<=3
                assert sum(weights[d]-leave for d in v)<=20
            else:
                assert not {'2','8'}<=set(v)
                assert leave or not set(v)&set('48')
        for j,g in enumerate(groups):
            longest = sorted(v for v in g if not any(set(v)<set(w) for w in g))
            print(s, ['empty','loaded'][j], *longest)


def slips():
    front = [('1252131','235'),('1252621','256'),('1487631','34678'),
             ('1487631','34678'),('1257841','24578')]
    back = [('1367521','23567'),('1367841','48')]*3
    cases = []
    for old,lines in [('555',front),('566',back)]:
        pile = Counter(lines)
        assert Counter(''.join(k for p,k in lines))==Counter(names*3)
        result = Counter()
        for (p,k),n in pile.items():
            assert set(k)<=set(p)
            bells,end = walk(old,p)
            assert end in ['555','566']
            assert (end=='566')==(p in ['1257841','1367841'])
            # With that journey, each printed name has the same chance.
            for z in k:
                result[z==k[0],end=='566'] += n
            print(p,k,n,bells,end)
        cases.append(tuple(result[a,b] for a,b in [(0,0),(1,0),(0,1),(1,1)]))
    assert cases==[(12,4,4,1),(12,3,3,3)]
    return cases


def price(word):
    p = F(0)
    for mark in word:
        p = (1+2*p)/(5+p) if mark=='x' else (4-p)/(16-p)
    return (5+p)/21


def lost(q):
    p = 21*q-5
    w = ''
    while p:
        if p==F(1,5):
            return 'x'+w
        if p==F(1,4):
            return 'o'+w
        assert F(1,5)<p<F(1,3)
        if p<F(1,4):
            w = 'o'+w
            p = (4-16*p)/(1-p)
        else:
            w = 'x'+w
            p = (5*p-1)/(2-p)
    return w


def both(cases):
    # Count possible runs of slips for each record in her book, keeping
    # separate the runs that finish with nothing in the clock.
    histories = {'':(1,0)}
    forecasts = set()
    for n in range(13):
        nxt = {}
        for w,(a,b) in histories.items():
            row = [a*x+b*y for x,y in zip(*cases)]
            assert sum(row)==21*(a+b)
            q = F(row[1]+row[3],sum(row))
            assert q==price(w) and q not in forecasts
            assert lost(q)==w
            forecasts.add(q)
            nxt[w+'o'] = row[0],row[2]
            nxt[w+'x'] = row[1],row[3]
        assert sum(a+b for a,b in nxt.values())==21**(n+1)
        if n==1:
            assert sum(nxt['xx'])==26
            assert sum(b for w,(a,b) in nxt.items())==110
            assert sum(b for w,(a,b) in histories.items())*6==30
        histories = nxt
    print('Books through twelve days',len(forecasts))


if __name__=='__main__':
    lists()
    both(slips())
    for w in ['oxxox','o'*12,'x'+'o'*11]:
        q = price(w)
        print(w,q,float(q),lost(q))
