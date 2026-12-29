"""Both empties. Reed at The Pond. Run with Python 3.10 or later.
Count the prices and check Fold's little bowl and Chalk's register.

This uses the eight slip types in the order of Chalk's table. Enumerate
return maps by respecting each intermediate equality as soon as it arises.
"""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction

B = '12478'
SLIPS = '11127 41424 44427 81128 81177 81444 82227 84447'.split()


def on(f, x):
    return f[B.index(x)]


def join(f, g):
    return ''.join(on(g, x) for x in f)


def image(f, xs):
    return frozenset(on(f, x) for x in xs)


def raw(xs):
    return frozenset(on(f, x) for x in xs for f in SLIPS)


def register():
    working = set()
    for digits in product(B, repeat=5):
        h = ''.join(digits)
        by_line = [[x for x, y in zip(B, join(f, h)) if x == y] for f in SLIPS]
        if any(len(xs) != 1 for xs in by_line):
            continue
        incoming = [xs[0] for xs in by_line]
        seen = set(on(f, x) for f, x in zip(SLIPS, incoming))
        assert seen == raw(incoming)
        if len(set(h)) > 3:
            continue
        working.add(h)
        for x in '178':
            r = image(h, raw(x))
            assert x not in r or r == {x}
        low = image(h, '124')
        assert not low.intersection('24') or (low <= set('24') and h[0] == h[2])
    assert len(working) == 50
    return working


def connected(xs, sets):
    here = {min(xs)}
    while True:
        n = len(here)
        for edge in sets:
            if here.intersection(edge):
                here.update(edge)
        if len(here) == n:
            return here == set(xs)


def opposite(a, reg):
    # For each line f, constrain the still unknown second label on the
    # inputs in f(A). All composite labels must lie in the register.
    # Join the lists of possible partial assignments by exact agreement.
    masks = {join(a, f) for f in SLIPS}
    options = {('',)*5}
    for f in sorted(masks, key=lambda s:-len(set(s))):
        valid = set()
        for h in reg:
            proposed = dict(zip(f,h))
            if all(proposed[x] == y for x, y in zip(f, h)):
                valid.add(tuple(proposed.get(x, '') for x in B))
        fresh = set()
        for p in options:
            for v in valid:
                if all(not x or not y or x == y for x,y in zip(p,v)):
                    fresh.add(tuple(x or y for x,y in zip(p,v)))
        if not fresh:
            return []
        options = fresh
    return [''.join(q) for p in options for q in product(*(x or B for x in p))]


def bowls():
    r = register()
    for u, v in combinations(B, 2):
        edges = [image(f, u+v) for f in SLIPS]
        assert connected(raw(u+v), edges) == (u+v != '24')
    print('Register and ten pairs checked.')
    large = [frozenset(q) for m in (3,4,5) for q in combinations(B, m)]
    sources = {b:raw(b) for b in large}
    n = 0
    steps = []
    for letters in product(B,repeat=5):
        a = ''.join(letters)
        h = opposite(a, r)
        n += len(h)
        if len(set(a)) < 3:
            continue
        for b in large:
            c = image(a, sources[b])
            if len(c) < 3:
                continue
            edges = {image(k, sources[c]) for k in h}
            if connected(b, [e for e in edges if e <= b]):
                steps.append((b, a, c))
    assert n == 128031 and len(steps) == 260
    print('Two-door agreements', n, 'connected steps', len(steps))
    # Find all closed subcollections by repeatedly crossing off any
    # input or output with nowhere to come from or nowhere to go.
    while True:
        possible = {b for b,a,c in steps} & {c for b,a,c in steps}
        short = [t for t in steps if t[0] in possible and t[2] in possible]
        if len(short) == len(steps):
            break
        steps = short
    print('On both sides', len(steps), sorted(''.join(sorted(g)) for g in possible))
    assert len(steps) == 208 and len(possible) == 8
    # Recover a smaller invariant bowl at each door by trying subsets,
    # without supplying the table from the other letter.
    allowed = {b:[frozenset(s) for k in (1,2) for s in combinations(sorted(b),k)] for b in possible}
    while True:
        keep = {b:list(g) for b,g in allowed.items()}
        for b,a,c in steps:
            keep[b] = [p for p in keep[b] if any(image(a,raw(p))<=z for z in allowed[c])]
            keep[c] = [z for z in keep[c] if any(image(a,raw(p))<=z for p in allowed[b])]
        if allowed == keep:
            break
        allowed = keep
    print('Subsets',sorted((''.join(sorted(b)),[''.join(sorted(m))for m in A])for b,A in allowed.items()))
    assert all(len(opts)==1 for opts in allowed.values())
    for b, a, c in steps:
        assert image(a,raw(allowed[b][0])) <= allowed[c][0]
    special = frozenset('1247')
    assert [b for b in possible if len(allowed[b][0])==2] == [special]
    assert allowed[special] == [frozenset('24')]
    labels = [a for b,a,c in steps if b==c==special]
    assert len(labels)==12
    for a in labels:
        if a[0]==a[2]:
            assert all(len(image(join(f,a),'24'))==1 for f in SLIPS)
        else:
            step = join('41424',a)
            assert image(step,B) == image(step,'24') == frozenset('24')
    print('Last twelve steps checked.')
    return steps


