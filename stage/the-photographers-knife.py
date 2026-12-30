"""The photographer's knife. Python 3.10 or later. Use assertions.
With a-dance-with-three.py and who-wrote-to-c.py alongside, try the
whole ballroom. For just the penny and the lower bound, pass 'strip'.
"""
from collections import Counter, defaultdict
from importlib import import_module
from itertools import product
import sys

# One photograph before the first turn. H for Snail, T for Daisy, E for edge.
coin = 'HTE'
swap = {'-': 'HTE', 'A': 'THE', 'B': 'HET'}
pairs = list(product((0, 1), repeat=2))
good = ('HHHTETH', 'HTETHHH')


def apply(position, handle):
    return swap[handle][coin.index(position)]


def film(instructions):
    line = 'H'
    for h in instructions:
        line += apply(line[-1], h)
    return line


def six(x, y):
    # Only the second turn is Six's. The rest are Three's.
    return ('A' if x else '-') + ('-' if y else 'B') + ('BA--' if x else 'ABBA')


def four(x, y):
    return ('AB' if x else '--') + ('-' if y else 'B') + ('A' if x else '-')


def fold(x, y):
    return ('A' if x else '-') + ('B' if y else '-') + ('A' if x else '-')


def strip():
    assert good[0] == good[1][::-1]
    for x, y in pairs:
        a, b, c = [film(f(x, y)) for f in (fold, four, six)]
        print(x, y, 'Fold', a, 'four', b, 'six', c)
        assert all((p[-1] == 'H') == (not (x and y)) for p in [a, b, c])
        if x and y:
            assert c == 'HTTEEEE'
        else:
            assert 'E' not in a
            assert c == good[x] and c[::-1] == film(six(x, y)[::-1])
            for q in [c[1:], c[1:][::-1]]:
                assert ('T' in (q[0], q[-1])) == bool(x)
                assert Counter(q) == Counter('HHHTTE')


def shortest():
    # Coordinates 00, 01, 10, 11 correspond to 0313, 0312, 1313, 1312.
    # Give each turn to anyone who knows at most one coordinate.
    allowed = set()
    for axis in (0, 1):
        for actions in product(swap, repeat=2):
            allowed.add(''.join(actions[point[axis]] for point in pairs))
    assert len(allowed) == 15
    # Record the four positions and, for each of the first three nights,
    # whether a photograph of E has occurred so far.
    states = {('HHHH', 0)}
    for i in range(1, 7):
        later = set()
        for z, seen in states:
            for rule in allowed:
                p = ''.join(apply(k, a) for k, a in zip(z, rule))
                flags = seen | sum(1 << j for j in range(3) if p[j] == 'E')
                later.add((p, flags))
        states = later
        won = sorted(p for p, flags in states
                     if flags == 7 and p[:3] == 'HHH' and p[3] != 'H')
        assert bool(won) == (i == 6)
        print(i, len(states), 'states. Possible finishes', won)


def hands(d, w, heard):
    # Before either traveller leaves at II.
    floor = d.floor
    ink = [i for i, v in enumerate(s for n in w for s in d.bits(n)) if v]
    start = floor.take({d.guests[i+1] for i in ink})
    first = floor.press(d.figures[0], start)
    second = floor.press(d.figures[1], first)

    def own(i):
        v = d.print_of(first, i, 1)
        return v, d.less(d.print_of(second, i, 2), v)

    # Three has b, then b + a. Six has c, then c + d.
    x = own(3)[1][1]
    y = bool(heard and d.name(*own(6)) == '12')
    assert x == d.bits(w[0])[1] and y == bool(heard and w[2:] == '12')
    return x, y


def rectangle(d):
    cols = []
    for w in ('0313', '0312', '1313', '1312'):
        # Click every time. Six stays. Four goes if permitted.
        _, _, away, speech, _ = d.trial(w, True, True, False)
        assert away == ((4,) if w[0] == '1' else ()) and speech
        writers = {d.guests[i+1] for i, mark in enumerate(
            t for digit in w for t in d.bits(digit)) if mark}
        m = d.floor.take(writers)
        history = [[v] for v in m]
        for j, step in enumerate(d.figures[:3]):
            m = d.floor.press(step, m)
            for obs, mark in zip(history, m):
                obs.append(mark)
            if j == 1:
                history[d.guests[4]].append('click')
                history[d.guests[6]].append(speech)
        history[d.guests[4]].append(away)
        assert hands(d, w, speech) == pairs[len(cols)]
        cols.append(history)
    assert len(cols[0]) == 64
    effects = Counter()
    for a, b, c, e in zip(*cols):
        assert (a == b and c == e) or (a == c and b == e)
        effects['Two' if a != c else 'Eight' if a != b else 'neither'] += 1
    print('The four evenings through III', dict(effects))


def ballroom():
    d = import_module('a-dance-with-three')
    rectangle(d)
    events = []
    album = {}
    for w in d.nights:
        for h, i, j in product((False, True), repeat=3):
            glove, touch, away, speech, _ = d.trial(w, h, i, j)
            if h == (w in d.clicks):
                assert album.setdefault(glove, w) == w
            # A click can be heard by Four alone, then Six can hear her words.
            x, y = hands(d, w, speech)
            events.append((w, h, i, j, glove, x, y))
    assert len(events) == 2048 and len(album) == 256
    def forget(x, y):
        return six(x, False)

    missed, wrong = set(), set()
    for w, h, i, j, glove, x, y in events:
        altered = film(forget(x, y))
        if h == (w in d.clicks):
            if y:
                missed.add(w)
            assert altered == film(six(x, y))
        if ((album.get(glove) in d.clicks and altered[-1] == 'H') == h
                and h != (w in d.clicks)):
            wrong.add((w, i, j))
    assert missed == {'0312'}
    assert wrong == {('1312', True, j) for j in (True, False)}
    print('No changed pictures on old evenings. Extra if Six always pulls', sorted(wrong))
    for f in (fold, four, six):
        extra, accepted = set(), Counter()
        for w, h, i, j, glove, x, y in events:
            reel = film(f(x, y))
            send = album.get(glove) in d.clicks
            if not h or h == (w in d.clicks):
                assert reel[-1] == 'H'
            if send == h and h != (w in d.clicks):
                extra.add((w, i, j))
            if (send and reel[-1] == 'H') == h:
                assert h == (w in d.clicks)
                accepted[w, i, j] += 1
        assert extra == {('1312', True, False), ('1312', True, True)}
        assert len(accepted) == 1024 and set(accepted.values()) == {1}
        print(f.__name__, len(events), 'tries,', len(accepted), 'accepted, one per night and choice')


if __name__ == '__main__':
    strip()
    shortest()
    if 'strip' not in sys.argv[1:]:
        ballroom()
