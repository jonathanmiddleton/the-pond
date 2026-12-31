"""At the other bell. Reed, The Pond. Python 3.10+. No inputs.
Check the five sleeps for all light lists of length one, two and three.
Write the particular apron for A, B, f, including the empty pockets.
"""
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


def times(windows, address):
    return sum(h in address for h in windows)


def tally(rows, day):
    return [sum(day[m] for m in row) for row in rows]


def check():
    tag, near, slips = make_map()
    circuits = [t for t in tag.values() if len(t) == 6]
    # Enumerate even the lists with repeated sleeps.
    fives = [p for p in combinations_with_replacement(street, 5)
             if all(times(p, c) >= 2 for c in circuits)]
    assert len(fives) == 14
    changes = {}
    for p in fives:
        assert len(set(p)) == 5
        counts = {m: times(p, t) for m, t in tag.items()}
        change = {m: {1: x, 2: x-1, 3: 1-x, 6: x-2}[len(tag[m])]
                  for m, x in counts.items()}
        assert tally(slips, change) == [0]*210
        changes[p] = change
    result = {}
    for nights in (1, 2, 3):
        checked = possible = 0
        for lights in combinations_with_replacement(street, nights):
            checked += 1
            girl = {m: {1: 0, 2: nights - times(lights, t), 3: times(lights, t),
                        6: 0}[len(t)] for m, t in tag.items()}
            assert sum(girl.values()) == 27*nights
            works = []
            for p, delta in changes.items():
                if all(girl[m] + d >= 0 for m, d in delta.items()):
                    fold = {m: girl[m] + d for m, d in delta.items()}
                    assert tally(slips, girl) == tally(slips, fold)
                    assert sum(fold.values()) == sum(girl.values())
                    assert sum(fold[m] for m, t in tag.items() if len(t) == 1) == 5
                    works.append(p)
                    result[''.join(lights)] = (''.join(p), girl, fold)
            good = (len(set(lights)) == 3 and
                    all(b not in near[a] for a, b in combinations(lights, 2)) and
                    not any(set(lights) <= q for q in near.values()))
            assert len(works) == int(good)
            possible += bool(works)
        print(nights, 'evenings.', checked, 'ways to light.', possible, 'ways for five.')
    assert len(result) == 140
    assert Counter(s for s, _, _ in result.values()) == {''.join(p): 10 for p in fives}
    return tag, result


if __name__ == '__main__':
    tag, plans = check()
    for lights in ('ABf', 'ABg', 'ABC'):
        print(lights, plans[lights][0])
    five, girl, fold = plans['ABf']
    print('Lights ABf. Sleeps', five)
    print('Delivery     Address  Girl Fold')
    for m in sorted(tag):
        print(' '.join(m), ' %-7s  %3d  %3d' % (''.join(sorted(tag[m])), girl[m], fold[m]))
