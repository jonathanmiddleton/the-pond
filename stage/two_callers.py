"""Two callers. Run with Python 3.10 or later. No packages.
Use the P lines of nineteen-prints.txt. Do not run with assertions disabled.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from pathlib import Path


def readings():
    file = Path(__file__).with_name("nineteen-prints.txt")
    if not file.exists():
        file = file.parent.parent / "letters" / file.name
    q = {}
    for line in file.read_text().splitlines():
        if line.startswith("P "):
            _, k, s = line.split()
            assert len(s) == 19 and s[0] == "0"
            q[int(k)] = int(s[::-1], 2)
    assert len(set(q.values())) == 36
    return q


def boards(q):
    # The groups that can tell the members of one pair apart
    # cannot do the job for any of the other seven pairs.
    pairs = ((8, 12), (7, 9), (12, 15), (10, 15), (8, 13),
             (3, 5), (2, 4), (2, 3))
    sets = []
    for i, j in pairs:
        s = [m for m in q.values() if (m >> (i-1) ^ m >> (j-1)) & 1]
        assert s and not any(set(s).intersection(t) for t in sets)
        sets.append(s)
    for cols in product(*sets):
        mats = [sum((w >> i & 1) << j for j, w in enumerate(cols))
                for i in range(19)]
        if len(set(mats)) == 19:
            yield cols, mats


def candidates(mats):
    # Try all 5 out of 8. Partition the stars by their five answers.
    # One change can get to a blank place only from a neighbouring pile.
    for buttons in combinations(range(8), 5):
        flips = [1 << j for j in buttons]
        mask = sum(flips)
        piles = defaultdict(int)
        for i, word in enumerate(mats):
            piles[word & mask] |= 1 << i
        blank = set()
        for pile in list(piles):
            for bit in flips:
                if pile ^ bit not in piles:
                    blank.add(pile ^ bit)
        for goal in blank:
            near = sum(piles.get(goal ^ bit, 0) for bit in flips)
            if near.bit_count() < 7:
                continue
            # The other three answers have to distinguish seven callers.
            if len({m & ~mask for i, m in enumerate(mats) if near >> i & 1}) >= 7:
                yield buttons, goal, near


def possible(cols, mats):
    @cache
    def fits(stars, left):
        # Can ordinary readings on this side be finished in time?
        n = stars.bit_count()
        if n <= 1:
            return True
        if n > 2**left:
            return False
        for q in cols:
            a, b = stars & q, stars & ~q
            if a and b and fits(a, left-1) and fits(b, left-1):
                return True
        return False

    result = []
    for questions, goal, near in candidates(mats):
        def orders(stars, prefix, remaining):
            if not remaining:
                assert stars == 0
                yield prefix
                return
            for j in remaining:
                dark = goal >> j & 1
                follow = stars & (cols[j] if dark else ~cols[j])
                # Check the branch that goes AWAY from this blank.
                if fits(stars ^ follow, len(remaining)-1):
                    yield from orders(follow, prefix + ((j, dark),), remaining - {j})

        paths = list(orders((1 << 19)-1, (), set(questions)))
        if paths:
            result.append((near, paths))
    return result


def together(p, q):
    for (j, a), (k, b) in zip(p, q):
        if j != k:
            return False
        if a != b:
            return True
    return False


def count():
    sets = singles = pairs = 0
    overlap = Counter()
    for cols, mats in boards(readings()):
        sets += 1
        pages = possible(cols, mats)
        singles += len(pages)
        for (s, first), (t, second) in combinations(pages, 2):
            if any(together(a, b) for a in first for b in second):
                pairs += 1
                # Count every reachable name, even if some have the
                # very same last three answers and could not both be used.
                overlap[(s & t).bit_count()] += 1
    print(sets, "sets of buttons,", singles, "possible blanks,", pairs, "pairs")
    print("Names in common", dict(sorted(overlap.items())))
    assert sets == 4241 and pairs == 77 and max(overlap) == 4


if __name__ == "__main__":
    count()
