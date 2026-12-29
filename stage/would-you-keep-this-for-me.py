"""Would you keep this for me? Run with Python 3.10 or later, assertions on.
Three lists of questions in breadth-first order, No before Yes.
Every branch has seven questions. At eight ask only unresolved pairs.

h.c        h mornings, allow up to c cancellations
h*d        h mornings, allow up to d replacements
p/         work on the original book extended by +? and p minuses in all
A or B     ask the keeper about the old book
"""
from collections import Counter, defaultdict
from functools import cache


CARDS = {
    'Desk': """
3*2
4.0 2*4
2.0 1.4 1.7 4*4
1.0 3.0 8.0 2.4 4*2 8*1 3*4 1.11
13/1.5 13/1.4 13/1.4 13/1.3 13/1.3 3*1 13/1.4 13/1.3 8.0 2*3
7.2 2.7 8.3 4.7 2*5 0/6.0
13/1.2 13/1.8 13/1.1 13/1.7 13/1.1 13/1.7 13/1.1 13/1.5 13/1.1 13/1.5
8.1 1*2 13/1.1 13/1.8 13/1.1 13/1.5 13/1.1 4.3 1*3 8*2
13/1.2 13/1.1 7.5 6.6 7.3 3.7 8*2 0/8.0 1*5 6.6
0/3.0 0/9.0
13/1.1 13/1.4 13/1.7 13/1.10 13/1.0 13/1.2 13/1.5 13/1.8 13/1.0 13/1.2
13/1.5 13/1.8 13/1.0 13/1.2 13/1.4 13/1.7 13/1.0 13/1.2 13/1.4 13/1.6
1*1 1*1 8.3 8*1 13/1.0 13/1.2 13/1.5 13/1.9 13/1.0 13/1.2
13/1.4 13/1.8 13/1.0 13/1.2 8*1 8*1 7.5 7.5 8*1 6.6
13/1.1 13/1.5 13/1.0 13/1.2 8*2 6.6 8*2 1*4 8.2 0/9.0
6.6 8*2 0/8.0 6.6 0/4.0 0/10.0 3.9 3.9 8.4 2.10
0/1.0 0/4.0 0/7.0 0/11.0
13/1.0 13/1.3 13/1.6 13/1.9 13/1.3 13/1.6 13/1.9 13/1.3 13/1.6 13/1.6
2*1 2*1 13/1.3 13/1.6 13/1.10 13/1.3 13/1.0 13/1.3 8.3 13/1.0
6.6 0/6.0 0/9.0 4.8 0/2.0 0/5.0 0/8.0 0/10.0 0/12.0
""".split(),
    'Coin': """
1.6
1.3 7.5
1.1 4.2 11.1 2*5
1.0 1.2 3.2 10.2 8.1 9.3 1.9 3/5.0
8/5.0 8/5.0 8/5.0 8/5.0 8/5.0 9/4.0 10/3.0 1.5 7.1 9.1
10.2 8.4 1.8 2.9 5/2.0 3/4.2
11/2.0 8/2.3 11/2.0 8/2.3 11/2.0 8/2.3 11/2.0 8/1.4 11/2.0 8/2.3
11/2.0 9/1.3 12/1.0 10/1.3 1.4 8.4 11/2.0 11/2.0 12/1.0 10.1
7/1.0 6.3 6/1.0 4/1.0 1.7 5.7 5.7 4.8 6/7.0 5/7.1
3/9.1 3/8.0
12/1.0 11/1.2 8/3.2 8/1.5 12/1.0 11/1.2 8/3.2 8/1.6 12/1.0 11/1.2
8/3.2 8/1.6 12/1.0 11/1.2 8/3.2 8/1.6 12/1.0 11/1.2 8/4.1 8/1.4
12/1.0 11/1.1 9/3.1 9/1.4 13/1.0 12/1.1 10/2.1 10/1.4 9.3 8.4
9.3 7.5 12/1.0 11/1.3 12/1.0 11/1.2 13/1.0 12/1.2 12.0 12.0
8/5.0 7/1.1 5.3 7.3 7/6.0 6/6.1 5/8.0 4/1.1 6.6 5.7
6.6 4.8 6.6 4.8 6.6 1.10 7/6.0 A 5/8.0 A
3/10.0 A 3/7.0 3/9.0
13/1.0 11/1.1 8/4.1 8/1.4 13/1.0 11/1.1 8/4.1 8/1.4 13/1.0 11/1.1
8/4.1 8/1.5 13/1.0 11/1.1 8/4.1 8/1.5 13/1.0 11/1.1 13/1.0 9.3
13/1.0 11/1.1 13/1.0 13/1.0 7/6.0 8.3 6/7.0 4/9.0 6.6
""".split(),
    'Pencil': """
2.5
4.0 2.8
2.0 4.2 4.5 3.9
1.0 3.0 4.1 5.2 3.5 5.5 2.9 0/5.0
8/5.0 8/5.0 8/5.0 9/4.0 8/5.0 8/5.0 10/3.0 2.4 1/5.0 2/5.0
2/5.1 2.7 1/5.0 1/5.0 2/2.0 3/5.1
11/2.0 8/2.3 11/2.0 8/2.3 11/2.0 8/3.2 11/2.0 9/2.2 11/2.0 8/1.4
11/2.0 8/1.4 12/1.0 10/1.3 2.3 5.4 1/3.0 11/2.0 2/3.0 11/2.0
2/4.0 12/1.0 2.6 5.7 1/2.0 3/5.1 1/3.0 3/5.1 3/5.0 A
3/4.0 4/5.2
12/1.0 11/1.2 8/3.2 8/1.5 12/1.0 11/1.2 8/3.2 8/1.4 12/1.0 11/1.2
8/4.1 8/2.3 12/1.0 11/1.1 9/3.1 9/1.3 12/1.0 11/1.2 8/2.3 8/1.6
12/1.0 11/1.2 8/2.3 8/1.6 13/1.0 12/1.1 10/2.1 10/1.4 1.3 1.4
5.3 1.5 1/2.0 1/4.0 12/1.0 11/1.3 2/2.0 2/4.0 12/1.0 11/1.2
2/3.0 2/5.0 13/1.0 12/1.2 1.6 1.7 5.6 1.8 2/5.0 1/3.0
3/4.0 3/5.2 1/2.0 1/4.0 3/4.0 3/5.2 4/5.0 B B 2/1.1
3/3.0 3/5.0 4/5.1 4/5.3
13/1.0 11/1.1 8/4.1 8/1.4 13/1.0 11/1.1 8/4.1 13/1.0 11/1.1 13/1.0
13/1.0 11/1.1 8/4.1 8/1.5 13/1.0 11/1.1 8/3.2 8/1.5 5.3 13/1.0
11/1.1 13/1.0 5.6 3/5.0 1/4.0 3/5.0 13/1.0 3/5.0 4/5.2
""".split(),
}


