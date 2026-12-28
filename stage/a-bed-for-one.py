"""A bed for one. Python 3.10+. Price the low cuts without predicting their form."""
from collections import Counter
from itertools import combinations
from math import comb

def slip(x, n, i):
    v = 0
    for d in range(1, n):
        if x & (1 << ((d+i) % n)):
            v += 1 if d % 2 == 0 else -1
    return (v+1)//2

def pairs(m):
    """Books by compatibility of the two trial lists. Bit 0 of x is A.
    In u and v, bit 0 is the nearest guest clockwise, B."""
    n, t = m+1, 1 << m
    bells = [sum((slip(x, n, i) % 2) << (i-1) for i in range(1, n))
             for x in range(2*t)]
    levels = {}
    for u in range(t):
        levels.setdefault(slip(2*u, n, 0), []).append(u)
    weights = [{} for _ in range(t)]
    incoming = Counter()
    for u in range(t):
        for v in range(t):
            changed = bells[2*u] ^ bells[2*v+1]
            if (u ^ v) & ~changed:
                continue  # different votes on the same line
            assert slip(2*u, n, 0) == slip(2*v+1, n, 0)
            a = t >> changed.bit_count()
            weights[u][v] = a
            incoming[v] += a
        assert sum(weights[u].values()) == t
    assert all(incoming[v] == t for v in range(t))

    if m <= 6:
        # Another way. Write every single book, filling unused lines.
        trials = []
        for a in (0, 1):
            books = {}
            for u in range(t):
                rings = bells[2*u+a]
                for free in range(t):
                    quiet = (u & ~rings) | (free & rings)
                    loud = (free & ~rings) | (u & rings)
                    assert (quiet, loud) not in books
                    books[quiet, loud] = u
            assert len(books) == t*t
            trials.append(books)
        counts = Counter((u, trials[1][book]) for book, u in trials[0].items())
        assert counts == {(u, v): a for u in range(t) for v, a in weights[u].items()}
    return levels, weights

def cuts(group, weights, t):
    # Double the bill and put both directions on one edge.
    edge = {i: {j: weights[i].get(j, 0)+weights[j].get(i, 0)
                for j in group if j != i} for i in group}
    degree = {i: sum(row.values()) for i, row in edge.items()}
    first = max(group, key=degree.get)  # leave one answer at No
    answers = {}

    def visit(yes, unset, paid):
        if paid >= 2*t:
            return
        if not unset:
            assert paid % 2 == 0
            if paid:
                answers[yes] = paid//2
            return
        # Every unset vertex must pay at least its smaller bill against
        # the assigned vertices. Ignore interactions among the unset ones.
        lower = paid + sum(min(a, b) for a, b in unset.values())
        if lower >= 2*t:
            return
        i = max(unset, key=lambda j: (abs(unset[j][0]-unset[j][1]), degree[j]))
        a, b = unset[i]
        base = lower - min(a, b)
        if base+b < 2*t:
            visit(yes, {j: (x+edge[i][j], y) for j, (x, y) in unset.items() if j != i}, paid+b)
        if base+a < 2*t:
            visit(yes | {i}, {j: (x, y+edge[i][j]) for j, (x, y) in unset.items() if j != i}, paid+a)

    visit(frozenset(), {j: (edge[first][j], 0) for j in group if j != first}, 0)
    return first, answers

def predict(m, group, first):
    if len(group) == 1:
        return {}
    t = 1 << m
    r = m//2
    g = frozenset(group)
    table = {}
    def add(changed, h):
        s = frozenset(changed)
        assert s <= g
        if first in s:
            s = g-s
        assert table.setdefault(s, t-(t >> h)) == t-(t >> h)

    for u in group:
        k = (u ^ ((t-1)//3)).bit_count()
        add([u], k if (k-r) % 2 == 0 else m-k)
    if len(group) == m+1:
        centre = (t-1)//3 if r % 2 else 2*((t-1)//3)
        line = [centre ^ (1 << j) for j in range(m)]
        for i, j in combinations(range(m), 2):
            add(line[i:j+1], j-i+1)
            add([line[i], line[j]], j-i+1)
    return table

def test(m):
    groups, weights = pairs(m)
    t = 1 << m
    count = Counter()
    assert len(groups) == m//2+1
    for group in groups.values():
        first, found = cuts(group, weights, t)
        assert found == predict(m, group, first)
        assert not found or min(found.values()) >= t//2
        count.update(found.values())
    assert sum(count.values()) == t-1+m*(m-2)
    for h in range(1, m+1):
        k = comb(m, h)
        if 2 <= h < m:
            k += m+1-h
        if h >= 3:
            k += m+1-h
        assert count[t-(t >> h)] == k
    safe = 1 << len(groups)
    print(m+1, 'rooms. Missing mornings and number of questions.')
    print(0, safe)
    for price, n in sorted(count.items()):
        print(price, n*safe)

if __name__ == '__main__':
    for m in range(2, 11, 2):
        test(m)
