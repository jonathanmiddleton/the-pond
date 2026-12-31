"""
You stay. Reed, The Pond. Python 3.10+.
Standalone. The two scores, their cards, all the other short dances.
"""
from collections import defaultdict, Counter
from itertools import combinations, product
group = '12345678'


def row(s):
    a, b = sorted(set(group) - set(''.join(s)))
    return tuple(sorted((*s, a+b)))


def beyond(a, b, c, n):
    if n == 0:
        yield ()
        return
    free = sorted(set(group) - set(a+b+c))
    for i, j in product(a, free):
        d = ''.join(sorted(i+j))
        for tail in beyond(b, c, d, n-1):
            yield (d,) + tail


def scores(prior, after):
    # All local choices, even ones that the drawings forbid.
    centre = ('12',)
    for left in beyond(after, '12', prior, 3):
        for right in beyond(prior, '12', after, 3):
            yield left[::-1] + (prior,) + centre + (after,) + right


def pictures(s):
    return [row(s[j:j+3]) for j in range(len(s)-2)]


def key(s):
    r = pictures(s)
    return s[:2], s[-2:], tuple(sorted(r[::2])), tuple(sorted(r[1::2]))


def losses(r, q):
    return [8-2*len(set(x) & set(y)) for x, y in zip(r, q)]


def card(r, n):
    return ''.join(c.replace(n, '') for m in r for c in m if n in c)


def prove():
    store = defaultdict(list)
    for t in scores('34', '56'):
        store[key(t)].append(t)
    print('Local dances before the change', sum(map(len, store.values())))
    cuts = set()
    for end in ['34', '78']:
        ok = 0
        identities = set()
        for other in scores('56', end):
            for t in store.get(key(other), []):
                ok += 1
                cuts.add(t)
                assert t[::-1] == other
                assert t[0] == t[-1] and t[1] == t[-2]
                assert [i-4 for i, (a, b) in enumerate(zip(t, other))
                        if a != b] == [-2, -1, 1, 2]
                r, q = pictures(t), pictures(other)
                assert len(set(r[3]) & set(r[1])) == 1
                assert losses(r, q) == [4, 6, 6, 0, 6, 6, 4]
                same = {n for n in group if card(r, n) == card(q, n)}
                assert len(same) == 1 and same == set(t[1]) & set('12')
                identities.add(next(iter(same)))
        print('After 56 asks 12, they ask', end, 'matches', ok, 'same card', sorted(identities))
        assert (ok > 0) == (end == '34')

    return cuts


film = """
34 12 58 47 26 15 78 24 16 37 45 68 17 34 28 57
13 26 58 17 36 28 15 67 48 13 56 47 38 26 14 37
25 48 36 12 45 37 28 15 36 48 17 56 28 47 36 18
24 67 15 34 26 57 14 23 78 45 12 38 56 17 34 25
67 14 35 78 46 23 18 47 26 15 78 36 12 47 38 15
67 34 18 57 46 12 37 68 15 27 38 14 26 35 47 16
23 78 14 35 68 47 13 28 45 17 23 56 14 27 58 46
37 18 45 23 68 14 37 56 48 23 16 45 27 68 14 57
38 46 17 58 24 13 78 26 34 18 27 46 38 12 47 36
28 17 34 25 78 14 56 27 48 35 17 68 23 57 16 24
78 36 45 28
""".split()

return_visit = """
34 12 67 38 15 26 34 18 56 47 12 36 78 24 35 18
47 36 28 17 56 23 14 57 38 12 47 58 26 34 15 68
37 12 46 38 27 56 13 28 67 15 23 78 14 36 58 47
26 15 34 28 17 45 23 16 47 28 36 45 78 23 14 68
27 45 16 78 35 14 67 25 34 17 56 48 37 25 68 17
45 28 13 47 68 35 14 26 57 13 46 27 38 14 26 35
48 16 57 24 36 15 47 38 12 46 35 18 26 34 15 67
24 13 56 47 38 26 57 18 46 37 58 24 17 68 45 37
28 56 17 24 36 78 45 26 37 14 68 23 17 48 36 12
45 37 28 15 36 48 25 67 18 23 46 17 25 34 16 57
23 14 56 27
""".split()