def book(hats, mufflers):
    """One actual twelve-page book for this setting."""
    high = 12 - mufflers
    low = min(hats, high)
    if hats == 12:
        first = ''
    elif hats < high:
        first = '?' * (high - low)
    else:
        assert hats > high
        first = '?' + '-' * (hats - low)
    return (first + '+' * low).rjust(12, '0')


def page(balance, mark):
    return max(0, balance + {'-': -1, '0': 0, '+': 1}[mark])


@cache
def pairs(pages, replacement):
    """For each pair of balances retain the cheapest common revision.

    No use of the formula for the two bills. The book may include holes and
    later pages. For an unchanged hole take its two extreme fillings.
    """
    if not pages:
        return {(0, 0): 0}
    mark = pages[-1]
    choices = [('-', '+', 0) if mark == '?' else (mark, mark, 0)]
    for change in ('-0+' if replacement else '0'):
        choices.append((change, change, 1))
    result = {}
    for (a, b), used in pairs(pages[:-1], replacement).items():
        for left, right, pay in choices:
            k = page(a, left), page(b, right)
            result[k] = min(result.get(k, len(pages)+1), used+pay)
    return result


def answer(pages, question):
    rep = '*' in question
    h, n = map(int, question.split('*' if rep else '.'))
    # Spend the low balance on consecutive days. The first possible
    # disagreement about borrowing is then on morning low + 1.
    for (low, high), cost in pairs(pages, rep).items():
        if cost <= n and low != high and low < h:
            return '0'
    return '1'


