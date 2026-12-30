"""Who goes next?  Python 3.10 or later.

With no arguments, walk the complete five-place round in the letter.
No packages needed. Never run with -O. The checks use assert.

For the upper bounds, install python-sat (tested with 1.9.dev28)
and add any of these words on the command line:
    shapes   All five-element sets of safe beginnings, hence six or more.
    unseen   Can three old messages survive an unnamed first caller?
    visits   Can a pair resist erasure beyond the number of differences?
    clean    Can four squares start from a blank card?
    old      Can five reuse every correct old card with one day's news?

These are finite searches. A bound is established only on completion.
The game itself is a separate offline HTML file.
"""
from functools import cache
from itertools import combinations, permutations, product
import sys

JOBS = list(product(range(2), range(4)))
DAYS = "TWHFS"
WED = ("TT", "LL", "LT", "TL")
KEY = "ABCDEFGHIJKLMNOPQR"
ROW = dict(zip(KEY, """
10000 10010 10100 10110 10111 11110
00110 01110 01100 01000 00000 00001
00011 01011 11011 11001 11101 10101
""".split()))
NAME = {s: k for k, s in ROW.items()}
ALWAYS = "AB AC BD CD ED HI IJ KL LM NO OP PQ RE RC".split()
TUESDAY = "AK DG FH".split()
RIGHT = {"DF": "02", "GH": "023", "JK": "123", "MN": "012", "QR": "013"}
ARROWS = {frozenset(e): e for e in ALWAYS + TUESDAY + list(RIGHT)}


def answer(x, y, s, i):
    """Return the whole card after one caller. Cover position i first."""
    a, b = (s[:i] + h + s[i+1:] for h in "01")
    u, v = NAME.get(a), NAME.get(b)
    if u is None and v is None:
        return a
    if u is None or v is None:
        here, other = (u, b) if u else (v, a)
        if i == 0 and not x and here in "JMQ":
            return other
        return ROW[here]
    edge = ARROWS[frozenset((u, v))]
    if edge in TUESDAY:
        return ROW[edge[x]]
    if edge in RIGHT:
        return ROW[edge[int(str(y) in RIGHT[edge])]]
    return ROW[edge[1]]


def fold(s):
    t, w, h, f, r = s
    return max(w, f) + min(t, r) + h + max(t, r) + min(w, f)


def compare(old):
    return tuple((a, b) for a, b in combinations(old, 2)
                 if sum(h != k for h, k in zip(ROW[a], ROW[b])) == 1)


def check():
    assert len(ROW) == len(NAME) == 18
    assert {frozenset(e) for e in compare(KEY)} == set(ARROWS)
    assert len(ARROWS) == len(ALWAYS) + len(TUESDAY) + len(RIGHT)
    states = ["".join(p) for p in product("01", repeat=5)]
    before, after = "JMGDFQ", "ABCDEF"
    local = {}
    visited = set()
    for left, right in zip(before, after):
        s, t = ROW[left], ROW[right]
        assert fold(s) == t
        assert sorted(s) == sorted(t)
        assert sum(a != b for a, b in zip(s, t)) in (0, 2)
        assert int(s[2]) == int(s[3]) ^ int(s[4])

    for x, y in JOBS:
        goal = ("FDFD", "JGQM")[x][y]
        verdict = (16 if (WED[y][1] == "T") ^ bool(x) else 14,
                   "ink" if x and y >= 2 else "pencil")
        assert verdict == (14 if goal in "JDQ" else 16,
                           "ink" if goal in "QM" else "pencil")
        nxt = {}
        for s in states:
            nxt[s] = tuple(answer(x, y, s, i) for i in range(5))
            for i, t in enumerate(nxt[s]):
                visible = s[:i] + s[i+1:]
                assert visible == t[:i] + t[i+1:]
                info = (i, (x, y, None, None, None)[i], visible)
                assert local.setdefault(info, t[i]) == t[i]
        assert [s for s in states if set(nxt[s]) == {s}] == [ROW[goal]]
        pending = set()

        @cache
        def path(s):
            # Stronger than fair termination. Even ignoring idle calls,
            # these particular walks have no reachable cycle of changes.
            assert s not in pending
            pending.add(s)
            visited.add(s)
            moves = [DAYS[i] + path(t) for i, t in enumerate(nxt[s]) if t != s]
            if not moves:
                assert s == ROW[goal]
            pending.remove(s)
            return max(moves, key=len, default="")

        longest = max((path(ROW[c]) for c in after), key=len)
        print(x, WED[y], "end", goal, "most changes", len(longest), longest)
        assert len(longest) <= 14

        # For each possible first name, cover that one column.
        for i in range(5):
            strip = lambda c: ROW[c][:i] + ROW[c][i+1:]
            assert len({strip(c) for c in "BCEF"}) == 4
            if (x, y) == (0, 1):
                assert all(ROW["D"] in nxt[ROW[c]] for c in "BCEF")
        assert set(nxt[ROW["A"]]).isdisjoint(nxt[ROW["D"]])
        for i, k in product(range(5), repeat=2):
            assert nxt[nxt[ROW["A"]][i]][k] != nxt[nxt[ROW["E"]][i]][k]
    assert visited == set(NAME)
    assert len(local) == 144
    for mask in range(1, 63):
        yes = {c for j, c in enumerate(after) if mask & (1 << j)}
        assert any((a in yes) != (b in yes) for a, b in compare(after))
    print("Six different preparations. All 62 nonconstant questions checked.")


