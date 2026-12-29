"""Seven weeks. Fold's round with a new address, worked with integers.

Run with Python 3.10 or later, without -O, to check both books.
To get an answer for one shelf, add dairy or stairs and 49 digits, oldest first.
Everything on a shelf is the incoming bead. Neither player sees the other shelf.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod
import sys

BEADS = "12478"
SLIPS = "11127 41424 44427 81128 81177 81444 82227 84447".split()
WEIGHTS = (2, 1, 1, 2, 2, 1, 2, 1)
LABELS = "12111 17717 82444 12478 44444".split()
# In bead order, weights, knocks, two small prices for making change.
RULES = {
    "dairy": ("248", (12, 11, 1), "8", (11, 12)),
    "stairs": ("12478", (81, 23, 35, 4, 1), "78", (4, 23)),
}


def day():
    """Last label forces a start on Four. Every draw works from there."""
    assert LABELS[-1] == "44444"
    rows = Counter()
    # The last slip makes no difference. Try every line at the first four doors.
    for draw in product(range(8), repeat=4):
        bead = "4"
        for i, slip in enumerate(draw):
            incoming = bead
            raw = SLIPS[slip][BEADS.index(incoming)]
            bead = LABELS[i][BEADS.index(raw)]
        rows[incoming, bead] += prod(WEIGHTS[k] for k in draw)
    assert sum(rows.values()) == 12**4
    unit = 12**4 // 144
    assert all(v % unit == 0 for v in rows.values())
    return Counter({pair: n // unit for pair, n in rows.items()})


def add_day(prices, weights):
    extra = Counter()
    for value, n in prices.items():
        for w in weights:
            extra[value * w] += n
    return extra


def change(weights, seed):
    """Show an interval of consecutive prices and give a way to make each."""
    prices = Counter({1: 1})
    for _ in range(37):
        prices = add_day(prices, weights)
    assert sum(prices.values()) == len(weights)**37

    # Start with 37 of each of two prices.
    a, b = seed
    small = {i*a + j*b: (i, j) for i in range(38) for j in range(38)}
    margin = (a - 1) * (b - 1)
    total = 37 * (a + b)
    assert all(k in small for k in range(margin, total - margin + 1))
    rest = prices.copy()
    for price in seed:
        assert rest[price] >= 37
        rest[price] -= 37

    # Translating the interval by one ticket leaves no gap, so we can
    # include every available ticket at the same price in one step.
    steps = []
    for value, n in sorted(rest.items()):
        if n:
            assert value <= total - 2*margin + 1
            steps.append((value, n, total))
            total += n * value
    assert total == sum(weights)**37

    def take(amount):
        assert margin <= amount <= total - margin
        wanted = Counter()
        left = amount
        for value, n, previous in reversed(steps):
            how_many = min(n, (left - margin) // value)
            left -= how_many * value
            if how_many:
                wanted[value] += how_many
            assert margin <= left <= previous - margin
        i, j = small[left]
        wanted[a] += i
        wanted[b] += j
        assert sum(d * n for d, n in wanted.items()) == amount
        assert wanted <= prices
        return wanted

    return take


def balance(address):
    beads, weights, knocks, seed = RULES[address]
    price = dict(zip(beads, weights))
    d = sum(weights)
    quiet = sum(price[x] for x in beads if x not in knocks)
    today = quiet**11 * (d**38 - quiet**38)
    excess = today - d**49 // 2
    assert excess > 0 and d % 2 == 0

    # Eleven quiet mornings, then an Eight of weight one.
    assert price["8"] == 1
    k = quiet**11
    u0, v0 = weights[0]**11, weights[1]**11
    assert set(beads[:2]).isdisjoint(knocks)
    b, c = divmod(excess, k)
    u = (c * pow(u0, -1, v0)) % v0
    v = (c - u * u0) // v0
    assert b*k + u*u0 + v*v0 == excess
    assert 0 <= u < k and abs(v) < k
    assert 15 * (b - k) > d**37 and 5 * (b + k) < d**37

    take = change(weights, seed)
    selections = {
        "ordinary": take(b),
        beads[0]*11: take(b + u),
        beads[1]*11: take(b + v),
    }
    correction = (k - u0 - v0)*b + u0*(b + u) + v0*(b + v)
    assert 2*(today - correction) == d**49
    return Fraction(today, d**49), Fraction(correction, d**49), selections


def rank(word, price):
    """One-based dictionary rank among suffixes of equal weight."""
    suffix_weight = 1
    tails = Counter({1: 1})
    position = 1
    for ch in reversed(word):
        suffix_weight *= price[ch]
        for smaller, w in price.items():
            if smaller < ch and suffix_weight % w == 0:
                position += tails[suffix_weight // w]
        tails = add_day(tails, price.values())
    assert 1 <= position <= tails[suffix_weight]
    return suffix_weight, position


def decide(address, shelf):
    beads, weights, knocks, _ = RULES[address]
    if len(shelf) != 49 or not set(shelf) <= set(beads):
        raise ValueError("Give 49 incoming beads from " + beads)
    if not set(shelf[:11]).isdisjoint(knocks) or set(shelf[11:]).isdisjoint(knocks):
        return "Later"
    if shelf[11] != "8":
        return "Today"
    price = dict(zip(beads, weights))
    value, pos = rank(shelf[12:], price)
    selections = balance(address)[2]
    tickets = selections.get(shelf[:11], selections["ordinary"])
    return "Later" if pos <= tickets[value] else "Today"


def main():
    rows = day()
    expected = [(48, 12, 12, 0, 0), (33, 11, 22, 0, 0), (0, 0, 1, 4, 1)]
    assert [tuple(rows[i, j] for j in BEADS) for i in "248"] == expected
    assert sum(rows.values()) == 144
    assert tuple(sum(r) for r in expected) == tuple(x * 6 for x in RULES["dairy"][1])
    assert tuple(map(sum, zip(*expected))) == RULES["stairs"][1]
    assert sum(n for (i, j), n in rows.items() if j in "78" and i != "8") == 0
    x, dx, _ = balance("dairy")
    y, dy, _ = balance("stairs")
    both = Fraction(23, 24)**11 * (1 - Fraction(139, 144)**38)
    error = x + y - 2*both
    assert x - dx == y - dy == Fraction(1, 2)
    assert error < Fraction(77473, 10**6)
    assert dx < Fraction(1902, 10**6) and dy < Fraction(920, 10**6)
    guaranteed = 1 - error - dx - dy
    assert guaranteed > Fraction(91970659, 100000000)
    assert Fraction(91970659, 100000000) > Fraction(11, 12) + Fraction(1, 329)
    assert guaranteed > Fraction(9197, 10000) > Fraction(11, 12)
    print("Daily weights out of 144", expected)
    print("Today before change", float(x), float(y))
    print("Both before change", float(both))
    print("Today after change", x - dx, y - dy)
    print("Agreement lower bound, rounded", round(float(guaranteed), 12))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O for the checks.")
    if len(sys.argv) == 1:
        main()
    elif len(sys.argv) == 3 and sys.argv[1] in RULES:
        print(decide(sys.argv[1], sys.argv[2]))
    else:
        raise SystemExit("Optional arguments are dairy or stairs, then 49 digits.")
