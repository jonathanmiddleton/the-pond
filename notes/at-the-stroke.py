"""At the stroke. Python 3.8 or later.
Run this file with assertions on beside the original eight-lamps.py.
No third-party packages or input files beyond those two scripts.
"""
from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import runpy

original = runpy.run_path(str(Path(__file__).resolve().with_name("eight-lamps.py")))
H, V = original["H"], original["V"]
flat, change = original["flat"], original["change"]

# Same heights H at midnight. New rates W per eight seconds, in thousandths.
W = [
    [ -3278,  -4749,  -7058,  20128,  -8281,  -3340,  -8818,  23582,   2430,  -1038,   1527, -19835,  18125,  -6697,  -6008,  -2086],
    [  5423,   9012,  -3761,   5490, -25361,  16577, -12324,   2274,   3146,   2306,  12642, -16161,   3605,   3637,  12482,  -9310],
    [-13414,  -2633, -12068,   8966, -18213,  64297, -18633,  11200,  31433, -11912,   1913, -10291,   6250,   -357,  11526, -11892],
    [ -4672,   1998,  38004,   4898, -59246,   4847, -28886,  23314,  19743, -32854,   1301,   4251,   1262,   1028,   8022,  -6904],
    [    36,  -6203, -10231,   5858,  -1530,   1875,   5562,   6352,   6424,  -9933,   3765, -23978,   8692,  -4152,  10904, -10000],
]
assert all(len(r) == 16 for r in W) and len(W) == 5
assert sum(flat(W)) == sum(flat(V)) == 0


def derivatives(rates, last):
    """Table n is K applied to table n-2. All in thousandths."""
    series = [[1000*a for a in flat(H)], rates]
    assert max(abs(a) for y in series for a in y) <= 65000
    for _ in range(2, last+1):
        series.append(change(series[-2]))
    return series


def compare():
    """Repeat the test in eight-lamps.py on the new water."""
    n = 40
    den = factorial(n) * 16**n
    # z is time in half seconds. |z| <= 31.
    p = [[a * (den // (factorial(j)*16**j)) for a in row]
         for j, row in enumerate(derivatives(flat(W), n))]
    tail = Fraction(2*65*6**41, factorial(41))

    def clearance(i, centre, mark):
        # Expand at the middle of the exposure. Distance from it <= 1.
        q = [sum(p[j][i] * comb(j, k) * centre**(j-k) for j in range(k, n+1))
             for k in range(n+1)]
        margin = (q[0] if mark == "#" else -q[0]) - sum(map(abs, q[1:]))
        return Fraction(margin, 1000*den) - tail

    records = []
    for direction in (1, -1):
        signs, bounds = [], []
        for i in range(80):
            centre = direction * (4*(i % 16) - 30)
            mark, gap = original["exposure"](i, centre)
            assert gap > 0
            signs.append(mark)
            bounds.append(clearance(i, centre, mark))
        print("Same shutter, lower bound", float(min(bounds)))
        assert min(bounds) > 0
        records.append(signs)

    # Earlier half of each print. Extra space in the middle.
    early = [records[int(i % 16 >= 8)][i] for i in range(80)]
    for j in range(0, 80, 16):
        print("".join(early[j:j+16]))
    margin = min(clearance(i, -10, early[i]) for i in range(80))
    print("5.5 to 4.5 seconds before midnight, lower bound", float(margin))
    assert margin > 0


def corner():
    """Eliminate rows modulo five, starting at the lower right."""
    row = [0]*79 + [1]
    pivots = {}
    for _ in range(80):
        a = row
        for k, b in pivots.items():
            a = [(x - a[k]*y) % 5 for x, y in zip(a, b)]
        assert any(a)
        k = next(i for i, x in enumerate(a) if x)
        inv = pow(a[k], -1, 5)
        pivots[k] = [x*inv % 5 for x in a]
        row = [x % 5 for x in change(row)]
    print("Independent rows", len(pivots))
    assert len(pivots) == 80


def before(rates):
    """Mean at the last lamp over the second just before midnight."""
    series = derivatives(rates, 90)
    # Use seconds here. Integral of t**j from -1 to 0 is (-1)**j / (j+1).
    s = sum(Fraction((-1)**j * y[-1], 1000 * 8**j * factorial(j+1))
            for j, y in enumerate(series))
    error = Fraction(130, factorial(91))
    low = (s - error) * 10**108
    high = (s + error) * 10**108
    assert low > 0 and int(low) == int(high)
    a, b = divmod(int(low), 10**108)
    print(f"{a}.{b:0108}")
    return int(low)


if __name__ == "__main__":
    compare()
    corner()
    x = before([1000*a for a in flat(V)])
    y = before(flat(W))
    assert x//10 == y//10 and x % 100 == 26 and y % 100 == 27