def patterns():
    # Centre, four neighbours and one opposite corner.
    six = set()
    for c in range(32):
        for bits in combinations([1, 2, 4, 8, 16], 4):
            for a, b in combinations(bits, 2):
                six.add(frozenset([c, c ^ a ^ b] + [c ^ j for j in bits]))
    five = {s - {u} for s in six for u in s}
    assert (len(five), len(six)) == (4000, 960)

    def extend(sets):
        for group in sets:
            for extra in set(range(32)) - group:
                new = group | {extra}
                if all(new - {u} in sets for u in new):
                    yield new

    # Check what follows if every five are on the list.
    assert set(extend(five)) == six
    assert not set(extend(six))
    return five


def cases(n):
    """Four ordered finishes when Tuesday split. The first is zero."""
    def apart(a, b):
        return (a ^ b).bit_count() >= 2

    words = [s for s in range(1 << n) if apart(0, s)]
    raw = {(0, a, b, c) for a, b, c in permutations(words, 3)
           if apart(a, b) and apart(a, c) and apart(b, c)}
    # Permute the helpers. Reorder the four Wednesday inputs by any
    # symmetry of a square, keeping opposite corners opposite. Renormalise.
    for_helper = []
    for p in permutations(range(n-2)):
        low = (1 << (n-2)) - 1
        for_helper.append([(s & ~low) | sum(((s >> a) & 1) << b
                            for b, a in enumerate(p)) for s in range(1 << n)])
    while raw:
        row = raw.pop()
        orbit = {tuple(mapping[row[h] ^ row[(h+k*i) % 4]] for i in range(4))
                 for h in range(4) for k in (1, -1) for mapping in for_helper}
        raw -= orbit
        yield min(orbit), len(orbit)

