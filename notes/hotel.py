"""Yesterday's. The hotel has a closing date, or it hasn't.
An unordered pair of nonnegative recipe numbers per evening.
Even indices belong to Kit. Nights themselves are numbered from one.
"""
from itertools import combinations, count

CARDS = {
    0: '', 1: '', 2: 'AB', 3: 'AB AC BC', 4: 'AB CD AC AD BC BD',
    5: 'AB CD AE BC AC BD CE AD BE DE',
    6: 'AB CD AE BC EF AC BE AD BF CE AF BD CF DE DF',
    7: 'AB CD EF AG BE AC BF AD BC DG AE BD CE BG AF DE CF EG DF CG FG',
}

def unpack(n):
    return [tuple(ord(c)-65 for c in word) for word in CARDS[n].split()]

def block(old, n):
    """Insert n and n+1. Everything here replaces the last old card."""
    x,y=n,n+1
    ab=old[-1]
    b,=set(ab)&set(old[-2])
    a,=set(ab)-{b}
    c,=set(old[-2])-{b}
    rest=sorted(set(range(n))-{a,b,c})
    line=rest[:1]+[a,b]+rest[1:]
    yield x,a
    yield y,c
    yield ab
    for k,z in enumerate(line):
        yield y,z
        w=line[(k+2)%len(line)]
        yield x,c if w==a else w
    yield x,y

def menu(n):
    if n<0:raise ValueError('negative number of recipes')
    if n<=7:return unpack(n)
    k=6+n%2
    old=unpack(k)
    for m in range(k,n,2): old[-1:]=list(block(old,m))
    return old

def stay(first=6):
    """Each pair comes. Only the next-to-last and last cards are
    needed to make more. The last one is emitted after two others.
    """
    if first not in (6,7): raise ValueError('start with six or seven')
    stack=unpack(first)
    yield from stack[:-1]
    for n in count(first,2):
        stack=list(block(stack,n))
        yield from stack[:-1]

def card(n):
    return chr(65+n) if n<26 else str(n)

if __name__=='__main__':
    for n in range(3,11):
        print(n, ' '.join(''.join(map(card,p)) for p in menu(n)))
