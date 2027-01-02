"""The back of his hand. Python 3.10 or later, assertions on.
All values are whole numbers or rational. No solver needed for this check.
See on-or-off.md for how to use the columns as weights.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

names = '2345678'
steps = {5: '12 13 14 25 26 45 48 57 78'.split(), 6: '13 36 45 67'.split()}
label = dict(zip('ABCDEFGHQS', [
    '1252131', '1252621', '1487631', '1257841', '1312541',
    '1262541', '1367521', '1367841', '1262131', '1457631']))
start = (5, 5, 5)


def day(owed, path='1'):
    if len(path) == 7:
        if path[-1] == '1' and len(set(path)) > 1:
            yield path, owed
        return
    v = path[-1]
    coming = (owed[1], 6, 6) if v == '4' else (owed[1], owed[2], 5)
    yield from day(coming, path+v)
    for edge in steps[owed[0]]:
        if v in edge:
            yield from day(coming, path+edge.replace(v, ''))

# Three intervals and one whole forgotten question. The last two lists are numerator and denominator
# of the gain over 399, coefficients of a^n, a^(n-1)b, ..., b^n.
bands = [
    (0, Fraction(1,6), [0,3,1], [6,11,5]),
    (Fraction(1,6), Fraction(1,4), [2,0], [10,9]),
    (Fraction(1,4), 1, [0], [1]),
    # The man forgets the question from One petal short.
    (0,1,[0],[1])]

# One's slips. One group of five entries for each coefficient.
# Row = pair of walks, Monday name, then counts for each Tuesday name
# in 25, 36, 4, 7 and 8. See expand() for the repeated rows.
books = ["""
AC 3  0 144 144 144 144    0 264 264 264 264    0 120 120 120 120
AD 2  180 0 180 0 180    330 0 330 0 330    150 0 150 0 150
CC 3  0 936 936 936 936    0 1626 1626 1626 1626    0 690 690 690 690
CC 7  0 324 324 0 324    0 666 666 0 666    0 330 330 0 330
CD 3  1080 0 1080 1080 1080    2070 0 2070 2070 2070    990 0 990 990 990
CD 4  360 0 1440 0 1440    420 0 2880 0 2880    100 0 1400 0 1400
CD 7  2160 0 1620 1224 1620    3960 0 2730 2436 2730    1800 0 1150 1180 1150
DG 4  1800 0 0 0 0    3540 0 0 0 0    1700 0 0 0 0
DG 7  0 900 0 0 0    0 1770 0 0 0    0 850 0 0 0
DH 2  0 864 1224 864 1224    0 1656 2136 1656 2136    0 792 912 792 912
DH 4  0 0 720 0 720    0 0 1080 0 1080    0 0 400 0 400
DH 7  0 936 216 936 216    0 1524 564 1524 564    0 620 320 620 320
EG 2  900 360 0 360 0    1650 570 0 570 0    750 210 0 210 0
EG 3  1080 1080 0 0 0    1890 2070 0 0 0    810 990 0 0 0
EG 4  0 1080 0 1080 0    0 1980 0 1980 0    0 900 0 900 0
EH 2  0 288 288 288 288    0 582 582 582 582    0 294 294 294 294
""", """
AC 3  0 2 1 0 2    0 0 0 0 0
AD 2  36 0 36 0 36    27 0 27 0 27
AD 3  27 0 27 29 27    19 0 19 32 19
CC 3  0 162 162 162 162    0 135 135 135 135
CC 4  0 0 216 0 0    0 0 0 0 0
CC 7  0 108 0 0 108    0 128 128 128 128
CD 3  169 0 162 169 169    170 0 170 157 170
CD 4  12 0 0 0 360    294 0 324 324 260
CD 7  354 0 360 108 180    177 0 162 162 194
DG 2  96 96 0 96 0    152 152 0 148 0
DG 4  348 0 0 0 0    30 0 0 0 0
DG 7  6 180 0 180 0    147 162 0 0 0
DH 2  0 72 72 72 72    0 0 0 0 0
DH 4  0 0 144 0 0    0 0 0 0 64
DH 7  0 72 0 72 72    0 34 34 34 2
EG 2  96 96 0 96 0    59 59 0 59 0
EG 3  156 156 0 0 0    135 135 0 0 0
EH 2  0 0 108 0 108    0 27 135 29 135
EH 3  0 36 0 0 0    0 54 0 0 0
EH 4  0 180 0 180 0    0 162 0 0 0
CE 3  4 4 4 0 0    0 0 0 0 0
""", """
AC 3  0 0 0 0 0    0 40 40 40 40
AD 2  50 0 50 0 50    50 0 50 0 50
AD 3  35 0 35 60 35    0 0 0 0 0
CC 3  0 250 250 250 250    0 60 60 60 60
CC 4  0 0 280 0 280    0 0 76 0 76
CC 7  0 140 0 140 0    0 188 150 188 150
CD 3  315 0 315 290 315    500 0 500 500 500
CD 4  0 0 320 0 320    124 0 0 0 0
CD 7  600 0 440 300 440    388 0 450 260 450
DG 2  100 100 0 100 0    100 100 0 100 0
DG 4  600 0 0 0 0    0 120 0 120 0
DG 7  0 300 0 0 0    212 152 0 152 0
DH 2  0 180 180 180 180    0 180 180 180 180
DH 4  0 0 0 0 0    0 0 520 0 520
DH 7  0 160 160 160 160    0 260 0 0 0
EG 2  200 0 0 160 0    200 0 0 160 0
EG 3  250 350 0 0 0    100 500 0 0 0
EG 4  0 300 0 60 0    238 238 0 238 0
EH 2  0 160 160 0 160    0 160 160 0 160
EH 4  0 0 0 240 0    0 2 2 2 2
""", """
AC 5  0 10 10 0 10    0 0 0 0 0
AD 2  30 0 30 0 30    0 0 40 0 40
AD 3  40 0 0 40 0    16 0 16 16 16
AD 5  0 0 40 0 40    40 0 0 0 0
CC 3  0 40 40 35 40    0 120 120 120 120
CC 4  0 90 110 0 110    0 0 62 0 62
CC 7  0 70 60 120 60    0 31 0 26 0
CD 3  80 0 80 45 80    104 0 104 104 104
CD 4  60 0 0 0 0    44 0 178 72 178
CD 7  30 0 60 0 60    238 0 171 214 171
DG 2  56 56 0 56 0    110 110 0 110 0
DG 4  0 0 0 0 0    196 0 0 0 0
DG 5  0 80 0 120 0    0 0 0 0 0
DG 7  90 50 0 0 0    2 100 0 0 0
DH 2  0 0 0 0 0    0 2 2 2 2
DH 4  0 0 0 0 0    0 0 0 168 0
DH 5  0 0 0 0 0    0 70 150 120 150
DH 7  0 0 0 0 0    0 109 69 0 69
EG 2  2 2 0 2 0    65 0 0 0 0
EG 3  0 65 0 0 0    120 120 0 0 0
EG 4  30 15 0 60 0    0 120 0 0 0
EG 5  60 10 0 0 0    80 25 0 0 0
EH 2  0 30 30 30 30    0 64 79 64 79
EH 3  0 15 0 0 0    0 0 0 0 0
EH 4  0 0 5 0 5    0 0 0 0 0
EH 5  0 0 10 0 10    0 60 45 60 45
"""]

# The girl's tickets. m is Monday, columns 2345678. On Tuesday 0
# means No, 1 means Yes. Same five Tuesday columns as above.
# A missing line asks for no chances.
tickets = ["""
Am    144 144 0 144 144 0 0    288 252 18 252 252 0 0    137 110 24 113 110 0 0
A0    108 108 0 0 216    198 162 0 0 396    84 48 1 0 191
A1    108 108 0 0 216    234 234 0 0 324    120 120 0 0 120
Bm    144 144 0 144 144 0 144    308 252 0 270 252 18 270    162 110 0 140 110 0 140
B0    108 108 0 0 216    198 198 18 0 378    90 90 19 0 161
B1    108 108 0 0 216    234 234 0 0 324    120 120 0 0 120
Cm    144 144 0 144 144 0 0    270 288 0 234 288 0 0    122 140 0 98 140 0 0
C0    108 108 0 0 216    216 180 18 0 414    108 72 19 0 197
C1    108 108 0 0 216    198 198 0 0 396    90 90 0 0 180
Dm    144 0 0 144 0 0 144    270 0 0 234 0 18 270    122 0 0 98 0 0 140
D0    108 108 0 0 216    198 198 18 0 378    90 90 19 0 161
D1    216 0 0 0 432    396 0 0 0 792    180 0 0 0 360
Xm    120 192 0 120 0 0 0    240 348 0 204 0 0 0    114 156 0 90 0 0 0
X0    132 132 24 0 0    258 222 52 0 0    121 85 29 0 0
X1    60 60 0 0 0    138 138 0 0 0    74 74 0 0 0
Ym    192 252 48 192 0 0 0    370 486 88 334 0 0 0    172 230 40 148 0 0 0
Y0    60 60 0 0 0    126 92 0 0 0    66 32 0 0 0
""", """
Am    560 440 96 440 440 0 0    1344 1056 252 1056 1056 0 0    675 594 162 675 594 0 0
A0    336 192 0 0 768    792 432 0 0 1872    432 216 0 0 1080
A1    480 480 0 0 480    1152 1152 0 0 1152    648 648 0 0 648
Bm    662 440 0 542 440 0 560    1542 1056 0 1254 1056 90 1254    756 594 0 756 594 0 756
B0    360 360 72 0 648    864 864 108 0 1620    486 486 0 0 972
B1    480 480 0 0 480    1152 1152 0 0 1152    648 648 0 0 648
Cm    500 560 0 380 560 0 0    1200 1344 0 912 1344 0 0    594 756 0 594 756 0 0
C0    432 288 72 0 792    1044 684 108 0 1980    594 378 0 0 1188
C1    360 360 0 0 720    864 864 360 0 1368    486 486 324 0 648
Dm    500 0 0 380 0 0 560    1200 0 0 912 0 90 1254    594 0 0 594 0 0 756
D0    360 360 72 0 648    864 864 108 0 1620    486 486 0 0 972
D1    720 0 0 0 1440    1548 180 360 0 2736    810 162 324 0 1296
Xm    500 560 0 380 0 0 0    1200 1344 0 912 0 0 0    594 756 0 594 0 0 0
X0    432 288 72 0 0    1044 684 180 0 0    594 378 108 0 0
X1    360 360 0 0 0    864 864 0 0 0    486 486 0 0 0
Ym    698 920 164 578 0 0 0    1680 2208 384 1392 0 0 0    870 1242 204 870 0 0 0
Y0    267 124 0 0 0    661 300 0 0 0    388 174 0 0 0
"""]
sizes = [[432,792,360], [1440,3456,1944]]


def grade(pending,first):
    # First = set of names passed on Monday, not counting One.
    if pending==(6,5,5):
        return 'X'
    if pending==(6,6,5):
        return 'Y'
    far = bool(first & set('78'))
    return ('AB' if pending==(5,5,5) else 'CD')[far]


def weights(row,cols,n):
    v = list(map(int,row))
    assert len(v)==n*len(cols) and min(v)>=0
    for j,w in enumerate(v):
        for x in cols[j%len(cols)]:
            yield j//len(cols), x, w


def expand(text,n,forgot):
    counts = Counter()
    for row in text.strip().splitlines():
        ab,x,*entries = row.split()
        # Repeat for Monday 5 in place of 2 (except for the forgotten
        # question) and 8 in place of 7.
        # Mirror Monday A/E as B/F, exchanging Monday 3 and 6.
        for i,y,w in weights(entries, ['25','36','4','7','8'], n):
            if not w:
                continue
            # Tuesday E is printed with 3 only. Use another copy F
            # with 6 in place of 3. Do both copies for Monday 3 and 6.
            if ab=='CE':
                if y!='6':
                    for name in '36':
                        counts[i,ab,name,y] += w
                        counts[i,'CF',name,'6' if y=='3' else y] += w
                continue
            for name in {'2':'2' if forgot else '25','7':'78'}.get(x,x):
                counts[i,ab,name,y] += w
                if ab[0] in 'AE' or x=='3':
                    alt = ab[0].translate(str.maketrans('AE','BF'))+ab[1]
                    other = '6' if x=='3' else name
                    counts[i,alt,other,y] += w
    return counts


def yes(x,t,forgot=False):
    if forgot:
        return t if x in '36' else 1-t if x=='2' else 0
    return 1 if x in '36' else t if x in '25' else 0


def mul(f,g):
    z = [0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            z[i+j] += x*y
    return z


def verify(which,mass,earnings,side):
    # Divide 18 times the count by (a+b) times the total mass
    # per ordered pair. Subtract 399 and compare by cross multiplication.
    assert all(m>0 for m in mass)
    num,den = bands[which][2:]
    total = mul([1,1],mass)
    extra = [18*x-399*y for x,y in zip(earnings,total)]
    assert mul(extra,den)==mul(total,num), (side,extra,total)
    print(which+1,side,mass,'excess weights', *extra)


def one(which,pairs):
    n = 3 if which==0 else 2
    mass = [Counter() for _ in range(n)]
    piles = [defaultdict(Counter) for _ in range(n+1)]
    for (i,ab,x,y),w in expand(books[which],n,which==3).items():
        a,b = [label[c] for c in ab]
        assert x in a and y in b and (a,b) in pairs
        mass[i][x,y] += w
        for j,t in enumerate(bands[which][:2]):
            r = piles[i+j]
            r[a][x] += w
            r[a,b,1][y] += w*yes(x,t,which==3)
            r[a,b,0][y] += w*(1-yes(x,t,which==3))
    for m in mass:
        assert len(m)==49 and len(set(m.values()))==1
    # Upper bound the biggest pile by taking the biggest coefficient
    # at each place separately, even if the guesses would be different.
    won = [sum(max(v.values()) for v in d.values()) for d in piles]
    verify(which,[m['2','2'] for m in mass],won,'One')


def girl(which,lists):
    req = Counter()
    for row in tickets[which].strip().splitlines():
        key,*entries = row.split()
        cols = list(names) if key[-1]=='m' else ['25','36','4','7','8']
        for i,y,w in weights(entries,cols,3):
            req[key,i,y] += w
    least = {}
    for m,t,pending in lists:
        h = grade(pending,m)
        for i,N in enumerate(sizes[which]):
            assert sum(req[h+'m',i,x] for x in m)<=N
            for reply in '01':
                assert sum(req[h+reply,i,y] for y in t)<=N
        for x,y in product(m,t):
            reward = [0]*4
            for i,j in product(range(3),range(2)):
                p = yes(x,bands[which][j])
                reward[i+j] += (req[h+'m',i,x] + p*req[h+'1',i,y]
                                + (1-p)*req[h+'0',i,y])
            for k,g in enumerate(reward):
                key = k,x,y
                least[key] = min(g,least.get(key,g))
    # A lower bound, even letting One choose different walks for the
    # different coefficients in each single pair of names.
    won = [sum(least[k,x,y] for x,y in product(names,repeat=2)) for k in range(4)]
    verify(which,sizes[which],won,'girl')


if __name__=='__main__':
    pairs = {(a,b):p for a,p in day(start) for b,_ in day(p)}
    assert len(pairs)==43529
    def names_on(path):
        return frozenset(path)-{'1'}
    lists = {(names_on(a),names_on(b),p) for (a,b),p in pairs.items()}
    print(len(pairs),'journeys,',len(lists),'distinct pairs of lists with clocks')
    for m,t,p in lists:
        assert len(m & set('23568'))<=3
        assert len(t & set('23568'))+('8' in t)<=4
    for band in range(4):
        one(band,pairs)
        if band<2:
            girl(band,lists)
