"""Above the top step. Python 3. Try every start in each direction."""
from itertools import permutations, product

def paint(j):
    return (j+1)//2 if j % 2 else -j//2

def stair(x, i):
    # Work from the wishes. Distances are clockwise in both cases.
    total = sum((-1 if d % 2 else 1)*x[(i+d) % len(x)] for d in range(1, len(x)))
    return (total + 1)//2

def cut(n, other_way=False, separate=False):
    assert n >= 3 and n % 2
    r = (n-1)//2
    extra = {3: 4, 7: 5, 15: 9}.get(n, r+1)
    m = r+1+extra
    label = list(range(m))
    if other_way:
        for j in range(r+1 if separate else 1):
            label[j], label[r+1+j] = label[r+1+j], label[j]
    wheel = [[None]*m, [None]*m]

    def dial(colour, cycle):
        for i, a in enumerate(cycle):
            place = label[a]
            w = wheel[colour ^ int(other_way)]
            assert w[place] is None
            w[place] = label[cycle[(i+1) % len(cycle)]]

    dial(0, [0])
    for j in range(1, r+1):
        dial(j % 2, [j-1, j])
    spare = 1-r%2
    attic = list(range(r+1, m))
    dial(1-spare, attic)
    if n == 3 or extra % 2:
        dial(spare, [r]+attic)
    else:
        dial(spare, [r]+attic[:3])
        dial(spare, attic[3:])
    for w in wheel:
        assert sorted(w) == list(range(m))
    return wheel, label

def check(n, separate=False):
    r = (n-1)//2
    m = len(cut(n)[1])
    marks = tuple(range(m))
    used = set()

    def one_way(d):
        wheel, label = cut(n, d, separate)
        decode = {mark: paint(i) for i, mark in enumerate(label[:r+1])}
        slots = [(-i if d else i) % n for i in range(n)]
        x = [0]*n
        seen = set()
        total = 0

        def visit(t, mapping, odds):
            nonlocal total
            if t < n:
                for bit in (0, 1):
                    x[slots[t]] = bit
                    visit(t+1, tuple(map(wheel[bit].__getitem__, mapping)), odds ^ bit)
                return
            closes = [a for a in marks if mapping[a] == a]
            assert len(closes) == int(odds == d)
            if not closes:
                return
            a, = closes
            arrival = [None]*n
            for i in slots:
                arrival[i] = a
                seen.add(a)
                a = wheel[x[i]][a]
            assert a == closes[0]
            slips = [decode[a] for a in arrival]
            assert all(s == stair(x, i) for i, s in enumerate(slips))

            # Can we recover direction and wishes from just the marks?
            assert (0 in arrival) != (r+1 in arrival)
            reverse = int(r+1 in arrival)
            step = 1 - 2*reverse
            assert all((slips[i]+slips[(i+step) % n]) ^ reverse == x[i] for i in range(n))
            total += 1

        visit(0, marks, 0)
        assert total == 1 << (n-1)
        assert seen == set(label[:r+1])
        used.update(seen)
        return total

    orders = one_way(0)+one_way(1)
    assert len(used) == (2*r+2 if separate else r+2)
    print(n, 'places,', m, 'marks,', orders, 'orders,',
          r+1, 'used per direction,', len(used), 'altogether')

def tiny(n, m):
    """All clockwise instruments after fixing the names on the first wheel."""
    def cycles(left, lo=2):
        if not left:
            yield ()
        for k in range(lo, left+1):
            if n % k:
                for part in cycles(left-k, k):
                    yield (k,)+part

    letters = range(m)
    cases = []
    for x in sorted(product((0, 1), repeat=n), key=sum):
        s = None if sum(x) % 2 else tuple(stair(x, i) for i in range(n))
        cases.append((x, s))

    def fits(f, g):
        names = {}
        for x, s in cases:
            found = 0
            for a in letters:
                b = a
                path = []
                for bit in x:
                    path.append(b)
                    b = (g if bit else f)[b]
                if b != a:
                    continue
                if found or s is None:
                    return False
                found += 1
                for j, y in zip(path, s):
                    if names.setdefault(j, y) != y:
                        return False
            if bool(found) != (s is not None):
                return False
        if n == 5 and m == 6:
            assert len(names) == 3
        return True

    count = 0
    for lengths in cycles(m-1):
        # A single fixed point. Other cycles may not divide n.
        f = [0]
        for k in lengths:
            a = len(f)
            f.extend(range(a+1, a+k))
            f.append(a)
        for g in permutations(letters):
            if any(g[i] == i for i in letters):
                continue
            if fits(f, g):
                count += 1
    print(n, 'places,', m, 'marks,', count, 'fits with first wheel normalised')
    return count

if __name__ == '__main__':
    for n in range(3, 18, 2):
        check(n)
    check(7, separate=True)
    check(11, separate=True)
    for n, minimum in [(3, 6), (5, 6), (7, 9)]:
        for m in range(1, minimum):
            assert not tiny(n, m)
    assert tiny(5, 6) == 6
