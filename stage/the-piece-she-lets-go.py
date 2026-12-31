"""The piece she lets go. Python 3.10 or later. Standard library."""
from collections import Counter
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Please enable assertions.")

LINES = {
    "":    ("12378", "day",  "238"),
    "1":   ("13",    "248",  "178"),
    "2":   ("2",     "378",  "17"),
    "3":   ("27",    "3",    "138"),
    "12":  ("3",     "1278", "278"),
    "13":  ("27",    "6",    "128"),
    "23":  ("18",    "6",    "127"),
    "123": ("12378", "day",  "3"),
}
DAYS = 9, 23, 30
FIRST = {"1245", "1346", "2356"}
LAST = {"1257", "2457"}


def parity(word, places):
    return sum(word[int(i)-1] for i in places) % 2


def toast(word):
    key = "".join(str(i) for i in (1, 2, 3) if word[i-1] != word[i+2])
    count, left, right = LINES[key]
    read = right if parity(word, count) else left
    if read == "day":
        return 23
    return 30 if parity(word, read) else 9


def box(word):
    total = sum(2**j * parity(word, places)
                for j, places in enumerate(("1357", "1256", "1234", "12345678")))
    return 9 if total < 7 else 23 if total < 9 else 30


def tables(word):
    if parity(word, "12345678"):
        return 23 if not any(parity(word, v) for v in ("2587", "3567", "4867")) else 30
    return 23 if not any(parity(word, v) for v in ("2468", "3478", "5678")) else 9


def inspect(draw):
    print(draw.__name__)
    lists = {w: draw(w) for w in product((0, 1), repeat=8)}
    turns = sum(d != lists[tuple(1-a for a in w)] for w, d in lists.items())
    print("Changed on flipping", turns)
    if draw != tables:
        assert turns == (224 if draw == toast else 0)
    changed = set()
    middle = set()
    for k in range(5):
        for t in combinations(range(8), k):
            key = "".join(str(i+1) for i in t)
            tally = Counter((tuple(w[i] for i in t), d) for w, d in lists.items())
            base = tuple((1 << (4-k))*s for s in (7, 2, 7))
            even = tuple(tally[(1,)*k, d] for d in DAYS)
            # The all-heads tally is the even case on four.
            if k < 4:
                assert even == base
            if even != base:
                changed.add(key)
                if draw == tables:
                    assert even[1] in (1, 3)
                if even[1] != 2:
                    middle.add(key)
                print(key, even)
            for u in product((0, 1), repeat=k):
                actual = tuple(tally[u, d] for d in DAYS)
                assert actual == (even if sum(u) % 2 == 0 else
                                  tuple(2*x-y for x, y in zip(base, even)))
                if draw == toast and k == 4:
                    assert even == ((6, 4, 6) if key in FIRST else
                                    (6, 2, 8) if key in LAST else (7, 2, 7))

    # Count the possible fourth looks with news after each triple.
    options = Counter()
    middle_options = Counter()
    for i, j, k in combinations(range(8), 3):
        seen = {str(t+1) for t in (i, j, k)}
        fourths = {next(iter(set(s)-seen)) for s in changed if seen <= set(s)}
        options[len(fourths)] += 1
        middle_options[sum(seen <= set(s) for s in middle)] += 1
        if draw == box:
            assert fourths == {str(1+(i ^ j ^ k))}
    print("With news", len(changed), "without", 70-len(changed))
    print("Options", dict(sorted(options.items())))
    print("For 23", len(middle), "fours", dict(sorted(middle_options.items())))
    if draw == toast:
        assert changed == FIRST | LAST and options == {0: 39, 1: 14, 2: 3}
    elif draw == tables:
        assert len(changed) == 28 and options == middle_options == {2: 56}
    else:
        assert middle_options == {0: 28, 1: 28}
        assert len(changed) == 14 and options == {1: 56}


def pay(marks):
    # Apart from the constant, all odd coefficients in an end account.
    return {s for s in range(256)
            if (int(s.bit_count() > 4) +
                sum(t & s == t for t in marks)) % 2}


def odd_figures():
    assert [sum(comb(n, k) for k in range(5)) for n in range(5, 9)] == [
        31, 57, 99, 163]
    # Set the pairs at 12, 34 and 56. The two loose places are 78.
    a, b, c, loose = 3, 12, 48, 192
    t = {a | b, a | c, b | c}
    assert [len(pay(z)) for z in [set(), {a | b, a | c}, t]] == [93, 73, 59]
    results = {}
    for d in range(256):
        if d.bit_count() != 4 or d in t:
            continue
        pairs = tuple(sorted(((d & x).bit_count() for x in (a, b, c)), reverse=True))
        shape = pairs + ((d & loose).bit_count(),)
        two = sorted(len(pay((t-{x}) | {d})) for x in t)
        total = len(pay(t | {d}))
        assert results.setdefault(shape, (two, total)) == (two, total)
        assert min(two) >= 63
        if total <= 63 and total % 4 == 3:
            assert shape == (2, 0, 0, 2) and total == 59
    assert len(results) == 5
    for shape, counts in sorted(results.items(), reverse=True):
        print(shape, counts)
    for marks in [t, t | {a | loose}]:
        for s in pay(marks)-t:
            if s.bit_count() % 2:
                assert s & loose
            else:
                assert s & loose == loose


if __name__ == "__main__":
    inspect(toast)
    inspect(box)
    inspect(tables)
    renumber = [0, 1, 2, 4, 3, 6, 7, 5]
    for s in ("1234", "1256", "1278", "1357", "1368", "1458", "1467"):
        v = 0
        for c in s:
            v ^= renumber[int(c)-1]
        print(s, "".join(t for j, t in enumerate("RBK") if v >> j & 1))
        assert v
    odd_figures()
