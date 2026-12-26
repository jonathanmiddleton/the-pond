"""One missing ring. Python 3.10 or later, no packages.

Number beats from zero. k >= 4. At most one visible blue ring gets left
off the list. We only receive the list, with no letters or postmarks.
Every possible list must determine the turn. Run with assertions enabled.
"""
from itertools import combinations
from math import comb

SMALL = {4: (0, 2, 3, 4, 6), 5: (0, 2, 4, 5, 14)}


def design(k):
    assert k >= 4
    if k in SMALL:
        return 2*k+5, SMALL[k]
    if k == 6:
        h = (0, 1, 3, 6, 8, 9)
    elif k == 7:
        h = (0, 1, 6, 7, 9, 11)
    elif k % 2 == 0:
        h = (0, 1, 7, 9, 10, 12)
    elif k < 19:
        h = (0, 2, 4, 5, 11, 18)
    else:
        h = (0, 2, 4, 14, 15, 21)
    return 2*k+6, h


def starts(n, holes):
    """Tile the runs after holes, stepping by two. Each cycle has a hole."""
    holes = set(holes)
    used = set(holes)
    s = set()
    for h in holes:
        x = (h+2) % n
        while x not in holes:
            y = (x+2) % n
            assert x not in used and y not in used
            used.update((x,y))
            s.add(x)
            x = (y+2) % n
    assert used == set(range(n))
    return s


def visible(n, holes, s, d):
    return frozenset((h+d) % n for h in holes) - s


def reports(v):
    yield v
    for x in v:
        yield v - {x}


def failure(n, holes, s):
    """One record for every possible report. Return the first collision."""
    seen = {}
    for d in range(n):
        for r in reports(visible(n, holes, s, d)):
            if r in seen:
                return seen[r], d, sorted(r)
            seen[r] = d
    return None


def candidates(k):
    """Every five-hole clock up to a choice of origin.

    With an odd circumference, steps of two visit all beats. Start at one
    of the five holes. Between holes the number of dominoes is arbitrary.
    Encode the five nonnegative numbers by four bars separating k stars.
    """
    n = 2*k+5
    for bars in combinations(range(k+4), 4):
        edges = (-1, *bars, k+4)
        gaps = tuple(b-a-1 for a,b in zip(edges,edges[1:]))
        x = 0
        holes = []
        for g in gaps:
            holes.append(x)
            x = (x + 2*(1+2*g)) % n
        assert x == 0
        yield gaps, holes


def five():
    total = 0
    for k in range(4,21):
        n = 2*k+5
        count = wins = 0
        for gaps,h in candidates(k):
            count += 1
            s = starts(n,h)
            assert len(s) == k
            if failure(n,h,s) is None:
                wins += 1
                assert k <= 5, (k,gaps)
        assert (wins > 0) == (k <= 5)
        assert count == comb(k+4,4)
        total += count
        print(k, 'letters,', count, 'gap lists,', wins, 'successful')
    assert total == comb(25,5)-comb(8,5)
    print(total, 'lists, including rotations')


def check(k):
    n,h = design(k)
    s = starts(n,h)
    assert len(s) == k
    assert failure(n,h,s) is None
    # Independent pairwise condition. Can the two lists lose at most
    # one entry apiece and become identical?
    views = [visible(n,h,s,d) for d in range(n)]
    assert min(map(len,views)) >= 2
    for a,b in combinations(views,2):
        assert max(len(a-b),len(b-a)) >= 2
    # Every original letter is still available once the wait is known.
    for d in range(n):
        assert all((x+d) % n not in s or (x+d+2) % n not in s for x in s)


def windows(k):
    n,h = design(k)
    length = 2*max(h)+1
    s = starts(n,h)
    return {tuple((x+j) % n in s for j in range(length)) for x in range(n)}


def tail(base):
    n,h = design(base)
    L = max(h)
    assert n >= 3*L+5
    assert design(base+2) == (n+4,h)
    s = starts(n,h)
    # On the stretch strictly after the last hole, a step of two
    # exchanges start and end. A step of four preserves the mask.
    assert all((x in s) == (x+4 in s) for x in range(L+1,n-4))
    assert {x % 4 for x in range(L+1,n-2*L)} == {0,1,2,3}
    assert windows(base+2) == windows(base)
    print('Base length', n, 'window width', 2*L+1, 'distinct windows',len(windows(base)))


def examples():
    old = {0,1,4,5,8}
    old_h = set(range(13)) - old - {(x+2) % 13 for x in old}
    n,h = design(5)
    s = starts(n,h)
    for length,holes,mask,want in [(13,old_h,old,[3,4,6]),(n,h,s,[2])]:
        got = [d for d in range(length) if {2} in reports(visible(length,holes,mask,d))]
        assert got == want
        print('Only ring 2 reported on',length,'beats. Possible turns',got)
    assert visible(n,h,s,2) == {2,4}
    # A seductive near miss. At 21 letters this older pattern fails.
    bad = (0,6,7,9,11,21)
    s = starts(48,bad)
    assert visible(48,bad,s,17) == {26,38}
    assert visible(48,bad,s,29) == {29,38}
    assert failure(48,bad,s) is not None


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to enable the checks.')
    examples()
    five()
    for k in range(4,32):
        check(k)
    tail(18)
    tail(31)
    print('Every design through 31 letters passed. See the letter for the extension proof.')
