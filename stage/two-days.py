"""Two days. Reed, The Pond. Python 3.10 or later. No input or other files.

A slip is for two disjoint pairs. Give it a mark for every delivery
containing both. Compare days with the same number of deliveries.
"""
from collections import Counter
from itertools import combinations, permutations

seats = '12345678'


def matching(left):
    if not left:
        yield ()
        return
    for i in range(1, len(left)):
        for tail in matching(left[1:i] + left[i+1:]):
            yield (left[0] + left[i],) + tail


def drawings():
    # Fix the first three numbered seats at corners 0, 1, 2.
    # In each drawing collect the seven parallel matchings.
    boxes = {}
    for rest in permutations('45678'):
        w = '123' + ''.join(rest)
        rows = frozenset(tuple(sorted(''.join(sorted(w[i] + w[i ^ step]))
                                     for i in range(8) if i < (i ^ step)))
                         for step in range(1, 8))
        fours = frozenset(''.join(sorted(a + b)) for m in rows
                          for a, b in combinations(m, 2))
        assert len(fours) == 14
        if fours in boxes:
            assert boxes[fours] == rows
        boxes[fours] = rows
    assert len(boxes) == 30
    return boxes


def walk(one, other):
    # Walking alternately back and forth. A doubled pair counts as a circle.
    red = {a: b for pair in one for a, b in [pair, pair[::-1]]}
    blue = {a: b for pair in other for a, b in [pair, pair[::-1]]}
    unused = set(seats)
    circles = 0
    while unused:
        circles += 1
        p = next(iter(unused))
        while p in unused:
            unused.remove(p)
            unused.remove(red[p])
            p = blue[red[p]]
    return {1: -1, 2: 2, 3: -4, 4: 8}[circles]


def paper(rows):
    bill = Counter()
    for m, times in rows.items():
        for slip in combinations(m, 2):
            bill[slip] += times
    return bill


all_rows = list(matching(seats))
assert len(all_rows) == 105
value = {k: {m: walk(k, m) for m in all_rows} for k in all_rows}
for k in all_rows:
    marks = paper(value[k])
    assert len(marks) == 210 and not any(marks.values())


def make(x, home, away):
    def weight(k):
        if k == x:
            return -44
        if k in home:
            return 6
        return 11 if set(k).intersection(x) else -14

    pots = [(weight(k), value[k]) for k in home | away]
    scores = {m: sum(w * v[m] for w, v in pots) for m in all_rows}
    assert all(n % 30 == 0 for n in scores.values())
    amounts = {m: n // 30 for m, n in scores.items()}
    assert amounts[x] == -5
    assert all(amounts[m] == 0 for m in (home | away) - {x})
    clean = {m: n for m, n in amounts.items() if m not in home | away}
    assert Counter(clean.values()) == {-4: 3, -3: 12, -1: 33, 1: 18, 2: 16, 4: 9}
    return clean


def compare(change, y):
    a = change.copy()
    a[y] -= 5
    mon = {m: n for m, n in a.items() if n > 0}
    tue = {m: -n for m, n in a.items() if n < 0}
    assert sum(mon.values()) == sum(tue.values())
    assert len(mon) + len(tue) == 91
    return mon, tue


def check(home, away):
    counts = Counter()
    for x in home:
        bills = make(x, home, away)
        neighbours = [y for y in bills if len(set(x).intersection(y)) == 2]
        assert len(neighbours) == 12
        assert Counter(bills[y] for y in neighbours) == {1: 6, 4: 6}
        target = paper(bills)
        assert target == paper({x: 5})
        for y in neighbours:
            mon, tue = compare(bills, y)
            counts[sum(mon.values())] += 1
    return counts


def show():
    def drawing(w):
        return next(rows for group, rows in boxes.items()
                    if all(sum_by_corner(w, block) == 0 for block in group))

    def sum_by_corner(w, block):
        s = 0
        for t in block:
            s ^= w.index(t)
        return s

    x, y = ('12', '34', '56', '78'), ('12', '34', '57', '68')
    mon, tue = compare(make(x, drawing('12345678'), drawing('12354867')), y)
    print('Delivery     Mon Tue')
    for m in sorted(set(mon) | set(tue)):
        print(' '.join(m), '%3d %3d' % (mon.get(m, 0), tue.get(m, 0)))
    print('Total', sum(mon.values()), sum(tue.values()))
    assert sum(mon.values()) == 82
    a, b = paper(mon), paper(tue)
    assert len(set(a) | set(b)) == 210
    print('Slip    Mon Tue')
    for k in sorted(set(a) | set(b)):
        print(' '.join(k), ('%4d %3d' % (a[k], b[k])) + (' *' if a[k] != b[k] else ''))
    a.subtract(b)
    assert Counter(a.values()) == {0: 200, -5: 5, 5: 5}


if __name__ == '__main__':
    boxes = drawings()
    cases = 0
    for (d, first), (f, second) in combinations(boxes.items(), 2):
        if d.isdisjoint(f):
            assert check(first, second) + check(second, first) == {82: 84, 85: 84}
            cases += 1
    assert cases == 120
    print(cases, 'pairs of drawings checked')
    show()
