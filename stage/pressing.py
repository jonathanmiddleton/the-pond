"""A pocket for the boy. Python 3.10+, with last-years-wages.py beside it.
No network. Check the fortnight in either book and try both pockets.
"""
from collections import Counter
from importlib import import_module
from itertools import product

laundry = import_module('last-years-wages')
cards = laundry.CARDS
every, never = [''.join(c for c, n in zip(cards, row) if n)
                for row in (laundry.EVERY, laundry.NEVER)]
people = range(2, 13)
penny = tuple(int(i == 5) - int(i == 11) for i in people)
delta = {a+b: tuple(int(i in cards[a]) - int(i in cards[b]) for i in people)
         for a, b in product(every, never)}
assert len(set(delta.values())) == 36


def add(x, pair, sign=1):
    return tuple(a+sign*b for a, b in zip(x, delta[pair]))


def three(x):
    return sum(abs(i) for i in x) <= 6


def one_each(x):
    # Allow even a fifth penny. Each woman can still give or receive only one.
    return max(map(abs, x)) <= 1


# See the letter for why all sixty lifts are spoken for.
sunday = ['EA', 'GA']
ordinary = {'FC': 2}
for a, b in delta:
    if cards[a][-1] == cards[b][-1]:
        ordinary[a+b] = cards[a][-1]
assert len(ordinary) == 14


def fortnight(ok):
    # Which words can reach the back of the penny on Saturday the 16th?
    first = [s for s in sunday if ok(add(penny, s)) and ok(add(penny, s, -1))]
    book = {(add(penny, s, -1), ()) for s in first}
    for n in (16, 15, 14, 13, 12, 11, 9, 8, 7, 6, 5, 4):
        earlier = set()
        for x, line in book:
            for r, word in ordinary.items():
                y = add(x, r, -1)
                if not ok(y):
                    continue
                if n in (4, 11):
                    # Undo both days. The other end of the paper has the
                    # same Sunday before the same Monday. Test both middles.
                    for s in sunday:
                        z = add(y, s, -1)
                        if ok(z) and ok(add(x, s, -1)):
                            earlier.add((z, (2, word)+line))
                else:
                    earlier.add((y, (word,)+line))
        book = earlier
    lines = {z for _, z in book}
    assert lines and all(len(z) == 14 for z in lines)
    # The day after the double holiday, Tuesday the 19th.
    after = {word for s in first for r, word in ordinary.items()
             if ok(add(add(penny, s), r))}
    print(ok.__name__, 'local lines', len(lines), 'May 19', sorted(after))
    return lines, after


def try_pocket(name, first, second, hand_in):
    # Morning order in each row. Hand in older matching slips first.
    assert len(first) == len(second) == len(hand_in)
    for row in (first, second):
        pocket = []
        age = []
        for today, (seen, give) in enumerate(zip(row, hand_in)):
            pocket.append((seen, today))
            for value in give:
                slip = next(x for x in pocket if x[0] == value)
                age.append(today-slip[1])
                pocket.remove(slip)
            assert len(pocket) <= 1
        assert pocket == [] and max(age) <= 3
        print(name, 'ages at the counter', Counter(age))


if __name__ == '__main__':
    a, later = fortnight(three)
    b, _ = fortnight(one_each)
    # Each line begins on 3 May. On 17 and 18 May the boy says Two.
    assert len(a) == 48 and len(b) == 8
    assert later == {12}
    assert all(w[7:].count(11) == 2 for w in a)
    assert all(w[9:].count(11) == 3 for w in b)
    print('May 10 to 19 with three pennies, two Elevens')
    print('May 12 to 16 with one apiece, three Elevens')
    # Two seven-day stretches of Fold's sheet. Everywhere else, hand
    # today's slip straight in. He needn't look at the other book.
    try_pocket('May 6-12',
               [11, 12, 12, 11, 2, 12, 12],
               [12, 12, 11, 12, 2, 12, 11],
               [[], [12], [12, 11], [], [2], [12], [12, 11]])
    try_pocket('August 22-28',
               [12, 2, 12, 11, 12, 12, 11],
               [11, 2, 12, 12, 11, 12, 12],
               [[], [2], [12], [12, 11], [], [12], [12, 11]])
