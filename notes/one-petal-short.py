"""One petal short. Python 3.10+, no packages. Leave assertions on.
One's six bags, then the girl's two guesses. See one-petal-short.md.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product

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


# Read a line as both walk codes, Monday names, then counts for
# EACH Tuesday name in 25, 36, 48, 7. Unlisted counts vanish.
# In V and VI include the mirror copies of A and E lines.
bags = """
I
BD 2     0  0  6  2
BD 5     3  0  3  2
BD 6     6  0  0  2
CC 3478  0  3  3  1
CC 6     0  6  6  4
CD 3478  3  0  3  3
DG 2478  3  3  0  2
DH 5     0  3  3  2
EG 235   3  3  0  2

II
BD 256   3  0  3  2
CC 378   0  3  3  1
CC 4     0  0  6  3
CC 6     0  6  0  3
CD 378   3  0  3  3
CD 4     0  0  0  2
CD 6     3  0  3  1
DG 2     1  1  0  1
DG 4     3  3  0  0
DG 5     2  2  0  1
DG 78    3  3  0  2
DH 2     0  2  2  1
DH 5     0  1  1  1
EG 2     2  2  0  1
EG 3     3  3  0  2
EG 4     3  3  0  1
EG 5     1  1  0  0
EH 2     0  1  1  1
EH 5     0  2  2  2

III
CC 367   0  3  3  3
CD 367   3  0  3  1
CD 48    6  0  6  4
DG 25    6  0  0  2
DG 48    0  6  0  2
DG 7     3  3  0  2
EG 3     3  3  0  2
EH 25    0  3  3  2
FG 6     3  3  0  2
FH 25    0  3  3  2

IV
CC 3     0  4  0  2
CC 4     0  2  2  1
CC 7     0  0  4  2
CD 3     1  0  1  0
CD 4     1  0  1  1
CD 6     6  0  0  2
CD 7     0  0  0  1
CD 8     0  0  6  2
QC 6     0  3  3  2
QD 23    3  0  3  2
SC 3     0  2  2  0
SC 4     0  1  1  1
SC 6     0  3  3  2
SC 7     0  0  0  2
SD 3     2  0  0  2
SD 4     2  0  2  1
SD 5     3  0  3  2
SD 7     0  0  2  0
DG 25    3  3  0  1
DG 4     3  3  0  2
DG 7     6  6  0  1
DG 8     6  6  0  4
DH 25    0  3  3  3

V
AC 5     0  4  4  0
AD 2    15  0 15  0
AD 3    22  0  5  6
AD 5     2  0 19  2
CC 36    0 40 40 36
CC 478   0 26 26 12
CD 36   18  0 15 18
CD 478  32  0 34 32
DG 2    28 28  0 28
DG 478  28 30  0 12
DG 5    16 10  0 54
DH 478   0  4  0  4
DH 5     0  2 14  2
EG 2     1  1  0  1
EG 35   20 20  0  0
EH 2     0 15 15 15

