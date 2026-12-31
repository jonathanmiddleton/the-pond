"""Number, please. The Pond. Python 3.10+, standard library, assertions on.
Put the-spare.py and two-pockets.py beside this file. No data needed.
One original bill, then at most one relocation of one lit night.
"""
from collections import Counter, defaultdict
from datetime import date, timedelta
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from pathlib import Path
import runpy

desk = runpy.run_path(str(Path(__file__).with_name('the-spare.py')))
keys = desk['keys']
street = desk['street']
lights = desk['lights']
read = desk['pins'] + desk['blank']
assert len(read) == 28 and keys[:14] == lights
extensions = ['.a', 'Dde', '.D', 'Fbf', 'Aab', 'C', 'Ccd']
week = [
    ((0,0,5,4,3), 'Ga'), ((0,2,6,1,4), 'Bb'), ((2,0,3,4,3), 'eD'),
    ((0,0,6,3,3), 'Bb'), ((0,0,3,6,2), 'Bb'), ((2,0,4,3,3), 'Gc'),
    ((3,0,3,3,3), '--')
]

def columns():
    # Solve with the chosen readings as right hand sides.
    pivots = {}
    def add(row, rhs=None):
        a = {keys.index(k):Fraction(v) for k,v in row.items() if v}
        if rhs is not None:
            a[len(keys)+rhs] = Fraction(-1)
        while a:
            i = min(a)
            assert i < len(keys)
            y = a[i]
            if i not in pivots:
                pivots[i] = {k:v/y for k,v in a.items()}
                return
            for j,v in pivots[i].items():
                a[j] = a.get(j,0) - v*y
                if not a[j]:
                    del a[j]
    for row,order in zip(desk['slips'], desk['orders'], strict=True):
        e = {j:1 for j in row}
        e.update({j:-v for j,v in zip(desk['lights'],order,strict=True)})
        add(e)
    assert len(pivots) == len(keys)-len(read)
    for i,k in enumerate(read):
        add({k:1},i)
    d = len(keys)
    assert len(pivots) == d
    vals = [[Fraction(0)]*len(read) for j in range(d)]
    for i in reversed(range(d)):
        for j,v in pivots[i].items():
            if j >= d:
                vals[i][j-d] -= v
            elif j != i:
                assert j>i
                for k in range(len(read)):
                    vals[i][k] -= v*vals[j][k]
    # Scale the whole matrix once. All entries have denominator dividing nine.
    assert all((9*x).denominator==1 for row in vals for x in row)
    return {k:tuple(int(9*v) for v in row) for k,row in zip(keys,vals,strict=True)}


def vector(u, v):
    # Moving u's light to v. A dot is a lamp.
    effect = {}
    for k in keys:
        if k in lights:
            effect[k] = int(k == '.'+v) - int(k == '.'+u)
        elif len(k) == 3:
            effect[k] = int(v in k) - int(u in k)
        elif len(k) == 2:
            effect[k] = int(u in k) - int(v in k)
        else:
            effect[k] = 0
    for row, order in zip(desk['slips'], desk['orders'], strict=True):
        assert sum(effect[k] for k in row) == order[street.index(v)] - order[street.index(u)]
    return tuple(effect[k] for k in keys)


def visitors():
    moves = {'--':(0,)*len(keys)}
    for u,v in permutations(street,2):
        step = vector(u,v)
        # These places are empty for every original.
        if all(step[keys.index(k)] >= 0 for k in desk['blank']):
            moves[u+v] = step
    log = defaultdict(list)
    for w,n,paper in desk['rows']():
        for m,delta in moves.items():
            b = tuple(paper[k]+z for k,z in zip(keys,delta))
            if min(b) >= 0:
                assert sum(b[:14]) == n and sum(b) == 28*n
                log[b].append((w,m))
    return log


def check_bills(log):
    # A part of b must be bounded by b at every reading. Use just
    # the 28 chosen readings to generate candidates for such a part.
    basis = columns()
    groups = defaultdict(list)
    for b in log:
        on = tuple(j for j,k in enumerate(read) if j<5 or b[keys.index(k)])
        groups[on].append(b)

    def check_group(on, group):
        rows = [tuple(basis[k][j] for j in on) for k in keys]
        pivot = next(r for r in rows if r[0]%3)

        @cache
        def legal(t):
            if not any(t) or sum(x*y for x,y in zip(pivot,t))%9:
                return False
            for row in rows:
                z = sum(x*y for x,y in zip(row,t))
                if z<0 or z%9:
                    return False
            return True

        def divides(t):
            for u in product(*(range(x+1) for x in t)):
                if legal(u) and legal(tuple(x-y for x,y in zip(t,u))):
                    return True
            return False

        for b in group:
            t = tuple(b[keys.index(read[j])] for j in on)
            assert tuple(sum(x*y for x,y in zip(row,t)) for row in rows) == tuple(9*x for x in b)
            yield b, not divides(t)
        legal.cache_clear()

    return dict(pair for j,group in groups.items() for pair in check_group(j,group))


