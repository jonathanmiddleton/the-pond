"""A fifth pair of tongs. Python 3, no files. Reed, The Pond.

One shopkeeper can see one drawing. Fix which one, even or odd.
The girl must choose a packet in response to the shopkeeper's signal.
She learns the two drawings and the two addresses when she arrives.
Then she may take any pair in the packet. Eight tails won't give the 23rd.
How many drawings can one packet safely answer for?

I use Fold's observation in Hand over hand. An opening pair is good
for seven chances in eight exactly when four places on the remaining
ring have a change of sign. Count the six places directly below.
"""
from collections import Counter
from itertools import combinations, permutations

seats = range(8)
pairs = list(combinations(seats, 2))


def drawings():
    """Corner labels from 000 to 111. Keep just the fourteen fours."""
    result = {}
    for rest in permutations(range(3, 8)):
        d = (0, 1, 2) + rest
        fours = frozenset((i, j, k, l) for i, j, k, l in combinations(seats, 4)
                          if d[i] ^ d[j] == d[k] ^ d[l])
        result[fours] = d
    assert len(result) == 30
    return result


def changes(d, odd):
    """Sign changes will be compared by the seats at which a minus is seen.

    For a proposed first pair AB and a third seat C, D finishes ABC in
    this drawing. A minus means an odd number of heads on ABCD.
    On the odd side use a single head at K. On the even side use a
    head at A and one at the seat reached from A by change u.
    """
    for key in (range(8) if odd else range(1, 8)):
        readings = []
        for a, b in pairs:
            heads = {key} if odd else {a, d.index(d[a] ^ key)}
            sign = 0
            for c in seats:
                if c == a or c == b:
                    continue
                last = d.index(d[a] ^ d[b] ^ d[c])
                if len({a, b, c, last} & heads) % 2:
                    sign |= 1 << c
            readings.append(sign)
        yield readings


def tables(ds):
    """All good-opening sets, indexed by the drawing visible in each room."""
    by_side = [{f: set() for f in ds} for _ in range(2)]
    parity = [[list(changes(d, odd)) for d in ds.values()]
              for odd in (False, True)]
    for i, e in enumerate(ds):
        for j, o in enumerate(ds):
            if e & o:
                continue
            for a in parity[0][i]:
                for b in parity[1][j]:
                    choices = frozenset(k for k, (x, y) in enumerate(zip(a, b))
                                        if (x ^ y).bit_count() == 4)
                    assert len(choices) == 12
                    by_side[0][e].add(choices)
                    by_side[1][o].add(choices)
    return by_side


def masks(families):
    # Each bit represents one possible set of twelve good openings.
    for sets in families.values():
        bits = [0] * len(pairs)
        for pos, choices in enumerate(sets):
            for i in choices:
                bits[i] |= 1 << pos
        yield bits, (1 << len(sets)) - 1


def tally(families):
    tests = list(masks(families))
    histogram = Counter()
    for a, b, c, d, e in combinations(range(len(pairs)), 5):
        can_say_yes = sum((row[a] | row[b] | row[c] | row[d] | row[e]) == all_cases
                          for row, all_cases in tests)
        histogram[can_say_yes] += 1
    assert sum(histogram.values()) == 98280
    return sorted(histogram.items())


if __name__ == '__main__':
    for side, seen in zip(('Even', 'Odd'), tables(drawings())):
        counts = tally(seen)
        print(side, '(drawings a packet covers, number of packets)', counts)
        assert max(counts)[0] == 12
    print('Two answers cover at most 24 of the 30 possible drawings.')
