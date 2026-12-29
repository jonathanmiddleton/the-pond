"""Three ticks for nobody. Python 3.10+, standard library, assertions on.

The first check gives every ticket obtained by the watch, including
uncertain readings. The second and third are upper bounds. They use
only the proximity and last-touch facts proved in the accompanying note.
"""
from collections import Counter
from itertools import combinations
from math import sqrt

SHORT, LONG = 51, 86
TICKS = (13.5, 99.5, 150.5, 185.5, 201.5, 236.5, 252.5, 287.5)


def clock(prefix):
    # Earliest possible times. Add the same amount in [0,78] to each.
    if len(prefix) < 2:
        return TICKS[len(prefix)]
    return (185.5 if prefix[1] == '0' else 150.5) + SHORT*(len(prefix)-2)


def motions():
    for a in '01':
        yield a+'0111', [(99.5, '0'), (185.5, '1')]
        yield a+'1111', [(99.5, '1')]
        for tail in range(7):
            end = f'{tail:03b}'
            moves = [(99.5, '0'), (141.5, '1')]
            moves.extend((185.5+51*i, b) for i,b in enumerate(end))
            yield a+'?'+end, moves


def envelopes(name, moves):
    # A movement (e,b) must be giving the mark b at e.
    initial = name[0]
    ready = 23 if initial == '1' else 0
    old = initial
    bands = []
    for e,b in moves:
        if old == '1' or b == '1':
            dip = old == b == '1'
            start = e - (16.1 if old == '1' else 7)
            assert start >= ready
            ready = e + (10 if dip else 9.1 if b == '1' else 0)
            bands.append((e - (8 if dip else 7), e, b))
        old = b
    assert ready < 330.5
    if '?' not in name and name[1] == '0':
        assert old == '1'

    def options(t):
        bit = initial
        for lo,hi,b in bands:
            if t <= lo:
                break
            if t < hi:
                return '01'
            bit = b
        return bit

    def try_one(p, s):
        t = clock(p)
        assert t in TICKS
        if t+s > 330.5:
            assert old == '1' and options(t+s) == '1'
        if '?' in name and len(p) >= 2:
            begin = 185.5+51*(len(p)-2)
            assert begin <= t+s <= begin+43
        for b in options(t+s):
            if len(p) == 4:
                yield p+b
            else:
                yield from try_one(p+b, s)
    edges = {u-t for lo,hi,_ in bands for u in (lo,hi) for t in TICKS}
    cuts = sorted({0,78} | {e for e in edges if 0 <= e <= 78})
    # Exact endpoints and one point in every open interval.
    samples = cuts + [(x+y)/2 for x,y in zip(cuts,cuts[1:])]
    return {word for s in samples for word in try_one('',s)}


def check_motions():
    # Arithmetic for the strokes used in the letter.
    special = sqrt(8114.4/(23*(1+23/48)))
    assert 13.5 < special and special*(1+23/48) < 23
    assert 23*13.5**2/2 > 2003
    assert 45*5.6**2 + (90*5.6)*1.4 - 24*1.4**2 > 2003
    assert abs(45*5.6**2 + 24*10.5**2 - 4057.2) < 1e-7
    h, v = 4057.2-24*8.2**2, 48*8.2
    assert h > 2003 and 0 < h-v*v/180 < 2000
    assert v/90 < 7.9 < 2*v/90 and h-v*7.9+45*7.9**2 > 2003
    assert -7.9+2*v/90+8.2 < 10
    t = .0003305
    r = sqrt(1-t*t)
    x, v = 23*t*t/(1+r), 23*t/r
    home = 330.5 + 1e6*(v/72 + 2*sqrt((x+v*v/144)/72))
    assert home < 739.53 and r > .999 and 23/r**3 < 23.001
    seen = set()
    ears = Counter()
    for name, moves in motions():
        actual = envelopes(name, moves)
        assert actual == {name.replace('?',c) for c in '01'}
        assert not seen & actual
        seen.update(actual)
        for second in {w[1] for w in actual}:
            ears[second] += 1
    assert len(seen) == 32 and ears == {'0':16,'1':16}
    print('18 places. All 32 tickets. Each five-tick rhythm serves 16 places.')


