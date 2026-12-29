"""His own time. Run with Python 3.10 or later, assertions on."""
from itertools import product
from collections import Counter, defaultdict

CERTIFICATE = """
00001  -      311
00011  -      226
00111  -      141
10000  -      91.5
10111  -      91.5 176.5
11111  -
00010  01010  98.5 141 190.5 275.5
00100  01100  98.5 190.5
00101  01101  98.5 190.5 240
01001  10101  49 105.5 204.5 261.5 311
01110  11110  49 275.5
01111  11101  49 226 275.5
10010  11010  91.5 134 176.5 226 275.5
10100  11100  91.5 134 226
10110  00110  49 141 275.5
11000  01000  49 91.5 141
11001  10011  134 261.5
11011  01011  49 91.5 141 190.5
"""


def wait(w):
    # Half-microsecond units
    if w in ('1', '00', '10', '000', '0000', '0101', '1100'):
        return 170
    if w == '0111':
        return 241
    if w == '1000':
        return 28
    return 99


def watch(w):
    # Earliest possible next look, in half-microseconds
    return 27 + sum(wait(w[:k + 1]) for k in range(len(w)))


def rows():
    for s in CERTIFICATE.strip().splitlines():
        a, b, *times = s.split()
        yield a, b, [int(2 * float(t)) for t in times]


def check():
    seen = set()
    stamps = {watch(''.join(w)) for n in range(5) for w in product('01', repeat=n)}
    assert min(stamps) == 27 and max(stamps) + 156 == 792
    print('Earliest times', sorted(t / 2 for t in stamps))
    for a, b, turns in rows():
        # Check clearance between successive movements in tenths.
        h = int(a[0])
        ready = 230 if h else 0
        for u in turns:
            z = 5 * u
            assert z - (91 if h else 0) >= ready
            ready = z + (70 if h else 161)
            h = 1 - h
        assert ready < 3305

        def marks(t):
            x = int(a[0])
            for z in turns:
                if t <= z:
                    break
                if t < z + 14:
                    return '01'
                x = 1 - x
            if t > 661:
                assert x == 1
            return str(x)

        def play(s, w):
            if len(w) == 5:
                return {w}
            return set.union(*(play(s, w + c) for c in marks(watch(w) + s)))

        ends = {z + d - t for z in turns for d in (0, 14) for t in stamps}
        edges = sorted({0, 156} | {z for z in ends if 0 <= z <= 156})
        sample = edges + [(x + y) / 2 for x, y in zip(edges, edges[1:])]
        words = set.union(*(play(s, '') for s in sample))
        assert words == {a, b} - {'-'}, (a, b, words)
        assert not seen & words
        seen |= words
    assert len(list(rows())) == 18 and len(seen) == 30
    left = {f'{i:05b}' for i in range(32)} - seen
    assert left == {'00000', '10001'}
    print('Left over', sorted(left))


def permissions(head, turns, now):
    # now in eighths of a microsecond. Give the glass both choices
    # throughout the open seven of a change. At half-microseconds
    # these permissions are exact.
    for z in turns:
        if now <= z*4:
            break
        if now < z*4+56:
            return '01'
        head = '1' if head == '0' else '0'
    if head == '0' and now > 2644:  # braking from a touch at 330.5
        return '01' if now < 2696 else '1'
    return head


def appointments(w):
    return [watch(w[:i]) / 2 for i in range(5)]


def crossing(left, right, wait, direction, step):
    # Pick one witness. All settings are relative to the earliest.
    # In the earlier direction, enforce the order of actual looks.
    low, high = (left,right) if direction == 1 else (right,left)
    width = 625 if direction == 1 else (wait*4-1)//step
    while low:
        flag = low & -low
        low ^= flag
        start = flag.bit_length()-1
        later = (high >> (start+1)) & ((1 << width)-1)
        if later:
            end = start+(later & -later).bit_length()
            return ((start,end) if direction == 1 else (end,start))


def accounts(step):
    book = {}
    times = {watch(''.join(c)) for i in range(5) for c in product('01',repeat=i)}
    shifts = range(0,625,step)
    all_shifts = (1 << len(shifts))-1
    for a,b,turns in rows():
        available = {}
        for t in times:
            for digit in '01':
                available[t,digit] = sum(1 << i for i,s in enumerate(shifts)
                    if digit in permissions(a[0],turns,t*4+s))
        for j in range(32):
            w = f'{j:05b}'
            at = [watch(w[:i]) for i in range(5)]
            reading = [available[t,m] for t,m in zip(at,w)]
            if not all(reading):
                continue
            suffix = [all_shifts]*6
            for i in range(4,-1,-1):
                suffix[i] = suffix[i+1] & reading[i]
            if suffix[0]:
                first = (suffix[0] & -suffix[0]).bit_length()-1
                book[a,w,0,0] = (first,first)
            prefix = all_shifts
            for k in range(1,5):
                prefix &= reading[k-1]
                for direction in (-1,1):
                    trial = crossing(prefix,suffix[k],at[k]-at[k-1],direction,step)
                    if trial:
                        book[a,w,k,direction] = trial
    return book


def count_slips():
    # Check the endpoints used for the two exact witness tests.
    assert 45*5.6**2 + 504*1.4 - 24*1.4**2 > 2003
    assert 4057.2-24*9.6**2 < 2000
    assert (72+23.001)*6**2/2 < 2000
    assert .999*(72+23)*6.5**2/2 > 2000
    # One eighth for the outer count, whole settings for the inner.
    proof = accounts(1)
    examples = accounts(8)
    assert set(proof) == set(examples) and len(proof) == 408
    where = defaultdict(set)
    for a,w,k,d in examples:
        where[w].add(a)
    unique = {w:next(iter(x)) for w,x in where.items() if len(x)==1}
    assert unique == {'00000':'11000','00010':'00010','10001':'11001','11010':'10010'}
    assert {(w,k,d) for a,w,k,d in examples if w in ('00000','10001')} == {
        ('00000',1,-1),('10001',2,-1),('10001',3,-1)}
    plain = {z for a,b,_ in rows() for z in [a,b] if z!='-'}
    assert plain == {w for a,w,k,d in examples if not k}
    print('Cases',len(examples),'   Steady',len(plain))
    tally = sorted(Counter(map(len, where.values())).items())
    assert tally == [(1, 4), (2, 8), (3, 7), (4, 8), (5, 5)]
    print('Places per ticket', tally)
    print('One place',sorted(unique.items()))
    return examples


if __name__ == '__main__':
    check()
    count_slips()
