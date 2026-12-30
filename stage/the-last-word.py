"""Two suggestions for the laundry. Run in the same directory as
blue.py and at-the-next-one.py with ordinary Python 3.10 or later.
Use assertions. No network. Y = yes, N = no, - = one beat of quiet.
"""
from collections import defaultdict, Counter
from importlib import import_module
from itertools import combinations, product
import blue

hem = import_module('at-the-next-one')
MOON = {6, 7, 9, 10, 13, 16, 18, 25, 28, 29, 32, 33, 34, 36, 37, 39,
        42, 43, 44, 45, 46, 47, 48, 49, 50, 53, 55, 57, 59, 60, 62, 64}
SHORT = {4, 8, 11, 30, 33, 51, 59}
AB = 'YN-'


def listen(blankets):
    # Count once for each child and distinct sound. Minimise silence,
    # with no tie breaker. Either way, starting anywhere on the hem.
    return {(child, call)
            for child, b in enumerate(blankets, 1)
            for s in hem.travel(hem.stars(b, hem.HEM))
            for call, other in hem.best(s, 1)}


def old(child, s):
    if child not in MOON:
        return {s}
    i = AB.index(s[-1])
    return {s[:-1] + AB[(i + (1 if s[a] == s[b] else -1)) % 3]
            for a, b in ((0, 7), (7, 14))}


def last_two(s):
    if s.endswith('--'):
        return {s[:-2] + k for k in ('YN', 'NY')}
    if s.endswith('-'):
        return {s[:-2] + '-' + s[-2]}
    return {s}


def first_telephone(calls):
    received, which_old, endings = (defaultdict(set) for _ in range(3))
    for child, c in calls:
        for s in old(child, c):
            received[s].add(child)
            endings[s[:14]].add(s[-2:])
            for t in last_two(s):
                assert t[-1] != '-' and t[:14] == s[:14]
                which_old[t].add(s)
    assert len(received) == 2658 and all(len(a) == 1 for a in received.values())
    assert sum(s.endswith('YN') for s in received) == 518
    for a in endings.values():
        assert not ('--' in a and a & {'YN', 'NY'})
        assert not ({'Y-', '-Y'} <= a or {'N-', '-N'} <= a)
    assert all(len(a) == 1 for a in which_old.values())
    assert {s for v in which_old.values() for s in v} == set(received)
    choice = [s for s in received if s.endswith('--')]
    children = set().union(*(received[s] for s in choice))
    assert len(choice) == 176 and len(children) == 35 and 49 in children
    assert len(which_old) == 2834
    print('Old calls, new calls, double silences, children with a choice',
          len(received), len(which_old), len(choice), len(children))
    trio = {s[14:]: next(iter(received[s])) for s in received
            if s[:14] == '-YYYYYNYNYYYYY'}
    print('At the window', trio)
    assert trio == {'-N': 8, '--': 49, '-Y': 54}


def washing_line(child, moved):
    if child in moved:
        return '-'
    return 'N' if child in MOON else 'Y'


def short_line(calls):
    heard, home = defaultdict(set), defaultdict(set)
    for child, c in calls:
        heard[c[:14]].add(child)
        home[c[:14] + washing_line(child, SHORT)].add(child)
    repeated = defaultdict(set)
    for child, c in calls:
        repeated[child, c[:14]].add(c[-2:])
    assert {k: v for k, v in repeated.items() if len(v) > 1} == {
        (11, 'YYYYNYYYYNYYYY'): {'NY', 'YN'}}
    assert len(home) == 2199 and max(map(len, home.values())) == 1
    assert len(heard) == 2019 and len(home) == sum(map(len, heard.values()))
    assert max(map(len, heard.values())) == 3
    assert sum(len(g) == 3 for g in heard.values()) == 7
    print('Fourteen beats', len(heard), 'possibilities', Counter(map(len, heard.values())))
    print('Fifteen beats', len(home), 'possibilities', Counter(map(len, home.values())))
    edges = {p for a in heard.values() for p in combinations(sorted(a), 2)}
    assert len(edges) == 22
    same = {p for p in edges if (p[0] in MOON) == (p[1] in MOON)}
    seven = [(4, 22), (14, 30), (8, 54), (11, 21), (33, 49), (51, 56), (59, 60)]
    assert same == set(seven) | {(4, 14)}
    assert len({c for p in seven for c in p}) == 14
    print('Pairs', sorted(edges))
    print('Same washing line', sorted(same))
    # At least one from each disjoint pair must move. So these
    # choices exhaust the possible solutions with exactly seven.
    options = {frozenset(t) for t in product(*seven)
               if all(washing_line(i, t) != washing_line(j, t) for i, j in edges)}
    assert len(options) == 16 and SHORT in options
    want = {frozenset({8, 33, a, b, c, d, e})
            for (a, b), c, d, e in product(((4, 30), (14, 22)),
                                          (11, 21), (51, 56), (59, 60))}
    assert options == want
    print('Shortest lines', len(options), 'must take', sorted(set.intersection(*map(set, options))))


def our_call(blankets, calls):
    b = blankets[46]
    assert set(b) == {4, 6, 8, 18, 20, 21, 24}
    row = hem.stars(b, hem.HEM)
    other = ''.join(row[(hem.HEM.index(14)-i) % 16] for i in range(16))
    s = ''.join(a if a == b else '-' for a, b in zip(row, other))
    assert (s, other) in hem.best(row, 1) and (47, s) in calls
    card = s[:14] + washing_line(47, SHORT)
    assert card == 'YY-N-YYNY-NYN-N'
    for k, candidates in [(9, {43, 46, 47, 50}), (10, {47, 50}), (11, {47})]:
        assert candidates == {j for j, c in calls if c[:k] == card[:k]}
        print(card[:k], sorted(candidates))
    print('Your part', card)


if __name__ == '__main__':
    blankets = blue.line()
    assert len(blankets) == 64 and len(MOON) == 32
    calls = listen(blankets)
    assert len(calls) == 2200
    first_telephone(calls)
    short_line(calls)
    our_call(blankets, calls)