# Each slip weight is a number of twelfths.
W = (2, 1, 1, 2, 2, 1, 2, 1)


def morning(labels):
    # A constant last label guarantees exactly one history. Follow it.
    assert labels[-1] == '44444'
    start = Counter({'4': 1})
    for label in labels[:-2]:
        nxt = Counter()
        for incoming, weight in start.items():
            for f, w in zip(SLIPS, W):
                nxt[on(label, on(f, incoming))] += weight*w
        start = nxt
    joint = Counter()
    for x, weight in start.items():
        for f, w in zip(SLIPS, W):
            joint[x, on(labels[-2], on(f, x))] += weight*w
    assert sum(joint.values()) == 12**(len(labels)-1)
    return joint


def orders(joint, dairy, stairs):
    # Dictionary lists yesterday's numbers giving Today against today's bead.
    total = sum(joint.values())**2
    book = Counter()
    for (x, y), w in joint.items():
        for (a, b), v in joint.items():
            book[a in dairy[x], b in stairs[y]] += w*v
    assert book[True, True] == book[False, False]
    assert book[True, False] == book[False, True]
    assert sum(book.values()) == total
    for index, rules in enumerate((dairy, stairs)):
        beads = {pair[index] for pair in joint}
        assert beads == set(rules)
        assert all(set(s) <= beads for s in rules.values())
        # Can change while holding the other bottle still, in both directions.
        assert any(0 < len(set(s)) < len(beads) for s in rules.values())
        assert len({frozenset(s) for s in rules.values()}) > 1
    return Fraction(2*book[True, True], total)


def prices():
    x = dict(zip('248', ('4', '2', '248')))
    y = dict(zip(B, ('', '', '17', B, '1478')))
    daily = morning('27411 28841 12478 44444'.split())
    agreement = orders(daily, x, y)
    assert agreement == Fraction(10333, 11664) > Fraction(71, 81)
    print('Four doors', agreement)
    f = dict(zip('1478', ('1478', '14', '', '178')))
    g = dict(zip(B, (B, '', '178', '', B)))
    other = dict(zip('1478', ('17', '78', '48', '147')))
    for n in other:
        assert len(other[n]) in (1, 2, 3)
        assert 0 < sum(n in line for line in other.values()) < 4
    for k in [1, 2, 3, 4, 6, 9, 11, 30]:
        q = 6**k
        labels = ['48444'] + ['44448']*(k-1) + ['17748', '12478', '44444']
        rows = morning(labels)
        u = sum(rows.values())//(36*q)
        assert [sum(v for (i,j), v in rows.items() if i==a) for a in '1478'] == [
            6*u*w for w in (3*q-3, 4, 3*q-2, 1)]
        assert [sum(v for (i,j), v in rows.items() if j==a) for a in B] == [
            u*w for w in (3*q+9, 12*q-4, 6*q+4, 3*q+2, 12*q-11)]
        agreement = orders(rows, f, g)
        assert agreement == Fraction(11, 12)-Fraction(17*q-1, 54*q*q)
        more = orders(rows, other, g)
        assert more == Fraction(11, 12)-Fraction(125*q-68, 108*q*q)
        print(len(labels), 'doors, short of eleven in twelve',
              Fraction(11,12)-agreement, Fraction(11,12)-more)


def arithmetic():
    F = Fraction
    p = F(6,35)
    r = 1-p
    assert F(11,36)/(1+F(5,6)*(1-F(11,180))) == p
    assert 1-p/2+p**3/(8*r) < F(11,12)
    assert (1+F(9,10)**2)/2 < F(11,12)
    assert F(5,246) < F(1,48) and F(5,366) < F(1,48)
    assert (4-F(5,36))/(5+F(11,6))*F(6,5) >= F(3,5)
    assert F(4,48)*F(5,3) == F(5,36)
    top = F(108,1000)
    assert all(F(1,10)+F(5,8)*v*v < v for v in (top,1))
    e = F(25,6)*top**2/4
    assert e < F(1216,100000)
    assert F(698,1000)**2 < F(1,2)-e
    assert F(198,1000)*F(90,1000) > e
    assert F(58,100)*(1+top)+2*e < F(3,4)
    assert F(25,6)*top == F(45,100)
    print('Allowances checked.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Please run with assertions enabled.')
    prices()
    arithmetic()
    bowls()
