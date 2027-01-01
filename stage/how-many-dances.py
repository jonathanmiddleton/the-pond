"""How many dances? Run with Python 3, assertions on. No files or packages."""

from collections import Counter, defaultdict
from itertools import combinations, product

rows = tuple(product(range(2), repeat=4))
nights = tuple(product(rows, repeat=2))
assert len(nights) == 256


def pictures(line):
    a, b, c, d = line
    return b, b + c, a + 2 * b + c, a + 3 * b + 3 * c + d


def street(pair):
    return "".join(str(2 * x + y) for x, y in zip(*pair))


def tray(views):
    # Just the readings to date, in the order she gets them.
    b = tuple(row[0] for row in views)
    possible = sum(
        all(v == h for v, h in zip(line[1:], (1, 2, 4)))
        for line in views
    )
    return b if sum(b) <= possible else (0, 0)


# The man gets just the last two readings on each side.
copies = {p: tuple(pictures(r)[2:] for r in p) for p in nights}
groups = defaultdict(list)
for p in nights:
    groups[copies[p]].append(p)
assert Counter(map(len, groups.values())) == {1: 196, 2: 28, 4: 1}
assert {street(p) for p in groups[((2, 4), (2, 4))]} == {
    "0303", "3030", "1212", "2121"
}
reverse = []
for a, b in combinations(nights, 2):
    if a == tuple(r[::-1] for r in b) and copies[a] == copies[b]:
        reverse.append((street(a), street(b)))
assert len(reverse) == 10
print("The ten pairs", sorted("-".join(sorted(pair)) for pair in reverse))


# Try taking the tray after any of the four dances.
# The collector's choice is not passed on.
directory = {}
before = {}
for dance in range(1, 5):
    by_view = {}
    classes = defaultdict(set)
    result = Counter()
    for p in nights:
        views = tuple(pictures(r)[:dance] for r in p)
        t = tray(views)
        if dance == 1:
            assert t == tuple(row[1] for row in p)
        else:
            assert t == before[p] or t == (0, 0)
        before[p] = t
        assert by_view.setdefault(views, t) == t
        classes[copies[p]].add(views)
        assert directory.setdefault((copies[p], t), p) == p
        result[sum(t)] += 1
    cost = result[1] + 2 * result[2]
    print(dance, "empty", result[0], "one", result[1], "two", result[2], "paid", cost)

    # What if the boy can see the readings so far, except I?
    public = defaultdict(set)
    for views in by_view:
        public[tuple(r[1:] for r in views)].add(views)

    # For a lower bound, let her choose ANY of the four trays afresh,
    # even adding or moving seeds. Two different views which can yield
    # identical late pictures must get different trays. Partition the
    # views into groups in which every two face that requirement.
    conflict = {v: set() for v in by_view}
    for vs in classes.values():
        for v in vs:
            conflict[v] |= vs
    assert all(conflict[u] == vs for vs in conflict.values() for u in vs)
    rooms = {frozenset(vs) for vs in conflict.values()}
    assert sum(map(len, rooms)) == 4**dance
    assert rooms == {frozenset(vs) for vs in public.values()}
    lower = 0
    for group in rooms:
        # Every view has exactly 4**(4-dance) possible continuations.
        cheapest = sum([0, 1, 1, 2][:len(group)])
        assert sum(sum(by_view[v]) for v in group) == cheapest
        lower += cheapest * 4**(4-dance)
    print("    rooms", dict(sorted(Counter(map(len, rooms)).items())), "least", lower)
    assert cost == lower == 512 // (2**dance)
print("Distinct packets, all times together", len(directory))
assert len(directory) == 417


def other_rule(views):
    b = tuple(row[0] for row in views)
    if len(views[0]) < 4:
        return b
    live = [row[1:] == (1, 2, 4) for row in views]
    if all(live):
        return b
    if any(live) and b[live.index(True)]:
        return b
    return (0, 0)


# Allow the boy to see whether there were TWO seeds at I.
# Collect all those at I, the others at IV. Check the new rule
# also works with every other choice of collection times.
other_directory = {}
bills = [0, 0]
for p in nights:
    b = tuple(row[1] for row in p)
    when = 1 if sum(b) == 2 else 4
    for dance in range(1, 5):
        view = tuple(pictures(r)[:dance] for r in p)
        t = other_rule(view)
        assert t == b or (dance == 4 and t == (0, 0))
        assert other_directory.setdefault((copies[p], t), p) == p
        if dance == when:
            bills[0] += sum(tray(view))
            bills[1] += sum(t)
print("Doubles first, others last. Two bills", bills)
assert bills == [158, 144]

# The 64 doubles cost two each at I. In a family with an empty
# original tray, every single has to pay at least one even at IV.
def load_at_first(p):
    return sum(row[1] for row in p)


forced = sum(
    load_at_first(p) == 1
    and any(load_at_first(q) == 0 for q in groups[copies[p]])
    for p in nights
)
assert forced == 16
assert 2 * sum(load_at_first(p) == 2 for p in nights) + forced == bills[1]
