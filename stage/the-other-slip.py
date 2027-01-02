"""The other slip. Python 3.10 or later, with assertions enabled.

A line is a string of twelve zeros and ones in the order of the blue room.
The two lines use the same sums. No files or extra packages needed.
"""

from collections import Counter, defaultdict
from itertools import combinations, product
from operator import itemgetter

photos = tuple(f"{c}{i}" for i in range(1, 6) for c in "GFD")
lines = tuple("".join(x) for x in product("01", repeat=12))


def expose(line):
    # At dance I a mark from each side has reached both partners. Follow
    # one side's contribution, in units that halve with every dance.
    left = right = list(map(int, line))
    out = []
    for i in range(1, 6):
        if i > 1:
            new_left, new_right = [0]*12, [0]*12
            for j in range(12):
                k = j if i % 2 else (j+1) % 12
                if i == 4:
                    k = {2: 5, 4: 7, 6: 9, 8: 3}.get(j, k)
                new_left[k] = new_right[j] = left[k] + right[j]
            left, right = new_left, new_right
        out.extend((left[0], left[8], left[5]))
    return tuple(out)


prints = {x: expose(x) for x in lines}
assert prints["1"*12] == tuple(2**(j//3) for j in range(15))


def sort_lines(early):
    take = itemgetter(*(photos.index(p) for p in early))
    piles = defaultdict(list)
    for x, readings in prints.items():
        piles[take(readings)].append(x)
    return piles


def clean(group, last):
    j = photos.index(last)
    return len({prints[x][j] for x in group}) == len(group)


def count():
    # Ignore singletons, which can't give even odds on any name.
    # For our two questions we need only piles where at most one
    # column is constant. Test every sixth plate allowed by the date.
    pages = 0
    doubts = Counter()
    alone = Counter()
    possible = defaultdict(set)
    doubles = set()
    same = set(combinations(range(12), 2))
    different = same.copy()
    can_pair = same.copy()
    for early in combinations(photos, 5):
        later = [p for p in photos if p not in early and p[1] >= early[-1][1]]
        if not later:
            continue
        pages += len(later)
        names = defaultdict(set)
        for g in sort_lines(early).values():
            if not 2 <= len(g) <= 17:
                continue
            # Cheap first test. A pair of rows differing at a position
            # puts a 1 there in at least one of the exclusive ors.
            mask = 0
            a = int(g[0], 2)
            for x in g[1:]:
                mask |= a ^ int(x, 2)
            if mask.bit_count() < 11:
                continue
            for q in later:
                if not clean(g, q):
                    continue
                c = [z.count("1") for z in zip(*g)]
                uneven = [j for j, n in enumerate(c) if n*2 != len(g)]
                assert uneven
                if len(uneven) == 1:
                    j, = uneven
                    assert c[j] in (0, len(g))
                    alone[j] += 1
                    possible[j].update(g)
                    names[q].add(j)
                if mask.bit_count() == 12:
                    doubts[12-len(uneven)] += 1
                    for i, j in list(can_pair):
                        relations = {x[i] == x[j] for x in g}
                        if False in relations:
                            same.discard((i, j))
                        if True in relations:
                            different.discard((i, j))
                        if len(relations) > 1:
                            can_pair.remove((i, j))
        for seats in names.values():
            doubles.update(product(seats, repeat=2))
    print("Pages", pages)
    print("Piles with all twelve in doubt, by number at evens", sorted(doubts.items()))
    print("Pairs always alike", sorted(same), "always opposite", sorted(different))
    print("Pairs whose relation is always known", sorted(can_pair))
    print("Eleven at evens, by the place that's left", sorted(alone.items()))
    print("Pairs of places on one page (left, right)", sorted(doubles))
    print("Different lines per place", sorted((k, len(v)) for k, v in possible.items()))
    assert pages == 7563 and sum(doubts.values()) == 92 and max(doubts) == 7
    assert same == {(2, 10)} and different == {(7, 8)}
    assert can_pair == {(0, 2), (0, 10), (2, 10), (7, 8)}
    assert alone == {3: 22, 5: 82, 6: 20}
    assert doubles == {(3, 3), (3, 5), (5, 3), (5, 5), (6, 6)}
    for i, j in combinations(sorted(possible), 2):
        shared = possible[i] & possible[j]
        print(i, "and", j, "can both occur on", sorted(shared))
        assert shared == ({"010001001101", "101110110010"} if (i, j) == (3, 6) else set())


first = [
    "D3 G4 F4 G5 F5 D5",
    "F1 D3 F4 G5 F5 D5",
    "D1 D3 F4 G5 F5 D5",
    "D1 F3 D3 D4 F5 G5",
]
second = first + ["F3 D3 F4 G5 F5 D5", "G2 F2 D2 G5 D5 F5"]
extra = [(2, 3, 8, 5, 2), (2, 4, 8, 7, 3), (1, 3, 8, 8, 1), (1, 4, 8, 10, 2)]
extra += [(4-d, 8-f, 16-g, 16-h, 4-t) for d, f, g, h, t in extra]


def label(row):
    # Only read figures on this page.
    d, f, g, h, t = map(row.get, ("D3", "F4", "G5", "F5", "F3"))
    if "D5" in row:
        start = (row["G2"], row["F2"], row["D2"], g)
        return "six" if start == (1, 1, 1, 8) and row["D5"] in (6, 10) else "-"
    if d is None:
        return "tea" if (g, h) == (8, 7) else "-"
    if f is None:
        return "four" if (d, h) == (2, 8) else "-"
    if (d, h) == (2, 8):
        ordinary = "H" if g == 8 else "N"
    else:
        ordinary = "Y" if d == 2 and f in (1, 4, 7) else "X"
    return (ordinary, (d, f, g, h) in [k[:4] for k in extra],
            (d, f, g, h, t) in extra, (g, h) == (8, 7))


def post(p, a, b, length):
    hub = 5 if length == 6 else 1
    if p == 4:
        return 4 if a == b == "four" else hub
    if p == 6:
        return 6 if a == b == "six" else hub
    if p == length == 5:
        return 5 if a == b == "tea" else 1
    x, u, v, w = a
    y, r, s, t = b
    if length == 5 and w and t:
        return 5
    if length == 6 and u and r:
        return 6 if p == 5 and v and s else 5
    if {x, y} <= {"H", "N"}:
        return 4
    if "H" not in (x, y):
        return 1
    return 3 if "Y" in (x, y) else 2


def test(book, samples):
    length = len(book)
    tags = {x: [] for x in lines}
    piles = {}
    for p, order in enumerate(book, 1):
        *early, last = order.split()
        assert len(set(early + [last])) == 6
        dances = [name[1] for name in early + [last]]
        assert dances == sorted(dances)
        piles[p] = sort_lines(early)
        for key, g in piles[p].items():
            desc = label(dict(zip(early, key))), clean(g, last)
            for x in g:
                tags[x].append(desc)
    # Compress only when every move and every clean flag agree.
    kinds = Counter(tuple(v) for v in tags.values())
    ends = {}
    totals = Counter()
    for a, b in product(kinds, repeat=2):
        go = {p: post(p, a[p-1][0], b[p-1][0], length) for p in range(1, length+1)}
        home, = [p for p in go if go[p] == p]
        assert all(go[go[p]] == home for p in go)
        assert a[home-1][1] and b[home-1][1]
        ends[a, b] = home
        totals[home] += kinds[a]*kinds[b]
    assert sum(totals.values()) == 4096**2
    print("Checked", book[-1], "evenings at each crease", sorted(totals.items()))
    for left, right, p, evens in samples:
        assert ends[tuple(tags[left]), tuple(tags[right])] == p
        *early, last = book[p-1].split()
        for line in (left, right):
            key = tuple(prints[line][photos.index(k)] for k in early)
            g = piles[p][key]
            assert sum(2*c.count("1") == len(g) for c in zip(*g)) == evens
            print(p, key, last, [(x, prints[x][photos.index(last)]) for x in g])


if __name__ == "__main__":
    count()
    a, b = "010001001101", "101110110010"
    c, d = "101001010110", "101010110010"
    for x in (a, b):
        assert prints[x][8:11] == (2, 4, 4)
        assert prints[x][3:6] == (1, 1, 1)
        assert prints[x][12:] == ((8, 7, 6) if x == a else (8, 9, 10))
    test(first, [(a, b, 1, 11), (c, d, 1, 11), (a, "010010001101", 1, 11)])
    test(second, [(a, b, 6, 11)])
    test(first + ["F2 D2 F4 G5 F5 D5"], [(c, d, 5, 0)])
    test(first + ["F2 D2 D4 G5 F5 D5"], [(c, d, 5, 7)])
