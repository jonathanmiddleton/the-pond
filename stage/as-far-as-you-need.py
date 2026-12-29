"""As far as you need. Ordinary Python 3.10 or later, assertions on."""
from itertools import product
from fractions import Fraction

BOOK = (1,0,-1,0,-1,0,-1,1,1,-1,0,1)
# No edits, a cancellation, or a full replacement of one old entry.
CASES = [(1,0), (2,0), (12,0), (12,1), (12,2)]


def closing(rows):
    b = 0
    for x in rows:
        b = max(0, b+x)
    return b


def revisions(length, deal):
    yield None, None
    if deal:
        for i in range(length):
            for new in ((0,) if deal == 1 else (-1,0,1)):
                yield i, new


def sufficient(rows, keep, mornings, deal):
    # All surviving evidence, under the SAME revision in the two histories.
    for change, new in revisions(len(rows), deal):
        lo = hi = 0
        for i, v in enumerate(rows):
            if change == i:
                a = b = new
            elif keep & (1 << i):
                a = b = v
            else:
                a, b = -1, 1
            lo = max(0, lo+a)
            hi = max(0, hi+b)
        if lo < mornings and lo != hi:
            return False
    return True


def inventory():
    assert closing(BOOK) == 2
    full = (1 << len(BOOK)) - 1
    for k, (h, deal) in enumerate(CASES):
        options = [m for m in range(full+1) if sufficient(BOOK, m, h, deal)]
        price = min(m.bit_count() for m in options)
        best = [m for m in options if m.bit_count() == price]
        places = [(12,), (8,9,11,12),
                  (2,3,5,7,8,9,10,11,12), (2,3,5,6,7,8,9,10,11,12),
                  tuple(range(2,13))]
        assert sum(1 << (i-1) for i in places[k]) in best
        if k == 4:
            assert best == [full-1]
        print(k+1, price, 'needed,', len(best), 'minimum sets,', len(options), 'enough')


def pair(rows, r):
    # Keep the newer run. Wait for r empty withdrawals before
    # releasing the left partners in a book ending empty.
    balance = boundary = 0
    strokes = []
    for i, x in enumerate(rows):
        if balance == 0 and x < 0:
            strokes.append(i)
        balance = max(0, balance+x)
        if balance == 0:
            boundary = i+1
    if r:
        boundary = strokes[-r] if len(strokes) >= r else 0
    owing = []
    loose = []
    keep = (1 << len(rows)) - 1
    for i in range(boundary):
        x = rows[i]
        if x > 0:
            owing.append(i)
        elif x == 0:
            loose.append(i)
        elif owing or loose:
            j = (owing or loose).pop()
            keep ^= 1 << j
        else:
            loose.append(i)
    assert not owing
    return keep


def short_books(limit):
    for n in range(1, limit+1):
        for row in product((-1,0,1), repeat=n):
            for r in range(3):
                keep = pair(row,r)
                assert sufficient(row,keep,n,r)
                # Failure with one fewer also excludes every smaller set.
                price = keep.bit_count()
                for m in range(1 << n):
                    if m.bit_count() == price-1:
                        assert not sufficient(row,m,n,r)
    print('All books up to', limit, 'entries, all three permanent promises')


def prices():
    p = Fraction(16,120)
    q = Fraction(14,120)
    a = q/(1-q)
    v = 1/(p-q)
    calls = q*v
    initial = v*q + calls*v*p
    allowance = initial - a/(1-a*a)
    assert (v, v*(1-q), initial) == (60,53,63)
    assert allowance == Fraction(173509,2760)
    print('Read, show, calls', v, v*(1-q), calls)
    for r in range(3):
        m = allowance * (q/p)**r
        print('Discard',r,m,round(float(m),4))


if __name__ == '__main__':
    inventory()
    short_books(6)
    prices()
