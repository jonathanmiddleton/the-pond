"""The fifth dance. Python 3.10 or later, assertions on."""
from collections import Counter
from itertools import product, combinations

red = """
 DEF   DF       D       Nobody    C      CD       CDF     CF
 F     FG       CFG     CDFG      DFG    BDFG     BDG     BG
 BEG   BE       BEF     BEFG      BFG    BCFG     BCF     BC
 B     BF       BDF     BD        BCD    BCDG     BCDFG   BCDF
 BCDEF BCDE     BCDEG   BCDEFG    BDEFG  BDEG     BDE     BDEF
""".split()
blue = """
 BCG   CG       G       DG        CDG    CDEG     CDE     CDEF
 CDEFG DEFG     DEG     DE        E      EG       EFG     EF
 CEF   CE       CEG     CEFG      BCEFG  BCEF     BCE     BCEG
""".split()
all_names = red + blue
assert len(set(all_names)) == 64
assert set(all_names) == {"".join(g) or "Nobody" for k in range(7)
                          for g in combinations("BCDEFG", k)}
first, second = {}, {}
for row in (red, blue):
    first.update(zip(row[::2], row[1::2]))
    second.update(zip(row[::2], [row[-1]]+row[1::2]))
changes = {right:left for left,right in second.items()}
for holder, old, new in (
        ("BCDE", "BCDEG", "BDE"),
        ("BDEG", "BDE", "BCDEG"),
        ("CDEG", "CDE", "DEG"),
        ("DEFG", "DEG", "EFG"),
        ("EG", "EFG", "CEG"),
        ("CE", "CEG", "CDE")):
    assert changes[holder] == old
    changes[holder] = new
fourth = {left:right for right,left in changes.items()}


def names(v):
    return set() if v == "Nobody" else set(v)


def lines(step):
    result = [(k,v) for k,v in step.items()]
    assert len(result) == 32
    assert {n for pair in result for n in pair} == set(all_names)
    for a,b in result:
        assert (a in red) == (b in red)
        assert len(names(a) ^ names(b)) == 1
    return result


rounds = [lines(d) for d in [first, second, first, fourth, first]]


for old, new in zip(rounds, rounds[1:]):
    assert not (set(old) & set(new))


def measure():
    # On each hand two tallies, forward and backward.
    hands = {n:(Counter({n: 1}),Counter()) for n in all_names}
    out = {}
    for t, couples in enumerate(rounds, 1):
        for u,v in couples:
            a,b = hands[u]
            c,d = hands[v]
            hands[u] = (a+d,b+c)
            hands[v] = (b+c,a+d)
        for n,(a,b) in hands.items():
            assert sum(a.values()) + sum(b.values()) == 2**t
            out[n,t] = (a,b)
    return out


pictures = measure()


def row(town, place, dance, side):
    idx = town.index(place) % 2
    tally = pictures[place,dance][side ^ idx]
    assert not set(tally).difference(town[side::2])
    return tuple(tally[n] for n in town[side::2])


def hands(town, plan):
    print("Picture weights")
    all_rows = []
    for place, times in plan.items():
        for t in times:
            w = row(town,place,t,0)
            assert w == row(town,place,t,1)
            print(place,t,' '.join(str(x) if x else '.' for x in w))
            all_rows.append(w)
    # Independent binary strings on the two sides have the same weights.
    # Append the readings one at a time in a mixed-radix integer.
    codes = [0] * (1 << (len(town)//2))
    for w in all_rows:
        one = [0]
        for x in w:
            one.extend([v+x for v in one])
        assert len(one) == len(codes)
        base = sum(w)+1
        codes = [z*base+v for z,v in zip(codes,one)]
    print("Different lists",len(set(codes)),"of",len(codes))
    assert len(set(codes)) == len(codes)


def counter(town, sitters):
    weights = {s+str(t): row(town,s,t,0) for s in sitters for t in range(1,6)}
    assert all(weights[s+str(t)] == row(town,s,t,1)
               for s in sitters for t in range(1,6))
    return weights


def sides(number):
    return tuple(tuple(int(d) >> k & 1 for d in number) for k in (1,0))


def red_cost():
    weights = counter(red, ("Nobody","CDFG","BEFG","BDF","BCDE"))
    left, right = sides("30202131213120303021")
    slips = """
    R 0 2 18
    R 4 6
    R 8 10
    L 1 2
    L 5 6
    L 9 10
    L 12 13
    L 17 18
    R 12 14 18
    L 15 16 17
    R 15 16 18
    L 8 11 12 13 14 15 16 17
    L 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19
    L 0 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19
    L 0 1 2 3 18 19
    R 0 3 18
    """
    required = []
    for slip in slips.strip().splitlines():
        side, *ns = slip.split()
        a = left if side == "L" else right
        places = list(map(int,ns))
        differs = {name for name,w in weights.items()
                   if sum((1-2*a[i])*w[i] for i in places)}
        print(slip.strip(), ":", *sorted(differs))
        required.append(differs)

    # If a slip is still uncovered we must take one picture on it.
    def bill(slips):
        if not slips:
            return 0
        return 1 + min(bill([s for s in slips if pic not in s])
                       for pic in min(slips, key=len))

    assert bill(required) == 10


def blue_lists():
    weights = counter(blue, ("BCG","CEF","DEG"))
    return {v: {p: sum(x*y for x,y in zip(v,w)) for p,w in weights.items()}
            for v in product((0,1), repeat=12)}


def blue_cost(readings):
    photos = tuple(next(iter(readings.values())))
    assert all(len(photos) == len(r) == 15 for r in readings.values())

    def successful(number, k):
        # For each picture, a bit per other list which would give
        # just that reading. A packet must rule out all other lists.
        matching = []
        for v in sides(number):
            matching.append({p:sum(1<<i for i,z in enumerate(readings)
                                   if z != v and readings[z][p] == readings[v][p])
                             for p in photos})

        def enough(plan, masks):
            rivals = -1
            for p in plan:
                rivals &= masks[p]
            return rivals == 0

        return [set(plan) for plan in combinations(photos,k)
                if all(enough(plan,m) for m in matching)]

    # Any first and second pictures in chronological order if the
    # first is at I and the second no later than IV.
    pairs = {(p,q) for p in photos if p.endswith("1") for q in photos
             if p != q and not q.endswith("5")}
    assert len(pairs) == 33
    for case in ("212203030130",
                 "230121010310",
                 "123002130210",
                 "121230321130",
                 "123121003310"):
        ways = successful(case,6)
        assert ways
        pairs = {(p,q) for p,q in pairs if any({p,q} <= w for w in ways)}
        print(case,len(ways),"good packets,",len(pairs),"starts left")
    assert not pairs
    for p in photos:
        if not p.endswith("1"):
            assert readings[(0,1)*6][p] == readings[(1,0)*6][p]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please run with assertions on.")
    # Keep Fold's other twenty.
    hands(red, dict(Nobody=[1,3,4], CDFG=[4,5], BEFG=[1,3,4],
                    BDF=[1,4], BCDE=[1,2,3,4]))
    hands(blue, dict(BCG=[1,3,4], CEF=[1,3,4], DEG=[3,4]))
    # Change the other pictures too.
    hands(red, dict(Nobody=[1,4,5], CDFG=[4,5], BEFG=[2,5],
                    BDF=[2,5], BCDE=[5]))
    hands(blue, dict(BCG=[1,4,5], CEF=[3,4,5], DEG=[5]))
    red_cost()
    blue_cost(blue_lists())
    print("Ten red, seven blue.")