def audit(log, single):
    observed = Counter()
    answers = {}
    cast = [None]*7
    cold = set()
    six = set()
    other = set()
    for b, visits in log.items():
        n = sum(b[:14])
        get = dict(zip(keys,b)).__getitem__
        assert get('b')-get('E') == get('e')-get('F') == get('g')-get('F') == 1
        # Two instructions, each with at most three looks if it
        # has the right colour of calendar to go on.
        ordinary = not (get('Aab') or get('.D') or get('Ccd'))
        assert ordinary == any(m=='--' for w,m in visits)
        if get('Aab'):
            if not get('C') and get('Fbf'):
                (cold if single[b] else six).add(n)
            if not get('Eaf') and not get('Dde'):
                (cold if single[b] else other).add(n)
            assert single[b] == (not get('C') and not get('Eaf') and not get('Dde'))
            assert single[b] == bool(get('Fbf') and not get('C') and get('.c'))
        else:
            assert single[b] == ordinary
        flags = tuple(bool(w) for w in b)
        assert answers.setdefault((n,flags),single[b]) == single[b]
        for w,m in visits:
            observed[m,single[b]] += 1
            if (w,m) in week:
                j = week.index((w,m))
                assert n == j+39
                cast[j] = flags
    assert len(log)==6889 and sum(single.values())==1054
    assert sum(observed.values()) == 8254+1047
    assert cold == set(range(33,52,3))
    assert six == set(range(28,44,3))
    assert other == set(range(40,62,3)) | set(range(47,72,3))
    assert date(2027,1,1)+timedelta(days=44) == date(2027,2,14)
    assert date(2027,2,8).weekday()==0
    for m in sorted({m for m,y in observed}):
        print(m,'single',observed[m,True],'divides',observed[m,False])
    assert all(cast)
    board = [''.join('+' if b[i] else '-' for b in cast) for i in range(len(keys))]
    useful = [board[keys.index(x)] for x in extensions]
    assert useful == ['+------','-+-----','--+----','-+-++--','++-++--','--+-+++','-----+-']
    for s in board:
        assert len(set(s))==1 or s in useful or s.translate(str.maketrans('+-','-+')) in useful
    assert [answers[i+39,b] for i,b in enumerate(cast)] == [0,0,0,1,0,0,1]
    print('Seven extensions', useful)
    return answers, cast, cold, six, other

def questions(answers, cast, cold, six, other):
    # Two records with the same yes/no answers even without the date
    # always agree about whether their bills can be divided.
    person = {}
    for (n,b),answer in answers.items():
        assert person.setdefault(b,answer)==answer
    where = {b: 1<<j for j,b in enumerate(person)}
    all_rows = sum(where.values())
    one = sum(where[b] for b in person if person[b])
    by_day = defaultdict(int)
    for n,b in answers:
        by_day[n] |= where[b]
    columns = {sum(where[b] for b in person if b[i]) for i in range(len(keys))}
    columns -= {0,all_rows}
    assert len(columns)==18 and len(person)==354

    @cache
    def can(rows,k):
        if not (rows&one and rows&~one):
            return True
        if not k:
            return False
        for column in columns:
            a = rows & column
            if a and a!=rows and can(a,k-1) and can(rows^a,k-1):
                return True
        return False

    def depth(rows):
        return next(k for k in range(5) if can(rows,k))

    # A fixed list must see a difference in every oppositely labelled pair.
    cols = list(columns)
    card = {b:sum(1<<i for i,m in enumerate(cols) if m & where[b]) for b in person}
    gaps = {card[b]^card[c] for b in person if person[b] for c in person if not person[c]}
    def works(pick):
        field = sum(1<<i for i in pick)
        return all(field&g for g in gaps)
    assert not any(works(p) for p in combinations(range(len(cols)),5))
    assert any(works(p) for p in combinations(range(len(cols)),6))

    def combine(days):
        rows = 0
        for n in days:
            rows |= by_day[n]
        return rows

    days = set(range(28,91))
    assert set(by_day)==days
    assert depth(all_rows)==depth(sum(where[b] for b in cast))==4
    assert {depth(one_day) for one_day in by_day.values()}=={3}
    weekdays = [depth(combine(n for n in days if (n-4)%7==i)) for i in range(7)]
    assert weekdays == [3,4,4,4,4,4,4]
    print('Questions on a fixed list, six. In turn, four. By weekday', weekdays)

    # The following pairs must have opposite colours. Together they
    # force the seven cold dates to agree, opposite to both 40 and 43.
    for j in cold:
        for m in [40,43]:
            if (j,m) not in {(33,43),(51,40)}:
                assert depth(combine([j,m]))==4
    # Once those colours are set, these trios rule out taking any
    # member of six AND any member of other on the cold side.
    for i in six-{40,43}:
        for j in other-{40,43}:
            assert depth(combine([i,j,36]))==4
    assert six & other == {40,43}
    assert not (six | other) & cold
    # Sufficiency, even with all optional dates.
    for absent in [six,other,cold]:
        assert depth(combine(days-absent))==3
    # If the six are marked, Monday is the one weekday with no dot.
    assert sorted((n-4)%7 for n in six)==list(range(1,7))
    print('All the calendars checked by the pairs, the trios and the three instructions.')
    for a in [six, cold, other]:
        print(*sorted(a))

if __name__=='__main__':
    log = visitors()
    single = check_bills(log)
    questions(*audit(log,single))
