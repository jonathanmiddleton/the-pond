"""Five Februaries. Reed, The Pond. Python 3.10+ with assertions on.
Keep two-pockets.py in the same folder. No inputs.
Count all 119 entries and check all 210 slips directly.
"""
from pathlib import Path
import runpy
from fractions import Fraction

shop = runpy.run_path(str(Path(__file__).with_name('two-pockets.py')))
H = shop['street']
tag, _, slips = shop['make_map']()
addr = {m: ''.join(sorted(s)) for m, s in tag.items()}
single = shop['single']
lamps = ['.'+i for i in H]
keys = lamps + sorted(addr.values())
assert len(set(keys)) == len(keys) == 119
way = {addr[m]: m for m in tag}
pair = ['CDd', 'Eef']
other = 'CDEdef'
assert [way[x] for x in pair+[other]] == [
    ('16', '25', '37', '48'), ('13', '25', '48', '67'), ('17', '25', '36', '48')]
assert any(set(addr[m] for m in row) == set(pair+[other]) for row in slips)

dark = ['.'+i for i in H[:7]]
blank = dark + """
A B
CEf CFf CGc Ccf Cdf Deg Eae Fbf Gag
ABCbcd ABDbde ABEabe ABGabc ACEadf ADEade ADFbdg ADGadg AEFabf
""".split()
assert len(blank) == len(set(blank)) == 27

def totals(n, p, q, lights, sleep, t):
    L = dict(zip(H, [0]*7+lights, strict=True))
    X = dict(zip(H, sleep, strict=True))
    assert sum(L.values()) == n and sum(X.values()) == 5*t
    got = {'.'+i: L[i] for i in H}
    for a in addr.values():
        l = sum(L[i] for i in a)
        x = sum(X[i] for i in a)
        got[a] = {1:x, 2:n-t+x-l, 3:t+l-x, 6:x-2*t}[len(a)]
    assert len(got) == 119 and min(got.values()) == 0
    assert sum(got.values()) == 28*n
    assert all(got[k] == 0 for k in blank)
    assert got['CDd'] == p and got['Eef'] == q
    assert 5*L['f'] == 4*p+6*q and n == 14*p+15*q
    for row in slips:
        seen = sum(got[addr[m]] for m in row)
        due = sum(L[i]*single(i, addr[m]) for i in H for m in row)
        assert seen == due
    print(n, 'nights, 25 48:', p, q, got[other], 'least',
          min(x for x in got.values() if x))
    return got

a = totals(70,5,0,[8,13,14,13,9,4,9],
           [0,0,25,15,10,10,20,28,38,24,23,34,24,24],55)
b = totals(75,0,5,[7,12,16,12,11,6,11],
           [0,0,30,20,10,10,20,32,42,26,22,36,26,26],60)
c = totals(29,1,1,[3,5,6,5,4,2,4],
           [0,0,11,7,4,4,8,12,16,10,9,14,10,10],23)
assert all(a[k]+b[k] == 5*c[k] for k in keys)
assert {k for k in keys if c[k] == 0} == set(blank)
assert all(min(v for v in g.values() if v) == 4 for g in (a,b))

# Independent rank check. The 210 actual slips and the 27 blanks
# have only two free variables. Adding p and q fixes both.
basis = {}
def add(eq):
    z = {name: Fraction(v) for name,v in eq.items() if v}
    while z:
        name = min(z)
        v = z[name]
        if name not in basis:
            basis[name] = {k:r/v for k,r in z.items()}
            return
        for k,r in basis[name].items():
            z[k] = z.get(k,0) - v*r
            if not z[k]:
                del z[k]

for row in slips:
    e = {addr[m]:1 for m in row}
    e.update({'.'+i:-sum(single(i,addr[m]) for m in row) for i in H})
    add(e)
assert len(basis) == 91
for k in blank:
    add({k:1})
assert len(basis) == 117
for k in pair:
    add({k:1})
assert set(basis) == set(keys)

print('deliveries    address   70   75   29')
for m,k in sorted(addr.items()):
    print(' '.join(m), f'{k:8}', *(f'{g[k]:4}' for g in (a,b,c)))
