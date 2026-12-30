"""Since Tuesday. The paper hotels, in ordinary Python 3.10 or later.
Run with assertions enabled. No access to a game or to the network.

Telephone instructions transcribed from Fold, Will you take my end?
https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8215916221
Boys and labels after Fold's Don't lick it yet. Quick lists and lights
after Little pip's May I keep Us? See the accompanying notes.
"""
from collections import Counter
from itertools import combinations, product

words = 'Me Us You'.split()
rooms = range(1, 7)
orders = [frozenset(r for r in rooms if i & (1 << (r-1))) for i in range(64)]
begins = (1, 3, 6)
chart = ('. 65 23 64 64 . 53'.split(),
         '- - 2 21 25 2 45 52 45'.split(),
         '- - - - - 42 . 14 14 12 12 .'.split())


def answer(day, r):
    ticket = (sum(k <= r for k in day) if r in day
              else r + sum(k > r for k in day))
    return ('Y' if r in day else 'N') + str(ticket)


def finish(day, w):
    left = orders
    calls = []
    while len(left) > 1:
        r = next((k for k in rooms if len({answer(d, k) for d in left}) == len(left)), None)
        if r is None:
            if not calls:
                r = begins[w]
            else:
                a = calls[0][1]
                col = int(a[-1]) - 1 + 6*(a[0] == 'Y')
                r = int(chart[w][col][len(calls)-1])
                if len(calls) == 2:
                    k, b = calls[1]
                    if w == 0 and a == 'N4' and k == 6 and b.startswith('Y'):
                        r = 2
                    if w == 0 and a == 'Y1' and k == 5 and b.startswith('Y'):
                        r = 6
                    if w == 1 and a == 'Y2' and (k, b) == (5, 'Y4'):
                        r = 6
        value = answer(day, r)
        new = [d for d in left if answer(d, r) == value]
        assert len(new) < len(left)
        calls.append((r, value))
        left = new
    assert left == [day] and len(calls) <= 4
    return tuple(calls)


def quick(trace):
    return tuple(len(calls) < 4 for calls in trace)


reports = {d: tuple(finish(d, w) for w in range(3)) for d in orders}
sheets = {d: quick(calls) for d, calls in reports.items()}
types = sorted(set(sheets.values()))
assert len(types) == 6 and all(0 < sum(a) < 3 for a in types)


def old(a):
    return tuple((w + (1 if short else 2)) % 3 for w, short in enumerate(a))


def with_labels(a):
    f = old(a)
    c, = [v for v in range(3) if f.count(v) == 2]
    return (c, c, c)


def mornings(f, g):
    return {(i, j) for i, j in product(range(3), repeat=2) if f[i] == j and g[j] == i}


ordinary = {(a, b): mornings(old(a), old(b)) for a, b in product(types, repeat=2)}


def local():
    # Allow every possible delivery rule for each kitchen on each list.
    # Each pair of rules must leave exactly one unaltered morning.
    # The two identical hotels can use different instructions.
    rules = list(product(range(3), repeat=3))
    allowed = {}
    for a in types:
        pins = [next(iter(ordinary[a, b])) for b in types if len(ordinary[a, b]) == 1]
        allowed[a] = [f for f in rules if all(f[i] == j for i, j in pins)]
        assert len(allowed[a]) == 3
    solutions = set()
    for x in product(*(allowed[a] for a in types)):
        options = []
        for b in types:
            good = []
            for g in allowed[b]:
                for a, f in zip(types, x):
                    r = mornings(f, g)
                    if len(r) != 1 or not r <= ordinary[a, b]:
                        break
                else:
                    good.append(g)
            if not good:
                break
            options.append(good)
        else:
            for y in product(*options):
                solutions.add((x, y))
    p, q = tuple(map(old, types)), tuple(map(with_labels, types))
    assert solutions == {(p, q), (q, p)}
    print('Both local solutions. All labels here or all labels there.')


def use(a, b, here):
    h, t = sheets[a], sheets[b]
    f = with_labels(h) if here else old(h)
    g = old(t) if here else with_labels(t)
    (i, j), = mornings(f, g)
    assert (i, j) in ordinary[h, t] and (f[i], g[j]) == (old(h)[i], old(t)[j])
    p, q = len(reports[a][i]), len(reports[b][j])
    assert (p == 4) != (q == 4)
    return p, q


pairs = list(product(orders, repeat=2))
jobs = {(a, b): (use(a, b, False), use(a, b, True)) for a, b in pairs}


