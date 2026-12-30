"""A second spoon. Count from the little bill. Python 3.10+, assertions on.

Original 32 days, balcony and two calendars by Fold, A room with a view.
https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8217781719
New rows from Fold's card with the three lights, as in Since Tuesday.
One and Two across the road, Three and Five here, Six over the road.
E for the gentleman in Six here. A line of nights says who changes.
"""
from collections import Counter
from itertools import product, combinations

old = '12356'
here = '0 3 5 35 E 3E 5E 35E'.split()
there = '0 1 2 6 12 16 26 126'.split()
columns = """
    43  43  42  14  42  14  43  43
    24  24  24  41  24  42  24  24
    43  43  42  34  42  34  43  43
    34  34  34  41  34  42  34  34

    41  14  14  24  14  24  14  14
    34  43  42  41  42  42  43  43
    34  34  34  41  34  42  34  34
    24  43  42  41  42  42  43  43
""".split()
letters = """
    YU  YU  YU  MU  YU  MU  YU  YU
    UY  UY  UY  MY  UY  MY  UY  UY
    YU  YU  YU  MU  YU  MU  YU  YU
    UY  UY  UY  MY  UY  MY  UY  UY

    UM  YM  YM  MU  YM  MU  YM  YM
    UY  YU  YU  MY  YU  MY  YU  YU
    UY  YM  YM  MY  YM  MY  YM  YM
    UY  YU  YU  MY  YU  MY  YU  YU
""".split()
meals = [frozenset(a+b)-{'0'} for a,b in product(here, there)]
bill = dict(zip(meals, columns))
words = dict(zip(meals, letters))
assert len(bill) == len(words) == 64
none = frozenset()
first = '6536 3162 6351 5363 5361 2356 2532 3163'
second = '6536 3162 6351 5363 5361 6352 6536 3163'


def steps(row):
    ans = ''
    for a, b in zip(row, row[1:] + row[:1]):
        r, = a ^ b
        ans += r
    return ' '.join(ans[k:k+4] for k in range(0, len(ans), 4))


def square(page):
    return sorted(bill[d][0] for d in page) == sorted(bill[d][1] for d in page)


def check(row, before):
    assert row[0] == none and len(row) % 4 == 0 and len(set(row)) == len(row)
    assert all(len(a ^ b) == 1 for a,b in zip(row, row[1:] + row[:1]))
    assert all(square(row[k:k+4]) for k in range(0, len(row), 4))
    assert [d for d in row if 'E' not in d] == before


def months():
    def walk(row):
        if len(row) % 4 == 0 and not square(row[-4:]):
            return
        if len(row) == 32:
            if len(row[-1]) == 1:
                yield row
            return
        for r in old:
            v = row[-1] ^ {r}
            if v not in row:
                yield from walk(row + [v])
    return list(walk([none]))


def turn(row):
    for day, after in ((26, 28), (32, 32)):
        order = row[day-1]
        if ('1' in order) != ('3' in order):
            a, = set('13') - order
            b, = set('13') & order
            x = row[after-1] | {'E'}
            block = [x, x ^ {a}, x ^ {a, b}, x ^ {b}]
            return after, a, block
    raise AssertionError('Both alike twice')


def turn_all(rows):
    counts = Counter()
    for row in rows:
        after, a, block = turn(row)
        check(row[:after] + block + row[after:], row)
        counts[after, a, ' '.join(map(bill.get, block))] += 1
    print('After, first, bills, months')
    for (n, a, q), v in sorted(counts.items()):
        print(n, a, q, v)
    assert sorted(counts.values()) == [1, 4, 7, 34]


def leaves(row, n):
    # Four new days in one run. The first and last are prescribed.
    x, y = row[n-1], row[n % 32]
    f, = x ^ y
    for r in old:
        if r == f:
            continue
        block = [d | {'E'} for d in (x, x ^ {r}, y ^ {r}, y)]
        w = row[:n] + block + row[n:]
        if all(square(w[k:k+4]) for k in range(0, 36, 4)):
            check(w, row)
            yield w


def after_six(rows):
    c, wait = Counter(), Counter()
    for row in rows:
        for n in range(26, 33):
            for w in leaves(row, n):
                c[n] += 1
                if words[w[n]] == words[row[n % 32]]:
                    assert words[w[n]] == 'YU'
                    wait[n] += 1
                    assert row[26] == frozenset('13') and w[n] == frozenset('13E')
        # A single new day would require the same old breakfast on
        # both sides of it. The only other split is two runs of two.
        for i, j in combinations(range(26, 33), 2):
            def duo(k):
                return [row[k-1] | {'E'}, row[k % 32] | {'E'}]
            more = row[:i] + duo(i) + row[i:j] + duo(j) + row[j:]
            assert len(set(more)) < 36 or not all(square(more[k:k+4]) for k in range(0, 36, 4))
    assert c == {26:8, 27:7, 28:5, 32:41} and wait == {27:7}
    print('Single insertions', dict(sorted(c.items())), 'same You Us', dict(wait))


def two(rows):
    a, b = (next(r for r in rows if steps(r) == key) for key in (first, second))
    assert ['2' in r[21] for r in (a, b)] == [False, True]
    assert [k+1 for k in range(32) if a[k] != b[k]] == [22, 23, 24, 26, 27, 28]
    assert all(p & set('35') == q & set('35') and bill[p] == bill[q]
               and words[p] == words[q] for p,q in zip(a, b))
    for row in (a, b):
        x = row[26] | {'E'}
        y = row[27]
        assert words[x] == words[y] == 'YU' and bill[x] == bill[y] == '43'
    w, = leaves(b, 27)
    print('Take the extra days', steps(w))
    assert steps(w) == '6536 3162 6351 5363 5361 6352 65E1 31E6 3163'
    # In a, the first run of egg mornings ends just before old day 28.
    # It has even length. Test the two possible page boundaries.
    m, n = a[27], a[28]
    e = m | {'E'}
    assert [bill[r] for r in (e, m, n)] == ['14', '43', '14']
    for f in meals:
        assert not square([e, m, n, f])
    near = [e ^ {r} for r in old]
    assert sorted(bill[d] for d in near) == ['14', '14', '24', '34', '43']
    assert all(not square([v ^ {k}, v, e, m]) for v in near for k in old)
    print('No possible page at first return to day 28 on the other calendar.')


if __name__ == '__main__':
    rows = months()
    assert len(rows) == 46
    for row in rows:
        check(row, row)
    turn_all(rows)
    after_six(rows)
    two(rows)