def search(test):
    """Look for a counterexample. Every constraint is over five bits
    (four in 'clean') and the eight jobs above. No time horizon for fairness.
    """
    from pysat.card import CardEnc
    from pysat.formula import IDPool
    from pysat.solvers import Solver

    n = 4 if test == "clean" else 5
    cards = range(1 << n)
    callers = range(n)
    bit = [1 << (n-1-i) for i in callers]
    pool = IDPool()
    clauses = []

    def add(*args):
        clauses.append(list(args))

    def fixed(j, s):
        return pool.id(("fixed", j, s))

    def keep(j, s, i):
        # Literal true iff the caller leaves this card unchanged.
        info = (j[0], j[1], None, None, None)[i]
        black = pool.id(("answer", i, info, s & ~bit[i]))
        return black if s & bit[i] else -black

    def selected(s):
        return pool.id(("start", s))

    def report(j):
        x, y = j
        return x, (y if x else y % 2)

    for j in JOBS:
        def live(a):
            return pool.id(("live", j, a))

        def path(a, b):
            return pool.id(("path", j, a, b))

        def absent(a, i):
            return pool.id(("absent", j, a, i))

        add(*(fixed(j, s) for s in cards))
        for a, b in combinations(cards, 2):
            add(-fixed(j, a), -fixed(j, b))
        for s in cards:
            add(fixed(j, s), *(-keep(j, s, i) for i in callers))
            for i in callers:
                add(-fixed(j, s), keep(j, s, i))
            for k in JOBS:
                if k < j and report(k) != report(j):
                    add(-fixed(k, s), -fixed(j, s))
            if test == "old":
                for k in JOBS:
                    if j[0] == k[0] or j[1] == k[1]:
                        add(-fixed(k, s), live(s))
            elif test == "clean":
                if s == 0:
                    add(live(s))
            else:
                add(-selected(s), live(s))

            # Every live nonterminal component must omit at least one
            # caller on all its internal edges, including idle visits.
            add(path(s, s))
            add(-live(s), fixed(j, s), *(absent(s, i) for i in callers))
            for i in callers:
                r = s ^ bit[i]
                add(-live(s), keep(j, s, i), live(r))
                add(-absent(s, i), -keep(j, s, i))
                add(-absent(s, i), -path(r, s))
                for a in cards:
                    add(-path(a, s), keep(j, s, i), path(a, r))
                    if a != s:
                        add(-path(a, s), -path(s, a), -absent(a, i), absent(s, i))

    if test != "clean":
        add(fixed((1, 0), 0))
    if test in ("shapes", "unseen", "visits"):
        starts = [selected(s) for s in cards]
        size = {"shapes": 5, "unseen": 3, "visits": 2}[test]
        clauses.extend(CardEnc.atleast(starts, bound=size, vpool=pool).clauses)

    if test == "shapes":
        # Seek five safe cards outside the list. We are free to select
        # just those five even when other safe cards also exist.
        for group in sorted(tuple(sorted(g)) for g in patterns()):
            add(*(-selected(s) for s in group))

    if test in ("unseen", "visits"):
        for a, b in combinations(cards, 2):
            diff = [i for i in callers if (a ^ b) & bit[i]]
            guard = (-selected(a), -selected(b))
            if len(diff) == 1:
                add(*guard)  # A visit to the sole difference merges them.
            elif test == "unseen" and len(diff) == 2:
                # They can meet in one visit only at a common neighbour.
                for j in JOBS:
                    for i, k in permutations(diff):
                        add(*guard, keep(j, a, i), keep(j, b, k))
            elif test == "visits" and len(diff) <= 3:
                # Try to avoid merging in exactly |diff| identical visits.
                # Forbid each possible common prefix written on the two
                # cards. The final writer then sees identical dots.
                for j in JOBS:
                    for order in permutations(diff):
                        for replies in product((0, 1), repeat=len(diff)-1):
                            u, v = a, b
                            block = list(guard)
                            for i, h in zip(order, replies):
                                u = (u & ~bit[i]) | (bit[i] * h)
                                v = (v & ~bit[i]) | (bit[i] * h)
                                block.extend((-keep(j, u, i), -keep(j, v, i)))
                            add(*block)
            # In 'visits', distance 4 or 5 counts as a counterexample too.

    if test == "clean":
        partitions = [((), 1)]
    else:
        partitions = sorted(cases(n))
        assert len(partitions) == 313 and sum(k for _, k in partitions) == 8820
    print("Testing", test, len(clauses), "clauses", flush=True)
    total = 0
    with Solver(name="cd19", bootstrap_with=clauses) as sat:
        for row, weight in partitions:
            given = [fixed((1, y), s) for y, s in enumerate(row)]
            if sat.solve(assumptions=given):
                raise AssertionError(("counterexample", test, row))
            total += weight
    print(test, "complete. No counterexample in", total, "cases.", flush=True)


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Run with assertions enabled.")
    check()
    for name in sys.argv[1:]:
        if name not in ("shapes", "unseen", "visits", "clean", "old"):
            sys.exit(__doc__)
        search(name)
