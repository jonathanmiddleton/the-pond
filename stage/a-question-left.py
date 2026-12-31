"""Ask me again. Python 3.10+ with asserts on.
Keep the-landing.py beside this file. All names here zero-based.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

landing = run_path(str(Path(__file__).with_name('the-landing.py')))
everyone = frozenset(range(8))


# Another way of making all the photographs. Start one turn early
# and trade partners twice.
def pairs(free):
    if not free:
        yield ()
        return
    a = min(free)
    for b in sorted(free-{a}):
        for v in pairs(free-{a,b}):
            yield ((a,b),)+v


def others(x,y):
    (a,b),(c,d) = x,y
    yield (a,c),(b,d)
    yield (a,d),(b,c)


def row(q):
    v = [None]*8
    for a,b in q:
        v[a],v[b] = b,a
    return bytes(v)


def rolls():
    for before in pairs(everyone):
        for host,first in product(before,repeat=2):
            if first==host:
                continue
            rest = [p for p in before if p not in [host,first]]
            for u,v in others(*rest):
                middle = row([host,first,u,v])
                for invited,left in [(u,v),(v,u)]:
                    for change in others(first,left):
                        yield row(before)+middle+row([host,invited,*change])


cards = sorted(rolls())
assert len(cards)==len(set(cards))==10080
assert cards==sorted(landing['films'])


# Each entry is a separate optimum for a particular place on the walk.
# Relabel the seven distinct doors as 0 ... 6 in order.
@lru_cache(maxsize=300000)
def visit(opts,i):
    n = len(opts)
    if n==1:
        return (1,)*(7-i)+(0,)*(14-2*i)
    if i==7:
        return None
    possible = None
    choices = []
    for t in [0,8,16]:
        q = {}
        for k in opts:
            q.setdefault(cards[k][i+t],[]).append(k)
        if len(q)>1:
            choices.append(q.values())

    def merge(p):
        nonlocal possible
        possible = p if possible is None else tuple(map(max,possible,p))

    m = 6-i
    for groups in choices:
        out = [0]*(3*m)
        for sub in sorted(groups,key=len,reverse=True):
            v = visit(tuple(sub),i+1)
            if v is None:
                break
            for j,x in enumerate(v):
                out[j] += x
        else:
            merge((0,)+tuple(out[:m])+(0,)+tuple(out[m:2*m])+(0,)+tuple(out[2*m:]))
    # Decide BEFORE knocking that this dancer needn't answer.
    v = visit(opts,i+1)
    if v is not None:
        merge((n,)+v[:m]+(n,)+v[m:2*m]+(0 if choices else n,)+v[2*m:])
    return possible


def line(p,q):
    return q//8, min(q%8,p[q]), max(q%8,p[q])


# For just one film, every subset of up to four questions.
# Every other film is a relabelling.
def short_proofs():
    p = landing['films'][0]
    masks = [a[c] for a,c in zip(landing['answers'],p)]
    table = Counter()
    for n in range(1,5):
        for qs in combinations(range(24),n):
            s = landing['all_films']
            for q in qs:
                s &= masks[q]
            if s==1:
                assert n==4
                table[frozenset(line(p,q) for q in qs)] += 1
    assert len(table)==6 and set(table.values())=={16}
    print('Sets of four lines',len(table))


def pins(p,job):
    a,b = job[-2:]
    for left,right in [(a,b),(b,a)]:
        x,y = p[left],p[right+16]
        for u,v in [(1,0),(1,1),(2,1)]:
            columns = left,x+8*u,y+8*v,right+16
            yield tuple(line(p,q) for q in columns)


def photographer():
    counts = Counter()
    exceptions = []
    spare = Counter()
    for r,t,k in landing['walk']():
        p,job = landing['films'][k],landing['jobs'][k]
        q = {d+8*'BNA'.index(w) for d,w in zip(landing['order'],t) if w!='-'}
        heard = {line(p,c) for c in q}
        assert len(q)==len(heard)==7-t.count('-')
        spare[t.count('-')] += 1
        any_four = fresh = 5
        for lines in pins(p,job):
            s = landing['all_films']
            for when,x,y in lines:
                s &= landing['answers'][8*when+x][y]
            assert s==1<<k
            cost = len(heard.intersection(lines))
            any_four = min(any_four,cost)
            if cost>=fresh:
                continue
            choices = [[8*w+x for x in (a,b) if 8*w+x not in q] for w,a,b in lines]
            if any(len({d%8 for d in selection})==4 for selection in product(*choices)):
                fresh = cost
        assert fresh<=4
        counts[fresh] += 1
        if any_four<fresh:
            exceptions.append((r,any_four,fresh))
    print('Spare questions in the play',sorted(spare.items()))
    print('Repeated lines with fresh questions',sorted(counts.items()))
    print('Cheaper with repetition',exceptions)
    assert counts=={0:1702,1:5722,2:2595,3:61}
    assert len(exceptions)==4 and ('55232-4',2,3) in exceptions


if __name__=='__main__':
    short_proofs()
    photographer()
    v = visit(tuple(range(len(cards))),0)
    for i,caption in enumerate(['Any spare','Still missing something','Knows this dancer too']):
        print(caption,*v[i*7:i*7+7])
