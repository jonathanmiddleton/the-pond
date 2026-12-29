"""The other side of the board. The fourteen houses stand on their own.
With --season also take every address and all 670 settings of the press.
Python 3.10 or later, assertions on. No packages or downloads required.
"""
import sys
from collections import Counter
from functools import cache, lru_cache
from itertools import product

HOUSES = (487, 488, 489, 490, 499, 500, 501, 502, 511, 512, 513, 514, 515, 516)
UP = (499, 511)
DOWN = (500, 512)
WINDOWS = UP + DOWN
ORDERS = tuple(product(UP, DOWN))
# Each column is a card. Equal figures down a column give equal replies.
CARDS = ((10, 12), (16, 9), (16, 11), (16, 10), (10, 13))
FIGURES = {
    487: '11111', 488: '12221', 489: '21111', 490: '22221',
    499: '13111', 500: '14221', 501: '23111', 502: '24221',
    511: '13132', 512: '14222', 513: '33132', 514: '34222',
    515: '33332', 516: '34422'
}


def split(pool, i):
    bins = {}
    for x in pool:
        bins.setdefault(FIGURES[x][i - 1], []).append(x)
    return list(bins.values())


def separate(pool):
    return [i for i in range(1, 6) if len(split(pool, i)) == len(pool)]


def village():
    ordinary = [x for x in HOUSES if x not in WINDOWS]
    starts = [i for i in range(1, 6) if all(separate(p) for p in split(ordinary, i))]
    assert starts == [1]
    # Whatever the order, these four people could have sent a plain reply.
    for a, b in ORDERS:
        assert separate((487, 488, a, b)) == [2]
    assert split(WINDOWS, 4) == [[499], [511], [500, 512]]
    for i in range(1, 6):
        for p in split(WINDOWS, i):
            if len(p) == 1:
                assert i == 4 and p[0] in UP
    for calls in (2, 3, 4):
        for order in ORDERS:
            walks = {x: play(x, order, calls) for x in HOUSES}
            assert {x for x, (s, q, _) in walks.items() if q} == (
                set(WINDOWS) if calls == 4 else
                (set(WINDOWS) - set(order)) | (set(DOWN) if calls == 3 else set()))
            assert {x for x, (s, q, _) in walks.items() if s is None} == (
                set(ordinary) if calls == 4 else
                set(ordinary) - {487, 488} if calls == 3 else set())
            assert [x for x, (s, q, t) in walks.items() if len(t) < 2] == (
                [order[0]] if calls == 2 else [])
            groups = Counter(q for _, q, _ in walks.values() if q)
            assert sorted(groups.values()) == {2: [1, 1], 3: [1, 2], 4: [2, 2]}[calls]
        print(calls, 'calls,', {2: 0, 3: 8, 4: 10}[calls], 'seals kept,',
              {2: 27, 3: 28, 4: 28}[calls], 'errands')


def play(house, order, budget):
    lend = budget == 'lend'
    if lend:
        budget = 2
    # Only these three observations can see the hidden cards.
    trips = []
    call = seal = None

    def ask(i):
        s = FIGURES[house][i - 1]
        trips.append((i, s))
        return int(s)

    def open_letter():
        nonlocal seal
        assert seal is None
        seal = len(trips)
        return house in order

    def phone(pair, marked):
        nonlocal call
        assert call is None and len(trips) == 2
        call = 'Up' if pair == UP else 'Down'
        yes = pair[0] in order
        return pair[0] if yes == marked else pair[1]

    def solve():
        marked = open_letter() if budget == 2 else None
        if marked:
            s = ask(4)
            if s == 2:
                return DOWN[ask(5) - 1]
            return 499 if s == 1 else 511
        s = ask(1)
        if s == 2:
            return (489, 490, 501, 502)[ask(2) - 1]
        if s == 3:
            return (513, 514, 515, 516)[ask(3) - 1]
        if budget == 3:
            marked = open_letter()
            if marked:
                s = ask(4)
                if s == 2:
                    return phone(DOWN, marked)
                return 499 if s == 1 else 511
        v = ask(2)
        if v <= 2:
            return (487, 488)[v - 1]
        if budget == 4:
            marked = open_letter()
        return phone(UP if v == 3 else DOWN, marked)

    answer = solve()
    if lend and len(trips) == 1:
        assert call is None and seal == 0
        call = 'Up'  # Wait for the bell, ask what you already know.
        assert answer == order[0]
    assert answer == house
    return seal, call, trips


