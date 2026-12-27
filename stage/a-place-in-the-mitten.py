"""A place in the mitten. Run with python3 and assertions enabled.

Three packets of up to nine distinct original slips apiece. All selected
counts are one except C, a required zero. Readers get the indicated packets,
know the clock rule and allow at most one wrong count. Nothing can be
inferred from omissions, ordering or the maker's choice of slips.

Any two packets must prove R0+B2 = 1. With all three, the reader must also
know that C is wrong. This script checks a packing, then rules out smaller
and earlier ones. The two lower bounds are finite exhaustive calculations.
No packages, files or network required.
"""
from collections import deque
from itertools import combinations


def meeting(post, beat):
    # R0..R59, then B0..B59 in the second half of the array.
    return (post - beat) % 60, 60 + (post + beat) % 60


tickets = {meeting(j, t): (j, t) for j in (0, 14, 35) for t in range(60)}
u, v = meeting(1, 1)
x, y = C = meeting(35, 45)


def route(s):
    return [int(a[1:]) + (60 if a.startswith("B") else 0) for a in s.split()]


def edges(seq):
    return frozenset((min(a, b), max(a, b)) for a, b in zip(seq, seq[1:]))


long = route("R0 B0 R10 B50 R20 B40 R30 B30 R58 B2")
short = route("R0 B10 R18 B52 R8 B2")
lining = route("B10 R50 B38 R22 B48 R40 B20 R8")
mittens = [edges(long), edges(short), edges(lining) | {C}]


def graph(es):
    g = [[] for _ in range(120)]
    for a, b in es:
        g[a].append(b)
        g[b].append(a)
    return g


def group(g, start):
    queue = [start]
    reached = {start}
    for i in queue:
        for j in g[i]:
            if j not in reached:
                reached.add(j)
                queue.append(j)
    return reached


def connected(es, a, b):
    return b in group(graph(es), a)


def both_split(es):
    g = graph(es)
    return v not in group(g, u) and y not in group(g, x)


def settles(es):
    # Use a label equal to actual light on R and its complement on B.
    # A count of one joins equal labels. A true C sets x=0 and y=1.
    if C not in es:
        # Allow any one of the reports to be wrong.
        return connected(es, u, v) and all(connected(es - {e}, u, v) for e in es)
    plain = es - {C}
    # C might itself be wrong, so we need a path without it.
    if not connected(plain, u, v):
        return False
    # Could C be right, one other count wrong, and the answer different?
    # Two simultaneous inequalities on components are feasible whenever
    # neither inequality is a loop. Reverse all labels if necessary for C.
    return not any(both_split(plain - {e}) for e in plain)


def check_packing():
    assert len(tickets) == 180
    assert [len(m) for m in mittens] == [9, 5, 8]
    all_slips = frozenset.union(*mittens)
    assert len(all_slips) == 22 and C in all_slips
    assert max(tickets[e][1] for e in all_slips) == 56
    for a, b in combinations(mittens, 2):
        assert settles(a | b)
    # Any single deletion still leaves a path contradicting C.
    plain = all_slips - {C}
    assert all(connected(plain - {e}, x, y) for e in plain)
    print("22 slips work at beat 56. Any two answer. Together they locate the error.")


def paths(g, start, finish, limit):
    # Distances ignore the visited set. They can only underestimate the
    # remaining length of a simple path.
    distance = {finish: 0}
    queue = deque([finish])
    while queue:
        i = queue.popleft()
        for j in g[i]:
            if j not in distance:
                distance[j] = distance[i] + 1
                queue.append(j)

    def extend(seq):
        if len(seq) - 1 + distance.get(seq[-1], 1000) > limit:
            return
        if seq[-1] == finish:
            yield seq
            return
        for j in g[seq[-1]]:
            if j not in seq:
                yield from extend(seq + [j])

    yield from extend([start])


def pairs(es, a, b, budget):
    # All unions of two edge-disjoint paths for this pair. A path of
    # fewer than five edges never occurs here, as checked directly.
    g = graph(es)
    assert not list(paths(g, a, b, 4))
    routes = sorted((edges(p) for p in paths(g, a, b, budget - 5)), key=len)
    for i, left in enumerate(routes):
        if 2 * len(left) > budget:
            break
        for right in routes[i + 1:]:
            if len(left) + len(right) > budget:
                break
            if left.isdisjoint(right):
                yield left | right, len(left), len(right)


def candidates(beat, limit):
    # Work without C. Only even counters can help either pair.
    pool = {e for e, (_, t) in tickets.items()
            if t <= beat and e != C and e[0] % 2 == 0}
    # Without C's packet we have at most 18 slips. The u-v connection
    # must survive deletion of any one. Likewise the full plain book must
    # connect x to y despite any one deletion. By edge-disjoint paths
    # versus cuts, each condition gives two edge-disjoint paths.
    uv = list(pairs(pool, u, v, 18))
    xy = list(pairs(pool, x, y, limit))
    bases = {p | q for p, _, _ in uv for q, _, _ in xy if len(p | q) <= limit}
    tried = set()

    def add(s):
        if s in tried:
            return
        tried.add(s)
        for e, f in combinations(sorted(s), 2):
            rest = s - {e, f}
            if not both_split(rest):
                continue
            # One packet can take e away. Then f can be the mistake.
            # Even if the absent packet took C or f too, the same
            # counterexample still fits the two packets left behind.
            if len(s) == limit:
                return
            g = graph(rest)
            U = group(g, u)
            X = group(g, x)
            # Any successful extension reconnects one of the pairs.
            # It must at least take a first step out of U or X.
            for a, b in pool - s:
                if (a in U) != (b in U) or (a in X) != (b in X):
                    yield from add(s | {(a, b)})
            return
        # Stop extending a surviving set. Below we verify that each one
        # already uses the entire allowance, so no supersets are needed.
        yield s

    left = {t for s in bases for t in add(s)}
    assert all(len(s) == limit for s in left)
    print("Through beat", beat, "with at most", limit + 1, "slips including C")
    print(len(bases), "initial unions,", len(left), "survive the cut test")
    return left


def check_time():
    left = candidates(55, 26)
    assert len(left) == 12
    for s in left:
        # Exactly one 18-edge cycle can go outside C's packet.
        [(cycle, p, q)] = list(pairs(s, u, v, 18))
        assert (p, q) == (7, 11)
        inside = s - cycle
        assert len(inside) == 8
        # Whoever carries the last slip of the seven can stay home.
        # With that slip gone, even taking the eight alongside any nine
        # of the remaining seventeen cannot give us a path.
        last = meeting(35, 27)
        assert last in cycle
        assert not any(len(edges(r) - inside) <= 9
                       for r in paths(graph(s - {last}), u, v, 17))
    print("None can be divided into three working packets by beat 55.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the assertions are checked.")
    check_packing()
    assert not candidates(59, 20)
    check_time()
