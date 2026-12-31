"""Where she put the pin, Reed at The Pond.
Python 3.10+, standard library. The assertions are part of the check.

Four-day reserve. An explicit new order of packing. Two needles walking
for a million nights on the mother's calendar. No random samples.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Please enable assertions.")

ORDERS = tuple(product(range(3), repeat=4))
DISTANCES = tuple(product(range(7), repeat=3))
DOORS = tuple(product(range(3), repeat=3))
PER_BAG = (189, 441, 1029, 343)
HOLE = 2048


def turn(j, s):
    # j quiet transfers already, s tickets altogether in the reserve.
    g = 1
    if j >= 6:
        assert 5073*(j-5)**2 <= s < 10146*(j-5)**2
        goal = 5073*(j-4)**2
        while 343*s >= 162*g*goal:
            g *= 2
        assert g <= 8
    b, r = divmod(343*s, 81*g)
    return g, b, r


def bags(s):
    # Heaviest first. Index in this tuple identifies a bag.
    if not s:
        return ()
    m = (s+1).bit_length()-1
    tail = s+1-2**m
    row = []
    for i in reversed(range(m)):
        row.extend([2**i] * (1+((tail >> i) & 1)))
    assert sum(row) == s
    return tuple(row)


def fresh(d):
    x, y, z = d
    return x, (x+y)%3, (x+z)%3, x


def packing(j, s):
    g, b, r = turn(j, s)
    old, new = bags(s), bags(b)
    assert g*new[0] > s
    promises = {d: (fresh(d), 0) for d in DOORS}
    assert len(set(promises.values())) == 27
    supply, demand, plan = defaultdict(list), defaultdict(list), {}
    for i, w in enumerate(old):
        for d in DISTANCES:
            if d in promises:
                plan[i, d] = promises[d]
            else:
                supply[w].append([(i, d)])
    target = Counter()
    for i, w in enumerate(new):
        for order in ORDERS:
            y = (order, i)
            size = w*g
            target[y] = size
            if y in promises.values():
                size -= s
            # A separate request for every one in its binary expansion.
            while size:
                unit = size & -size
                demand[unit].append(y)
                size -= unit

    for i, w in enumerate([1]*r if j < 6 else bags(r)):
        target[None, i] = w
        demand[w].append((None, i))

    w = 1
    carry = []
    while w <= max(max(supply), max(demand)) or carry:
        left = supply.get(w, []) + carry
        want = demand.get(w, [])
        assert len(want) <= 269
        if w <= old[0]:
            assert len(left) >= 316
        assert len(left) >= len(want)
        for parcel, y in zip(left, want):
            for x in parcel:
                assert x not in plan
                plan[x] = y
        remain = left[len(want):]
        assert len(remain)%2 == 0
        carry = [a+c for a, c in zip(remain[::2], remain[1::2])]
        w *= 2

    # Read everything back, including the 27 promises and the leftovers.
    got = Counter()
    for i, w in enumerate(old):
        for d in DISTANCES:
            y = plan[i, d]
            if max(d) < 3:
                assert y == (fresh(d), 0)
            got[y] += w
    assert got == target
    return len(plan)


def hand(trit, question, double):
    # The chosen single, or the double going on to the next button.
    choices = (1 << question)
    if double:
        choices |= 1 << ((question+1)%3)
    return choices, trit + (3 if double else 0)


def walk():
    # From every order and on every one of the 81 public lines.
    steps = {}
    for start in ORDERS:
        cases = set()
        for questions in ORDERS:
            pairs = [hand(t, q, t < start[0])
                     for t, q in zip(start, questions)]
            deals, fields = zip(*pairs)
            assert deals not in cases
            cases.add(deals)
            d = tuple((a-fields[0])%7 for a in fields[1:])
            assert d in DOORS
            assert steps.setdefault(start, d) == d
    for start in ORDERS:
        t = start
        x, y, z = steps[t]
        for expected in ((x, y, z), (y, z, 0), (z, 0, 0), (0, 0, 0)):
            assert steps[t] == expected
            t = fresh(expected)
        assert t == (0, 0, 0, 0)
    print("Four sets of four. All 81 starts, all 81 question lines per set.")


def forecast(row, s, m, hole):
    # Count the settings shared with each bag on this night.
    a, b = (hole-1)*HOLE, hole*HOLE
    return F(sum(w*max(0, min(b, (i+1)*m)-max(a, i*m))
                 for i, w in enumerate(row)), s*m)


def calendar(n=1_000_000):
    # Gap 28 at the first watch. Thereafter the allowance never binds.
    # Only the two movement rules and the chances on the quiet list matter.
    assert n % 4 == 0
    day_1 = 28
    blue, red = 1, 29
    seen = []
    total = F()
    s = 1
    first_at_43 = None
    completed = []
    print("blue red   first    last  nights   blue sum (rounded)")
    for j in range(n//4):
        row = bags(s)
        if len(row)*max(PER_BAG) > 42*HOLE and first_at_43 is None:
            first_at_43 = (4*j+3, forecast(row, s, 1029, 43))
        if len(row)*max(PER_BAG) > (red-1)*HOLE:
            for offset, m in enumerate(PER_BAG, 1):
                day = j*4+offset
                if day < day_1 or len(row)*m <= (red-1)*HOLE:
                    continue
                u = forecast(row, s, m, blue)
                v = forecast(row, s, m, red)
                assert 0 < v <= u / 2**((red-blue)*HOLE//2058)
                seen.append(day)
                total += u
                if total >= 1:
                    assert total-u < 1 and total < 2
                    print(f"{blue:4} {red:3} {seen[0]:7} {day:7} {len(seen):7}   {float(total):.6f}")
                    completed.append((seen[0], day, len(seen)))
                    total = F()
                    seen = []
                    blue += 1
                    red += 2
                    day_1 = day+2
        s = turn(j, s)[1]
    print("Next", blue, red, "so far", *seen)
    print("First chance of 43", *first_at_43)
    return completed, seen, first_at_43


def check():
    walk()
    j, s, checks = 0, 1, 0
    # Include examples far down the list as well as all the early transfers.
    for t in list(range(25))+[100, 1000, 10000, 208543, 249999]:
        while j < t:
            s = turn(j, s)[1]
            j += 1
        checks += packing(j, s)
    print("Packed and recovered", checks, "entries on 30 transfers.")
    finished, pending, first = calendar()
    assert finished == [
        (4027, 4711, 2), (10403, 12431, 5), (20483, 26899, 10),
        (38123, 67587, 20), (92583, 144047, 47),
        (147203, 339659, 98), (346351, 778499, 222)]
    assert pending == [
        834175, 879243, 916891, 923923, 942207, 949655, 954527, 981139]
    assert first == (834175, F(10, 7_539_148_916_977_517))
    b = 28*HOLE//2058
    assert b == 27 and 8*(F(2058, 1024)+8) < 81 < F(2**b, 1_000_000)


if __name__ == "__main__":
    check()
