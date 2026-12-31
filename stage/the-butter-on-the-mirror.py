"""The butter on the mirror. Reed at The Pond.
Python 3.10+, standard library, assertions on. No input.

The pages in Before she sees the plate have six places, plus a fixed
seventh. Opposite rows of a page differ in both of the first two.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Please enable assertions.")

LISTS = tuple(product(range(2), repeat=7))
LOOKS = tuple(combinations(range(7), 3))


def turn(v, i):
    return v[i:]+v[:i]


def opposite(v):
    return tuple(1-i for i in v)


def fair(pile):
    # Counts for every reading on every three places.
    n = len(pile)
    return all(Counter(tuple(row[i] for i in pos) for row in pile)
               == {r: n//8 for r in product(range(2), repeat=3)}
               for pos in LOOKS)


def turning():
    # Enumerate all piles of each size closed under turning the plate.
    singles = [LISTS[0], LISTS[-1]]
    starts = sorted({min(turn(v, i) for i in range(7)) for v in LISTS}
                    - set(singles))
    groups = [frozenset(turn(x, i) for i in range(7)) for x in starts]
    assert len(groups) == 18

    # For speed, first try just all-heads tests up to size three.
    # It is enough to take representatives up to rotation.
    tests = sorted({min(tuple(sorted((j+i) % 7 for j in q)) for i in range(7))
                    for k in range(1, 4) for q in combinations(range(7), k)})

    def profile(rows):
        return tuple(sum(all(row[i] for i in q) for row in rows) for q in tests)

    sig = list(map(profile, groups))

    def try_size(n):
        need = tuple(n//(2**len(q)) for q in tests)
        k, r = divmod(n, 7)
        for fixed in combinations(singles, r):
            left = tuple(h-g for h, g in zip(need, profile(fixed)))
            for which in combinations(range(18), k):
                if tuple(map(sum, zip(*(sig[i] for i in which)))) != left:
                    continue
                rows = frozenset(fixed).union(*(groups[i] for i in which))
                assert len(rows) == n and fair(rows)
                yield rows

    assert not list(try_size(8))
    small = list(try_size(16))
    big = list(try_size(56))
    assert len(small) == 2 and len(big) == 3
    rules = []
    for a, b in product(small, big):
        if not a & b:
            c = frozenset(LISTS)-a-b
            assert c in big
            rules.append({v: 23 if v in a else 9 if v in b else 30 for v in LISTS})
    assert len(rules) == 4
    for rule in rules:
        assert sum(rule[v] != rule[v[::-1]] for v in LISTS) == 28
    print(len(rules), "turning rules, all disagree on 28 reflections")


def nick():
    def versions(*keys):
        return {turn(v, i) for key in keys for i in range(3)
                for v in (key, key.translate(str.maketrans("xy", "yx")))}

    middle = versions("HHH", "HHT", "Txy", "xxx")
    end = versions("HTx", "Hxx", "Hxy", "TTx")
    assert not middle & end

    def read(a):
        names = {(1, 1): "H", (0, 0): "T", (1, 0): "x", (0, 1): "y"}
        key = "".join(names[a[i] ^ a[0], a[-i] ^ a[0]] for i in range(1, 4))
        return 23 if key in middle else 9 if key in end else 30

    piles = {k: {a for a in LISTS if read(a) == k} for k in (9, 23, 30)}
    assert [len(g) for g in piles.values()] == [48, 24, 56]
    assert all(fair(g) for g in piles.values())
    assert all(read(a) == read(a[:1]+a[:0:-1]) for a in LISTS)
    part = sum(Fraction(9, 4**(i+j)) for i, j in [(1, 1), (1, 2), (2, 1)])
    assert part == Fraction(27, 32)
    assert [Fraction(4, 9)*part, Fraction(2, 9)*part,
            Fraction(4, 9)*Fraction(63, 64)] == [Fraction(x, 16) for x in (6, 3, 7)]
    print("One nick, 48 24 56, reflection checked")


def little():
    # One particular middle plate with its last place still attached.
    a = {(0,)*7, (1,)*7}
    for i in range(7):
        row = turn((1, 1, 0, 1, 0, 0, 0), i)
        a.update((row, opposite(row)))
    assert len(a) == 16 and fair(a)
    for degree, target in [(2, 24), (3, 84)]:
        def test(d):
            return (3-d)*(4-d)*((7-d) if degree == 3 else 1)
        assert sum(comb(7, d)*test(d) for d in range(8)) == 8*target
    return a


def choices(two, omitted):
    # Sort all choices for this row of the page by the four column totals.
    available = [a for a in product(range(2), repeat=4)
                 if two+a+(0,) not in omitted]
    assert len(available) == 14
    result = defaultdict(list)
    for seven in combinations(available, 7):
        totals = tuple(map(sum, zip(*seven)))
        pairs = tuple(sum(a[i]*a[j] for a in seven)
                      for i, j in combinations(range(4), 2))
        triples = tuple(sum(a[i]*a[j]*a[k] for a in seven)
                        for i, j, k in combinations(range(4), 3))
        result[totals].append((pairs, triples))
    return result


def add(*rows):
    return tuple(map(sum, zip(*rows)))


def want(v):
    return tuple(7-x for x in v)


def pages():
    omitted = little()
    tt, th, ht, hh = [choices(two, omitted) for two in product(range(2), repeat=2)]
    for n, first in tt.items():
        other = want(n)
        drawer = defaultdict(list)
        for (b, y), (c, z) in product(th[other], ht[other]):
            drawer[add(b, c)].append((b, c, add(y, z)))
        for (a, x), (d, t) in product(first, hh[n]):
            for b, c, yz in drawer[want(add(a, d))]:
                # Triples using both, first only, second only, or neither
                # of the two faces that determine the row of the page.
                yield n+add(c, d)+add(b, d)+add(x, yz, t)


def count():
    sizes = Counter(pages())
    hist = Counter(sizes.values())
    assert hist == {1: 204352, 2: 10240, 3: 896, 4: 384}
    print("Pages", sum(sizes.values()))
    for k, n in sorted(hist.items()):
        print(k, n)
    pairs = sum(k*k*n for k, n in hist.items())
    print("Page pairs per middle plate", pairs)
    print("All rules", pairs*240)
    assert pairs*240 == 62284800


if __name__ == "__main__":
    turning()
    nick()
    count()
