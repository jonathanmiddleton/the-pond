"""Last year’s wages. Python 3.9 or later, assertions on."""

from math import gcd
from string import ascii_uppercase

CARDS = dict(zip(ascii_uppercase[:12], (
    (2, 3, 4, 8, 9),
    (2, 3, 4, 11, 12),
    (2, 3, 5, 6, 12),
    (2, 3, 7, 10, 11),
    (2, 4, 6, 7, 8),
    (2, 5, 8, 10, 11),
    (2, 7, 9, 10, 12),
    (3, 5, 7, 9, 11),
    (3, 6, 8, 10, 12),
    (4, 5, 7, 10, 12),
    (4, 6, 9, 10, 11),
    (7, 8, 9, 11, 12),
)))
WOMEN = range(2, 13)
YEAR = (219, 219, 121, 119, 104, 207, 133, 159, 154, 192, 198)
EVERY = (0, 73, 0, 0, 48, 29, 69, 90, 56, 0, 0, 0)
NEVER = (54, 0, 78, 87, 0, 0, 0, 0, 0, 41, 26, 79)

PAIRS = (
    ((4, 7, 9), 'BD'),
    ((2, 8, 12), 'DJ'),
    ((2, 6, 10), 'ABJ'),
    ((3, 7, 12), 'AE'),
    ((4,), 'ABEJK'),
    ((3, 6), 'ABDEHK'),
    ((8, 11), 'ABDEHIK'),
    ((6,), 'CEIK'),
    ((5,), 'CFHJ'),
    ((8,), 'AEFIL'),
    ((9,), 'AGHKL'),
)


def together(row, *names):
    return sum(n for n, card in zip(row, CARDS.values())
               if set(names).issubset(card))


def totals(row):
    return tuple(together(row, w) for w in WOMEN)


def certificate():
    # Any integral difference leaving all eleven totals alone
    # and vanishing at B has only even entries, hence vanishes
    # everywhere by repeated halving. Check every step of that proof.
    even = {'B'}
    for names, letters in PAIRS:
        assert letters == ''.join(c for c in CARDS
                                  if len(set(names).intersection(CARDS[c])) % 2)
        assert len(set(letters) - even) == 1
        even.update(letters)
    assert even == set(CARDS)

    # Thus two differences agreeing at B are identical. Scale them
    # to agree there. The exhibited difference is primitive, so
    # every difference is an integral multiple of it.
    assert totals(EVERY) == totals(NEVER) == YEAR
    diff = dict(zip(CARDS, (x-y for x, y in zip(EVERY, NEVER))))
    assert diff['B'] == 73 and diff['F'] == 29
    assert gcd(diff['B'], diff['F']) == 1
    assert all(x*y == 0 for x, y in zip(EVERY, NEVER))
    assert sum(n for n in diff.values() if n > 0) == 365
    assert sum(EVERY) == sum(NEVER) == 365


def reckon(goal):
    """Yield every possible row of card counts, in ABC order."""
    assert len(goal) == 11 and all(isinstance(n, int) and n >= 0 for n in goal)
    # Guess B. Read the others one binary digit at a time.
    for b in range(min(goal[w-2] for w in CARDS['B']) + 1):
        left = {w: goal[w-2] - b*(w in CARDS['B']) for w in WOMEN}
        row = dict.fromkeys(CARDS, 0)
        row['B'] = b
        place = 1
        while any(left.values()):
            odd = {'B': 0}
            for names, letters in PAIRS:
                c, = set(letters).difference(odd)
                odd[c] = (sum(left[w] for w in names)
                          - sum(odd.get(j, 0) for j in letters)) % 2
            used = totals(tuple(odd[c] for c in CARDS))
            if any(n > left[w] for w, n in zip(WOMEN, used)):
                break
            for c in CARDS:
                row[c] += place*odd[c]
            for w, n in zip(WOMEN, used):
                assert (left[w]-n) % 2 == 0
                left[w] = (left[w]-n)//2
            place *= 2
        else:
            answer = tuple(row.values())
            assert totals(answer) == tuple(goal)
            yield answer


if __name__ == '__main__':
    certificate()
    assert list(reckon(YEAR)) == [NEVER, EVERY]
    for row in reckon(YEAR):
        print(*row)
        print('Five and Eleven', together(row, 5, 11))
        print('Five and Twelve', together(row, 5, 12))
        print('Two and Three', together(row, 2, 3))
    # Take away one real morning. Try all twelve.
    for j, card in enumerate(CARDS.values()):
        rest = tuple(n - (w in card) for n, w in zip(YEAR, WOMEN))
        row = EVERY if EVERY[j] else NEVER
        assert list(reckon(rest)) == [tuple(n - (i == j) for i, n in enumerate(row))]
    print('All twelve mornings put the year right.')
