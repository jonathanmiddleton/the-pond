"""The other bunch. Python 3.10+ with assertions on.
All offsets here are relative to a real first look at 13.5 microseconds.
"""
from fractions import Fraction as F
from itertools import product

ROOMS = {
    'Parcels': ('00100',),
    'Cloakroom': ('10001',),
    'Lost property': ('00101', '10110'),
    'Left luggage': ('01000', '10010'),
}
HAND = {
    '': 0, '0': 28, '1': 92, '00': 113, '01': 113, '10': 153,
    '001': 198, '010': 120, '100': 203, '101': 156,
    '0010': 239, '0100': 128, '1000': 288, '1001': 253, '1011': 216,
}
# Starting mark and the start of each seven for a change.
TRIPS = {
    'Parcels': (0, [106,191]),
    'Cloakroom': (1, [78,281]),
    'Lost property': (1, [44,146,209,276]),
    'Left luggage': (0, [21,57,78,106,217,267]),
}


def read(trip,t):
    """Allow both marks throughout each open seven."""
    mark,changes = TRIPS[trip]
    for a in changes:
        if t <= a:
            break
        if t < a+7:
            return '01'
        mark ^= 1
    if t > 317:
        assert mark == 1
    return str(mark)


def tickets(trip,s,w=''):
    if len(w)==5:
        return {w}
    return {q for c in read(trip,HAND[w]+s)
              for q in tickets(trip,s,w+c)}


def sweep(trip):
    # Try every possible endpoint of a window, and once in each open interval.
    edges = {0,78}
    for t in HAND.values():
        for a in TRIPS[trip][1]:
            for c in (a,a+7):
                if 0<c-t<78:
                    edges.add(c-t)
    edges = sorted(edges)
    steps = sorted(edges+[F(a+b,2) for a,b in zip(edges,edges[1:])])
    seen = set()
    for s in steps:
        found = tickets(trip,s)
        assert found and found.issubset(ROOMS[trip])
        seen.update(found)
        if trip=='Left luggage':
            expected = set()
            if s<28 or s>57:
                expected.add('01000')
            if 21<s<64:
                expected.add('10010')
            assert found == expected
    assert seen == set(ROOMS[trip])
    print(trip,len(steps),'tests',sorted(seen))


def strokes():
    # Distance in trillionths, time in microseconds.
    a,b = F(56,10), F(105,10)
    height = F(90,2)*a*a + F(48,2)*b*b
    assert 90*a == 48*b and height == F(40572,10)
    assert F(999,1000)*(height-24*(a+b-7)**2) > 2000
    assert height-24*(a+b-F(13,2))**2 < 2000
    # Initial rise with 23, then brake at 48.
    change2 = 2*height / (23*(1+F(23,48)))
    base = F(27,2)
    assert change2 > base**2 and change2*(1+F(23,48))**2 < 23**2
    assert F(999,1000)*F(23,2)*base**2 > 2000
    for mark,changes in TRIPS.values():
        last = F(23) if mark else F(0)
        for t in changes:
            begin = base+t+7-(a+b) if mark else base+t
            assert begin>=last
            last = begin+a+b
            mark ^= 1
        assert last <= base+317
    # Bounds on the last possible starting point and speed of the return.
    end = base+317
    x = 23*end*end/F('1.999999')
    v = 23*end/F('0.999999')
    assert 4*(x+v*v/144)/72 < (F('740.27')-end-v/72)**2


def cost(slots):
    """Delete closed intervals of radius one about all same-arm differences.
    Return the right end of the deleted stretch containing zero.
    """
    lower = 0
    for d in sorted({j-i for i in slots for j in slots if i<=j}):
        if d-1 > lower:
            break
        lower = d+1
    return lower


def available(w,x,y):
    # Twice u must be strictly between these bounds. Remove the forbidden
    # intervals caused by the second look on the 0 arm hitting the first on 1.
    low,high = y+4, 2*(12-x)
    for t in sorted({2*(j-i) for i,c in enumerate(w) for j,b in enumerate(w)
                     if c=='0' and b=='1'}):
        if t-2<=low:
            low = max(low,t+2)
    return low<high


def thirteen():
    # The impossible all-zero and all-one cases are handled separately.
    found = []
    for row in product('01',repeat=13):
        if len(set(row))<2:
            continue
        a,b = [{j+k for j,d in enumerate(row) if d==c for k in (0,1)}
               for c in '01']
        x,y = cost(a),cost(b)
        if 2*x+y>=20 or 2*y+max(b)>=39:
            continue
        if available(row,x,y):
            found.append(''.join(row))
    assert len(found)==16
    for w in found:
        assert w.startswith('1') and w.endswith('0')
        assert w.rfind('1')>=9 and '000' not in w.rstrip('0')
        print(w)


def check():
    assert len(set(w for pair in ROOMS.values() for w in pair))==6
    assert all(w=='' or HAND[w]>HAND[w[:-1]] for w in HAND)
    for trip in ROOMS:
        sweep(trip)
    strokes()
    thirteen()


if __name__ == '__main__':
    check()
