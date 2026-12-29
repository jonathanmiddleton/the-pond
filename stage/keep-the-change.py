"""Keep the change. Python 3.10+, standard library. Leave assertions on.

By itself, uses the sorted piles below. To check them, run with '-' and
paste the two lots in Chalk's 'The second picture first' into standard
input, forty then twenty six-digit strips with repeats. No network.
"""
from collections import Counter
from itertools import product
import sys

# Two pictures in order of purchase. Counts of cards 1,2,3.
# First three exposures with multiplicity when the frame is used.
# In a tie the sorted list of starts and the cards go together as below.
BOOK = """
01 060 105 105 105 150 150 153
02 500 200 222 242 243 243
04 702 423 442 442 442 446 446 455 455 455
12 012
13 003
15 060
16 034
21 011 112 132
22 200 202 242
23 011 315 332
24 101 405 442
31 011 113 150
32 101 223 240
33 020 313 353
34 101 423 443
40 600
42 003
43 102
46 304
51 072 100 100 100 113 113 113 116 116 132
53 050 312 312 313 333 355
54 600 402 405 405 450 450 450
60 400 240 240 420 440
62 106 112 202 242 242 332 442 442
63 016 113 113 223 313 313 353 443
65 040 115 135 315 315
66 220 156 156 406 406
"""
TIED = dict(zip('21 23 24 31 32 34 66'.split(), '32 23 13 32 31 13 2211'.split()))
PILES = {k: (n, words) for k, n, *words in map(str.split, BOOK.strip().splitlines())}
AT = '02356'
FACE = dict(zip('ABCDEFG', '11111 22222 11113 22223 13311 23322 13323'.split()))
# First switch, rows A-F just before picture three. Columns 0,2,3,5,6.
# At A and B substitute the second switch for the last column.
KEYS = ('EEEEE FFFFF ACCAA BDDBB ECCEE FDDFF',
        'AAAAA BBBBB AGGAA BGGBB ACGAA BGDBB')


def agree(strips):
    assert len(strips) == 60
    turn = str.maketrans('0123456', '5432106')
    hands = Counter()
    for i, x in enumerate(strips):
        assert len(x) == 6 and set(x) <= set('0123456')
        for side, word in enumerate((x, x.translate(turn))):
            card = '12'[side] if i < 40 else '3'
            f = word[3]
            pair = f + word[int('1511513'[int(f)]) - 1]
            hands[pair, word[:3], card] += 1
    assert set(k for k, p, c in hands) == PILES.keys()
    for k, (n, words) in PILES.items():
        row = sorted((p, c) for key, p, c in hands.elements() if key == k)
        assert ''.join(str(sum(y == c for _, y in row)) for c in '123') == n
        if k[0] in AT:
            assert words == [p for p, c in row]
        if k in TIED:
            assert ''.join(c for p, c in row) == TIED[k]
    print('Piles agree with all 120 draws.')


def read(place, f):
    return FACE[place][AT.index(f)]


def run(word, small, big):
    a, b, c = word
    place = 'BEFA'['1234'.index(a)]
    if b in '14':
        place = place.translate(str.maketrans('AB', 'CD'))
    if c == '6' and place in 'AB':
        end = place if big else 'BA'['AB'.index(place)]
    else:
        end = KEYS[small].split()['ABCDEF'.index(place)][AT.index(c)]
    return place, end


def game(small, big):
    # No card labels go on any slip.
    cash = 0
    slips = []
    for k, (counts, starts) in PILES.items():
        f = k[0]
        allowed = [c for c, n in zip('123', counts) if n == max(counts)]
        assert (len(allowed) == 2) == (k in TIED)
        if not starts:
            assert f in '14' and len(allowed) == 1
            slips += [(k, allowed[0], '-', '-')] * sum(map(int, counts))
        for i, word in enumerate(starts):
            prev, place = run(word, small, big)
            bet = read(place, f)
            assert bet in allowed
            slips.append((k, bet, prev, place))
            if k in TIED:
                cash += bet == TIED[k][i]
        if k not in TIED:
            cash += int(max(counts))
    assert len(slips) == 120
    return cash, slips


def small_ties(slips):
    m = sum(k in TIED and k != '66' and b == '3' for k, b, _, _ in slips)
    balance = 0
    for k, _, _, end in slips:
        if k in ('62', '63'):
            trial = read(end, k[1])
            balance += (trial == '3') - (trial == ('2' if k == '62' else '1'))
    return 10 + balance - m


def big_tie(slips, kept):
    _, wager, mark, _ = kept
    if len({b for k, b, _, _ in slips if k == '66'}) == 1:
        return 2
    def ticks(key):
        return sum(k == key and p == mark for k, _, p, _ in slips)
    from_15 = ticks('31') - (ticks('51') >= 5)
    assert from_15 in (0, 1)
    return 4 * (wager == ('2' if from_15 else '1'))


def projections(slips):
    # Keep both piles in the third comparison, with the halves apart.
    shop = sorted((k, b) for k, b, _, _ in slips)
    left = sorted((k, p) for k, _, p, _ in slips)
    right = sorted((k, b, q) for k, b, _, q in slips)
    whole = sorted(slips)
    return shop, right, (left, right), whole


def check():
    assert sum(sum(map(int, n)) for n, w in PILES.values()) == 120
    assert sum(int(max(n)) for k, (n, _) in PILES.items() if k not in TIED) == 90
    view = []
    for s, b in product(range(2), repeat=2):
        cash, slips = game(s, b)
        assert cash == 90 + 12*s + 4*b
        assert small_ties(slips) == 12*s
        assert all(big_tie(slips, r) == 4*b for r in slips if r[0] == '66')
        view.append(projections(slips))
        print('Switches', s, b, '   Shillings', cash)
    assert [len(set(map(tuple, column))) for column in list(zip(*view))[:2]] == [1, 2]
    for i, j in product(range(4), repeat=2):
        assert (view[i][2] == view[j][2]) == (i//2 == j//2)
        assert (view[i][3] == view[j][3]) == (i == j)


if __name__ == '__main__':
    if sys.argv[1:] == ['-']:
        agree(sys.stdin.read().split())
    check()