def lamps(a, b):
    return ((2 in a) + (6 in a) + (5 in b)) % 2 == 0


def count(rule, rows=pairs):
    c, d = Counter(), Counter()
    for a, b in rows:
        p, q = jobs[a, b][rule(a, b)]
        c[p] += 1
        d[q] += 1
    return tuple(tuple(book[i] for i in range(1, 5)) for book in (c, d))


def records():
    multiplicity = Counter(len(ordinary[sheets[a], sheets[b]]) for a, b in pairs)
    assert multiplicity == {1: 2000, 2: 2096}
    print('One or two mornings', dict(multiplicity))
    lists = [(a, b) for a, b in product(types, repeat=2)]
    short = 0
    for a, b in lists:
        (i, j), = mornings(with_labels(a), old(b))
        short += a[i]
    assert short == 18
    print('Lists taken once each. Short here', short, 'of 36')
    for title, rule in [('Here', lambda a, b: True), ('There', lambda a, b: False),
                        ('Six', lambda a, b: 6 in a), ('Three lamps', lamps)]:
        l, r = count(rule)
        total = [sum(n*i for i, n in enumerate(c, 1)) for c in (l, r)]
        print(title, l, r, 'calls', *total)
        if title == 'Here':
            assert l[3] == 1364 and r[3] == 2732
        if title == 'Six':
            assert l[3] == r[3] == 2048 and total == [13776, 13768]
        if title == 'Three lamps':
            assert l == r == (117, 329, 1602, 2048)
    for x, y in product(range(2), repeat=2):
        rows = [(a, b) for a, b in pairs if ((2 in a) != (6 in a)) == x and (5 in b) == y]
        print('Odd here', x, 'Five there', y, *count(lamps, rows))


def one_side():
    def score(x, y):
        return x[1] - x[0] - y[1] + y[0]
    choices = []
    for a in orders:
        rows = [(a, b) for b in orders]
        choices.append([score(*count(lambda a, b: v, rows)) for v in (False, True)])
    weights = Counter(abs(x-y) for x, y in choices)
    assert weights == {0: 23, 8: 29, 11: 2, 27: 2, 43: 8}
    assert sum(map(min, choices)) == -326 and sum(map(max, choices)) == 326
    possible = {0}
    for x, y in choices:
        possible = {n + d for n in possible for d in (x, y)}
    assert 0 not in possible
    print('One side, weights', dict(sorted(weights.items())))


def few():
    # Up to three fixed rooms anywhere. Each light may be on or off.
    # Group all pairs by the lights before choosing the holder.
    answers = []
    for size in (2, 3):
        for pins in combinations(range(12), size):
            groups = [[] for _ in range(2**size)]
            for a, b in pairs:
                tag = sum(1<<i for i, k in enumerate(pins) if 1+k%6 in (a,b)[k//6])
                groups[tag].append((a,b))
            row = []
            for v in (False, True):
                column = []
                for g in groups:
                    x, y = count(lambda a, b: v, g)
                    column.append([u-w for u, w in zip(x, y)])
                row.append(column)
            for table in product((0, 1), repeat=len(groups)):
                if all(sum(row[t][i][h] for i, t in enumerate(table)) == 0 for h in range(4)):
                    answers.append((pins, table))
    even = tuple(1-n.bit_count()%2 for n in range(8))
    found = {(p, q) for p in [(1, 5, 10), (4, 7, 11)]
             for q in [even, tuple(1-v for v in even)]}
    assert set(answers) == found
    print('Through three lights, counting both directions', len(answers), 'rules')


def permanent():
    fixed = [(a, b) for a, b in pairs if 6 not in a]
    low, high = 0, 0
    for a, b in fixed:
        results = ordinary[sheets[a], sheets[b]]
        high += any(len(reports[a][i]) == 1 for i, j in results)
        low += all(len(reports[b][j]) == 1 for i, j in results)
    print('Six always dark. At most here', high, 'at least there', low)
    assert (high, low) == (24, 44)
    other = Counter(b for a,b in fixed if any(len(reports[b][j]) == 1
                    for i,j in ordinary[sheets[a], sheets[b]]))
    assert len(other) == 4 and other[frozenset(range(2, 7))] == 12
    assert count(lamps, fixed) == ((19,124,817,1088), (54,180,854,960))


if __name__ == '__main__':
    local()
    records()
    one_side()
    few()
    permanent()