# Each route is four bits for the waits, 0 short and 1 long.
# A ticket number is 16 times the word of five answers, plus its route.
def moments(route):
    # Working at integer settings, drop the common half. Differences
    # do not change, and t + 0.5 >= 333 exactly when t >= 333.
    return tuple(13 + SHORT*i + (LONG-SHORT)*(route >> (4-i)).bit_count() for i in range(5))


def looks(a):
    return tuple(zip(map(int, f'{a//16:05b}'), moments(a%16)))


def solo(row):
    # A single ticket has the same answers throughout the sweep.
    if any(b == 0 and t+78 >= 333 for b,t in row):
        return False
    return all(b == c or u-t > 84 for (b,t),(c,u) in zip(row,row[1:]))

# Necessary conditions for using just two tickets, tested at 79 settings.
# Bit s denotes the setting s. Times and endpoints here are integers.
ALL = (1 << 79)-1


def after(t):
    return ALL ^ ((1 << max(0, min(79, t)))-1)


def close(settings, d):
    # For a force at time x+s, which settings r of time y+r lie within
    # six of it? Take d=x-y. Dilate by 12 then shift by d-6.
    a = settings | (settings << 1) | (settings << 2)
    a |= a << 3
    a |= a << 6
    a |= settings << 12
    return ALL & (a << (d-6) if d >= 6 else a >> (6-d))


