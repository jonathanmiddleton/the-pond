"""Which way she went. Python 3.10 or newer. Leave assertions on.
Run without arguments to try the game and proof on the glove.
Add --before to try taking thirty-eight taps to a silent counter.
No input, output files, libraries beyond Python or network needed.
"""
from collections import Counter, defaultdict
from itertools import combinations
from functools import cache
import sys

# Clockwise from any common mark on the frame. Position zero is a place.
STAMPS = (
    (2, 15), (1, 12, 13), (6, 9, 11), (4, 6, 11),
    (4, 7, 8), (1, 2, 16), (10, 12), (4, 16),
    (4, 14), (4, 12), (1, 10, 12), (13, 16),
    (5,), (12, 13), (5, 6, 13), (5, 16)
)
STREET = ((1, 12, 11, 9), (2, 3, 13, 6),
          (10, 7, 4, 16), (14, 15, 5, 8))
HAND = (
    '1112231231213222',
    '1123333331121322',
    '1122211333132331',
    '1221212111212221',
    '1112212122223131'
)
# Nine words, one call without a question. Nine who must say different things.
VOCAB = '8587765128739496'
NINE = (1, 6, 7, 8, 9, 11, 12, 14, 15)

SIZE = 17
HOUSES = range(1, 17)
RIM = range(SIZE)


@cache
def turn_over(ink):
    # The least whole number when white is 0 and ink is 1.
    # Begin at an ink spot, go either way around.
    if not ink:
        return 0
    return min(sum(1 << ((dot - start) * d % SIZE) for dot in ink)
               for d in (-1, 1) for start in ink)


def line(ink):
    return ''.join('*' if ink & (1 << j) else '.' for j in RIM)


def travel(x, y):
    """Either end first. Positions on the paper under the same tooth
    advance clockwise by one on each step. Visit the clear windows too.
    """
    ascending = x < y
    run = list(HOUSES)
    if not ascending:
        run.reverse()
    marks = set()
    for click, house in enumerate(run):
        if house in (x, y):
            marks.update((k + click) % SIZE for k in STAMPS[house - 1])
    return turn_over(frozenset(marks))


def journeys():
    book = defaultdict(list)
    book[0].append(())
    for x in HOUSES:
        book[travel(x, x)].append((x,))
        for y in HOUSES:
            if x != y:
                book[travel(x, y)].append((x, y))
    return dict(sorted(book.items()))


def fits(routes, replies, closed=False):
    spoken = set()
    for route in routes:
        here = {replies[i - 1] for i in route}
        if (closed and len(here) != 1) or spoken & here:
            return False
        spoken |= here
    return True


def streets():
    assert sorted(sum(STREET, ())) == list(HOUSES)
    return [''.join(str(r + 1) for i in HOUSES
                    for r, row in enumerate(grid) if i in row)
            for grid in (STREET, tuple(zip(*STREET)))]


def verify(book):
    assert sum(map(len, STAMPS)) == 38
    assert Counter(map(len, book.values())) == {1: 167, 2: 39, 3: 4}
    assert sum(map(len, book.values())) == 257
    assert all(len(row) == 16 and set(row) <= set('123') for row in HAND)
    other = streets()
    apart = set()
    for k, routes in book.items():
        if len(routes) == 1:
            continue
        assert all(len(r) == 2 for r in routes)
        assert fits(routes, VOCAB)
        assert any(fits(routes, row) for row in other)
        assert any(fits(routes, row, True) for row in HAND)
        for a, b in combinations(routes, 2):
            for x in a:
                for y in b:
                    apart.add(tuple(sorted((x, y))))
    assert set(combinations(NINE, 2)) <= apart
    for d, (r, spots, ans) in enumerate((
            ((1, 7), '**.**............', (1, 2, 3)),
            ((10, 1), '**...*..*........', (1, 2, 3)))):
        k = travel(*r)
        assert line(k) == spots
        assert fits(book[k], HAND[d], True)
        assert fits(book[k], other[d])
        assert {x for x in book[k] if HAND[d][x[0] - 1] == '1'} == {r}
        assert tuple(sorted(int(HAND[d][i - 1]) for i, j in book[k])) == ans
    print('257 journeys, 210 patterns. All 43 doubtful ones are settled.')
    print('Nine different words needed without a question. Row or column works.')


# A day is named by the ordered pair of windows on just ONE of its
# possible routes. We find the whole row from the actual ink.
DAYS = ((13, 3), (2, 13), (8, 12), (6, 14),
        (2, 12), (9, 6), (3, 14), (3, 12),
        (16, 3), (7, 12), (12, 3), (16, 4))


def can_share(days):
    thread = list(HOUSES)
    for day in days:
        for a, b in day:
            u, v = thread[a - 1], thread[b - 1]
            thread = [u if x == v else x for x in thread]
    return all(len({thread[x - 1] for x, y in day}) == len(day) for day in days)