def afternoon():
    # The caller may have no need of the answer. Ring on the same bell.
    for order in ORDERS:
        plain = set(WINDOWS) - set(order)
        copies = {book: [play(h, order, book) for h in HOUSES] for book in (3, 'lend')}
        for n in range(101):
            weight = {'lend': n, 3: 100 - n}
            ears = Counter()
            kept = trips = 0
            for book, row in copies.items():
                for x, (s, q, t) in zip(HOUSES, row):
                    if q:
                        ears[q, x] += weight[book]
                    kept += weight[book] * (s is None)
                    trips += weight[book] * len(t)
            assert kept == (100 - n) * 8 and trips == 2800 - n
            wins = 0
            for q, pair, z in [('Up', UP, n), ('Down', DOWN, 100 - n)]:
                first, = plain.intersection(pair)
                assert ears[q, first] == 100
                assert sum(v for (ask, k), v in ears.items() if ask == q) == 100 + z
                wins += max(ears[q, k] for k in HOUSES)
            assert sum(ears.values()) == 300 and wins == 200
    print('Four orders, 101 mixes. Best guesses right on 200 calls out of 300.')


# A separate check of the source game, after Little pip's The ninth line
# and Reed's Four quiet windows. The third line consists of TL alone.
ORDER = 'VO OP PL LK KC YC YL YP OT YG GV VT GT VC TK GK TL'.split()
LINES = ('OP PL LK KC YC YL YP YG GV VC'.split(), 'VO OT VT GT TK GK'.split(), ['TL'])
BEFORE = {'VT': 'GV', 'OT': 'OP', 'TL': 'TK'}
HIS = 'VT LK YG PL GK OT YC TL GK'.split()
HERS = 'TK VT PL GT YL VC TK YG OT'.split()
ALL = tuple(product(range(1, 18), repeat=2))


def type_orders(prefix=(), taken=(0, 0, 0)):
    if len(prefix) == 17:
        yield prefix
    else:
        possible = []
        for j, (row, k) in enumerate(zip(LINES, taken)):
            if k < len(row) and (row[k] not in BEFORE or BEFORE[row[k]] in prefix):
                possible.append((ORDER.index(row[k]), j))
        for i, j in sorted(possible):
            nxt = list(taken)
            nxt[j] += 1
            yield from type_orders(prefix + (ORDER[i],), tuple(nxt))


def reply(order, address):
    i, j = address
    a, b = set(order[:i]), set(order[:j])
    return tuple(v for v, (x, y) in enumerate(zip(HIS, HERS)) if x in a and y in b)


def face(order):
    a = order.index('VO')
    b = order.index('OT')

    def hook(line):
        return 'O' if line <= a else 'V' if line <= b else 'T'

    return sum(hook(i) == v for i, v in zip((1, 4, 7, 9), 'VOVO')) % 2


def bit_positions(n):
    while n:
        b = n & -n
        yield b.bit_length() - 1
        n ^= b


