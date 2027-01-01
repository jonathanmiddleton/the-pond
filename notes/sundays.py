"""Counting with a loose cup. Run with Python 3.10 or later and assertions on."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product

names = "01234567"
high, low = names[:4], names[4:]
sends = dict(zip(names, "13305754"))


def dances():
    # A breakfast has a top guest, a bottom guest and a choice of host order.
    for u, v in product(high, low):
        a, b = sends[u], sends[v]
        outside = set(high) - {u, a}, set(low) - {v, b}, {a, b}
        for w, k in ((u, v), (v, u)):
            couples = [*outside, (w, "W"), (k, "K")]
            edges = ["".join(sorted(x)) for x in couples]
            assert sorted("".join(edges)) == sorted(names + "WK")
            yield u + v, w, frozenset(edges)


rows = list(dances())
all_rows = frozenset(range(len(rows)))
taps = {
    q: frozenset(i for i, (_, _, dance) in enumerate(rows) if q in dance)
    for q in map("".join, combinations(names + "WK", 2))
}


def subsets(s):
    for n in range(1, len(s) + 1):
        yield from map("".join, combinations(s, n))


@cache
def unsure(group):
    """Names whose destinations still differ across the remaining dances."""
    options = [set(rows[i][0]) for i in group]
    return set.union(*options) - set.intersection(*options)


@cache
def forks(group):
    # A tap with a foregone conclusion can be omitted.
    return {(a, group - a) for y in taps.values() if (a := group & y) and a != group}


def none():
    return 0, 0, 0, frozenset(), frozenset()


def score(group, lift, details):
    if not lift:
        return none()
    # Exactly one of the names lifting can be guessed, on each of these dances.
    meals = Counter(rows[i][0] for i in group)
    certain = len(meals) == 1
    return (
        len(group),
        len(lift) * len(group) * certain,
        len(lift) * max(meals.values()),
        group if details and len(lift) == 4 else frozenset(),
        frozenset(product(group, lift)) if details and certain else frozenset(),
    )


def add(a, b):
    return a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] | b[3], a[4] | b[4]


@cache
def visit(group, active, left, details):
    """Each row is a possible dance. The active names have heard the same replies."""
    if not active:
        return {none()}
    if left == 0 or len(active) == 1:
        return set()
    choices = set()
    for yes, no in forks(group):
        y = active & unsure(yes)
        n = active & unsure(no)
        if len(active - y) == 1 or len(active - n) == 1:
            continue
        a = visit(yes, y, left - 1, details)
        if not a:
            continue
        b = visit(no, n, left - 1, details)
        if not b:
            continue
        at_tap = add(score(yes, active - y, details), score(no, active - n, details))
        for i, j in product(a, b):
            choices.add(add(at_tap, add(i, j)))
    if details and choices:
        # Callers' scores add. Keep every way of reaching the minimum.
        best = min(r[0] for r in choices)
        choices = {r for r in choices if r[0] == best}
    return choices


def census():
    usable = set()
    for card in subsets(names):
        ways = visit(all_rows, frozenset(card), 4, False)
        if not ways:
            continue
        usable.add(card)
        if len(card) == 2:
            assert {a for a, *_ in ways} == {32}
            assert all(b >= 0 and c >= 16 for _, b, c, *_ in ways)
            assert any(r[:3] == (32, 0, 16) for r in ways)
        else:
            assert {a for a, *_ in ways} == {63, 64}
            assert {(b, c) for a, b, c, *_ in ways if a == 63} == {
                (26, 62),
                (30, 66),
                (34, 74),
                (42, 70),
            }
            assert all(b >= 16 and c >= 48 for a, b, c, *_ in ways if a == 64)
        print(card, len(ways), "different totals. Best", min(r[:3] for r in ways))
    assert usable == {high, low} | {
        x + y for side in (high, low) for x, y in combinations(side, 2)
    }


def count_pages():
    possible = visit(all_rows, frozenset(high), 4, True)
    books = defaultdict(set)
    for a, b, c, same, write in possible:
        assert a == 63 and len(same) == 1 and len(write) == b
        (i,) = same
        books[i].add(write)
    assert set(books) == {i for i, (pair, w, _) in enumerate(rows) if pair[1] in "57"}
    fixed = {
        (i, name)
        for i, (pair, w, _) in enumerate(rows)
        if pair[0] in "12" and pair[1] in "57"
        for name in "12"
    }
    assert len(fixed) == 16
    for i, orders in sorted(books.items()):
        special, w, _ = rows[i]
        b = special[1]
        more = {
            (j, name)
            for j, (p, _, _) in enumerate(rows)
            if p[0] in "03" and p[1] == b
            for name in "03"
        }
        minimum = fixed | more | {(i, name) for name in high}
        assert len(minimum) == 26
        assert set.intersection(*map(set, orders)) == minimum
        assert minimum in orders
        assert sorted(map(len, orders)) == [26, 30, 30, 30, 30, 34, 42]
        for page in orders:
            account = Counter(rows[d][0][1] for d, x in page)
            assert account[b] == 18
            assert account["5"] + account["7"] >= 26
            assert account["4"] <= 8 and account["6"] <= 8
        print("All four at once", special, "with Wren having", w, "lists", len(orders))
    assert (
        set.intersection(*(set(l) for group in books.values() for l in group)) == fixed
    )
    return books


def check(x):
    side = high if x in high else low
    return "".join(y for y in side if y not in (x, sends[x]))


def policy(heard, extra=False):
    # Top platform, with Zero and Wren as the early way out.
    if not heard:
        return "46"
    if heard[0]:
        if len(heard) == 1:
            return "0W"
        if len(heard) == 2:
            return "37"
        return check("1" if heard[-1] else "0")
    if len(heard) == 1:
        return "35"
    if heard[1]:
        if extra and len(heard) == 2:
            return "4W"
        return check("1")
    if len(heard) == 2:
        return "34"
    return check("1" if heard[-1] else "0")


def act(card, ask):
    transcripts = defaultdict(list)
    for person, i in product(card, range(32)):
        replies = []
        remaining = all_rows
        while person in unsure(remaining):
            q = ask(tuple(answer for key, answer in replies))
            answer = q in rows[i][2]
            replies.append((q, answer))
            assert len(replies) <= 4
            remaining = (remaining & taps[q]) if answer else (remaining - taps[q])
        transcripts[tuple(replies)].append((i, person))
    callers = pairs = 0
    special = set()
    book = set()
    for events in transcripts.values():
        who = Counter(x for i, x in events)
        meals = Counter(rows[i][0] for i, x in events)
        assert len(who) >= 2
        callers += max(who.values())
        pairs += max(meals.values())
        if len(who) == 4:
            special.update(i for i, x in events)
        if len(meals) == 1:
            book.update(events)
    return callers, len(book), pairs, frozenset(special), frozenset(book)


def perform():
    if not __debug__:
        raise RuntimeError("Please run with assertions on.")
    assert len(rows) == 32
    census()
    books = count_pages()
    for side in [high, low]:
        for u, v in combinations(side, 2):
            others = [check(x) for x in side if x not in (u, v)]
            order = others + [check(u)]
            assert act(u + v, lambda h, seq=order: seq[len(h)])[:3] == (
                32,
                0,
                16,
            )
    flip = dict(zip("01237465WK", "74650123WK"))
    assert all(flip[sends[x]] == sends[flip[x]] for x in names)
    little = act(high, policy)
    big = act(high, lambda h: policy(h, True))
    for v, want in ((little, (63, 26, 62)), (big, (63, 30, 66))):
        print("As played", v[:3])
        assert v[:3] == want
        (i,) = v[3]
        assert rows[i][:2] == ("05", "0") and v[4] in books[i]
    assert (
        act(low, lambda h: "".join(sorted(flip[x] for x in policy(h))))[:3]
        == little[:3]
    )
    assert little[4] < big[4]
    added = {
        (i, x)
        for i, (p, w, _) in enumerate(rows)
        if p in ("14", "24") and w == "4"
        for x in "12"
    }
    assert big[4] - little[4] == added
    print("Four’s new drawings", sorted((rows[i][0], rows[i][1], x) for i, x in added))
    print("All checks passed")


if __name__ == "__main__":
    perform()