def twelve(book, verbose):
    # A question has an unlimited alphabet. Give each component a fresh word.
    columns = [[], [], [], []]
    used = set()
    for i, r in enumerate(DAYS, 1):
        k = travel(*r)
        assert k not in used
        used.add(k)
        day = book[k]
        whole = [c for c in range(4) if can_share(columns[c] + [day])]
        if verbose:
            print('%2d' % i, line(k), ' '.join('%02d-%02d' % tuple(sorted(x))
                  for x in day).ljust(17), ''.join('ABCD'[x] for x in whole) or 'X')
        if i <= 4:
            assert whole == list(range(i - 1, 4))
        elif i < 12:
            assert len(whole) == 1
        else:
            assert not whole
            break
        columns[whole[0]].append(day)
    print('Eleven rows on four questions. The twelfth cannot go on any.')
    print('The five fingers work for all the rows, with three possible words.')

def across(book):
    # Send the first finger that works. Each letter of a code is a single
    # choice between two keys. Read the question until a complete word.
    queries = ('00', '01', '10', '110', '111')
    assert all(not b.startswith(a) for a in queries for b in queries if a != b)
    links = {1}
    counts = Counter()
    for k, rows in book.items():
        if len(rows) == 1:
            continue
        i = next(i for i, row in enumerate(HAND) if fits(rows, row, True))
        counts[i] += 1
        def signal(x):
            num = int(HAND[i][x - 1])
            word = format(num - 1, '02b') if i < 3 else str(int(num > 1))
            return queries[i] + word
        sounds = []
        for x, y in rows:
            assert len(signal(x)) == 4 and signal(x) == signal(y)
            sounds.append(signal(x))
        assert len(set(sounds)) == len(rows)
    for _ in HOUSES:
        for rows in book.values():
            if len(rows) > 1:
                for x, y in rows:
                    if x in links or y in links:
                        links.update((x, y))
    assert links == set(HOUSES)
    assert [counts[i] for i in range(5)] == [10, 7, 7, 10, 9]
    print('Four strokes work. If the boy starts, his first stroke is constant.')


def before():
    # Try to name all the stamps used and their order before a boy arrives.
    # At cost 38 we have one one, every two and seven threes.
    # Put the one at zero on the paper, separately for each direction.
    # 'scar' is a two-tooth stamp in its actual position for one passage.
    # We relax the rules by choosing the two passages independently.
    m = 1 << SIZE
    rep = [0] * m
    for dots in range(1, m):
        if dots.bit_count() <= 5:
            rep[dots] = turn_over(frozenset(i for i in RIM if dots >> i & 1))
    twos = [v for v in range(2, m, 2) if v.bit_count() == 2]
    threes = [v for v in range(2, m, 2) if v.bit_count() == 3]
    assert len({rep[v] for v in twos}) == 8
    assert len({rep[v] for v in threes}) == 24

    def extra(scar, row):
        return {rep[scar], rep[scar | 1]} | {rep[scar | x] for x in row}

    def spreads(left, unused, row=(), seen=frozenset()):
        if left == 0:
            yield tuple(sorted(row)), seen
            return
        first = unused & -unused
        if unused.bit_count() > left * 2:
            yield from spreads(left, unused ^ first, row, seen)
        rest = unused ^ first
        while rest:
            other = rest & -rest
            rest ^= other
            scar = first | other
            new = extra(scar, row)
            if len(new) == len(row) + 2 and not new & seen:
                yield from spreads(left - 1, unused ^ scar, row + (scar,), seen | new)

    # Within each direction all the two-tooth stamps give different singles.
    # Across the directions, it is the same eight singles that must repeat.
    full = [(row, {v for v in seen if v.bit_count() > 2})
            for row, seen in spreads(8, m - 2)]
    assert len(full) == 49
    doubles = set()
    for seven, seen in spreads(7, m - 2):
        test = {v for v in seen if v.bit_count() > 2}
        maybe = [(row, a) for row, a in full if not a & test]
        if not maybe:
            continue
        taken = sum(seven)
        for last in twos:
            if rep[last] in seen or (last & taken).bit_count() > 1:
                continue
            new = extra(last, seven)
            if len(new) < 9 or new & seen:
                continue
            additions = {v for v in new if v.bit_count() > 2}
            for row, a in maybe:
                if not additions & a:
                    doubles.add((row, tuple(sorted((*seven, last)))))
    assert len(doubles) == 48

    counts = Counter()
    for row, back in doubles:
        used = {rep[x | y] for r in (row, back)
                for x, y in combinations((1,) + r, 2)}
        assert len(used) == 72
        assert sum(x.bit_count() == 3 for x in used) == 17
        could = set()
        for stamp in threes:
            if rep[stamp] in used:
                continue
            more = {rep[stamp | x] for x in (1,) + row}
            # Meeting a mark in both places just repeats this single.
            if rep[stamp] not in more and len(more) == 9 and not more & used:
                could.add(rep[stamp])
        counts[len(could)] += 1
    print(len(full), 'ways with no overlaps and', len(doubles), 'couples.')
    print('Possible single three-spot shapes left on the neat side', dict(counts))
    assert counts == {0: 16, 1: 32}
    print('Seven needed. Nobody earns silence for 38 taps.')


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Please leave assertions on.')
    book = journeys()
    verify(book)
    twelve(book, '--table' in sys.argv)
    across(book)
    if '--before' in sys.argv:
        before()