def possible_pair(a, b):
    # a<b. A different wait before an answer differs is impossible.
    k = 5-((a//16) ^ (b//16)).bit_length()
    if k == 5 or (a%16) >> (4-k) != (b%16) >> (4-k):
        return False
    p,q = looks(a),looks(b)
    common = p[:k]
    if not solo(common):
        return False
    assert common == q[:k] and p[k][1] == q[k][1]
    assert p[k][0] == 0 and q[k][0] == 1
    t = p[k][1]

    # At the fork the four assertions are
    #   0 can take the left path       2 cannot take the left path
    #   1 can take the right path      3 cannot take the right path.
    # Flipping the bit worth 2 negates an assertion. If the right path
    # is impossible, the mark is forced to 0. Similarly for 1.
    forced = [(3,0,t), (2,1,t)]
    for h, row in enumerate((p,q)):
        # A reachable path after the fork forces all its remaining marks.
        forced += [(h,m,x) for m,x in row[k+1:]]

    # '1' is always possible at an actual time of 333 or more.
    facts = [0, after(333-t), 0, 0]
    for h,m,x in forced:
        if m == 0:
            facts[h^2] |= after(333-x)
        for u,y in common:
            if u != m:
                facts[h^2] |= close(ALL,y-x)

    rules = [[] for _ in range(4)]
    for (h,m,x),(j,u,y) in combinations(forced,2):
        if m != u and abs(x-y) <= 84:
            # Two close times cannot force opposite marks.
            rules[h].append((j^2, x-y))
            rules[j].append((h^2, y-x))

    def consistent(f):
        done = [0]*4
        todo = [i for i in range(4) if f[i]]
        while todo:
            i = todo.pop()
            if f[i] & f[i^2]:
                return False
            fresh = f[i] & ~done[i]
            if not fresh:
                continue
            done[i] |= fresh
            for j,d in rules[i]:
                new = close(fresh,d) & ~f[j]
                if new:
                    f[j] |= new
                    todo.append(j)
        return True

    if not consistent(facts):
        return False
    # Try one assertion, on one setting. If it implies a contradiction
    # then its opposite is compulsory. No need to find every exclusion.
    for h in (0,1):
        unknown = ALL & ~(facts[h] | facts[h+2])
        while unknown:
            flag = unknown & -unknown
            unknown ^= flag
            for i in (h,h+2):
                trial = facts.copy()
                trial[i] |= flag
                if not consistent(trial):
                    facts[i^2] |= flag
                    if not consistent(facts):
                        return False
    return True


def most(allowed, fee):
    # One choice of wait for the two possible NEXT answers. Add the
    # children before maximising. No route outside the pool is used.
    def value(word, waits):
        if len(word) == 5:
            return fee[int(word+waits,2)]
        choices = []
        for w in '01':
            if any(f'{r:04b}'.startswith(waits+w) for r in allowed[int(word[0])]):
                choices.append(sum(value(word+c,waits+w) for c in '01'))
        return max(choices)
    return tuple(value(b,'') for b in '01')


def charge(allowed, fee, one, two, price):
    assert min(fee.values())*3 >= price
    assert all(fee[i] >= price for i in one if i in fee)
    assert all(fee[i]+fee[j] >= price for i,j in two if i in fee and j in fee)
    return most(allowed,fee)


# After a first 1, is the next wait short or long? Use the corresponding
# bill. Within it, take the tickets in number order, omitting routes that
# disagree with this one decision. Each place owes nine.
BILLS = ("""
99969663966363336969696969696966
55666663555353336699669966996699
66666663655343335666666945566644
66666663544343336666999966669999
33333333433363333333333344446944
33334443444343333333333333444499
33333333656333333355555555695544
54333333665343333333333399999999
33333333333333334444444333333333
44555333555545555554543343333333
66669663666669695555555366666699
66946563444945696966664399999999
""","""
99949563956363336949596959696955
56666553645353334399449966995599
55555563533353335555556955555655
55555533543333336666999933339999
44434333433363335444444434446955
44444453433333335566444444445599
44444343656343334444444456694544
46646443665343334333333399999999
95636333596969554433333366995599
44434333445545446443433333339999
55536333555569556553533344555599
55635333556956555533333399999999
""")


def eighteen(one, two):
    for i,bill in enumerate(BILLS):
        allowed = (range(16), range(8*i,8*i+8))
        ids = [a for a in range(512) if a%16 in allowed[a//256]]
        coins = [int(x) for x in bill if x.isdigit()]
        assert len(coins) == len(ids)
        side = charge(allowed,dict(zip(ids,coins)),one,two,9)
        print('After air, wait', (SHORT,LONG)[i], '  Tills', *side)
        assert sum(side) <= 170 < 19*9


def cover(one,two):
    # Any timing palette of at most seven distinct ticks. Build every
    # nonempty pool of routes that fits one. Keep maximal pools only.
    bags = {frozenset()}
    for v in range(16):
        bags |= {b | {v} for b in bags
                 if len({t for r in b | {v} for t in moments(r)}) <= 7}
    pools = [b for b in bags if not any(b<c for c in bags)]
    assert len(pools) == 25
    paid = []
    for bag in pools:
        pairs = [(a,b) for a,b in two if a%16 in bag and b%16 in bag]
        active = {i for e in pairs for i in e}
        fee = {i:(6 if i in one else 3 if i in active else 2)
               for i in range(512) if i%16 in bag}
        # In two pools, charge a few tickets 2 and their partners 4.
        sale = set()
        if bag in ({10,11,12,13}, {12,13,14}):
            sale.update({3*16+12,3*16+13})
        if bag == {12,13,14}:
            sale.update({1*16+14,6*16+12})
        for i in sale:
            fee[i] = 2
        for a,b in pairs:
            if a in sale:
                fee[b] = 4
            if b in sale:
                fee[a] = 4
        total = sum(charge((bag,bag),fee,one,two,6))
        paid.append(total)
    print('Seven ticks or fewer.',len(pools),'pools. Most pennies',max(paid))
    assert max(paid) == 107 < 18*6


if __name__ == '__main__':
    check_motions()
    one = {i for i in range(512) if solo(looks(i))}
    # A pair using an expensive single ticket already pays its fare.
    two = [(a,b) for a,b in combinations(sorted(set(range(512))-one),2)
           if possible_pair(a,b)]
    print('Tickets charged in full',len(one),'  Pairs still to pay',len(two))
    assert len(one) == 82 and len(two) == 1896
    eighteen(one,two)
    cover(one,two)
