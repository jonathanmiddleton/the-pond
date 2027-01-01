"""Six in a drawer. Python 3.10 or later. No packages required."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from sys import argv

# Left writers in order. The same numbers apply on the right.
# A is BCG, B is CEF, C is DEG. Compare the-fifth-dance.py.
weights = """
A1 100000000000
A2 100000000001
A3 210000000001
A4 310000000013
A5 641000000014
B1 000000001000
B2 000000011000
B3 000000012100
B4 000000133100
B5 001210145200
C1 000001000000
C2 000011000000
C3 000012100000
C4 012112100000
C5 012125410000
"""
rows = dict(line.split() for line in weights.strip().splitlines())
pictures = tuple(rows)
side = list(product((0,1), repeat=12))
reading = {
    name: [sum(bit*x for bit,x in zip(bits, map(int,w))) for bits in side]
    for name,w in rows.items()
}
N = len(side)


def piles(names):
    # One pile for all lists giving the very same pictures on that side.
    all_piles = defaultdict(list)
    for i,values in enumerate(zip(*(reading[p] for p in names.split()))):
        all_piles[values].append(i)
    return all_piles


def sixth(names, endings):
    # The first print in either plan is C3.
    assert names.split()[0] == 'C3'
    classes = Counter()
    for prefix,group in piles(names).items():
        possible = frozenset(p for p in endings.split()
                             if len({reading[p][i] for i in group}) == len(group))
        classes[prefix[0] == 2, possible] += len(group)
    return classes


def check_rule():
    usual = sixth("C3 B4 C5 A5 B5", "A4 B1")
    special = sixth("C3 C1 C4 A5 B5", "B3 B4 C5")
    for label,rows_ in [("ordinary",usual),("two twos",special)]:
        print(label)
        for (two,choices),count in rows_.items():
            if rows_ is usual or two:
                print("2" if two else "not 2", *sorted(choices), count)
    for (two,choices),count in usual.items():
        assert choices and (two or len(choices)==2)
    for (two,choices),count in special.items():
        if two:
            assert len(choices)>=2
    # The unusual call, the first six if something goes wrong, and the spare.
    assert sum(usual.values())==sum(special.values())==N
    calls = bad = 0
    for ((x,a),m),((y,b),n) in product(usual.items(),repeat=2):
        if x and y:
            calls += m*n
            if not a&b:
                bad += m*n
        else:
            assert a&b
    assert calls == N*N//16 and bad == 520
    assert len(piles("C3 B4 C5 A5 B5 A4 B1")) == N
    print(calls, "calls and", bad, "sevenths if all calls go astray")

    # Three sixes with hindsight. Each side rules out at most one.
    counts = [0]*N
    for packet in ("A4 A5 B1 B5 C1 C5", "A4 A5 B4 B5 C2 C5", "A5 B4 B5 C1 C2 C5"):
        for group in piles(packet).values():
            if len(group)>1:
                for i in group:
                    counts[i] += 1
    assert max(counts)==1
    print("On one side, number of packets spoiled:",dict(Counter(counts)))

    # One evening for which even with hindsight five will never do.
    example = "123210101010"
    players = [side.index(tuple(int(c)>>b & 1 for c in example)) for b in (1,0)]
    for five in combinations(pictures,5):
        if not any(any(i!=j and all(reading[p][i]==reading[p][j] for p in five)
                       for j in range(N)) for i in players):
            raise AssertionError(five)
    print(example,"needs six")


# Optional price check. Use one bit for each list of twelve writers.
FULL = (1<<N)-1
ALL = (1<<15)-1
plate = {p:1<<i for i,p in enumerate(pictures)}
masks = {p:tuple(sum(1<<i for i,r in enumerate(ys) if r==v)
                 for v in sorted(set(ys))) for p,ys in reading.items()}


def packets():
    # For each packet, the sides it can single out even against every
    # alternative. Combine two lots of three readings for speed.
    labels = {}
    for three in combinations(pictures,3):
        a,b,c = three
        labels[three] = [(x*17+y)*17+z for x,y,z in
                         zip(reading[a],reading[b],reading[c])]
    for six in combinations(pictures,6):
        codes = [(x<<13)+y for x,y in zip(labels[six[:3]],labels[six[3:]])]
        copies = Counter(codes)
        single = sum(1<<i for i,key in enumerate(codes) if copies[key]==1)
        if single:
            yield sum(plate[p] for p in six),single


def colours(mask):
    return [p for p in pictures if plate[p]&mask]


def subsets(mask,k):
    return (sum(plate[p] for p in picks) for picks in combinations(colours(mask),k))


def covers(family):
    # Every pair of sides can use a common packet, chosen with hindsight.
    whole = 0
    for option in family:
        whole |= option
    if whole != FULL:
        return False
    seen = set()
    for i in range(N):
        choices = sum(1<<j for j,z in enumerate(family) if z>>i&1)
        if choices not in seen:
            if any(not choices&r for r in seen):
                return False
            seen.add(choices)
    return True


@lru_cache(32000)
def split(cell,p):
    return sorted((cell&v for v in masks[p] if cell&v),
                  key=int.bit_count, reverse=True)


def can_print(pool, first=None, a=FULL, b=FULL, paid=0):
    # In the darkroom, pool is the set of available negatives.
    rack = [(m,z) for m,z in sixes.items() if m&pool==m]

    @lru_cache(None)
    def after(known):
        return sorted((z for m,z in rack if m&known==known),
                      key=int.bit_count, reverse=True)

    @lru_cache(20000)
    def finish(left,right,known):
        possible = after(known)
        if not possible:
            return False
        if any(not (left|right)&~z for z in possible):
            return True
        # With just one print left every possible finish was tested above.
        if known.bit_count()>=5:
            return False
        return any(try_one(left,right,known,q) for q in colours(pool&~known))

    def try_one(left,right,known,q):
        return all(finish(max(l,r),min(l,r),known|plate[q])
                   for l in split(left,q) for r in split(right,q))

    result = try_one(a,b,paid,first) if first else finish(a,b,paid)
    finish.cache_clear()
    after.cache_clear()
    return result


def check_stock():
    for size,expected in ((7,0),(8,2),(9,20)):
        shelves = []
        for s in subsets(ALL,size):
            if covers([sixes[m] for m in subsets(s,6) if m in sixes]):
                shelves.append(s)
        print(size,"negatives,",len(shelves),"racks suffice with hindsight")
        assert len(shelves)==expected
        if size==9:
            assert not any(can_print(s) for s in shelves)
    print("No rack of nine can guarantee six by choosing prints as we go.")
    both = 'A4 A5 B1 B3 B4 B5 C1 C3 C4 C5'
    assert can_print(sum(plate[p] for p in both.split()))


def check_eight():
    # He can choose his exposures as he goes. Could eight do?
    step = {t:sum(plate[p] for p in pictures if int(p[1])==t) for t in range(1,6)}
    future = {t:sum(step[j] for j in range(t,6)) for t in range(1,7)}

    # If he starts with a V picture, five or fewer saved negatives plus
    # the three at V would be a fixed rack of eight. If he saved six
    # or seven, even the packets he can put together with hindsight fail.
    for k in (6,7):
        for s in subsets(ALL^step[5],k):
            for q in ("A5","B5"):
                assert not covers([z for m,z in sixes.items() if m&plate[q]
                                   and m&(s|step[5])==m and (m|s).bit_count()<=8])
    print("He cannot start with a V picture on eight.")

    # Therefore he must start with C3. Two possible results are 2 and 1, or
    # 2 and 2. Each possibility forces a first-dance exposure in advance.
    pair = masks["C3"][2]
    for gone,other in (("B1",1),("C1",2)):
        assert not can_print(ALL^plate[gone],a=pair,b=masks["C3"][other],
                             paid=plate["C3"])
    print("He must have B1 and C1 before he prints C3.")

    @lru_cache(10000)
    def available(t,s,known):
        pool = s|future[t]
        return [z for m,z in sixes.items() if m&known==known and m&pool==m
                and (m|s).bit_count()<=8]

    @lru_cache(30000)
    def win(t,s,known,left,right):
        # s counts every exposure including those printed, known just prints.
        if s.bit_count()>8:
            return False
        ways = available(t,s,known)
        if not ways:
            return False
        if any(not (left|right)&~z for z in ways):
            return True
        if known.bit_count()>=5:
            return False
        # Print an earlier negative, or take one now and print it.
        for q in colours((s|step[t])&~known):
            take = s|plate[q]
            see = known|plate[q]
            if all(win(t,take,see,max(l,r),min(l,r))
                   for l in split(left,q) for r in split(right,q)):
                return True
        # Save any number of the remaining pictures for later.
        if t==5:
            return False
        for k in range(4):
            for extra in subsets(step[t]&~s,k):
                if win(t+1,s|extra,known,left,right):
                    return True
        return False

    reserve = plate["B1"]|plate["C1"]
    for k in range(5):
        for extra in subsets((step[1]|step[2])&~reserve,k):
            early = extra|reserve|plate["C3"]
            assert not win(3,early,plate["C3"],pair,pair)
    print("Eight fail on 2 and 2.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Please run with assertions on.")
    check_rule()
    if "--prices" in argv:
        sixes = dict(packets())
        check_stock()
        firsts = [q for q in pictures if can_print(ALL,first=q)]
        print("possible first prints",firsts)
        assert firsts==["A5","B5","C3"]
        check_eight()
