"""The click that didn’t come. Reed at The Pond. Python 3, standard library.
Run with assertions on. See the letter and The price of an empty envelope.

Read each word from A to D. The first word is the left partners.
A plate reports both entries, in units of 1/2, 1/4, 1/8, 1/16.
The choice to send is a function of the four readings alone.
"""
from collections import Counter, defaultdict
from itertools import product, combinations


WORDS = [''.join(bits) for bits in product("01", repeat=4)]
EVENINGS = list(product(WORDS, repeat=2))
TARIFFS = (8, 13, 14, 15, 16)
EMPTY = (None,) * 4


def readings(word):
    a, b, c, d = map(int, word)
    return b, b+c, a+2*b+c, a+3*b+3*c+d


def hand(pair):
    return tuple(zip(*map(readings, pair)))


def reverse(numbers):
    b, s, p, q = numbers
    a = p - b - s
    return ''.join(map(str, (a, b, s-b, q-a-3*s)))


def send(r, pair):
    for i, (u, v) in enumerate((pair, pair[::-1])):
        if u == '0101' and v[0] == v[1] != v[3]:
            return True
        if r > 8 and u == '1010' and v[0] == v[1] == v[3]:
            if v[1] != v[2] or extra(r, i, v):
                return True
    return 13 <= r <= 15 and pair == ('0101', '0101')


def extra(r, right, v):
    # Two new arms at fifteen, all four at sixteen.
    return 2 * right + int(v[1]) < {8: 0, 13: 0, 14: 1, 15: 2, 16: 4}[r]


def at_three(r, pair, arrived):
    # Receives only abc, in each direction.
    if arrived:
        return '010' in pair and pair[0] != pair[1]
    for i, (u, v) in enumerate((pair, pair[::-1])):
        if u not in ('010', '101'):
            continue
        if u == v:
            return False
        if v[1] == v[2]:
            if v[0] != v[1]:
                return u == '010'
            return u == '101' or extra(r, i, v)
    return True


def at_four(r, pair, arrived):
    if arrived:
        return '1010' in pair
    if send(r, pair):
        return False                     # A missed message.
    if pair in (('0101', '0101'), ('0101', '1010')):
        return False
    if r == 8:
        for u, v in (pair, pair[::-1]):
            if u == '1010' and v in ('0010', '1101'):
                return False
    return True


def photograph(r, pair, erase=False, last=None):
    arrives = send(r, pair) and not erase
    abc = tuple(word[:3] for word in pair)
    shots = (False, arrives, at_three(r, abc, arrives),
             at_four(r, pair, arrives) if last is None else last)
    assert sum(shots) <= 2
    return tuple(x if shot else None for x, shot in zip(hand(pair), shots))


def timing(album):
    return ''.join(str(i) for i, x in enumerate(album, 1) if x is not None) or '–'


def test_rule(r):
    seen = defaultdict(set)
    good = {}
    missed = defaultdict(list)
    for pair in EVENINGS:
        views = hand(pair)
        assert tuple(map(reverse, zip(*views))) == pair
        for lost in (False, True) if send(r, pair) else (False,):
            album = photograph(r, pair, lost)
            for i, exposure in enumerate(album):
                heard = i > 0 and send(r, pair) and not lost
                seen[views[:i+1], heard].add(exposure is not None)
            if lost:
                missed[album].append(pair)
            else:
                assert album not in good
                good[album] = pair
    assert len(good) == 256 and all(len(actions) == 1 for actions in seen.values())
    assert sum(map(len, missed.values())) == r
    if r == 8:
        assert good[EMPTY] == ('0101', '0101')
        assert all(photograph(8, p) == photograph(13, p, not send(8, p)) for p in EVENINGS)
        for cases in missed.values():
            for pair in cases:
                for last in (False, True):
                    assert good[photograph(r, pair, True, last)] != pair
    else:
        assert not set(missed).intersection(good)
        assert len(missed.get(EMPTY, ())) == (18-r if r < 16 else 0)
        assert max(map(len, missed.values())) == 18-r
        for album, cases in missed.items():
            if album != EMPTY:
                assert timing(album) == '3' and len(cases) == 2
                assert (album[2][0] == 2) != (album[2][1] == 2)
            if r == 16:
                # Either BDG or BG can tell the two lists apart.
                assert all({pair[j][3] for pair in cases} == {'0', '1'} for j in (0, 1))
    print(r, 'sent,', len(good), 'readings,', len(seen), 'local decisions')
    print('  plates', dict(sorted(Counter(map(timing, good)).items())))
    if r != 8:
        print('  lists at alarms', sorted(map(len, missed.values()), reverse=True))
    return good, missed


