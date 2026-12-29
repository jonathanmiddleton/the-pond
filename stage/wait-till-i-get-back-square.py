"""Wait till I get back. The 48 evenings in the cross. Python 3.10+, assertions on.

Run with no arguments. Only integers, no solver. The four early packets
0, 1, 2, 3 have no pictures, II, III, II and III respectively.
A load is nine counts in reading order on the square Q = 33 to 55.
"""

from functools import cache
from itertools import product

corners = range(4)
empty = (0,) * 9


def plus(a, b):
    # Add two corners digit by digit and number the result from 0 to 8.
    return 3 * (a // 2 + b // 2) + a % 2 + b % 2


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def cost(n, good, white):
    """How many of n attempts here MUST omit IV?
    White means that the one envelope without IV is reserved for good news.
    A price of 5 is impossible in either currency.
    """
    bad = n - good
    if white:
        if bad > 4:
            return 5
        return max(0, good - int(bad == 0))
    if good > 1:
        return 5
    return bad if good else max(0, bad - 4)


@cache
def best(n, white, room):
    """Most good deliveries one packet can carry with this much room left."""
    if not n:
        return 0
    return max((g + best(n[1:], white, left)
                for g in range(min(n[0], 2) + 1)
                if (left := room - cost(n[0], g, white)) >= 0), default=-1000)


@cache
def roof(n):
    return max(best(n, True, 1), best(n, False, 4))


@cache
def fits(n, good):
    return any(sum(cost(x, g, white) for x, g in zip(n, good)) <= room
               for white, room in ((True, 1), (False, 4)))


# P = 11 + a + b in this square. Sort the 12 prefixes into five groups.
groups = [tuple((a, b) for a in corners for b in corners if plus(a, b) == p)
          for p in (4, 1, 3, 5, 7)]
# The four corners of each small square correspond to d = 0,1,2,3.
tile = {(a, mask): tuple(int(any(plus(a, d) == q and mask >> d & 1
                                for d in corners)) for q in range(9))
        for a in corners for mask in range(16)}


@cache
def loads(group, plan):
    n = [empty] * 4
    for (a, b), pair in zip(group, plan):
        for i in pair:
            n[i] = add(n[i], tile[a, 15])
    return tuple(n)


def local(group, modes):
    # Per b, either neither hearing uses II, or just one of them does.
    # Sort the two responses. Sending can still choose either at each d.
    kinds = [[(0, 0), (0, 2), (2, 2)], [(0, 1), (0, 3), (1, 2), (2, 3)]]
    for plan in product(*(kinds[modes[b]] for a, b in group)):
        u, v, w, z = loads(group, plan)
        # Packet 3 can carry at most one good delivery for this P.
        need = max(0, 4 * len(group) - roof(w) - int(any(z)))
        if need <= roof(u) + roof(v):
            yield plan, u, v, need


def candidates(modes):
    options = [list(local(group, modes)) for group in groups]

    def extend(plans, x, y, need):
        if len(plans) == len(groups):
            yield plans, x, y
            return
        for plan, u, v, k in options[len(plans)]:
            p, q = add(x, u), add(y, v)
            if need + k <= roof(p) + roof(q):
                yield from extend(plans + (plan,), p, q, need + k)

    yield from extend((), empty, empty, 0)


@cache
def project(group, plan):
    """Try each choice of correct hearing at the four d's of each prefix."""
    n = loads(group, plan)
    rows = {(empty,) * 4}
    for (a, b), (i, j) in zip(group, plan):
        more = set()
        for row in rows:
            for mask in range(16):
                r = list(row)
                r[i] = add(r[i], tile[a, mask])
                r[j] = add(r[j], tile[a, 15 - mask])
                # With II and III, any good delivery must leave IV out.
                # At most four attempts meet at a site in this packet.
                if sum(r[3]) <= 1 and all(fits(n[k], r[k]) for k in range(3)):
                    more.add(tuple(r))
        rows = more
    return {(r[0], r[1]) for r in rows}


def possible(plans, x, y):
    # Packets 0 and 1 share their envelopes across P. Treat unassigned
    # attempts as errors. Each good delivery can be demoted on its own.
    parts = []
    for group, plan in zip(groups, plans):
        part = [(p, q) for p, q in project(group, plan) if fits(x, p) and fits(y, q)]
        if not part:
            return False
        parts.append(part)
    rows = {(empty, empty)}
    for part in sorted(parts, key=len):
        rows = {(p, q) for a, b in rows for u, v in part
                if fits(x, p := add(a, u)) and fits(y, q := add(b, v))}
        if not rows:
            return False
    return True


def count():
    tried = 0
    found = set()
    for modes in product(range(2), repeat=4):
        for plans, x, y in candidates(modes):
            tried += 1
            if possible(plans, x, y):
                found.add(plans)
    print('Through the capacity test', tried)
    print('After assigning the good deliveries', len(found))
    # The answer we expect. Two opposite corners in the middle.
    # On each edge there is a free choice of which end gets (1,2).
    middle = [((0, 3), (2, 3), (2, 3), (0, 3)),
              ((2, 3), (0, 3), (0, 3), (2, 3))]
    edge = [((1, 2), (2, 3)), ((2, 3), (1, 2))]
    assert found == set(product(middle, edge, edge, edge, edge))
    print('Both diagonals and all sixteen ways of pointing the edges.')


if __name__ == '__main__':
    count()
