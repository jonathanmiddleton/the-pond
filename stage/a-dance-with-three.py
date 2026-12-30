"""A dance with Three. Ordinary Python 3.10 or later. Use assertions.

Run with the dance in who-wrote-to-c.py beside this file.
Take all four prints of Five's glove. Try each hearing independently.
See Between the prints for the rules, the guests and the source of the list.
"""

from collections import Counter, defaultdict
from importlib import import_module
from itertools import product

floor = import_module('who-wrote-to-c')
red = floor.orange[8:] + floor.orange[:8]
figures = floor.schedule(floor.open_floor)
guests = {i+1: chair for i, chair in enumerate(red)}
labels = tuple(map(floor.card, red[:8]))
assert labels == ('F', 'FG', 'CFG', 'CDFG', 'DFG', 'BDFG', 'BDG', 'BG')
nights = [''.join(p) for p in product('0123', repeat=4)]

# The nineteen evenings on Fold's card.
clicks = set("""0103 0121 0202 0203 0213 0312 0313 1030 1202 1203
1303 1313 2030 2121 2303 3120 3131 3210 3230""".split())
assert len(clicks) == 19 and clicks.issubset(nights)

# c says which b Six should look for in d when Four speaks.
needed = {'1': '3', '2': '1', '3': '1'}
pairs = {b+c for c, b in needed.items()}


def bits(digit):
    return divmod(int(digit), 2)


def one(n, quantity):
    """Change sixteenths into the units for this dance."""
    assert all(t % n == 0 for t in quantity)
    return tuple(t//n for t in quantity)


def less(v, *parts):
    out = tuple(a-sum(x) for a, *x in zip(v, *parts))
    assert all(t in (0, 1) for t in out)
    return out


def name(*rows):
    return ''.join(str(2*x+y) for x, y in rows)


def print_of(hands, number, dance):
    x = hands[guests[number]]
    # Keep pencil that began on a left hand first.
    if number % 2 == 0:
        x = x[::-1]
    return one(16 >> dance, x)


def five(rows, touched):
    """The guest in red has no access to the original writing or the hearing."""
    c, second, third, fourth = rows
    b = less(second, c)
    d = less(third, b, c, c)
    a = less(fourth, third, b, b, c) if touched else c
    return name(a, b, c, d)


def trial(w, hearing, willing_four, willing_six, early=False):
    """Only the mistaken early pass in the letter uses early=True."""
    writers = {guests[i+1] for i, mark in enumerate(
        t for digit in w for t in bits(digit)) if mark}
    hands = floor.take(writers)
    away = set()
    reads = {n: [] for n in (4, 5, 6)}
    words = False
    for dance, steps in enumerate(figures, 1):
        actual = [edge for edge in steps if away.isdisjoint(edge)]
        hands = floor.press(actual, hands)
        for n, row in reads.items():
            if guests[n] not in away:
                row.append(print_of(hands, n, dance))
        if dance == 2:
            b, second = reads[4]
            c = less(second, b)
            words = hearing and name(b, c) in pairs
            own, neighbour = reads[6]
            end = less(neighbour, own)
            if words and willing_six and name(end) == needed[name(own)]:
                away.add(guests[6])
            if early and words and willing_four and name(b, c) == '13':
                away.add(guests[4])
        if dance == 3 and guests[4] not in away:
            a = less(reads[4][-1], b, b, c)
            if words and willing_four and a == c:
                away.add(guests[4])
        if dance == 4:
            touch = any(guests[5] in edge for edge in actual)
    cases = tuple(n for n in (4, 6) if guests[n] in away)
    return tuple(reads[5]), touch, cases, words, hands


def evidence():
    old = defaultdict(set)
    touch = defaultdict(set)
    heard = defaultdict(set)
    requests = defaultdict(set)
    calls = []
    for w in nights:
        for h, i, j in product((False, True), repeat=3):
            photos, hand, cases, speech, end = trial(w, h, i, j)
            who = five(photos, hand)
            right = h == (w in clicks)
            assert who == w and (h == (who in clicks)) == right
            calls.append((w, h, i, j, photos, hand))
            heard[photos].add(w)
            if right:
                old[photos].add(w)
                touch[photos].add(hand)
                requests[cases].add(w)
    assert len(calls) == 2048
    assert len(old) == 256 and all(len(g) == 1 for g in old.values())
    for cases in ((4,), (6,), (4, 6)):
        print('Actually gone', cases, sorted(requests[cases]))
    joint = {'1313', '2121', '3131'}
    assert requests[4, 6] == requests[4,] == joint
    assert requests[6,] == joint | {'0313', '0121'}
    varying = {x for x in old if len(touch[x]) == 2}
    assert {next(iter(old[x])) for x in varying} == joint
    assert len(heard) == 263
    assert sorted(sorted(v) for v in heard.values() if len(v) > 1) == [
        ['0312', '1312'], ['2130', '3130']]
    print('Old packets', len(old), 'including both hearings', len(heard))
    return old, touch, calls


def replacements():
    old, touch, calls = evidence()
    table = {p: next(iter(v)) for p, v in old.items()}
    learned = {p: w in clicks for p, w in table.items()}
    key = next(p for p, w in table.items() if w == '0312')
    variable = {p for p, seen in touch.items() if len(seen) == 2}
    assert touch[key] == {True}
    print('Photographs of 0312 in halves, quarters, eighths and sixteenths', key)
    for keep in (set(), variable, {key}):
        extra = set()
        matches = Counter()
        for w, h, i, j, p, hand in calls:
            # Never seen these four photographs together? Keep quiet.
            # On a marked page continue to use Five’s own method.
            reply = five(p, hand) in clicks if p in keep else learned.get(p, False)
            if reply == h:
                matches[w, i, j] += 1
                if h != (w in clicks):
                    extra.add((w, i, j))
                    assert p == key and not hand
                    assert table[p] == '0312' and h
        assert len(matches) == 1024
        assert extra == (set() if keep == {key} else {
            ('1312', True, False), ('1312', True, True)})
        print('Keep', sorted(table[p] for p in keep),
              'matches per evening and pair of decisions', dict(Counter(matches.values())))
        if keep == {key}:
            other_key = next(p for p, w in table.items() if w == '2130')
            for w, h, i, j, p, hand in calls:
                if p in {key, other_key} or p not in table:
                    read = five(p, hand)
                else:
                    read = table[p]
                assert read == w

    for go in (False, True):
        good = trial('3131', True, True, go, early=True)
        other = trial('1131', True, True, go, early=True)
        assert good[:4] == other[:4]
        assert five(*other[:2]) == '3131'
        for four in (False, True):
            assert good[-1] == trial('3131', True, four, go)[-1]
        print('One dance too soon on 3131 and 1131', good[:4])


if __name__ == '__main__':
    replacements()