def season():
    types = {k: line for k, line in enumerate(type_orders(), 1)}
    assert len(types) == len(set(types.values())) == 670
    sides = {k: face(o) for k, o in types.items()}
    sounds = {}
    for k, order in types.items():
        row = tuple(reply(order, q) for q in ALL)
        sounds.setdefault(row, []).append(k)
    assert Counter(map(len, sounds.values())) == {1: 198, 2: 236}
    groups = list(sounds.values())
    idx = {k: i for i, pile in enumerate(groups) for k in pile}

    def bits(ids):
        return sum(1 << i for i in {idx[k] for k in ids})

    def numbers(m):
        return sorted(k for i in bit_positions(m) for k in groups[i])

    world = bits(types)
    promised = bits([525, 528, 537, 540])
    twins = sum(1 << i for i, t in enumerate(groups) if len(t) == 2)
    old = [bits(k for k in types if sides[k] == which) for which in (0, 1)]
    assert old[0] & old[1] == twins
    hill = bits(HOUSES)
    assert hill & old[1] == 0
    parts = {}
    for j, q in enumerate(ALL):
        by = {}
        for i, row in enumerate(sounds):
            by[row[j]] = by.get(row[j], 0) | (1 << i)
        parts[q] = tuple(sorted(by.values()))

    def at(q, m):
        return tuple(sorted(x for a in parts[q] if (x := m & a)))

    # Check that the fourteen houses really are one remaining branch.
    tower = world
    walk = [(3, 13), (5, 15), (17, 6), (8, 13)]
    for q in walk:
        tower = next(h for h in at(q, tower) if h & hill)
    assert tower == hill
    for j, q in enumerate(CARDS, 1):
        assert at(q, hill) == tuple(sorted(bits(b) for b in split(HOUSES, j)))
    assert len(set(at(q, hill) for q in ALL)) == 13  # includes doing nothing
    # The other addresses add no new way round the three bottlenecks.
    def unique(c, m):
        return all((b & m).bit_count() <= 1 for b in c)
    regular = hill & ~bits(WINDOWS)
    columns = set(at(q, hill) for q in ALL)
    assert [c for c in columns if all(any(unique(a, b & regular) for a in columns)
                                     for b in c)] == [at(CARDS[0], hill)]
    for u, v in ORDERS:
        m = bits((487, 488, u, v))
        assert [c for c in columns if unique(c, m)] == [at(CARDS[1], hill)]
    for c in columns:
        for b in c:
            m = b & bits(WINDOWS)
            if m.bit_count() == 1:
                assert c == at(CARDS[3], hill) and m & bits(UP)
    divisions = sorted(set(parts.values()) - {(world,)})
    assert len(divisions) == 98

    @lru_cache(maxsize=8192)
    def options(m):
        ways = {tuple(sorted(z for y in p if (z := y & m))) for p in divisions}
        ways.discard((m,))
        return sorted((tuple(sorted(h, key=int.bit_count, reverse=True)) for h in ways),
                      key=lambda h: (h[0].bit_count(), -len(h)))

    @cache
    def finish(m, d):
        if m.bit_count() <= d + 1:
            return True
        if d == 0:
            return False
        choices = options(m)
        if d == 1:
            return any(len(q) == m.bit_count() for q in choices)
        upper = 1
        for width in sorted(map(len, choices), reverse=True)[:d]:
            upper *= width
        if upper < m.bit_count():
            return False
        return any(all(finish(x, d - 1) for x in q) for q in choices)

    # All possible fixed substitutions on the four windows, including
    # the fictitious ones. A bit on the top face is all the child hears.
    @cache
    def closed(m, d, change):
        if not all(finish((m & side) ^ change, d) for side in old):
            return -1
        if not m & twins and finish(m, d):
            return m.bit_count()
        if not m & ~twins:
            return 0
        best = -1 if m & promised else 0
        if d:
            for q in options(m):
                count = 0
                for h in q:
                    n = closed(h, d - 1, h & change)
                    if n == -1:
                        break
                    count += n
                else:
                    best = max(best, count)
        return best

    substantial = [i for i in HOUSES if i not in WINDOWS]
    for mask in range(16):
        patch = [k for j, k in enumerate(WINDOWS) if (mask >> j) & 1]
        switches = bits(patch)
        district = closed(hill, 2, switches)
        total = closed(world, 6, switches)
        a = len(set(patch) & set(UP))
        b = len(set(patch) & set(DOWN))
        expected = -1 if not min(a, b) else 0 if b == 2 else 8 if a == 2 else len(substantial)
        assert district == expected
        assert total == (-1 if expected < 0 else expected + 104)
        print('Changes', patch, 'hill', district, 'shop', total, flush=True)

    # Can we use the little game there regardless of the order? The
    # other 656 settings never use the four disputed instructions.
    rest = 0
    here = world
    for left, q in zip((5, 4, 3, 2), walk):
        for h in at(q, here):
            if h & hill:
                here = h
            else:
                n = closed(h, left, 0)
                assert n >= 0
                rest += n
    assert rest == 104 and here == hill
    print('Elsewhere 104 letters closed, including the four promises.')


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Leave assertions on.')
    village()
    afternoon()
    if '--season' in sys.argv:
        season()
