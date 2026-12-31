"""Make it out to her. Reed, The Pond. Python 3.10+, assertions on.
Keep the-spare.py and two-pockets.py beside this file. No inputs.
Count unordered partitions into indivisible bills, using the actual slips.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import runpy

desk = runpy.run_path(str(Path(__file__).with_name('the-spare.py')))
keys = desk['keys']
marks = ['Bbc','Ccd','Ccf']
read = desk['pins'] + marks
locked = set(desk['blank']) - set(marks)
assert len(locked) == 20 and len(read) == 8

def columns():
    # Solve with the eight chosen readings as right hand sides.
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
    for j in sorted(locked):
        add({j:1})
    assert len(pivots) == 111
    for i,k in enumerate(read):
        add({k:1},i)
    d = len(keys)
    assert len(pivots) == d
    vals = [[Fraction(0)]*8 for j in range(d)]
    for i in reversed(range(d)):
        for j,v in pivots[i].items():
            if j >= d:
                vals[i][j-d] -= v
            elif j != i:
                assert j>i
                for k in range(8):
                    vals[i][k] -= v*vals[j][k]
    # Scale the whole matrix once. All entries have denominator dividing nine.
    assert all((9*x).denominator==1 for row in vals for x in row)
    return {k:tuple(int(9*v) for v in row) for k,row in zip(keys,vals,strict=True)}

def white():
    for w in range(10):
        for p in range(w+1):
            for q in range(w+1-p):
                for r in range(w+1-p-q):
                    yield p,q,r,w-p-q-r

def size(t):
    p,q,r,a,h,b,d,f=t
    return 10*(p+q)+9*r+6*a-10*h+11*b-8*d-3*f

def all_parts():
    coeff = columns()
    assert tuple(x-y for x,y in zip(coeff['b'],coeff['E'])) == (1,1,1,1,0,0,4,-4)
    assert tuple(map(sum, zip(*(coeff[j] for j in desk['lights'])))) == (90,90,81,54,-90,99,-72,-27)
    pool = {}
    for p,q,r,a in white():
        for h,b,d,f in product(range(5), range(2), range(2), range(2)):
            t = p,q,r,a,h,b,d,f
            if not any(t) or (p+q+r+a+4*d-4*f)%9:
                continue
            result = {}
            for k,row in coeff.items():
                z = sum(x*y for x,y in zip(t,row))
                if z < 0 or z%9:
                    break
                result[k] = z//9
            else:
                assert size(t)>0
                assert tuple(result[k] for k in read) == t
                pool[t] = result
    return pool

def partitions():
    pool = all_parts()
    # Every possible summand of a member is still inside the search box.
    # A sum can be computed in the eight coordinates, by uniqueness.
    ways = defaultdict(list)
    atoms = []
    for t in sorted(pool,key=size):
        for p in atoms:
            if 2*size(p)>size(t):
                break
            if all(x<=y for x,y in zip(p,t)):
                u=tuple(y-x for x,y in zip(p,t))
                if u in pool:
                    for parts in ways[u]:
                        if (size(p),p)<=(size(parts[0]),parts[0]):
                            ways[t].append((p,)+parts)
        if not ways[t]:
            atoms.append(t)
            ways[t].append((t,))
    return pool, ways, atoms

def check():
    pool, ways, atoms = partitions()
    print(len(pool), 'nonempty bills in the search box')
    print(len(atoms), 'indivisible')
    count = Counter()
    total = 0
    highest = 0
    biggest = []
    one = (0,0,0,0,1,1,0,0)
    for t,n,book in desk['rows']():
        before, after = t+(0,0,0), t+(1,1,1)
        assert pool[before] == book and ways[before] == [(before,)]
        assert size(after)==n
        for addr,v in book.items():
            diff = 0
            if addr.startswith('.'):
                diff = (addr=='.c')-(addr=='.G')
            if len(addr)==3:
                diff = ('c' in addr)-('G' in addr)
            if len(addr)==2 and not addr.startswith('.'):
                diff = ('G' in addr)-('c' in addr)
            assert pool[after][addr] == v + diff
        parts = ways[after]
        assert len(parts)==len(set(parts)) and parts
        kinds = tuple(sorted(set(map(len,parts))))
        count[kinds] += 1
        total += len(parts)
        if len(parts)>highest:
            highest = len(parts)
            biggest = []
        if len(parts)==highest:
            biggest.append(t)
        assert (t[-1]>0)==any(one in w for w in parts)
        if t==(0,0,5,4,1):
            print("At the window")
            assert all(len(w)==3 for w in parts) and len(parts)==13
            assert sum(one in w for w in parts)==5
            for w in parts:
                print(*(size(p) for p in w))
    assert count == {(3,):959,(2,3):87,(2,):1}
    assert total==24729 and highest==100
    assert sorted(biggest)==[(2,3,2,2,2),(3,2,2,2,2)]
    print('Before, 1047 indivisible')
    print('After', sorted(count.items()))
    print(total, 'partitions, most', highest)
    print('Most at', sorted(biggest))
    return ways

if __name__=='__main__':
    check()