VI
AC 3     0  4  4  4
AC 5     0  1  1  0
AD 2     5  0  5  0
AD 5     4  0  4  0
CC 36    0 26 26 26
CC 478   0 15 15 13
CD 36   30  0 30 30
CD 478  44  0 44 31
DG 2    22 16  0  7
DG 478  16 24  0  4
DG 5    18  0  0  4
DH 2     0  2 20 13
DH 478   0 21  1 12
DH 5     0  0 42 16
EG 2    14  7  0  7
EG 3    30 30  0  0
EG 5    17 24  0 17
EH 2     0 14 15 13
EH 5     0  5  4  3
"""


def open_bag(block):
    k, *rows = block.splitlines()
    slips = Counter()
    for row in rows:
        ab, xs, *figures = row.split()
        assert len(figures) == 4
        for ys, p in zip(['25', '36', '48', '7'], map(int, figures)):
            if not p:
                continue
            for x, y in product(xs, ys):
                slips[ab, x, y] += p
                if k.startswith('V') and ab[0] in 'AE':
                    alt = {'A':'B', 'E':'F'}[ab[0]] + ab[1]
                    slips[alt, x.translate(str.maketrans('36','63')), y] += p
    return k, slips


def cover(slips, xy):
    count = Counter()
    for ((a,b),x,y), n in slips.items():
        a, b = label[a], label[b]
        assert x in a and y in b and (a,b) in xy and n>0
        count[x,y] += n
    lots = count['2','2']
    assert count == Counter({k:lots for k in product(names, repeat=2)})
    return lots


def price(slips, lots, partition):
    block = {x:k for k in partition.split() for x in k}
    assert ''.join(sorted(partition.replace(' ',''))) == names
    front, back = defaultdict(Counter), defaultdict(Counter)
    for (ab,x,y), n in slips.items():
        front[ab[0]][x] += n
        back[ab,block[x]][y] += n
    m,t = [sum(max(v.values()) for v in bank.values()) for bank in (front,back)]
    return m, t, Fraction(18*(m+t),lots)


def exchanges(slips, swap25, swap36, swap78):
    def change(c, switch, i, j):
        return {i:j,j:i}.get(c,c) if switch else c
    out = Counter()
    for ((a,b),x,y), p in slips.items():
        x = change(x,swap25,'2','5')
        x = change(x,swap36,'3','6')
        x = change(x,swap78,'7','8')
        a = change(change(a,swap36,'A','B'),swap36,'E','F')
        out[a+b,x,y] += p
    return out


def check_bags(xy):
    codes = dict(open_bag(r) for r in bags.strip().split('\n\n'))
    wanted = dict(I='26 3 4 5 7 8', II='2 3 46 5 7 8', III='28 3 45 6 7',
                  IV='2 37 4 5 68', V='2 345678', VI='36 24578')
    good = set()
    for k, slip in codes.items():
        n = 60 if k.startswith('V') else 6
        assert cover(slip,xy) == n
        m,t,z = price(slip,n,wanted[k])
        assert (m,t,z) == (70*(n//6),63*(n//6),399)
        print(k,n,m,t,z)
        if k.startswith('V'):
            other = 'VI' if k=='V' else 'V'
            assert price(slip,n,wanted[other]) == (700,670,411)
            continue
        for switches in product([0,1],repeat=3):
            if k!='I' and any(switches[:2]):continue
            if k!='III' and switches[2]:continue
            perm = exchanges(slip,*switches)
            assert cover(perm,xy)==6
            for u in range(4):
                for s in combinations(names,u):
                    x = ''.join(s)
                    q = x+' '+''.join(c for c in names if c not in s)
                    if price(perm,6,q)[-1]==399:
                        good.add(x)
    assert len(good)==64
    print('All 64 fixed questions, including silence, at most 399.')


def check_girl(xy):
    value = {}
    basic = dict(zip(names, (9,9,0,9,9,0,18)))
    first = dict(zip(names, (12,12,0,12,12,0,12)))
    second = dict(zip(names, (12,6,3,12,6,0,21)))
    for (a,b), pending in xy.items():
        m, t = set(a)-{'1'}, set(b)-{'1'}
        assert len(m & set('23568')) <= 3
        assert sum(basic[y] for y in t) <= 36
        if pending[1]==5:
            front = dict(zip(names, (14,11,0,11,11,0,14)))
            test, new = '36', first
        else:
            front = dict(zip(names, (11,14,0,11,14,0,14)))
            test, new = '2', second
            if pending==(6,6,5):
                front['2'] += 3
                test, new = '', basic
        assert sum(front[x] for x in m) <= 36
        assert sum(new[y] for y in t) <= 36
        # The two backs together occupy at most 42 slots, so they can
        # share at least 30 when laid out as 36 guesses each.
        assert sum(max(basic[y],new[y]) for y in t) <= 42
        for x,y in product(m,t):
            score = front[x]+(new if x in test else basic)[y]
            value[x,y] = min(value.get((x,y),72),score)
    assert len(value)==49 and sum(value.values())==802
    for x in names:
        print(x,' ',*[value[x,y] for y in names])
    print('Silent',18*(7*Fraction(5,3)+7*Fraction(6,4)))
    print('Private',sum(value.values())//2)


if __name__=='__main__':
    pairs = {(a,b):p for a,p in day(start) for b,q in day(p)}
    assert len(pairs) == 43529
    check_bags(pairs)
    check_girl(pairs)
