"""The last buttonhole, by Reed. Run with Python 3 and no arguments.

Check the little dials, pack real examples, do the bill and count all the
lengths of the tape through the millionth night. No random samples.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product

M = 3**4
K = 7**3
PLACES = 2**11
NIGHTS = (7 * 3**3, 7**2 * 3**2, 7**3 * 3, 7**3)
DAYS = 1_000_000


def ticket(difference, third):
    """Number I, N, ? as 0, 1, 2. Ticket sectors are 0..2, 3..5 and 6."""
    assert 0 < difference < 8 and 0 <= third < 3
    if difference == 7:
        return third, 6
    for q in range(3):
        mark = 4 >> q
        if difference == mark:
            return q, third
        if difference == (mark | (4 >> ((q + 1) % 3))):
            return q, 3 + third
    raise ValueError(difference)


def relative(pointers):
    return tuple((v - pointers[0]) % 7 for v in pointers[1:])


def dials():
    for own in range(8):
        table = Counter()
        for other in range(8):
            if own == other:
                continue
            for trit in range(3):
                q, t = ticket(own ^ other, trit)
                assert ticket(other ^ own, trit) == (q, t)
                assert (own ^ other) & (4 >> q)
                table[q, t] += 1
        assert table == Counter(product(range(3), range(7)))
    turns = Counter((relative(p), i, p[i])
                    for p in product(range(7), repeat=4) for i in range(4))
    assert len(turns) == K * 4 * 7 and set(turns.values()) == {1}
    print("Seven tickets at each question. All four dials turn freely.")


def bags(size):
    """Bags of weight 2**level. One or two at each level, lightest first."""
    level = 0
    while size:
        faces = 2 if size % 2 == 0 else 1
        for face in range(faces):
            yield level, face
        size = (size - faces) // 2
        level += 1


def transfer(step, size):
    """step is the number of quiet transfers since the last payment."""
    total = K * size
    d = 0
    if step >= 6:
        if step == 6:
            assert size == 5073
        assert 5073 * (step - 5)**2 <= size < 10146 * (step - 5)**2
        target = 5073 * (step - 4)**2
        while total // (M << (d + 1)) >= target:
            d += 1
    new, left = divmod(total, M << d)
    if step < 6:
        assert new >= 4 * size and left < M
    else:
        assert target <= new < 2 * target and d <= 3 and left < 648
    return new, left, d


def pack(step, size):
    """One deterministic assignment of old possibilities to new ones.

    An input is an old (level, face) and the three relative readings
    numbered 0..342. The output is an order for four mornings numbered
    0..80 and a new (level, face), or (None, leftover label). On a
    leftover start a fresh reserve of size one. In steps 0..5 use the
    label as your initial number in a range of size left. Later ignore it.
    """
    new, left, shift = transfer(step, size)
    old = defaultdict(list)
    want = defaultdict(list)
    for b in bags(size):
        for r in range(K):
            old[b[0]].append([(b, r)])
    for b in bags(new):
        for order in range(M):
            want[b[0] + shift].append((order, b))
    if step < 6:
        want[0].extend((None, u) for u in range(left))
    else:
        for b in bags(left):
            want[b[0]].append((None, b))

    plan = {}
    carry = []
    for level in range(1 + max(max(old), max(want))):
        pieces = old[level] + carry
        targets = want[level]
        assert len(pieces) >= len(targets)
        for piece, target in zip(pieces, targets):
            for atom in piece:
                assert atom not in plan
                plan[atom] = target
        tail = pieces[len(targets):]
        assert len(tail) % 2 == 0
        carry = [a + b for a, b in zip(tail[::2], tail[1::2])]
    assert not carry

    # Read back the assignment independently, adding the exact weights.
    got = Counter()
    for b in bags(size):
        for r in range(K):
            got[plan[b, r]] += 1 << b[0]
    for b in bags(new):
        for order in range(M):
            assert got.pop((order, b)) == 1 << (b[0] + shift)
    assert sum(got.values()) == left
    assert all(key[0] is None for key in got)
    if step < 6:
        assert got == Counter((None, u) for u in range(left))
    return plan


def examples():
    chosen = set(range(12)) | {20, 54, 282, 1000, 208543, 229222, 249999}
    size = 1
    count = 0
    for step in range(max(chosen) + 1):
        if step in chosen:
            count += len(pack(step, size))
            # Repeated faces give the heavier bags a single identity each.
        size, _, _ = transfer(step, size)
    print(len(chosen), "complete transfers read back,", count, "input settings.")


def first_terms(size, count):
    data = [(size << i) % M for i in range(count)]
    s = sum(F(n, 1 << i) for i, n in enumerate(data))
    return (s + F(160, 1 << count)) / size


def bill():
    assert first_terms(1, 13) == F(7743, 1024) < F(121, 16)
    assert first_terms(19, 9) == F(4565, 1216) < F(19, 5)
    chance = F(19, 343) + F(80, 3 * 343) + F(1, 1024)
    extra = F(19, 343) * F(19, 5) + F(160, 3 * 343) + F(8, 1024)
    assert chance < F(1, 7) and extra < F(3, 8)
    high = first_terms(1, 13) + extra / (1 - chance)
    print("Lifetime upper bound", high, "tosses, below eight.")
    assert high < 8


def sum_holes(count):
    full, rest = divmod(count, PLACES)
    return PLACES * full * (full + 1) // 2 + (full + 1) * rest


def tape():
    # Every reset starts this sequence again. The third night of a
    # four always gives the largest list and the greatest mean for that
    # size. There are 1029 equally likely possibilities alongside each bag.
    crowd = max(NIGHTS)
    size = 1
    peak = 0
    worst = F(0)
    from_hole = 42 * PLACES
    for step in range(DAYS // 4):
        slots = list(bags(size))
        length = crowd * len(slots)
        assert length <= 49 * PLACES
        assert sum(1 << level for level, _ in slots) == size
        # In descending weight order, place the 1029 items of one
        # bag just after all the items belonging to earlier bags.
        weighted = 0
        prev = 0
        far = 0
        for i, (level, face) in enumerate(reversed(slots), 1):
            total = sum_holes(i * crowd)
            weighted += (total - prev) << level
            prev = total
            if length > from_hole:
                cut = max((i - 1) * crowd, from_hole)
                far += max(0, i * crowd - cut) << level
        den = size * crowd
        assert weighted * 1024 <= den * 2058
        if worst.denominator * weighted > worst.numerator * den:
            worst = F(weighted, den)
        if length > peak:
            peak = length
        if length > from_hole:
            assert length <= 43 * PLACES
            assert len(slots) * max(NIGHTS[:2] + NIGHTS[3:]) <= from_hole
            print("Night", 4 * step + 3, "hole 43, chance", F(far, den))
        size, _, _ = transfer(step, size)
    print("For", DAYS, "mornings, largest list", peak)
    print("Greatest mean hole number", worst, "or", float(worst))
    assert peak == 87465 and worst == F(6338229809, 3156355629)


if __name__ == "__main__":
    dials()
    bill()
    examples()
    tape()
