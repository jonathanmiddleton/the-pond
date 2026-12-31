"""On the lining. Reed, The Pond. Python 3.10+ with assertions on.
Put next to two-pockets.py. No input. The optional rows() iterator
gives the five counts, number of nights and all 119 readings.
"""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import runpy

shop = runpy.run_path(str(Path(__file__).with_name('two-pockets.py')))
street, single = shop['street'], shop['single']
tag, _, mail = shop['make_map']()
places = {m: ''.join(sorted(v)) for m, v in tag.items()}
slips = [tuple(places[m] for m in row) for row in mail]
lights = ['.' + h for h in street]
keys = lights + sorted(places.values())
assert len(keys) == len(set(keys)) == 119
blank = """
.C .D .F .a B
ADd Aab Bbc Ccd Ccf DEe DFg Ddg Fbf Gac
ABCbcd ACFbdf BCDcde BCEcef BCFbcf BDFbeg CDFdfg CFGcfg
""".split()
four = ['Eaf', 'Dde', 'CDd', '.A']
pins = four + ['.B']
assert len(set(blank + pins)) == 28
orders = [tuple(sum(single(h, m) for m in row) for h in street) for row in slips]

def bill(p, q, r, a, h):
    # Start with the star, then make the changes printed in the letter.
    s, rem = divmod(p + q + r + a, 9)
    assert rem == 0
    L = [a, h, 0, 0, 27*s-q-r-2*a-3*h, 0, 18*s-a-2*h,
         0, 13*s-a-2*h, 4*s-h, 10*s-a-h, 7*s+q-h, 4*s, 7*s-h]
    X = [15*s-2*h, 0, 15*s-r-a-2*h, 42*s-r-2*a-5*h, 48*s-r-3*a-6*h,
         21*s-a-3*h, 27*s-r-2*a-3*h, 27*s-a-4*h, 49*s-r-3*a-6*h,
         46*s-2*a-6*h, 31*s-2*a-4*h, 22*s-a-3*h, 25*s-a-3*h, 22*s-a-3*h]
    n = 10*p + 10*q + 9*r + 6*a - 10*h
    t = 78*s - r - 4*a - 10*h
    assert sum(L) == n and sum(X) == 5*t
    assert X[8]-X[4] == s == X[11]-X[5]
    x = dict(zip(street, X, strict=True))
    l = dict(zip(street, L, strict=True))
    got = dict(zip(lights, L, strict=True))
    for addr in places.values():
        u = sum(x[j] for j in addr)
        v = sum(l[j] for j in addr)
        got[addr] = {1:u, 2:n-t+u-v, 3:t-u+v, 6:u-2*t}[len(addr)]
    assert all(got[j] == 0 for j in blank)
    assert [got[j] for j in pins] == [p, q, r, a, h]
    assert got['.c'] == 4*s-h and got['BEFbef'] == 9*s-a-h
    assert got['C'] == 6*s+p+q-2*h
    assert sum(got.values()) == 28*n
    for (j,k,m), values in zip(slips, orders, strict=True):
        assert got[j]+got[k]+got[m] == sum(night*v for night,v in zip(L, values))
    return n, got

def rows():
    for p in range(10):
        for q in range(10-p):
            for r in range(10-p-q):
                a = 9-p-q-r
                for h in range(5):
                    w = (p,q,r,a,h)
                    n, got = bill(*w)
                    good = a+h <= 9 and p+q >= 2*h-6
                    assert good == (min(got.values()) == 0)
                    if good:
                        yield w, n, got

def independent():
    # Actual slip equations, before any omitted addresses.
    basis = {}
    def add(row):
        r = {j:Fraction(v) for j,v in row.items() if v}
        while r:
            i = min(r)
            x = r[i]
            if i not in basis:
                basis[i] = {j:v/x for j,v in r.items()}
                return
            for j,v in basis[i].items():
                r[j] = r.get(j, 0) - v*x
                if not r[j]:
                    del r[j]
    for row, order in zip(slips, orders, strict=True):
        eq = {k:1 for k in row}
        eq.update({j:-v for j,v in zip(lights, order)})
        add(eq)
    assert len(basis) == 91
    for j in blank:
        add({j:1})
    assert len(basis) == 114
    for j in pins:
        add({j:1})
    assert set(basis) == set(keys)

def check():
    independent()
    # Ten tests before applying the rule for C.
    tested = 0
    for h,a in [(0,0),(0,9),(4,0),(4,5)]:
        for j in range(1 if a==9 else 3):
            v = [0,0,0,a,h]
            v[j] = 9-a
            _, got = bill(*v)
            assert all(x>=0 for k,x in got.items() if k!='C')
            assert got['C'] == (-2 if h==4 and j==2 else 6+v[0]+v[1]-2*h)
            tested += 1
    assert tested == 10
    group = [Counter() for _ in range(5)]
    different = set()
    cues = {(0,1,0,8,0):58, (0,0,2,7,0):60, (0,0,5,4,0):69, (0,0,5,4,1):59}
    for w,n,got in rows():
        group[w[-1]][n] += 1
        different.add(tuple(got[j] for j in keys))
        if w in cues:
            assert n == cues.pop(w)
    assert not cues
    all_dates = sum(group, Counter())
    assert len(different) == all_dates.total() == 1047
    assert set(all_dates) == set(range(28,91))
    assert set(group[0]) == set(range(54,91)) - {55,56,59}
    assert [g.total() for g in group] == [220,219,216,210,182]
    assert [g[59] for g in group] == [0,5,7,9,0]
    print("The 210 slips and 23 blanks leave five choices before fixing the length.")
    print("All 1,047 bills checked at each slip. The four cues agree.")
    print("B   bills    shortest    longest    last of February")
    for h,g in enumerate(group):
        print(h, f"{g.total():7}{min(g):12}{max(g):11}{g[59]:15}")
    for j in sorted(all_dates):
        print(j, *(g[j] for g in group), all_dates[j])

if __name__ == '__main__':
    check()
