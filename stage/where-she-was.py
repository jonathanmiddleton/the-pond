"""Where she was. Sunday at Six, with Fold and Little pip. By Reed.

Python 3.10 or later, standard library, assertions on.
After Sunday use Fold's printed tables and any renaming at each stop.
Keep both sides of the envelope. Work backwards to find the best play.
Then take a best play forwards, counting the two words separately.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import permutations, product

# In order, the two places on each double and the three on the triple.
Q = 'IN?'
D = ('I', 'N', '?', 'IN', 'N?', '?I', 'IN?')
places = [(d,q) for d in D[3:] for q in d]


def first(sugar, home):
    """The first Sunday. Each number counts stops on that question.
    The weight includes every subsequent visit to a repeated line.
    """
    if sugar:
        a,b,c = 'I?N' if home else 'IN?'
        x,y,p,r = b,a,'?','N'
        return [
            (4, F(1,16), {
                a+b:{a:11,b:5}, b+c:{b:15}, c+a:{c:15}, Q:{a:9,c:5}}),
            (8, F(1,256), {
                c+y:{y:15}, c+x:{p:9,r:5}, Q:{p:11,r:15,y:5}}),
            (12, F(1,3840), {
                c+y:{c:5,y:10}, c+x:{c:15,x:15}, Q:{x:5,y:10}})]
    early,late = ('N?','?I') if home else ('?I','N?')
    return [
        (4, F(1,16), {
            'IN':{'I':11,'N':5}, 'N?':{'N':15}, '?I':{'?':15}, Q:{'I':9,'?':5}}),
        (6, F(1,64), {early:{'?':1}, Q:{'?':3}}),
        (8, F(1,256), {'N?':{'N':11}, '?I':{'I':11}, Q:{'I':9,'N':9}}),
        (10, F(1,960), {late:{'?':15}, Q:{'?':5}}),
        (12, F(1,3840), {'N?':{'N':15}, '?I':{'I':15}, Q:{'I':5,'N':5}})]


def page(sugar, home):
    rows = {}
    live = dict.fromkeys(D,1)
    after = 0
    for t,w,write in first(sugar,home):
        for d in D:
            live[d] *= 2**(t-after)
        if t == 10 or (t == 12 and sugar):
            loop = dict(live)
        for d,b in write.items():
            d = next(k for k in D if set(k)==set(d))
            assert all(i in d for i in b)
            for i,m in b.items():
                rows[t,i,d] = m
        for i in Q:
            s = sum(rows.get((t,i,d),0) for d in D[3:])
            assert s % 4 == 0
            rows[t,i,i] = 3*s//4
            assert max(rows.get((t,i,d),0) for d in D) <= 3*s//4
        for d in D:
            live[d] -= sum(rows.get((t,i,d),0) for i in Q)
            assert live[d] >= 0
        after = t
    assert all(loop[d] == live[d]*(16 if sugar else 4) for d in D)
    return rows


def clean(s):
    return tuple(sorted((x,y) for x,y in s if x+y))


def opening(sugar, identical=False):
    a,b = page(sugar,False),page(sugar,not identical)
    cases = []
    for t,w,_ in first(sugar,False):
        for q in Q:
            s = tuple((a.get((t,q,d),0),b.get((t,q,d),0)) for d in D)
            s = tuple(row for row in s if sum(row))
            if s:
                x,y = zip(*s)
                assert sorted(x) == sorted(y)
                cases.append((w/7,s))
    assert sum(w*sum(x for x,y in s) for w,s in cases)==1
    return cases


@cache
def tables(h,n):
    """Fold's table for one stop with n tickets, in every lettering."""
    assert n%3==0
    base = (n,0, n,0, n,0, n//3,n//3,n//3)
    if n==15 and h>=5:
        base = (10,5, 15,0, 15,0, 10,0,5)
    if n==15 and h in (3,4):
        base = (9,6, 12,3, 15,0, 11,2,2)
    if n==12 and h==3:
        base = (6,6, 9,3, 12,0, 10,1,1)
    out = set()
    for names in permutations(Q):
        rename = dict(zip(Q,names))
        row = {}
        for (d,q),v in zip(places,base):
            e = next(k for k in D if set(k)==set(map(rename.get,d)))
            row[e,rename[q]] = v
        for d in D[3:]:
            assert sum(row[d,q] for q in d)==n
        for q in Q:
            assert sum(v for (d,i),v in row.items() if q==i)*3 == 4*n
        out.add(tuple(row[p] for p in places))
    return tuple(sorted(out))


@cache
def stops(h,n):
    """Tickets at count zero, one, each later even, each later odd."""
    assert n in (0,1,2,3,4,5,6,9,10,11,12,15)
    if n==5 and h>=3:
        return 0,9,0,3
    k,r = divmod(n,3)
    return 3*k,3*(r==2),3*(r==1),3*(r==2)


def hearings(h,s):
    for t,w in enumerate((6,3,2,1)):
        yield w,tuple((stops(h,x)[t],stops(h,y)[t]) for x,y in s)


@cache
def options(h,side):
    """Group all choices for one word by what a single visitor can see."""
    out = defaultdict(list)
    for sheets in product(*(tables(h,n) for n in side)):
        columns = tuple(zip(*sheets))
        out[tuple(map(sum,columns))].append(columns)
    return out


def shared(s):
    return sum(x+y for x,y in s if x and y)


def balanced(s):
    return sum(x-y for x,y in s)==0


def branches(s,m,n):
    # All three single differences keep exactly today's piles.
    yield 3,s
    for col,row in zip(m,n):
        yield 1,tuple(zip(col,row))


# Work in tickets times 42**h. Each charge for a group of counts
# carries weight 6,3,2 or 1 divided by six, each difference one seventh.
# None means the remaining pages cannot satisfy the promise.
@cache
def unread(h,s):
    assert balanced(s)
    if not h or len(s)<=1:
        return shared(s)*42**h
    total = 0
    for w,t in hearings(h,s):
        if not balanced(t):
            return None
        if not any(x+y for x,y in t):
            continue
        v = best(h,clean(t))[0]
        if v is None:
            return None
        total += w*v
    return total


@cache
def best(h,s):
    x,y = zip(*s)
    left,right = options(h,x),options(h,y)
    price,choice = None,None
    for key in sorted(left.keys() & right.keys()):
        for m,n in product(left[key],right[key]):
            cost = 0
            for weight,t in branches(s,m,n):
                v = unread(h-1,clean(t))
                if v is None:
                    break
                cost += weight*v
            else:
                if price is None or cost < price:
                    price,choice = cost,(m,n)
    return price,choice


def by_hand():
    """The quiet stop on Monday after four and ?, for the scene."""
    # After dropping the two empty fives the differences are N?, ?I, ?.
    s = ((0,15),(15,0),(15,15))
    strip = (5,10, 0,15, 0,15, 0,10,5)
    plain = (15,0, 15,0, 10,5, 0,5,10)
    assert strip in tables(7,15) and plain in tables(7,15)
    empty = (0,)*9
    m = tuple(zip(empty,plain,strip))
    n = tuple(zip(strip,empty,plain))
    assert tuple(map(sum,m)) == tuple(map(sum,n))
    value = sum(w*unread(6,clean(t)) for w,t in branches(s,m,n))
    assert value == best(7,s)[0]
    assert sorted(zip(m[7],n[7])) == [(0,10),(5,0),(10,5)]
    return m,n


def walk(cases, show=True):
    price = sum(w*unread(7,clean(s)) for w,s in cases)
    answer = 1-price/(2*42**7)
    # Forward. Keep the words in order and count them separately.
    states = Counter()
    for w,s in cases:
        states[clean(s)] += w
    for h in range(7,-1,-1):
        for i in (0,1):
            assert sum(w*sum(p[i] for p in s) for s,w in states.items())==1
        read = [sum(w*sum(p[i] for p in s if not p[1-i])
                    for s,w in states.items()) for i in (0,1)]
        if show:
            print(8-h,*(f'{float(t):.8f}' for t in read))
        if not h:
            assert read == [answer,answer]
            return answer
        new = Counter()
        for s,weight in states.items():
            for factor,a in hearings(h,s):
                t = clean(a)
                if not t:
                    continue
                assert balanced(t)
                if h==7 and t==((0,15),(15,0),(15,15)):
                    m,n = by_hand()
                else:
                    m,n = best(h,t)[1]
                for idx,side in enumerate((m,n)):
                    for p,row in zip(t,zip(*side)):
                        assert row in tables(h,p[idx])
                for mult,b in branches(t,m,n):
                    assert balanced(b)
                    if clean(b):
                        new[clean(b)] += weight*factor*mult/42
        states = new


def alone(cases):
    """If Monday to Sunday always use the printed lettering."""
    a=b=0
    for w,s in cases:
        for x,y in s:
            if not x*y:
                a += w*(x+y)/2
            elif x!=y:
                assert {x,y}=={5,15}
                b += w*(x+y)/2
    return a,a+b


if __name__=='__main__':
    assert __debug__
    for sugar,title in ((False,'Fold'),(True,'With sugar')):
        print(title)
        c = opening(sugar)
        print('Fixed lettering, Sunday and Monday',*alone(c))
        print('Day     Stay       Home')
        print('Whole week',walk(c))
        print('If Sunday is identical',walk(opening(sugar,True),False))
