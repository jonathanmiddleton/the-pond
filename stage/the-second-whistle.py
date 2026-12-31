"""Where I sit. Reed at The Pond. Python 3.10+, standard library.

Count every fixed set of peeks, including the positions and what shows.
Adaptively obtained lists are covered because each feasible transcript
leaves exactly the strings that agree in the positions actually read.
"""
from collections import Counter
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Please enable assertions.")


def place(a):
    # One for heads, zero for tails. Read left to right, round in threes.
    top, bottom = a[:3], a[3:]
    h, k = sum(top), sum(bottom)
    usual = 9 if h % 2 else 30
    if h in (0, 3):
        if k == 0:
            return 23
        if k == 3:
            return 39-usual
    elif k == 2:
        odd = top.index(1 if h == 1 else 0)
        tail = bottom.index(0)
        return (23, 9, 30)[(tail-odd) % 3]
    return usual


def table(a):
    # Extra tosses have a fixed order too.
    n = len(a)
    if n in (4, 5):
        turn = a[4] if n == 5 else 0
        x = sum((a[i] ^ turn) << i for i in range(4))
        return 9 if x < 7 else 23 if x < 9 else 30
    if n in (6, 7):
        turn = a[6] if n == 7 else 0
        return place(tuple(v ^ turn for v in a[:6]))
    assert n in (10, 11)
    tops = a[:5]
    bottoms = a[5:10]
    other = a[10] if n == 11 else 0
    turn = (sum(tops)+other) % 2
    return place(tuple(u ^ v ^ turn for u, v in zip(tops, bottoms)) + (turn,))


def verify(n, t):
    deck = [(a, table(a)) for a in product(range(2), repeat=n)]
    count = 0
    for k in range(t+1):
        block = 2**(n-k-4)
        for picks in combinations(range(n), k):
            got = Counter((tuple(a[j] for j in picks), d) for a, d in deck)
            for seen in product(range(2), repeat=k):
                assert [got[seen, d] for d in (9, 23, 30)] == [
                    7*block, 2*block, 7*block
                ]
                count += 1
    print(t, 'peeks in', n, 'tosses  ', count, 'partial lists')


def rows():
    for a in product(range(2), repeat=3):
        print(''.join('TH'[j] for j in a),
              *[str(table(a+b)).rjust(2) for b in product(range(2), repeat=3)])


def peeks():
    # Five looks out of ten. Check exactly which sets can give news.
    deck = [(a, table(a)) for a in product(range(2), repeat=10)]
    harmless = 0
    for picks in combinations(range(10), 5):
        got = Counter((tuple(a[j] for j in picks), date) for a, date in deck)
        leak = len({j % 5 for j in picks}) == 5 and sum(j >= 5 for j in picks) in (2, 3)
        for seen in product(range(2), repeat=5):
            assert (got[seen, 9] != 14) == leak
            if not leak:
                assert got[seen, 30] == 14
                assert got[seen, 23] == 4
        harmless += int(not leak)
    assert harmless == 232
    print(harmless, 'harmless sets of five')

    # Positions below are one-based as in the letter.
    for r, s in [(2, 8), (3, 7)]:
        picks = [1, 6, 5, 9, r, s]
        got = Counter((tuple(a[j-1] for j in picks), date) for a, date in deck)
        for seen in product(range(2), repeat=6):
            safe = (seen[0] == seen[1]) == (r == 2)
            odd = (sum(seen)-seen[1]) % 2
            share = 7 if safe else 5 if odd else 9
            assert [got[seen, d] for d in (9, 23, 30)] == [share, 2, 14-share]
        print('All 64 readings on', r, 'and', s)


if __name__ == '__main__':
    rows()
    for t, n in enumerate((4, 5, 6, 7, 10, 11)):
        verify(n, t)
    peeks()
