"""Which two first?  Python 3.10 or later.  No outside packages.

Every bell is fixed before anybody looks at an address or the pennies.
C for the clerk, A B D for the windows.
"""
from collections import Counter
from itertools import product

STAFF = "CABD"
BELLS = tuple("".join(t for j,t in enumerate(STAFF) if m & (8 >> j))
              for m in range(1,16))
PENNIES = tuple(product(range(2), repeat=4))
DARK = (0,0,0)

RED = "C AB CA CA BD CAD CD CD B C A"
BLUE = "C BD CB CB AD CAB CA CA D C B"
YELLOW = "C AD CD CD AB CBD CB CB A C D"
PENNY = "C D C AB CA CB D C A C B C D"
LONG = "C A C B C A C D C A C B C A"


def ring(address, old, names):
    new = list(old)
    for name in names:
        i = STAFF.index(name)
        want = int(name == "C" and old[1:] != address)
        new[i] = (sum(old[:i]) + sum(old[i+1:]) + want) % 2
    return tuple(new)


def check(strip):
    for address in product(range(2), repeat=3):
        for start in PENNIES:
            old = start
            for names in strip:
                old = ring(address, old, names)
            assert old[1:] == address and sum(old) % 2 == 0


def images(names):
    # One bit per picture. Precompute what a bell does to any set.
    singles = [1 << PENNIES.index(ring(DARK, s, names)) for s in PENNIES]
    out = [0]
    for v in singles:
        out.extend([s | v for s in out])
    return out


def count(size):
    # The front of each layer records the least number of individual calls
    # for this set at exactly this many bells. The four-tails picture is bit 0.
    all_pictures = (1 << 16) - 1
    end = 1
    moves = [(k, images(k)) for k in BELLS if len(k) <= size]
    costs = [{all_pictures: 0}]
    for depth in range(1,15):
        layer = {}
        for k, effect in moves:
            price = len(k)
            for before, cost in costs[-1].items():
                after = effect[before]
                if cost + price < layer.get(after, 100):
                    layer[after] = cost + price
        costs.append(layer)

    # Work backwards. A prefix on a cheapest strip must itself be cheapest
    # for its own length and its own set. Save all the ways to finish.
    winners = {}
    for d in range(1,15):
        if end not in costs[d]:
            continue
        suffixes = {end: [()]}
        for e in range(d,0,-1):
            shorter = {}
            for k, effect in moves:
                for a, val in costs[e-1].items():
                    b = effect[a]
                    if b in suffixes and val + len(k) == costs[e][b]:
                        shorter.setdefault(a, []).extend((k,) + s for s in suffixes[b])
            suffixes = shorter
        trips = suffixes[all_pictures]
        calls = costs[d][end]
        assert len(set(trips)) == len(trips)
        rolls = Counter()
        for strip in trips:
            assert len(strip) == d and sum(map(len,strip)) == calls
            check(strip)
            pay = Counter("".join(strip))
            rolls[pay["C"],tuple(sorted(pay[k] for k in "ABD"))] += 1
        print(d, "bells", calls, "calls", 5*d + 3*calls, "pence", len(trips), "strips")
        print(sorted(rolls.items()))
        winners[d] = frozenset(trips)
    return winners


if __name__ == "__main__":
    old = count(3)
    assert old == count(4)
    assert {k:len(v) for k,v in old.items()} == {11:30, 12:240, 13:72, 14:18}
    for paper in [RED, BLUE, YELLOW, PENNY, LONG,
                  RED.translate(str.maketrans("AB","BA"))]:
        strip = tuple("".join(sorted(s, key=STAFF.index)) for s in paper.split())
        assert strip in old[len(strip)]
        print(paper, [3*"".join(strip).count(s) for s in "ABDC"], 5*len(strip))
