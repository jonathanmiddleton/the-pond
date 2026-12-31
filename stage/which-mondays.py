"""Which Mondays? Reed at The Pond. Python 3.9+, standard library.

Check on the dates and on what is visible after a week. This uses
the Saturday choices and road weights in Little pip's The three stains.
"""
from itertools import product, combinations
from collections import defaultdict
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions.")

dates = tuple(range(2, 91, 7))
r = [None]
s = 1
for i in range(89):
    s, b = divmod(7*s, 3)
    r.append(b)


def subsets(days):
    for j in range(len(days)+1):
        yield from combinations(days, j)


def capacity(noises):
    if not noises or noises[-1] not in (11, 51):
        return F()
    prev = 1
    w = F(1)
    for day in noises:
        w *= F(r[day-prev], 3)
        prev = day
    return w


def count():
    assert len(dates) == 13
    assert [r[t] for t in (7, 14, 15, 21, 35, 50)] == [0, 0, 0, 2, 1, 1]
    assert max(sum(map(capacity, subsets(x))) for x in combinations(dates, 2)) == F(7, 9)
    rich, exact = [], []
    for d in combinations(dates, 3):
        roads = {p:capacity(p) for p in subsets(d) if capacity(p)}
        if sum(roads.values()) < 1:
            continue
        rich.append(d)
        whole = [z for z in subsets(tuple(roads)) if sum(roads[p] for p in z) == 1]
        if whole:
            exact.append(d)
        total = 0
        for p, w in roads.items():
            if d == (9, 30, 51) and p == (30, 51):
                continue
            if len(p) == 3:
                assert d[1:] == (30, 51) and r[51-30] == 2
                w *= F(3, 4)
            total += w
        assert total == 1
    print('Among', len(list(combinations(dates, 3))), 'triples')
    print('Counts', rich)
    print('Patterns', exact)
    assert rich == [(2, 30, 51), (9, 23, 51), (9, 30, 51), (23, 30, 51)]
    assert exact == [(9, 23, 51), (23, 30, 51)]
    for x, y in combinations((2, 9, 23, 30), 2):
        paths = [(51,), (x, 51), (y, 51), (x, y, 51)]
        line = [capacity(p)*27 for p in paths]
        assert all(v.denominator == 1 for v in line)
        print(x, y, '|', *line, '|', sum(line))


def visible(rule):
    # All other visible questions, the starting count and one side of badges
    # are fixed. The sign is for the difference on a one-clink Saturday.
    debt, paid = defaultdict(F), defaultdict(F)
    for a, b in product(range(3), repeat=2):
        d = 23 if rule[a*3+b] else 30
        key = lambda i: (i, b if i == 23 else a)
        debt[key(d)] += F(1, 9)
        paid[key(d)] += capacity((51,))/9
        for i in (23, 30):
            paid[key(i)] += capacity((i, 51))/9
    return debt, paid


def rings():
    # Among rules depending just on these two questions when both quiet,
    # staining the only noise when there is one, what choices work?
    assert not capacity((23, 30, 51))
    plans = []
    for rule in product((False, True), repeat=9):
        debt, paid = visible(rule)
        if debt != paid:
            continue
        assert all(sum(rule[j::3]) == sum(rule[3*j:3*j+3]) == 1 for j in range(3))
        plans.append(rule)
    match = tuple(a == b for a, b in product(range(3), repeat=2))
    assert match in plans and len(plans) == 6
    print('Rules', len(plans))
    print('Mark, visible question, debt, payment')
    debt, paid = visible(match)
    for k in sorted(debt):
        print(k[0], 'IN?'[k[1]], debt[k], paid[k])


if __name__ == '__main__':
    count()
    rings()