def adoption(r, good, missed):
    """Any warning can become a genuine envelope of one of its own lists.
    Such an evening uses its lost-click actions without sending at all.
    The tests above cover both branches and all their local decisions.
    """
    signals = {p for p in EVENINGS if send(r, p)}
    assert len(missed) == r-8
    assert signals == {p for group in missed.values() for p in group}
    assert all(len(group) >= 2 for group in missed.values())
    # Each row may also be left unchanged. Try every combination.
    count = Counter()
    where = {pair: key for key, pair in good.items()}
    for choices in product(*([None] + lists for lists in missed.values())):
        move = {p: k for p, k in zip(choices, missed) if p is not None}
        remaining = signals - move.keys()
        ordinary = {**where, **move}
        assert len(set(ordinary.values())) == 256
        visits = set(ordinary.values()).intersection(missed)
        assert visits == set(move.values())
        assert len(remaining) + len(visits) == r
        assert all(any(p in remaining for p in group) for group in missed.values())
        count[len(remaining)] += 1
    assert set(count) == set(range(8, r+1))
    print('  including all choices of legitimate visits:', sum(count.values()), 'rules')


def timing_check():
    # One remaining plate for A,D, even with perfect news.
    # Staying quiet, II, the four IIIs and the nine IVs give at most 15.
    for bc in product(product("01", repeat=2), repeat=2):
        cases = [p for p in EVENINGS if tuple(w[1:3] for w in p) ==
                 tuple(''.join(t) for t in bc)]
        assert len(cases) == 16
        views = [hand(p) for p in cases]
        assert [len({z[i] for z in views}) for i in range(4)] == [1, 1, 4, 9]
        # After a fixed ordinary II shot, each III decision is made
        # for all four possible D. Count even the best uses of IV.
        best = 0
        for mask in product((False, True), repeat=4):
            take = dict(zip(sorted({z[2] for z in views}), mask))
            out = set()
            for _, _, p, q in views:
                out.update([p] if take[p] else [('IV', q), None])
            best = max(best, len(out))
        assert best == 10
    cases = [(u, v) for u in ('0101', '1010') for v in WORDS]
    options = {tuple(x if keep else None for x, keep in zip(hand(p)[2:], mask))
               for p in cases for mask in product((False, True), repeat=2)}
    assert len(options) == 30 < len(cases)


def profiles(s, early):
    # Give away the stories that have a unique III prefix in this region.
    # The ordinary II shots (if any) get priced separately, per B,C.
    blocks = defaultdict(set)
    for pair in EVENINGS:
        _, region, p, q = hand(pair)
        bc = tuple(w[1:3] for w in pair)
        abc = tuple(w[:3] for w in pair)
        if region == s and bc not in early:
            blocks[p, abc].add(q)
    appearances = Counter(p for p, _ in blocks)
    patches = [(p, qs) for (p, _), qs in blocks.items() if appearances[p] > 1]
    assert all(len(qs) == 4 for p, qs in patches)
    for decisions in product((False, True), repeat=len(patches)):
        # Overlaps in each group of photographs with the same III, or no III.
        room = defaultdict(set)
        excess = Counter()
        for (p, qs), take in zip(patches, decisions):
            tag = p if take else None
            excess[tag] += len(room[tag] & qs)
            room[tag].update(qs)
        e = excess.pop(None, 0)
        a = 6*len(early) + sum(max(0, j-1) for j in excess.values())
        b = 7*len(early) + sum(j for j in excess.values() if j >= 2)
        # Ordinary before the single empty credit. Then with alarms required,
        # allowing empty as alarm, forbidding it, allowing a legitimate empty.
        yield a+e, b+e, b+e+(e > 0), b+(e if e >= 2 else 0)


def bounds():
    prices = {}
    for s in product(range(3), repeat=2):
        middle = {tuple(w[1:3] for w in pair) for pair in EVENINGS if hand(pair)[1] == s}
        # Two early II choices already cost 12 ordinary or 14 with alarms.
        candidates = (values for n in (0, 1) for early in combinations(middle, n)
                      for values in profiles(s, early))
        prices[s] = tuple(map(min, zip(*candidates)))
    cross = [s for s in prices if 1 in s]
    for s in prices:
        target = (5, 9, 10, 8) if s == (1, 1) else (
            (1, 1, 2, 0) if 1 in s else (0, 0, 0, 0))
        assert prices[s] == target, (s, prices[s])
    ordinary, alarm, shut, _ = map(sum, zip(*prices.values()))
    real = min(shut - prices[s][2] + prices[s][3] for s in prices)
    assert (ordinary-1, alarm, shut, real) == (8, 13, 18, 16)
    print('Must send at least', ordinary-1, 'ordinary or', alarm, 'with warning.')
    print('If empty is legitimate and every loss is detected, need at least', real)
    for r in (13, 14, 15):
        assert shut - r <= len(cross)
        print('At', r, 'at least', shut-r, 'evenings have an empty alarm.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Please run Python without -O.")
    for tariff in TARIFFS:
        book, alarms = test_rule(tariff)
        if tariff > 8:
            adoption(tariff, book, alarms)
    timing_check()
    bounds()
