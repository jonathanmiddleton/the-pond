"""The laundry book. Run with Python 3.10 or later, no downloads.

See What I asked the boy for the sources and the rules of the game.
The four tests are a modern reconstruction. All charges below are
coefficients of 10^-10 in the historical electrostatic units.
"""
from collections import Counter
from itertools import combinations
from math import sqrt
from statistics import NormalDist

SQUARES = range(1, 26)
# Millikan, PNAS 3 (April 1917), p. 235. Horizontal coordinate 1/(pa)
# times 100, ordinate (e1^(2/3) times 10^8) times 1000.
X = (5745, 5750, 6300, 8670, 9060, 10130, 10240, 10630, 10970, 10730,
     15060, 16010, 15560, 20640, 20070, 22780, 26240, 28140, 32140,
     34540, 35910, 37150, 38060, 38850, 43830)
Y = (63210, 63204, 63540, 64270, 64630, 65020, 65070, 65130, 65190,
     65210, 66700, 67120, 67140, 68900, 68970, 69880, 70850, 71600,
     73340, 74270, 74540, 75000, 75620, 75920, 77740)
POINTS = [(x, y, x*x, x*y, y*y) for x,y in zip(X,Y)]
TOTAL = list(map(sum,zip(*POINTS)))
Z = NormalDist().inv_cdf(.75)
# Smithsonian Physical Tables, 8th rev. ed., table 40, p. 89.
WANTED = (61.121, .123, .038, 4.7733)
HALF = (.0005, .0005, .0005, .00005)


def fit(blue):
    """Ordinary unweighted regression with a fitted intercept and slope."""
    gone = zip(*(POINTS[d-1] for d in blue))
    x,y,xx,xy,yy = (t-sum(g) for t,g in zip(TOTAL,gone))
    n = 18
    u,v,w = n*xx-x*x, n*xy-x*y, n*yy-y*y
    intercept = (y*u-x*v)/(1000*n*u)
    scatter = sqrt((u*w-v*v)/(n*(n-2)*u))/1000
    probable = Z * scatter * sqrt(xx/u)
    # Viscosity correction from 1913 to 1917 before taking the power.
    charge = (intercept * 18227/18240)**1.5 / 100
    return intercept, scatter, probable, charge


def line():
    close, wider = [], []
    match = [0,0,0,0]
    fifth = rounded = 0
    for blue in combinations(SQUARES,7):
        values = fit(blue)
        ratios = [abs(a-b)/e for a,b,e in zip(values,WANTED,HALF)]
        for j,t in enumerate(ratios):
            if t > 1: break
            match[j] += 1
        if max(ratios) <= 2: wider.append(blue)
        if max(ratios) <= 1:
            close.append(blue)
            a,s,p,e = values
            fifth += round(1.5*e*p/a,4) == .0045
            rounded += round(1.5*round(e,4)*round(p,3)/round(a,3),4) == .0045
    print('Left after each test:', match)
    print('Adding uncertainty in the charge, full precision and rounded:', fifth, rounded)
    print('Wider windows:',len(wider),'with 4,21,24 plain:',sum({4,21,24}<=set(b) for b in wider))
    return close


def beside(book):
    """A group of squares identifies a blanket if its reply occurs only once."""
    need = set(book)
    for k in range(1, 5):
        before = len(need)
        for ask in combinations(SQUARES,k):
            replies = {}
            for b in book:
                reply = tuple(q in b for q in ask)
                replies[reply] = b if reply not in replies else None
            alone = set(replies.values()) - {None}
            if book[46] in alone:
                if k<=3: print('For the boy:', ask)
            need -= alone
        print('Needing exactly',k,':',before-len(need))
    assert not need


# Line, question, next line or blanket on Star, likewise on Blue.
# This is the actual directory on the fourth page.
PHONE = """A1 4 A2 A3
A2 24 A4 A5
A3 21 A6 A7
A4 9 A8 A9
A5 22 A10 A11
A6 13 A12 A13
A7 24 A14 47
A8 1 A15 A16
A9 16 A17 A18
A10 13 A19 A20
A11 9 A21 B1
A12 7 B2 B3
A13 23 B4 B5
A14 6 B6 B7
A15 8 B8 B9
A16 10 B10 B11
A17 2 B12 B13
A18 18 B14 B15
A19 2 B16 B17
A20 2 B18 B19
A21 1 B20 B21
B1 20 C1 C2
B2 3 53 41
B3 9 50 49
B4 6 51 45
B5 5 54 44
B6 1 52 2
B7 8 48 46
B8 5 C3 22
B9 2 43 C4
B10 3 C5 1
B11 7 16 C6
B12 1 C7 9
B13 6 31 C8
B14 1 C9 14
B15 8 C10 15
B16 8 C11 C12
B17 3 C13 21
B18 1 C14 C15
B19 5 C16 23
B20 8 C17 C18
B21 6 C19 7
C1 1 C20 17
C2 1 C21 20
C3 10 28 27
C4 7 36 30
C5 5 6 3
C6 14 11 10
C7 7 61 60
C8 14 26 25
C9 2 59 37
C10 14 19 18
C11 1 42 5
C12 5 57 55
C13 5 32 24
C14 5 58 56
C15 5 8 4
C16 7 40 33
C17 6 39 29
C18 14 35 34
C19 11 13 12
C20 8 63 62
C21 2 64 38"""


def telephone(book):
    directory={r:(int(d),yes,no) for r,d,yes,no in
               (s.split() for s in PHONE.splitlines())}
    print('Least possible worst first remainder:',
          min(max(sum(q in b for b in book),sum(q not in b for b in book))
              for q in SQUARES))
    costs = Counter()
    for i,b in enumerate(book, 1):
        row, path = 'A1', []
        while row in directory:
            d, star, plain = directory[row]
            assert d in SQUARES and d not in path
            path.append(d)
            row = plain if d in b else star
        assert int(row) == i and len(path)<=7
        if i==47: assert path==[4,21,24]
        costs[len(path)] += 1
    print('Calls by length:',sorted(costs.items()))


def post(book):
    """Try all envelopes of size nine and ten. A shorter successful one
    would still work padded with arbitrary extra questions up to nine.
    """
    def mask(places):
        return sum(1<<(q-1) for q in places)
    words = list(map(mask,book))
    pairs = {a^b for a,b in combinations(words,2) if (a^b).bit_count()==2}
    print('Pairs of places:',len(pairs))
    for n in (9,10):
        passed = 0
        wins = []
        for group in combinations(SQUARES,n):
            keep = mask(group)
            if any(keep & p == 0 for p in pairs):
                continue
            passed += 1
            if len({keep & w for w in words})==len(book):
                wins.append(group)
        print(n,'questions,',passed,'pass pairs,',len(wins),'work')
        if n==10:
            assert (2,16,17,18,19,20,22,23,24,25) in wins
            assert all(not {4,21,24}<=set(g) for g in wins)
        else: assert not wins


if __name__ == '__main__':
    blankets=line()
    assert len(blankets)==64 and blankets[46]==(4,6,8,18,20,21,24)
    for index,item in enumerate(blankets,1):
        print(str(index).rjust(2), 'plain blue at',*item)
    beside(blankets)
    telephone(blankets)
    post(blankets)
