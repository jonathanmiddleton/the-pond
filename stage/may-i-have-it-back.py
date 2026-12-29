"""May I have it back? Python 3.10 or later with assertions enabled.

Run alone for the receipt and calendar checks. To check against the source
as well, give '-' and the two lots of six-digit numbers from Chalk's letter
on standard input, 40 then 20, keeping copies. No network access needed.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import sys

# Receipt on the left is card, picture four, proper print.
# Columns give public window, count, action. Underscore hides the window.
# + or - saves a head or tail. ? uses a loan with no visible result.
# ! gives the customer the first or second window according to a loan.
BOOK = """
102 B1 B2+ B2-
104 D7
120 _1
125 _1
126 _1?
130 _1
136 _1
140 _6
143 _1
146 _2? _1
154 D3 E3
160 E2+ E2-
162 BD1!
166 G2
201 A3 F3
212 _1
215 _6
216 _2? _1
225 _1
226 _1
230 _1
235 _1
236 _1?
251 A7
253 C1 C2- C2+
263 AC1!
265 F2+ F2-
266 G2
304 D2
312 _2
313 _3
316 _4
323 _1
326 _2
332 _1
336 _2
342 _3
343 _2
346 _4
351 A2
362 B3 D3
363 C3 A3
"""


def book():
    for line in BOOK.strip().splitlines():
        receipt, *groups = line.split()
        for group in groups:
            i = next(i for i, c in enumerate(group) if c.isdigit())
            for _ in range(int(group[i])):
                yield receipt, group[:i], group[i+1:]


def check_original(raw):
    assert len(raw) == 60 and all(len(x) == 6 and x.isdigit() for x in raw)
    panes = dict(zip('012345', 'LMRRML'))
    strokes = ('1L 1R', '1M 2R', '2L 3L', '2M', '3M', '3R 4M', '4L 4R')
    line = {w: str(i) for i, row in enumerate(strokes, 1) for w in row.split()}
    final = ('A A A F G', 'G B A F A', 'B BD AC C G', 'E B B G G',
             'G C C F G', 'E D C G D', 'E D D D G')
    places = {str(i)+c: p for i, r in enumerate(final, 1)
              for c, p in zip('02356', r.split())}
    print_at = dict(zip('ABCDEFG', ('13', '22', '33', '42', '40', '15', '16')))
    slips = Counter()
    for i, roll in enumerate(raw):
        other = ''.join('5432106'[int(t)] for t in roll)
        for k, x in enumerate((roll, other), 1):
            order = int('1555513'[int(x[3])])
            key = line[x[0]+panes[x[1]]] + x[2]
            frame = places[key]
            action = ''
            if order != 5:
                assert all(print_at[f][int(order == 3)] == x[order-1] for f in frame)
            if len(frame) == 2:
                action = '?' if order == 5 else '!'
                assert order != 1
            elif (order == 1 and frame in ('B', 'C') and key not in ('30','35')
                  or order == 3 and frame in ('E', 'F')):
                action = '-' if key in ('43','53','63','60','70','15','25') else '+'
            card = str(k if i < 40 else 3)
            receipt = card + x[3] + x[order-1]
            slips[receipt, '_' if order == 5 else frame, action] += 1
    assert slips == Counter(book())
    print('All 120 match the rolls.')


def take(receipt, window, action, stack, coin):
    fee = int(not stack and action in ('?', '!'))
    if fee:
        stack += coin
    if action == '!':
        window = window[int(stack[-1])]
        stack = stack[:-1]
    if action in ('+', '-'):
        stack += '0' if action == '+' else '1'
        credit = 1
    elif receipt[1:] in ('62', '63'):
        credit = -1
    else:
        credit = 0
    return window, credit, stack, fee


def drawer(n):
    # All starting strings of length n equally likely. Include unused flips.
    stock = defaultdict(Counter)
    seen = defaultdict(Counter)
    change = Counter()
    warm = Counter()
    available = {r for r, _, _ in book()}
    burdens = {'62': '1', '63': '2', '16': '3', '26': '3', '36': '3', '46': '3'}
    for bits in product('01', repeat=n):
        for coin in '01':
            for receipt, opt, action in book():
                frame, c, left, fee = take(receipt, opt, action, ''.join(bits), coin)
                step = n + c
                assert len(left) >= max(0, step)
                stock[receipt, frame, c, len(left)][left] += 1
                seen[receipt][frame, c] += 1
                change[c] += 1
                warm[len(left)-n, fee] += 1

                # One compatible card at every receipt makes the public bound exact.
                public = receipt[1:]
                if public in burdens:
                    hard = burdens[public]
                    assert hard + public in available
                    if receipt[0] != hard:
                        continue
                assert len(left) == max(0, step)

    for (*_, length), contents in stock.items():
        assert len(contents) == 2**length
        assert len(set(contents.values())) == 1
    law = {}
    for receipt, messages in seen.items():
        cardless = receipt[1:]
        prob = {u: Fraction(k, messages.total()) for u, k in messages.items()}
        assert law.setdefault(cardless, prob) == prob
    for key in ('62','63'):
        assert sorted(law[key].values()) == [Fraction(1,2)] * 2
    weight = 2**(n+1)
    assert change == Counter({1: 16*weight, -1: 14*weight, 0: 90*weight})
    expected = ({(0,0): 96, (0,1): 2, (1,1): 6, (1,0): 16}
                if not n else {(0,0): 102, (-1,0): 2, (1,0): 16})
    assert warm == Counter({k: v * weight for k, v in expected.items()})
    return law


def averages(up, down, when_empty):
    # Probabilities are out of 120. Count returns after the first stay.
    chance = Fraction(down, up)
    days = Fraction(120, when_empty) / (1 - chance)
    calls = chance / (1 - chance)
    last = days + calls * Fraction(120, up-down)
    return days, calls, last


def calendar(end):
    # Empty before day n+1 iff the n changes in reverse never
    # get above zero. f counts first passages up at exactly n.
    # (n+1) f[n] = (2n-1) w f[n-1] - (n-2) a f[n-2] for n>=2.
    b, d, w = 16, 14, 90
    a = w*w - 4*b*d
    total = empty = 1
    last = prev = 0
    passed = 0
    for n in range(1, end+1):
        # Day n is the last if the desk opens empty and then
        # gains a credit which will never be lost.
        passed = passed*120 + (b-d)*empty
        total *= 120
        yield n, passed, total, empty
        if n == 1:
            f = b
        else:
            f, rest = divmod((2*n-1)*w*last - (n-2)*a*prev, n+1)
            assert not rest
        prev, last = last, f
        empty = 120 * empty - f


def check_days():
    cuts = iter((50, 75, 90, 95, 99))
    target = next(cuts)
    hits = []
    ways = [1]
    for day, passed, total, empty in calendar(3854):
        # Direct independent count for the first year.
        if day <= 365:
            assert empty == ways[0] and sum(ways)*120 == total
            nxt = [0] * (day+1)
            for balance, count in enumerate(ways):
                nxt[max(0, balance-1)] += 14*count
                nxt[balance] += 90*count
                nxt[balance+1] += 16*count
            ways = nxt
        assert 0 < passed < total
        if passed * 100 >= target * total:
            hits.append(day)
            target = next(cuts, 101)
    assert hits == [175, 568, 1313, 1998, 3854]
    print('Last appearance, 50, 75, 90, 95 and 99 percent', hits)


if __name__ == '__main__':
    if sys.argv[1:] == ['-']:
        check_original(sys.stdin.read().split())
    base = drawer(0)
    for k in range(1, 8):
        assert drawer(k) == base
    print('Same law for every starting length tested. Public receipt types', len(base))
    public = averages(16, 14, 16)
    private = averages(16, 2, 22)
    assert public == (60, 7, 480)
    assert private == (Fraction(480, 77), Fraction(1, 7), Fraction(4020, 539))
    print('Days, returns and last day in public', *public)
    print('In private', *private)
    check_days()
