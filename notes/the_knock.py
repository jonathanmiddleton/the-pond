"""A caller who knows a name, and a keeper who knows the list.
Teapot's answers are audible to both. All possible dance states are included.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product

names = "01234567"
room = names + "WK"
fold = "13305754"


def dances():
    sends = fold
    for i, x in enumerate(names[:4]):
        for j, y in enumerate(names[4:]):
            a, b = sends[i], sends[j + 4]
            garden = (set(names[:4]) - {x, a}, set(names[4:]) - {y, b}, {a, b})
            for flip in [True, False]:
                w, k = (x, y) if flip else (y, x)
                edges = {"".join(sorted(p)) for p in (*garden, (w, "W"), (k, "K"))}
                assert sorted("".join(edges)) == sorted(room)
                yield x + y, w, edges


def queries(lines):
    q = {}
    for pair in map("".join, combinations(room, 2)):
        yes = sum(1 << i for i, (_, _, edges) in enumerate(lines) if pair in edges)
        if yes:
            q[yes] = pair
    return q


def plant(lines, lists, depth):
    """Try all useful taps on each remaining set of dances, represented as a bit mask."""
    q = queries(lines)
    goals = {}
    for i, (pair, _, _) in enumerate(lines):
        g = "".join(y for y in pair if y in lists)
        goals[g] = goals.get(g, 0) | (1 << i)

    @lru_cache(None)
    def possible(s, d):
        n = sum(bool(s & x) for x in goals.values())
        if n < 2:
            return True
        if n > 2**d:
            return False
        mid = s.bit_count() // 2
        choices = sorted(
            {s & x for x in q if s & x and s & x != s},
            key=lambda z: abs(mid - z.bit_count()),
        )
        for yes in choices:
            if possible(s ^ yes, d - 1) and possible(yes, d - 1):
                return True
        return False

    return possible((1 << len(lines)) - 1, depth)


def maxima(lines, d):
    """A tree for a list also serves any subset."""
    good = set()
    for k in range(8, 0, -1):
        for p in combinations(names, k):
            label = "".join(p)
            if any(set(label) <= set(h) for h in good):
                continue
            if plant(lines, label, d):
                good.add(label)
    return sorted(good, key=lambda t: (-len(t), t))


def sealed(lines):
    # It suffices to give Wren the top guest for the upper bound.
    # A question about a host on this slice either does nothing or
    # coincides with a single guest check. Those checks and the
    # across-track questions work the same in both orders.
    rows = [d for d in lines if d[1] == d[0][0]]
    assert len(rows) == 16
    q = list(queries(rows))
    full = (1 << len(rows)) - 1
    mask = {
        x: sum(1 << i for i, (pair, _, _) in enumerate(rows) if x in pair)
        for x in names
    }
    assert all(v in q for v in mask.values())

    def split(parts, key):
        return [a for group in parts for a in (group & key, group & ~key) if a]

    def fixed(parts):
        return "".join(
            x for x, m in mask.items() if all(g & m in (0, g) for g in parts)
        )

    sizes = []
    for taps in range(1, 7):
        goods = set()
        for sub in combinations(q, taps):
            groups = [full]
            for key in sub:
                groups = split(groups, key)
            goods.add(fixed(groups))
        sizes.append(max(map(len, goods)))
    return sizes


tickets = list(dances())
red = "1246"
middle = ("01234", "01236", "14567", "24567")
long = ("012357", "034567")
one = (*long, red)
two = (*long, *middle)


def tag(x):
    # The on-platform question whose yes identifies x
    p = names[:4] if x < "4" else names[4:]
    return "".join(a for a in p if a not in [x, fold[int(x)]])


def ask_on(card, heard):
    if card == red:
        if len(heard) < 2:
            return tag("24"[len(heard)])
        if not heard[0] and len(heard) == 2:
            return tag("1")
        if not heard[1] and len(heard) == 2 + int(not heard[0]):
            return tag("6")
        return None
    top = card.startswith("0123")
    big = names[:4] if top else names[4:]
    small = "".join(x for x in card if x not in big)
    if not heard:
        return tag(small[0])
    if len(small) == 1 or heard[0]:
        # The first yes about any of the first three settles the whole platform
        if any(heard[1:]) or len(heard) == 4:
            return None
        return tag(big[len(heard) - 1])
    if len(heard) == 1:
        return tag(small[1])
    if len(heard) == 2:
        # One guest on the small side is settled or two
        # indistinguishable names remain. In either case the send is known.
        point = ("4" if top else "0") if heard[1] else ("5" if top else "3")
        return "".join(sorted([point, ("3" if top else "5")]))
    if len(heard) == 3:
        return tag(("1" if top else "4") if heard[2] else ("0" if top else "5"))
    assert len(heard) == 4


def interview(card, dance):
    steps = []
    while (q := ask_on(card, [v for k, v in steps])) is not None:
        steps.append((q, int(q in dance[2])))
        assert len(steps) <= 4
    return tuple(steps)


def groups(card):
    paths = defaultdict(set)
    for d in tickets:
        paths[interview(card, d)].add((d[0], d[1]))
    full = {}
    for trace, worlds in paths.items():
        visible = {"".join(y for y in meal if y in card) for meal, w in worlds}
        assert len(visible) == 1
        for pair, w in worlds:
            other = next(v for v in pair if v != w)
            assert (pair, other) in worlds
        goal = visible.pop()
        assert goal not in full
        full[goal] = (trace, worlds)
    return full


def performance(deck):
    board = defaultdict(list)
    for x in names:
        usable = [p for p in deck if x in p]
        assert len(usable) == len(deck) * 2 // 3
        for signal, d in product(usable, tickets):
            obs = (signal, interview(signal, d))
            board[obs].append((x, d[0]))
    n = sum(map(len, board.values()))
    name = meal = certain = 0
    worst = F(0)
    for (k, t), lot in board.items():
        who = Counter(x for x, y in lot)
        eat = Counter(y for x, y in lot)
        assert sorted(who) == list(k) and len(set(who.values())) == 1
        name += max(who.values())
        meal += max(eat.values())
        worst = max(worst, F(max(who.values()), len(lot)))
        certain += len(lot) * (len(eat) == 1)
    print(
        n,
        "paths. Caller",
        F(name, n),
        "worst",
        worst,
        "meal",
        F(meal, n),
        "certain",
        F(certain, n),
    )
    return F(name, n), worst, F(meal, n), F(certain, n)


def cost(classes):
    r, c = [len(set(classes) & set(s)) for s in (names[:4], names[4:])]

    def single(n):
        return n if n < 3 else 4

    letters = min(r + 1, 4) * min(c + 1, 4)
    cert = single(r) * single(c)
    return F(letters, 16), F(cert, 16)


def audit():
    for i, h in enumerate([one, two]):
        for slip in h:
            paths = groups(slip)
            chance, certain = cost(slip)
            assert F(len(paths), 16) == chance
            assert F(sum(len(w) == 2 for t, w in paths.values()), 16) == certain
            print(
                slip,
                len(paths),
                Counter(len(t) for t, w in paths.values()),
                chance,
                certain,
            )
        assert (
            performance(h)
            == [
                (F(3, 16), F(1, 4), F(45, 64), F(7, 16)),
                (F(3, 16), F(1, 5), F(19, 32), F(11, 32)),
            ][i]
        )
    possible = maxima(tickets, 4)
    valid = []
    for s in range(1, 256):
        card = "".join(x for j, x in enumerate(names) if s >> j & 1)
        if not any(set(card) <= set(q) for q in possible):
            continue
        score = sum(1 + int(x in red) for x in card)
        assert score <= 8
        if score == 8:
            assert card in set(one + two)
        guess, certain = cost(card)
        assert certain + F(15, 2 * len(card)) >= F(7, 4)
        assert guess + F(15, 2 * len(card)) >= 2
        valid.append(card)
    print(len(valid), "usable lists")


def verify():
    if not __debug__:
        raise RuntimeError("Please run with assertions on.")
    assert len(tickets) == 32
    for x in names:
        assert all((tag(x) in g) == (x in pair) for pair, w, g in tickets)
    lengths = []
    for taps in range(1, 7):
        cards = maxima(tickets, taps)
        lengths.append(len(cards[0]))
        if taps == 4:
            assert {x for x in cards if len(x) == 6} == set(long)
        print(taps, "taps", dict(sorted(Counter(map(len, cards)).items())))
    print("Listen", lengths)
    assert lengths == [1, 2, 4, 6, 8, 8]
    without = sealed(tickets)
    print("Sealed", without)
    assert without == [1, 2, 4, 5, 6, 8]
    play = next(t for t in tickets if t[:2] == ("14", "1"))
    prefix = (("01", 0), ("67", 1))
    assert interview(red, play) == prefix + (("02", 1),)
    assert interview("24567", play) == prefix
    for card in (red, "24567"):
        at_door = [t for t in tickets if interview(card, t)[:1] == prefix[:1]]
        early = [x for x in card if len({x in t[0] for t in at_door}) == 1]
        print("First No", card, "can lift", early)
        assert early == ["2"]
    audit()


if __name__ == "__main__":
    verify()
