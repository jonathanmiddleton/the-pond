"""The sixth place. A complete finite check for two paper stencils.

Run this file with Python 3.10 or later. No packages. All positions here
start at zero. Add one to print a beat number. Keep waits zero-based.

For n >= 29, the ten positive differences in the first stencil are
distinct and <= 14, so all twenty signed differences remain distinct
modulo n. The letter proves the construction for every such n. This
program checks the eight smaller cases directly and two more for luck.
"""
from itertools import combinations
from math import gcd

def chairs(n):
    if n % 3 == 0:
        return tuple(range(0,n,3))
    if n == 22:
        return (0,1,6,7,12,17)
    if n == 26:
        return (0,1,6,7,12,15,18,21)
    if n % 2:
        return tuple(sorted((6*j)%n for j in range(n//3)))
    return tuple(6*j+p for j in range(n//6) for p in (0,1))


def pattern(n):
    if n in (22,23):
        return (0,1,6,9,13)
    return (0,1,5,8,14)

def shift(s,k,n):
    return frozenset((b+k)%n for b in s)


def visible(n,origin,wait):
    # Each letter and its echo travel together. Only the cover stays still.
    cover=shift(pattern(n),origin,n)
    writing=shift(cover,wait,n)
    echoes=shift(writing,2,n)
    assert writing.isdisjoint(echoes)
    for b in writing:
        assert not {b,(b+2)%n} <= cover
    return frozenset(range(n))-writing-echoes-cover


def check(n):
    assert n>=21
    group=chairs(n)
    cycles=gcd(n,2)
    assert len(group)==cycles*(n//cycles//3)
    assert len({(a+k)%n for a in group for k in (0,2,4)})==3*len(group)
    seen={}
    for a in group:
        for d in range(n):
            rings=visible(n,a,d)
            for lost in [None,*rings]:
                posted=rings-{lost}
                if posted in seen:
                    raise ValueError((n,posted,seen[posted],(a,d,lost)))
                seen[posted]=(a,d,lost)
    assert len(seen)==len(group)*(n+(n-10)*(n-5))
    return len(seen)


def long_rims():
    s=pattern(29)
    distances=sorted(y-x for x,y in combinations(s,2))
    assert distances==[1,3,4,5,6,7,8,9,13,14]
    for n in range(29,41):
        assert pattern(n)==s
        assert len({(x-y)%n for x in s for y in s if x!=y})==20
        for a,b in combinations(chairs(n),2):
            assert (a-b)%n not in (2,4,n-2,n-4)


if __name__=='__main__':
    long_rims()
    for n in range(21,31):
        print(n,len(chairs(n)),check(n))
