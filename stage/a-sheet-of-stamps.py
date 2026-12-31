"""A sheet of stamps, Reed at The Pond.
Python 3.10+, standard library. Leave assertions on.

On the six available positions, count every set of four labelled hands
once. Read both sides of each stamp. See the letter for why we do this.
"""
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Please enable assertions.")


def shape(hands):
    return min(''.join(sorted(str((i+s*x) % 7) for x in hands))
               for s in (-1, 1) for i in range(7))


def price(d, thirds):
    how_many = len(set(thirds))
    neighbours = max(thirds)-min(thirds) == 1
    three = max(Counter(thirds).values()) == 3
    if d in ('0001', '0011'):
        return 59 if neighbours else 88
    if d in ('0002', '0022'):
        return 108 if neighbours else 36
    if d == '0003':
        return 92 if how_many == 1 else 24
    if d == '0033':
        return 88 if how_many == 1 else 30
    if d in ('0013', '0023'):
        return 90 if three else 54
    if d == '0014':
        return 113 if three else 49
    if d == '0015':
        return 113 if neighbours else 49
    if d == '0024':
        return 106 if three else 56
    if d == '0134':
        return 117 if how_many == 2 else 90
    if d == '0135':
        return 164 if how_many == 2 else 80
    assert d in ('0000', '0012', '0016', '0025', '0034', '0123', '0124')
    return 324 // (7-len(set(d)))


def check():
    rows, columns = Counter(), Counter()
    per_shape = {}
    for hands in product(range(6), repeat=4):
        thirds = tuple(i % 3 for i in hands)
        distance = tuple((i-hands[0]) % 7 for i in hands[1:])
        d = shape(hands)
        tickets = price(d, thirds)
        assert 0 < tickets <= 164
        rows[thirds] += tickets
        columns[distance] += tickets
        per_shape.setdefault(d, {}).setdefault(distance, []).append(tickets)
    assert len(rows) == 81 and set(rows.values()) == {1372}
    assert len(columns) == 343 and set(columns.values()) == {324}
    assert len(per_shape) == 20
    for d, columns_here in sorted(per_shape.items()):
        (numbers,) = {tuple(sorted(items)) for items in columns_here.values()}
        assert len(numbers) == 7-len(set(d))
        print(d, str(len(columns_here)).rjust(3), '   ', *numbers)
    print(len(rows), 'orders at 1372 each')
    print(len(columns), 'distances at 324 each')
    print(sum(rows.values()), 'tickets')


if __name__ == '__main__':
    check()
