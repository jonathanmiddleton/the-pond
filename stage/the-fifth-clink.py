"""The fifth clink. A check for Little pip and Fold, by Reed.

Run with Python 3.10 or later, assertions on. Uses rational arithmetic.
Prices for one morning with the count held back from the question,
or from the pair. The following seven mornings have no extra condition.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import permutations, product
from math import lcm

LETTERS = (1, 2, 4)
LIMIT = 32


def receipt(rows):
    """rows[d] has the three numbers of stops on difference d."""
    cells = Counter()
    for q, bit in enumerate(LETTERS):
        col = [rows[d][q] for d in range(1, 8)]
        assert all(x >= 0 and (x == 0 or (i & bit))
                   for i, x in enumerate(col, 1))
        assert 7 * max(col) == 3 * sum(col) == 7 * rows[bit][q]
        cells.update(x for x in col if x)
    return cells


def later(h, n):
    """Fold's plan on a whole table. Use it also on fifteen at eight."""
    assert n % 3 == 0
    # Entries in the order I N ? IN N? ?I IN?
    r = [(n,0,0), (0,n,0), (0,0,n), (n//3,)*3]
    if n == 15 and 5 <= h <= 8:
        r = [(10,5,0), (0,15,0), (0,0,15), (10,0,5)]
    if n == 15 and h in (3,4):
        r = [(9,6,0), (0,12,3), (0,0,15), (11,2,2)]
    if n == 12 and h == 3:
        r = [(6,6,0), (0,9,3), (0,0,12), (10,1,1)]
    rows = dict(zip((1,2,4,3,6,5,7), [(n,0,0), (0,n,0), (0,0,n)] + r))
    assert all(sum(row) == n for row in rows.values())
    return receipt(rows)


@cache
def bill(h, n):
    """Expected bill, added over n tickets. Includes this morning."""
    if not n or not h:
        return F(0)
    if n <= 2:
        return n * (F(8,3) - (n-1) + bill(h, 3)/3)
    if n == 5 and h >= 3:
        return 5 + bill(h, 10)/2
    if n % 3:
        assert n in (4,5,10,11)
        return bill(h, n-n%3) + bill(h, n%3)
    cells = later(h,n)
    return sum(times*bill(h-1,j) for j,times in cells.items())/7


def put(a,b,c,h,p):
    """Sunday from one badge. AB empties. CH grows. P gets the nine at eight."""
    l = 7-c-h
    other = c+h-p
    book = {d: [[0,0,0] for _ in range(3)] for d in range(1,8)}

    def issue(d, tick, stops):
        for q,x in stops.items():
            book[d][tick][LETTERS.index(q)] = x

    for t in range(3):
        for q in LETTERS:
            issue(q, t, {q:15})
    issue(a+b, 0, {a:11,b:5})
    issue(b+c, 0, {b:15})
    issue(c+a, 0, {c:15})
    issue(7, 0, {a:9,c:5})
    issue(c+h, 1, {p:9,other:5})
    issue(c+l, 1, {l:15})
    issue(7, 1, {p:11,other:15,l:5})
    issue(c+h, 2, {h:15,c:15})
    issue(c+l, 2, {c:5,l:10})
    issue(7, 2, {h:5,l:10})
    # Each entry is the same on both sides of the door if this
    # particular table is used throughout. Check the four-toss cycle.
    live = [1]*7
    profits = []
    for t in range(3):
        table = {d:book[d][t] for d in book}
        rows = [sum(table[d]) for d in range(1,8)]
        votes = receipt(table)
        assert [sum(col) for col in zip(*table.values())] == [35]*3
        left = [16*r-x for r,x in zip(live,rows)]
        assert min(left) >= 0 and sum(left) == 7
        if t == 2:
            assert live == left
        live = left
        profits.append(sum(times*bill(7,j) for j,times in votes.items()))
    assert profits == [bill(8,15)*7-2]*2 + [bill(8,15)*7]
    return tuple(tuple(tuple(r) for r in book[d]) for d in range(1,8))


UNIFORM = F(64,15) + bill(8,15)/15
SURPRISE = UNIFORM - F(2,7)*(F(1,16)+F(1,256))
FOLD = F(8273471359, 1581202560)


def columns(m):
    for k in range(m//3+1):
        for x,y in product(range(3*k+1),repeat=2):
            z = 4*k-x-y
            if 0 <= z <= 3*k:
                yield 3*k,x,y,z


def baseline(h, b):
    """One column alone. A short way of filling the proposed list.

    The proposed stops are only for computing numbers. Check the
    resulting list against every possible stop, including zero.
    """
    price = [min(F(3,7)*sum(b[x] for x in col) for col in columns(3*k)
                 if col[0] == 3*k) for k in range(LIMIT//3+1)]

    def use(m):
        k = m//3
        if ((m == 5 and h >= 3) or (m == 8 and h >= 6)
                or (m == 17 and h >= 7) or (m in (4,7,14) and h == 8)):
            return 0
        if (m == 14 and h >= 4) or (m == 32 and h >= 3):
            return k-1
        return k

    def proposed(m):
        v,weight = F(0),F(1)
        record = {}
        while 0 < m <= LIMIT:
            if m in record:
                old,w = record[m]
                return old + (v-old)/(1-weight/w)
            record[m] = v,weight
            k = use(m)
            r = m-3*k
            v += weight * (price[k]+r)
            weight /= 2
            m = 2*r
        return v

    v = [proposed(j) for j in range(LIMIT+1)] + [F(0)]*LIMIT
    for m in range(LIMIT+1):
        assert v[m] >= 0
        for k in range(m//3+1):
            r = m-3*k
            assert v[m] <= price[k]+r+v[2*r]/2
    return v


# A shape specifies the live counts on the three pairs in order of
# their missing letters, then the triple. Multiply by m, the live
# count on any of the singles. Permute the three letters as needed.
whole = (1,1,1,1)
second = (0,1,1,2)
third = (0,1,2,1)
blind = (1,1,2,0)
asks = {whole:SURPRISE, second:UNIFORM-F(1,56),
        third:UNIFORM, blind:UNIFORM-F(1,56)}
silent = {whole:UNIFORM}


def extra(m, four, rates, v):
    """Price above the baseline. Units of one column of three."""
    if m not in (1,2,4,8,16):
        return F(0)
    for shape,rate in rates.items():
        if tuple(m*i for i in shape) == four and (m != 1 or shape == whole):
            x = m * (rate - (m.bit_length()-1)) - v[m]
            assert x >= 0
            return x
    return F(0)


def assign(m, b, v):
    """Fill the three columns independently before testing row sizes.

    Each column uses two pair rows and the triple besides its single.
    The two pair rows are ordered by their missing letters.
    """
    result = []
    for s,x,y,z in columns(m):
        r = m-s
        d = F(3,7) * (b[s]+b[x]+b[y]+b[z]) + r + v[r*2]/2 - v[m]
        assert d >= 0
        result.append((d,s,x,y,z))
    return sorted(result)


def mark(m, shape, gaps, rise, v, rule):
    """Check a price on the full position, including any rise.
    None means no restriction beyond the original game.
    Return all tight actions for the Sunday with the question protected.
    """
    available = tuple(m*x for x in shape)
    u,t,w,total = available
    threshold = 3*rise
    ties = []
    for a in gaps:
        if a[0] > threshold:
            break
        if a[2] > t or a[3] > w or a[4] > total:
            continue
        for d in gaps:
            if a[0]+d[0] > threshold:
                break
            if rule and a[1] != d[1]:
                continue
            if d[2] > u or a[3]+d[3] > w or a[4]+d[4] > total:
                continue
            for c in gaps:
                fee = a[0]+d[0]+c[0]
                if fee > threshold:
                    break
                if rule and a[1] != c[1]:
                    continue
                used = (d[2]+c[2],a[2]+c[3],a[3]+d[3],a[4]+d[4]+c[4])
                remains = [r-s for r,s in zip(available,used)]
                if min(remains) < 0:
                    continue
                if rule:
                    r = m-a[1]
                    if rule == silent and remains != [r]*4:
                        continue
                    # Necessary even if there is no limit on the tosses.
                    if sum(sorted(remains)[:2])*3 < r or max(remains[:3]) > 2*r or remains[3] > 3*r:
                        continue
                    new = (*sorted(2*x for x in remains[:3]),2*remains[3])
                    fee += F(3,2)*extra(2*r,new,rule,v)
                assert fee >= threshold
                if rule == asks and fee == threshold:
                    ties.append(((2*r,new), (a[1:],d[1:],c[1:])))
    return ties


def lower():
    b = [F(0)]*(LIMIT+1)
    for h in range(1,8):
        v = baseline(h,b)
        fresh = v[:LIMIT+1]
        # These stronger prices apply at the beginning of this
        # morning. Inside it we use only the single-column prices.
        for m in ((12,15) if h == 3 else (15,) if h > 3 else ()):
            rise = bill(h,m)-v[m]
            assert rise > 0
            mark(m,whole,assign(m,b,v),rise,v,None)
            fresh[m] += rise
        assert fresh[1] == F(48+8*h,21)
        b = fresh

    v = baseline(8,b)
    ties = {}
    for m in (1,2,4,8,16):
        gaps = assign(m,b,v)
        for rule in (asks,silent):
            for shape in rule:
                if m == 1 and shape != whole:
                    continue
                cells = tuple(m*i for i in shape)
                rise = extra(m,cells,rule,v)
                good = mark(m,shape,gaps,rise,v,rule)
                if rule == asks:
                    ties[m,cells] = good
    return ties


def tie_check(ties, books):
    """Only equality all the way down can attain the Sunday price."""
    assert len(ties) == 17
    for (m,rows),acts in ties.items():
        if m < 16:
            doubled = tuple(x*2 for x in rows)
            assert acts == [((m*2,doubled),((0,0,0,0),)*3)]
    # Before counts 4, 8, 12: normalise by the live count on each
    # single and put pairs in increasing order of their live counts.
    def full(shape):
        return 16,tuple(16*x for x in shape)
    def half(shape):
        return 2,tuple(2*x for x in shape)
    assert not ties[full(blind)]
    assert Counter(t for t,act in ties[full(whole)]) == {half(blind):6, half(second):6}
    assert [t for t,act in ties[full(second)]] == [half(third)]*4
    assert [t for t,act in ties[full(third)]] == [half(third)]
    real = [set() for _ in range(3)]
    for book in books:
        left = [0]+[1]*7
        for tick,shape in enumerate((whole,second,third)):
            order = sorted(LETTERS,key=lambda q:left[7-q])
            assert tuple(left[7-q] for q in order)+(left[7],) == shape
            def at(d,q):
                return book[d-1][tick][LETTERS.index(q)]
            row = tuple((at(q,q),*(at(7-p,q) for p in order if p!=q),at(7,q)) for q in order)
            real[tick].add(row)
            left = [0]+[16*left[d]-sum(book[d-1][tick]) for d in range(1,8)]
    for tick,shape in enumerate((whole,second,third)):
        assert real[tick] == {act for t,act in ties[full(shape)] if t!=half(blind)}
    assert len(books) == 6*4*1 == len(set(books))
    print('Ways with one badge, keeping ties with a future',*[len(s) for s in real])


def join(books):
    """Choose a table for each of the eight badges in each seat.
    For a particular deal the two tables must agree at every count.
    On a difference of 7 the entry already identifies the table.
    """
    assert len({book[6] for book in books}) == len(books)
    # Thus right badge 7-y uses left y's table. The difference when
    # left x meets right 7-y is 7 XOR x XOR y. Skip a repeated badge.
    def complete(prefix):
        x = len(prefix)
        if x == 8:
            yield prefix
            return
        for i in range(len(books)):
            good = True
            for y,j in enumerate(prefix):
                d = 7 ^ x ^ y
                if d and books[i][d-1] != books[j][d-1]:
                    good = False
                    break
            if good:
                yield from complete(prefix+(i,))

    pages = fixed = several = 0
    for page in complete(()):
        pages += 1
        fixed += page == page[::-1]
        missing = set()
        for i in page:
            a = [16-sum(row[0]) for row in books[i]]
            assert a[6] == 2 and sorted(a) == [0,1,1,1,1,1,2]
            missing.add(a.index(0)+1)
        assert len(missing) <= 2
        several += len(missing) == 2
    assert (pages,fixed,several) == (576,48,192)
    print('Pages',pages,'unchanged on swapping seats',fixed,'two missing differences in use',several)


if __name__ == '__main__':
    assert __debug__
    pages = [put(a,b,c,h,p) for a,b,c in permutations(LETTERS) for h in (a,b) for p in (c,h)]
    tie_check(lower(),pages)
    join(pages)
    print('Same count law on every pair',UNIFORM)
    print('Question a surprise',SURPRISE)
    print('Extra over Fold',SURPRISE-FOLD)
