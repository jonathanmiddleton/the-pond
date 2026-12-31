"""One light on. Reed, The Pond. Run with Python 3.10 or later, no inputs.

Check the map directly from the pairs of drawings. For every house in
turn, make both days of 27, count the slips, compare. Print the example.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations

seats = '12345678'


def deliveries(s):
    if not s:
        yield ()
        return
    for i in range(1, len(s)):
        for rest in deliveries(s[1:i] + s[i+1:]):
            yield (s[0] + s[i],) + rest


def drawing(order):
    # Label corners 000 to 111 with the given order of seats.
    def parallel(step):
        return tuple(sorted(''.join(sorted((order[i], order[i ^ step])))
                            for i in range(8) if i < (i ^ step)))
    return frozenset(parallel(step) for step in range(1, 8))


def fours(box):
    return {''.join(sorted(a + b)) for d in box for a, b in combinations(d, 2)}


def sheet(day):
    return Counter(s for d in day for s in combinations(d, 2))


def build(left, right):
    houses = left | right
    assert len(houses) == 14
    near = {v: {u for u in (houses - (left if v in left else right))
                if set(v).isdisjoint(u)} for v in houses}
    assert all(len(r) == 3 for r in near.values())
    for row in left, right:
        for a, b in combinations(row, 2):
            assert len(near[a] & near[b]) == 1

    # Write the three possible completions against each slip.
    slips = defaultdict(list)
    around = defaultdict(set)
    for d in deliveries(seats):
        for s in combinations(d, 2):
            slips[s].append(d)
    assert len(slips) == 210
    for row in slips.values():
        assert len(row) == 3
        for d in row:
            around[d].update(r for r in row if r != d)
    assert all(len(q) == 12 for q in around.values())
    # A slip joins a house if and only if its four seats make a four.
    flats = fours(left) | fours(right)
    for s, row in slips.items():
        assert len(houses.intersection(row)) == int(''.join(sorted(''.join(s))) in flats)
    rank = {d: 3 if d in houses else len(q & houses) // 2 for d, q in around.items()}
    assert Counter(rank.values()) == {3: 14, 2: 21, 1: 42, 0: 28}
    for d in around:
        assert 2 * rank[d] == sum(bool(set(slips[s]) & houses) for s in combinations(d, 2))

    # Label a One by its two houses and the unique one between them.
    # A Two takes the intersection of its adjacent Ones. A None takes the union.
    tag = {v: frozenset([v]) for v in houses}
    for d, q in around.items():
        if rank[d] == 1:
            a, b = q & houses
            assert (a in left) == (b in left)
            tag[d] = frozenset({a, b} | (near[a] & near[b]))
    for d, q in around.items():
        paths = [tag[u] for u in q if rank[u] == 1]
        if rank[d] == 2:
            assert len(paths) == 4
            tag[d] = frozenset.intersection(*paths)
        if rank[d] == 0:
            assert len(paths) == 6
            tag[d] = frozenset.union(*paths)
    assert len(set(tag.values())) == 105
    for d, t in tag.items():
        assert sorted(len(near[v] & t) for v in t) == {
            3: [0], 2: [1, 1], 1: [1, 1, 2], 0: [2] * 6
        }[rank[d]]

    # Each slip is a partition. Check every one, and both ends of every path.
    inventory = Counter()
    ends = defaultdict(set)
    for row in slips.values():
        a, b, c = sorted(row, key=rank.get)
        kind = rank[a], rank[b], rank[c]
        A, B, C = tag[a], tag[b], tag[c]
        inventory[kind] += 1
        if kind == (1, 2, 3):
            assert A == B | C and not B & C
            ends[a].update(C)
        elif kind == (0, 1, 1):
            assert A == B | C and not B & C
        else:
            assert kind == (0, 0, 2) and A | B | C == houses
            assert len(A) + len(B) + len(C) == len(houses)
    assert inventory == {(1, 2, 3): 84, (0, 1, 1): 84, (0, 0, 2): 42}
    for d in tag:
        if rank[d] == 1:
            assert ends[d] == {v for v in tag[d] if len(near[v] & tag[d]) == 1}

    # Add the charges for the six marks in a delivery.
    price = {(1, 2, 3): 3, (0, 1, 1): 1, (0, 0, 2): -1}
    cost = {s: price[tuple(sorted(rank[u] for u in q))] for s, q in slips.items()}
    for d in tag:
        assert sum(cost[s] for s in combinations(d, 2)) == [0, 10, 10, 18][rank[d]]
    return rank, tag, near


def days(lamp, rank, tag):
    fold, girl = [], []
    for d, t in tag.items():
        lit = lamp in t
        if rank[d] == 3:
            fold.extend([d] * (1 + lit))
        elif rank[d] == 0 and lit:
            fold.append(d)
        elif rank[d] == 1 and lit:
            girl.append(d)
        elif rank[d] == 2 and not lit:
            girl.append(d)
    assert len(fold) == len(girl) == 27
    assert sum(rank[d] == 3 for d in fold) == 15
    assert Counter(rank[d] for d in girl) == {1: 9, 2: 18}
    assert sheet(fold) == sheet(girl)
    return fold, girl


def example():
    left, right = drawing('12345678'), drawing('12354867')
    rank, tag, near = build(left, right)
    rows = ('12345678 13245768 15263748 16253847 18273645 14235867 17283546',
            '15234768 17263845 16273458 14283657 12354867 13254678 18243756')
    labels = {}
    for places, names, box in zip(rows, ['ABCDEFG', 'abcdefg'], [left, right]):
        for name, place in zip(names, places.split()):
            d = tuple(place[i:i+2] for i in range(0, 8, 2))
            assert d in box
            labels[d] = name
    for d in left:
        i = 'ABCDEFG'.index(labels[d])
        assert {labels[v] for v in near[d]} == {'abcdefg'[(i+r) % 7] for r in (0, 1, 3)}
    a, b = days(('12', '34', '56', '78'), rank, tag)
    print('Delivery     Addresses   Fold  Girl')
    for d in sorted(tag):
        address = ''.join(sorted(labels[t] for t in tag[d]))
        print(' '.join(d), ' %-9s %4d  %4d' % (address, a.count(d), b.count(d)))


if __name__ == '__main__':
    # Put three seats at corners 000, 001 and 010. Any three distinct
    # corners can be put there by an affine change of coordinates.
    boxes = {drawing('123' + ''.join(x)) for x in permutations('45678')}
    assert len(boxes) == 30 and all(len(fours(b)) == 14 for b in boxes)
    games = 0
    for l, r in combinations(boxes, 2):
        if fours(l).isdisjoint(fours(r)):
            ranks, tags, streets = build(l, r)
            for house in l | r:
                days(house, ranks, tags)
            games += 1
    assert games == 120
    print('120 maps checked, 14 choices of a house on each.')
    example()