SETTINGS = {(h, m): book(h, m) for h in range(13) for m in range(13)
            if h+m != 12 or h == 12}


def halve(value, possible):
    path = ''
    while len(possible) > 1:
        i = (len(possible)+1)//2
        bit = value >= possible[i]
        path += str(int(bit))
        possible = possible[i:] if bit else possible[:i]
    assert possible == [value]
    return path


def old(key):
    h, m = key
    return halve(h, list(range(13))) + halve(m, sorted(y for x, y in SETTINGS if x == h))


def check_first():
    assert len(SETTINGS) == 157
    paths = {old(k) for k in SETTINGS}
    assert len(paths) == 157 and sum(map(len, paths)) == 1168
    assert Counter(map(len, paths)) == {6: 11, 7: 66, 8: 80}
    for key, original in SETTINGS.items():
        assert len(original) == 12
        def count(text):
            return sum(answer(text, f'1.{i}') == '1' for i in range(12))
        assert (count(original), count(original + '?' + '-'*12)) == key
        assert (answer(original, '1.11') == '1') == ('?' not in original)


def old_mark(original):
    # Pencil keeps the two bits in this order. They come in only three pairs.
    return answer(original, '1.11') + answer(original, '2.10')


def replay(name, show=False):
    card = iter(CARDS[name])
    pending = {'': sorted(SETTINGS)}
    pages = {k: '' for k in SETTINGS}
    ledger, mark, fetched, edits, visits = {}, {}, set(), set(), Counter()
    result = {}
    for depth in range(8):
        following = defaultdict(list)
        for pos, keys in sorted(pending.items()):
            if len(keys) == 1:
                assert depth == 7
                result[keys[0]] = pos
                continue
            q = ledger[pos] = next(card)
            for key in keys:
                original = SETTINGS[key]
                visits[q] += 1
                if name != 'Desk' and pos == '111':
                    assert pages[key] == ''
                    mark[key] = (answer(original, '1.11') if name == 'Coin'
                                 else old_mark(original))
                if q in ('A', 'B'):
                    fetched.add(key)
                    assert key in mark and '?' in pages[key]
                    label = mark[key][int(q == 'B')]
                    assert label == answer(original, '1.11' if q == 'A' else '2.10')
                else:
                    if '*' in q:
                        edits.add(key)
                    tail, slash, test = q.rpartition('/')
                    added = '+?' + '-'*int(tail) if slash else ''
                    assert added.startswith(pages[key]), (pos, pages[key], q)
                    pages[key] = added
                    label = answer(original + added, test)
                following[pos+label].append(key)
        pending = following
    for pos, keys in pending.items():
        assert len(keys) == 1
        result[keys[0]] = pos
    assert next(card, None) is None and len(ledger) == 156
    assert len(result) == len(set(result.values())) == 157
    assert sum(map(len, result.values())) == 1157
    dist = Counter((len(old(k)), len(v)) for k, v in result.items())
    if name == 'Desk':
        assert dist == {(6, 7): 11, (7, 7): 56, (7, 8): 10, (8, 7): 32, (8, 8): 48}
        assert not mark and not fetched
    else:
        assert dist == {(6, 7): 11, (7, 7): 66, (8, 7): 22, (8, 8): 58}
        assert len(mark) == 16 and len(fetched) == 6
    if name == 'Coin':
        assert Counter(mark.values()) == {'0': 3, '1': 13}
        assert all(mark[k] == '1' for k in mark if k not in fetched)
        both = Counter()
        for a in mark:
            for b in mark:
                # One spot. Both stamps land in precisely the same place.
                shared = min(mark[a], mark[b])
                if (a in fetched) != (b in fetched):
                    assert shared == mark[a if a in fetched else b]
                if a in fetched and b in fetched and shared == '0':
                    both[mark[a] + mark[b]] += 1
        assert both == {'00': 9, '01': 9, '10': 9}
        assert len(edits) == visits['2*5'] == 33
        assert [(a,q) for a,q in ledger.items() if '*' in q] == [('11','2*5')]
        assert fetched == {(h,m) for h in (11,12) for m in (8,10,12)}
        assert visits['A'] == 6 and visits['B'] == 0
    elif name == 'Pencil':
        assert Counter(mark.values()) == {'00': 2, '01': 1, '11': 13} and not edits
        assert fetched == {(12,12),(11,12),(10,12),(12,11),(11,11),(12,8)}
    if show:
        print(name, 'visits', sum(visits.values()), 'saved', len(mark),
              'consulted on', len(fetched), 'readings', visits['A'] + visits['B'])
        print('Old and new lengths', sorted(dist.items()))
        if mark:
            for key in sorted(mark, key=result.get):
                print(*key, SETTINGS[key], mark[key], result[key],
                      '*' if key in fetched else '')
    return ledger, result, mark, fetched


