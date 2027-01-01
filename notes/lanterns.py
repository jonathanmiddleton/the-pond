"""The twelfth glass. Count conversations, including ties. Python 3.10+."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product

dates = range(3)
sizes = (5, 5, 5, 5, 5, 1, 2, 2)  # dozens, the ducks come sixth


def orders(mother, aunt):
    return tuple(sum(n for n, d in zip(sizes, mother + aunt) if d == i)
                 for i in dates)


def answer(mother, aunt):
    nights = orders(mother, aunt)
    if 0 in nights:
        return "."
    cost = sum(18 * min(4, n) + 15 * max(0, n - 4) for n in nights)
    return "P" if cost < 480 else "T" if cost == 480 else "S"


def play(mother, aunt, hide=False, exceptions=frozenset()):
    """Return the spoken lines in order. An opening by Aunt uses a set of dates."""
    if exceptions and len(set(aunt)) == 1 and aunt[0] in exceptions:
        return ("together",)
    start = ("go on",) if exceptions else ()
    if len(set(mother)) == 3:
        return start + ("all",)
    if len(set(mother)) == 1:
        if not hide:
            return start + ("one",)
        month = mother[0]
    else:
        month, = set(dates) - set(mother)
    n = (aunt[0] == month) + 2 * aunt[1:].count(month)
    if n <= 1:
        return start + (month, "at most one")
    if n >= 3:
        return start + (month, "more than two")
    last = ("only" if month in mother else "miss",) if hide else ()
    return start + (month, "two") + last


programmes = {(m, a): v for m in product(dates, repeat=5)
              for a in product(dates, repeat=3) if (v := answer(m, a)) != "."}


def check(number, hide=False, exceptions=frozenset()):
    pictures = {}
    visits = defaultdict(set)
    for (m, a), v in programmes.items():
        lines = play(m, a, hide, exceptions)
        assert pictures.setdefault(lines, v) == v
        visits[lines].add(a[0])
    assert len(pictures) == number
    assert all(w[:i] not in pictures for w in pictures for i in range(len(w)))
    narrowest = min(map(len, visits.values()))
    if hide:
        assert narrowest >= 2
    return Counter(map(len, visits.values()))


# A restriction to one actual book of each indicated kind.
mothers = [(1, 2, 2, 2, 2), (0, 2, 2, 2, 2), (0, 1, 1, 1, 1),
           (0,) * 5, (1,) * 5, (2,) * 5, (0, 1, 2, 2, 2)]
columns = "122 023 032 212 203 302 221 230 320".split()
aunts = [next(a for a in product(dates, repeat=3)
              if tuple((a[0] == i) + 2 * a[1:].count(i) for i in dates)
              == tuple(map(int, col))) for col in columns]
table = ["".join(answer(m, a) for a in aunts) for m in mothers]


def splits(mask):
    """Unordered nontrivial binary divisions. Leave the low bit on one side."""
    rest = mask & (mask - 1)
    part = rest
    while part:
        yield part, mask ^ part
        part = (part - 1) & rest


def paired(left, right, cols):
    # On the head for i, a conversation that could conceal the duck's date
    # must keep miss i and only i together. This constraint alone suffices.
    for i in dates:
        if (cols >> (3 * i)) & 1:
            both = (1 << i) | (1 << (3 + i))
            if left & both and right & both:
                return False
    return True


@cache
def minimum(rows, cols, keep=False):
    """A bit either divides rows or divides columns. An empty part costs zero."""
    possible = {table[i][j] for i in range(7) if (rows >> i) & 1
                for j in range(9) if (cols >> j) & 1} - {"."}
    if len(possible) <= 1:
        return len(possible)
    best = 64
    for left, right in splits(rows):
        if keep and not paired(left, right, cols):
            continue
        best = min(best, minimum(left, cols, keep) + minimum(right, cols, keep))
        if best == len(possible):
            return best
    for left, right in splits(cols):
        best = min(best, minimum(rows, left, keep) + minimum(rows, right, keep))
        if best == len(possible):
            return best
    return best


if __name__ == "__main__":
    print(len(programmes), "programmes", Counter(programmes.values()))
    assert len(programmes) == 5796
    for n in (11, 12, 13, 14):
        options = frozenset(dates) if n % 2 == 0 else frozenset()
        print(n, "pictures by number of possible dates", check(n, n >= 13, options))
    by_aunt = defaultdict(set)
    for (_, a), verdict in programmes.items():
        by_aunt[a].add(verdict)
    fixed = {a for a, choices in by_aunt.items() if len(choices) == 1}
    assert fixed == {(i,) * 3 for i in dates}
    assert all(by_aunt[a] == {"S"} for a in fixed)
    for mask in range(1, 8):
        check(12, exceptions={i for i in dates if (mask >> i) & 1})
    print("Aunt can tell on her own", sorted(fixed))
    for row in table:
        print(row[:3], row[3:6], row[6:])
    for keep in (False, True):
        bills = [minimum(r, 511, keep) for r in (63, 127)]
        print("six and seven rows", "keeping pairs" if keep else "ordinary", bills)
        assert bills == ([12, 13] if keep else [10, 11])
    aunt_first = min(minimum(127, a) + minimum(127, b) for a, b in splits(511))
    print("Aunt separates any of the nine columns at the start", aunt_first)
    assert aunt_first == 13
