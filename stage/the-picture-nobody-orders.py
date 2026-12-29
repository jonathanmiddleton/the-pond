"""The picture nobody orders. Python 3.10+, standard library.

Run without arguments to try the desks on the order book.
To check the book against Chalk's letter too, run with '-' and supply
the two lots of six-digit numbers on standard input, forty then twenty.
Keep repetitions. No network access. Run with assertions enabled.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
import sys

# Possible first three moves, sorted by the requests the clerk might get.
# A morning on which no request is possible still counts as a morning.
BOOK = {
    '':   '133 206 220 246 316 335 356 422',
    '1':  '100 105 116 132 150 153 200 222 243 312 333 355 402 405 423 446 450 455',
    '3':  '112 115 135 156 202 223 240 315 332 353 406 420 440 443',
    '13': '113 242 313 442',
}
EXTRA = '112 202 223 240 315 332 353 443'.split()
LOW = '000111'
FOLD = '012210'
TARIFF = '1555513'
ORIGINAL = '1511513'


def orders(extra=False):
    book = {p: q for q, words in BOOK.items() for p in words.split()}
    if extra:
        for p in EXTRA:
            assert book[p] == '3'
            book[p] = '13'
    assert len(book) == 44
    return dict(sorted(book.items()))


# Each line starts with the replies engraved on the positions A, B, C ...
# The next seven strings give the keys 0 through 6, one destination per position.
# With the shade across the middle, begin on D and use the special lamp move.
# All the others begin on A and use the very same keys for all three pictures.
DESKS = {
    'lamp': (
        '33 13 46 22 15 42 40',
        'ABGDEGG ABCBEFG ADCDEFD ABCAEBD ABCCEFG EECAEFG ABCDCFG'),
    'seven': (
        '42 15 22 40 13 36 33',
        'DBCDEFD BEFDEFG CBCDCFA CBGDEGG DBAGEFG ABGDBBG AFCFEFA'),
    'eleven': (
        '35 32 33 23 12 36 22 43 20 42 13',
        'EAGKEEIHIIK BFKIKKKKKKK CBHHJEGDAJK DFKBKKGDCHD EKGKJKKKKKK KEKIHAAJAKK KKKKFKKKKJK'),
    'undo': (
        '32 35 13 42 43 10 12 22 33 45 26 20 23',
        'AEHIGDCLMKFBJ BFCIADGJEHMLK CBEFKGJHIADLM DFBJMCGHIAELK '
        'EAHBKGIDMLFJC DGHIFJECBAKML IAEDFCKBLGJHM'),
    'pass': (
        '33 -6 -2 3- 4- -5 13 -3 -0 1- 42 22 2-',
        'EFDMLJHMIMIII BBMJMMMMMMMMM CCHLLMJLLDCEK DGHKEGGHMAAEH '
        'EMIMMMMMMMMMM EFDCAJFFEFDEF MJDMMBJLBDMBE'),
}


def walk(name, p):
    labels, keys = (row.split() for row in DESKS[name])
    state = 'D' if name == 'lamp' else 'A'
    trail = state
    for time, digit in enumerate(p, 1):
        index = ord(state) - 65
        if time == 2 and name == 'lamp':
            assert index < 4
            state = chr(ord(state) + 3 * int(LOW[int(digit)]))
        else:
            state = keys[int(digit)][index]
        trail += state
    return trail, labels[ord(state) - 65]


def inspect(name, book):
    labels, keys = (row.split() for row in DESKS[name])
    alphabet = 'ABCDEFGHIJKLM'[:len(labels)]
    assert len(keys) == 7
    for k in keys:
        assert len(k) == len(labels) and set(k) <= set(alphabet)
        if name == 'undo':
            assert ''.join(sorted(k)) == alphabet
    wrong = []
    for p, q in book.items():
        trail, label = walk(name, p)
        for n, digit in zip('13', label):
            same = digit == p[int(n)-1]
            assert n not in q or same, (name, p, trail, label, q)
            if digit != '-' and not same:
                wrong.append((p, n))
    if name == 'pass':
        assert not wrong
    return wrong


def pane(p, glass):
    return p[0] + (glass[int(p[1])] if glass else p[1]) + p[2]


def group(book, glass):
    out = defaultdict(set)
    for p, q in book.items():
        out[pane(p, glass)].update(q)
    return out


def rows(book, glass=None):
    """Final positions forced even if the clerk had infinite working room."""
    d = group(book, glass)
    pairs = {p[::2] for p, q in d.items() if len(q) == 2}
    others = {p[2] for p, q in d.items() if '3' in q} - {b for a, b in pairs}
    assert {p[0] for p, q in d.items() if '1' in q} <= {a for a, b in pairs}
    return pairs, others


def size(book, glass=None):
    return sum(map(len, rows(book, glass)))


def readout(book, glass):
    """With a known lamp pattern, remember (first, lamp), then change to a label.
    A dash means the clerk may pass, never that she may give a wrong answer.
    """
    labels = '13 33 22 42 1- 2- 3- 4- -0 -2 -3 -5 -6'.split()
    if glass == LOW:
        labels += ['15', '40']
    d = group(book, glass)
    assert len({p[:2] for p in d}) <= len(labels)
    out = {}
    for p, q in d.items():
        ok = [v for v in labels if all(a == b or (a == '-' and n not in q)
                                      for n, a, b in zip('13', v, p[::2]))]
        assert ok, (p, q)
        out[p] = ok[0]
    assert set(out.values()) == set(labels)
    return out


def lower_bounds(book):
    # A set of slips requiring different final positions on a desk which
    # may pass off the list. Each demanded answer has to be safe for BOTH
    # slips if they share a position. A distinct outside pair suffices
    # when one needs both, or when the two need different pictures.
    def separate(witnesses):
        for (p, a), (v, b) in combinations(witnesses, 2):
            assert any(p[int(k)-1] != v[int(k)-1] for k in a | b), (p, v)
    def slips(seq):
        return [(p, set(book[p])) for p in seq.split()]
    fixed = slips('113 242 313 442 100 455 156')
    separate(fixed + slips('200 355 420 112 223 115'))
    # At least one collision among each triple of middle digits.
    # Give each collision its full two-answer obligation.
    # Check the actual three edges in each triangle, not just their names.
    for a, b in [('105', '115'), ('105', '135'), ('112', '132'),
                 ('420', '450'), ('440', '450'), ('423', '443')]:
        assert a[::2] == b[::2] and set(book[a]+book[b]) == set('13')
    for a, b in product(('105', '112'), ('420', '423')):
        u = '312 112 315' if a == '105' else '355 332 135'
        v = '243 240 443' if b == '420' else '200 440 223'
        separate(fixed + [(a, set('13')), (b, set('13'))] + slips(u+' '+v))
    # A short count for reversible keys. Check every premise and its mirror.
    for turn in (False, True):
        def test(first_two, last, order):
            assert all(order in book[mirror(p + last) if turn else p + last]
                       for p in first_two.split())
        test('11 24 33 42', '3', '1')
        test('11 44', '6', '1')
        test('24 44', '2', '1')
        test('11 24 33 44', '2', '3')
        test('24 42 44', '0', '3')
    assert '3' in book['156']
    assert '1' in book['113'] and '1' in book['333']


def mirror(s):
    return s.translate(str.maketrans('0123456', '5432106'))


def draws(s):
    assert len(s) == 60 and all(len(p) == 6 and not set(p) - set('0123456') for p in s)
    a, b = s[:40], s[40:]
    return [(p, i) for i, lot in enumerate((a, list(map(mirror,a)), b + list(map(mirror,b))),1)
            for p in lot]


def check_strips(s):
    pile = draws(s)
    for p, i in pile:
        marks = set(('024', '135', '6')[i-1])
        for k in p:
            assert not marks.intersection({str((int(k)+a) % 7) for a in [-1, 1]})
            marks ^= {k}
        assert marks == {'6'}
    def profit(items, j):
        by_digit = defaultdict(Counter)
        for p, i in items:
            by_digit[p[j]][i] += 1
        return sum(max(c.values()) for c in by_digit.values())
    def second(j, places):
        by_digit = defaultdict(list)
        for p, i in pile:
            by_digit[p[j]].append((p, i))
        result = {}
        for k, items in by_digit.items():
            prices = {t+1:profit(items,t) for t in places if t != j}
            high = max([profit(items,j)] + list(prices.values()))
            result[int(k)] = high, {n for n, v in prices.items() if v == high}
        return sum(n for n, _ in result.values()), result
    assert [profit(pile,j) for j in range(6)] == [80,68,60,62,54,56]
    assert [second(j,range(j+1,6))[0] for j in range(6)] == [80,80,80,80,80,56]
    assert [second(j,range(6))[0] for j in range(6)] == [80,88,94,98,94,88]
    bill = second(3,range(6))[1]
    assert [bill[k][0] for k in range(7)] == [18,15,5,5,15,18,22]
    assert [bill[k][1] for k in range(7)] == [{1},{5},{1,2,5,6},{1,2,5,6},{5},{1},{3}]
    for tariff in (ORIGINAL, TARIFF):
        d = defaultdict(set)
        for p, i in pile:
            q = tariff[int(p[3])]
            want = d[p[:3]]
            if q != '5':
                want.add(q)
        assert {p: ''.join(sorted(v)) for p, v in d.items()} == orders(tariff == ORIGINAL)
    print('All 120 draws. Both bills 98. Order book matches.')


def main():
    assert __debug__
    book = orders()
    old = orders(True)
    for name in DESKS:
        inspect(name, book)
    for name in ('eleven','undo'):
        inspect(name, old)
    assert walk('lamp','116') == ('DBBB','13')
    assert walk('lamp','156') == ('DBEC','46')
    assert (size(book),size(old),size(book,'000000')) == (7,11,14)
    assert rows(book,'000000')[1] == set()
    masks = ['0'+''.join(a) for a in product('01',repeat=5)]
    assert [m for m in masks if size(book,m)==7] == [LOW,'010010']
    for glass in (LOW, FOLD):
        readout(book, glass)
    lower_bounds(book)
    print('44 mornings. Seven positions, eleven with the old orders, fourteen in the dark.')
    print('Thirteen with reversible keys. With passes, thirteen under three panes, fifteen under two.')
    if len(sys.argv)>1:
        if sys.argv[1:] != ['-']:
            raise SystemExit('Use - and give the 60 six-digit entries on standard input.')
        check_strips(sys.stdin.read().split())


if __name__ == '__main__':
    main()