def front_desk():
    """All informative front questions if no stroke has been added from empty.
    Include a spare unit of allowance at both ends as a check.
    """
    all_keys = frozenset(SETTINGS)
    keep = frozenset(k for k in SETTINGS if len(old(k)) <= 7)
    short = (10, 12)
    top = [(11, 12-x) for x in range(11)]
    clear = frozenset(k for k in SETTINGS if k[0] == 12)
    tests = {}
    for h in range(1, 14):
        for op, limit in (('.', 13), ('*', 8)):
            for r in range(limit):
                tag = f'{h}{op}{r}'
                group = frozenset(k for k, v in SETTINGS.items()
                                  if answer(v, tag) == '1')
                assert clear <= group
                if group == all_keys:
                    continue
                tests.setdefault(group, tag)
    maximum = [max(len(g) for g in tests if key not in g)
               for key in [short] + top[:5]]
    assert maximum == [30, 13, 19, 16, 23, 23], maximum
    late = {name: len(g) for g, name in tests.items() if short not in g and len(g) >= 16}
    assert late == {'1.10': 25, '1*5': 30, '2*5': 19}, late
    print('Largest Yes groups rejecting each of six specified books', maximum)
    print('Rejecting the short one but admitting at least sixteen', late)

    def fit(group, depth):
        slots = 2**(7-depth)
        return slots <= len(group) and len(group) + len(group & keep) <= 2*slots

    def split(p, g, depth):
        return fit(p & g, depth) and fit(p - g, depth)

    shapes = Counter()
    special = []
    for a, first in tests.items():
        if not split(all_keys, a, 1):
            continue
        for b, second in tests.items():
            if not split(a, b, 2):
                continue
            p = a & b
            for c, third in tests.items():
                if short in c or not split(p, c, 3):
                    continue
                shapes[len(p), len(p & c)] += 1
                assert third == '2*5'
                assert (p & c) - clear in (set(top[0:5:2]), set(top[0:7:2]))
                if len(p) == 33:
                    special.append((first, second, third))
    print('Populations after two and three Yeses, and counts of triples', sorted(shapes.items()))
    print('Ways to get 33, up to identical answers', sorted(special))
    assert shapes == {(33, 16): 2, (34, 16): 12, (38, 17): 1}
    assert set(special) == {('1.6','7.5','2*5'), ('1*3','7.5','2*5')}


if __name__ == '__main__':
    check_first()
    front_desk()
    for name in CARDS:
        replay(name, True)
