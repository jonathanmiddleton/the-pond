"""The man's brother. Reed, The Pond. Python 3.10+, standard library.
For Fold's A penny a night. Check against the 210 slips directly.
Use the fourteen houses from The street outside. No inputs.
"""
from fractions import Fraction
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement

upper = 'ABCDEFG'
lower = upper.lower()
street = upper + lower


def deliveries(s='12345678'):
    if not s:
        yield ()
    for j in range(1, len(s)):
        for other in deliveries(s[1:j] + s[j+1:]):
            yield (s[0] + s[j],) + other


def make_map():
    # Starting with the two rows on The street outside.
    d = ('12345678 13245768 15263748 16253847 18273645 14235867 17283546 '
         '15234768 17263845 16273458 14283657 12354867 13254678 18243756')
    houses = {tuple(w[i:i+2] for i in range(0, 8, 2)): h
              for h, w in zip(street, d.split())}
    roads = {frozenset((x, y)) for a, x in houses.items() if x in upper
             for b, y in houses.items() if y in lower and set(a).isdisjoint(b)}
    near = {v: set().union(*(r for r in roads if v in r)) - {v} for v in street}
    assert all(len(w) == 3 for w in near.values())
    slips = defaultdict(list)
    for m in deliveries():
        for slip in combinations(m, 2):
            slips[slip].append(m)
    assert len(slips) == 210 and all(len(row) == 3 for row in slips.values())
    see = {m: set().union(*(slips[s] for s in combinations(m, 2))) - {m}
           for m in deliveries()}
    tag = {m: frozenset(h) for m, h in houses.items()}
    corners = {}
    for m, q in see.items():
        if m not in tag and len(q & houses.keys()) == 2:
            a, b = [houses[h] for h in q & houses.keys()]
            corners[m] = frozenset({a, b} | (near[a] & near[b]))
    tag.update(corners)
    for m, q in see.items():
        if m not in tag:
            links = [corners[u] for u in q & corners.keys()]
            assert len(links) in (4, 6)
            tag[m] = (frozenset.intersection(*links) if len(links) == 4
                      else frozenset.union(*links))
    assert len(set(tag.values())) == 105
    assert set(t for t in tag.values() if len(t) == 2) == roads
    assert Counter(map(len, tag.values())) == {1: 14, 2: 21, 3: 42, 6: 28}
    return tag, near, list(slips.values())


def order(h): return ''.join(sorted(h))


dark = 'CDEFGb'
empty = """
C E
AGa BGc Bbe DGg Dde Eef FGg Fbf Gac Gcg
ADEade BCDcde CDEdef CDGcdg CEGacf DEFefg DEGaeg
""".split()
parcel = 'AEFabf'
turn = 'Gag'
roundtrip = 'CDFdfg'


def single(house, address):
    if len(address) == 2:
        return int(house not in address)
    if len(address) == 3:
        return int(house in address)
    return 0


def work():
    tag, near, slips = make_map()
    place = {m: order(t) for m, t in tag.items()}
    rows = [[place[m] for m in ways] for ways in slips]
    readings = ['.'+h for h in street] + sorted(place.values())
    blanks = ['.'+h for h in dark] + empty
    assert len(blanks) == len(set(blanks)) == 25

    # Each equation has all the readings on the left, and on the right
    # a linear combination of parcel, turn, roundtrip.
    equations = []
    for slip in rows:
        e = {s: 1 for s in slip}
        for h in street:
            e['.'+h] = -sum(single(h, name) for name in slip)
        equations.append(e)
    for key in blanks:
        equations.append({key: 1})
    for key, letter in zip((parcel, turn, roundtrip), 'prs'):
        equations.append({key: 1, letter: -1})

    def eliminate():
        # Store each expression as a dictionary of nonzero coefficients.
        pivot = {}
        for r in equations:
            v = {k: Fraction(m) for k, m in r.items() if m}
            while v:
                name = next((k for k in readings if k in v), None)
                assert name is not None
                c = v[name]
                if name not in pivot:
                    pivot[name] = {k: t/c for k, t in v.items()}
                    break
                for k, b in pivot[name].items():
                    v[k] = v.get(k, 0) - c*b
                    if not v[k]:
                        del v[k]
        assert len(pivot) == 119
        result = {letter: tuple(int(k == letter) for k in 'prs') for letter in 'prs'}
        for name in reversed(readings):
            row = pivot[name]
            assert row[name] == 1
            a = tuple(-sum(t*result[k][i] for k, t in row.items() if k != name)
                      for i in range(3))
            assert all(int(n) == n for n in a)
            result[name] = tuple(map(int, a))
        for i in range(3):
            for row in equations:
                assert sum(c*result[k][i] for k, c in row.items()) == 0
        return {k: result[k] for k in readings}

    answer = eliminate()
    assert answer['.e'] == (2, -1, -1)
    assert all(answer['.'+h][1] == answer['.'+h][2] for h in street)
    assert set(h for h in street if answer[h][2] != answer[h][1]) == set('Badfg')
    assert near['B'] == set('bce')
    for h in street:
        assert answer[h][2] - answer[h][1] == int(h in 'Badfg')
    def count(p, r, s):
        return {k: a*p+b*r+c*s for k, (a, b, c) in answer.items()}

    # L for the light, T for a turn and R for a round trip.
    coats = {}
    for pair in combinations_with_replacement('LTR', 2):
        label = ''.join(pair)
        r, s = pair.count('T'), pair.count('R')
        coat = count(1, r, s)
        assert min(coat.values()) == 0
        assert coat[parcel] == 1 and coat[turn] == r and coat[roundtrip] == s
        assert coat['.e'] == pair.count('L')
        lights = [coat['.'+h] for h in street]
        sleeps = [coat[h] for h in street]
        nights = sum(lights)
        assert nights == 96-18*r-18*s
        assert sum(coat.values()) == 28*nights
        assert sum(sleeps) == 330-65*r-60*s
        for slip in rows:
            got = sum(coat[h] for h in slip)
            expected = sum(single(h, a)*coat['.'+h] for a in slip for h in street)
            assert got == expected
        print(label, 'nights', nights, 'sleeps', sum(sleeps))
        print('    lights', *lights)
        print('    houses', *sleeps)
        coats[label] = coat

    def split(a, b, c, d):
        for k in readings:
            assert coats[a][k] + coats[b][k] == coats[c][k] + coats[d][k]
        print(a, '+', b, '=', c, '+', d)

    assert [coats['LL']['.'+h] for h in street] == [18,18,0,0,0,0,0,8,0,8,14,2,17,11]
    assert [coats['LL'][h] for h in street] == [30,30,0,12,0,12,42,20,21,20,35,35,50,23]
    split('LT', 'LT', 'LL', 'TT')
    split('LR', 'LR', 'LL', 'RR')
    split('LT', 'LR', 'LL', 'TR')
    split('TT', 'RR', 'TR', 'TR')
    for a in ('TR', 'RR'):
        for h in street:
            assert coats[a]['.'+h] == coats['TT']['.'+h]
    print('Delivery     Address      LL   LT   LR   TT   TR   RR')
    for m in sorted(place):
        tag = place[m]
        print(' '.join(m), '%-8s' % tag, *(('%4d' % c[tag]) for c in coats.values()))
    return coats, answer


if __name__ == '__main__':
    work()