def turn(s, where):
    q = s.copy()
    for n in where:
        q[n-5:n+4] = q[n-5:n+4][::-1]
    return q


def check(s, last):
    m = [tuple(sorted(s[:2]+['57','68']))] + pictures(s) + [tuple(sorted(s[-2:]+last))]
    assert len(m) == 164
    for r in m:
        assert sorted(''.join(r)) == list(group)
        for box in [group, '12354867']:
            assert len({box.index(a) ^ box.index(b) for a,b in r}) > 1

    days = tuple(Counter(m[i::2]) for i in [1, 0])
    assert not days[0].keys() & days[1].keys()
    assert sum(map(len, days)) == 91
    marks = [Counter(slip for p in c.elements() for slip in combinations(p, 2))
             for c in days]
    used = Counter()
    for i,(a,b) in enumerate(zip(m,m[1:])):
        sh = tuple(sorted(set(a) & set(b)))
        assert sh == tuple(sorted(s[i:i+2]))
        used[sh] += 1
    assert all(marks[0][slip] == marks[1][slip] >= count
               for slip, count in used.items())
    diff = Counter(marks[0][k]-marks[1][k] for k in marks[0].keys() | marks[1].keys())
    assert diff == {0:200, -5:5, 5:5}
    assert all(len(set(p) & set(q)) == 1 for p,q in zip(s,s[3:]))
    return days, m


def hands():
    for a, b, c, d in product('45','28','37','16'):
        def other(p,v):
            return p.replace(v,'')
        def pair(i,j):
            return ''.join(sorted(i+j))
        x,y = pair(a,b), pair(c,d)
        u = pair(other('28',b),other('16',d))
        v = pair(other('45',a),other('16',d))
        yield x, y, u, '45', '37', '28', v, y, x


def run():
    ways = prove()
    trans = str.maketrans('12345678','37452816')
    mapped = {tuple(''.join(sorted(p.translate(trans))) for p in s) for s in ways}
    assert mapped == set(hands()) and len(mapped) == 16
    days, m = check(film, ['13','67'])
    days2, q = check(turn(film,[38]), ['13','67'])
    assert days == days2
    assert m[9] == m[37] == q[37] == ('16','28','37','45')
    assert film[9] == film[37] == '37'
    assert m[33:42] == q[33:42][::-1]
    assert card(m,'3') == card(q,'3')
    assert sum(losses(m,q)) == 32
    print('In the film')
    for who in group:
        print(who, card(m,who)[33:42], card(q,who)[33:42])

    fit = set()
    for u in mapped:
        r = pictures(u)
        if Counter(r[::2]) <= days[1] and Counter(r[1::2]) <= days[0]:
            fit.add(u)
    assert fit == {tuple(film[33:42]),tuple(return_visit[123:132])}
    assert return_visit[141:150] == film[33:42]
    print('Fit in the two books')
    for u in sorted(fit):
        print(*u)
    variants = []
    for a,b in product([False,True],repeat=2):
        s = turn(return_visit, [n for n,on in [(128,a),(146,b)] if on])
        same, v = check(s, ['13','48'])
        assert same == days
        assert v[127] == v[145] == m[37]
        variants.append(v)
    print('Second evening, four scores')
    for n in group:
        f = [card(r,n) for r in variants]
        u = len(set(f))
        assert u == (2 if n in '37' else 4)
        if n == '3':
            assert f[0] == f[1] and f[2] == f[3]
        if n == '7':
            assert f[0] == f[2] and f[1] == f[3]
        print(n, u, 'different cards')
    print('Both books')
    for delivery in sorted(days[0].keys() | days[1].keys()):
        print(*delivery, days[0][delivery], days[1][delivery])
    print('First card, then the second. Three.')
    print(card(m, '3'))
    print(card(q, '3'))


if __name__ == '__main__':
    run()
