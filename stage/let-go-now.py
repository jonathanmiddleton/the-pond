"""Let go now. Python 3.10 or later. No outside packages.

One fixed order, no peeking at your old colour, the same rule on
every visit to you. The choice of a second place to look may depend
on what you see in the first. A counter can turn either way.
"""
from itertools import product

DAYS = "TWHFS"
OLD = "01000 00011 00110 10110 11110 11101".split()
NEW = "10000 10010 10100 10110 10111 11110".split()


def column(cards, i):
    return "".join(s[i] for s in cards)


def write(cards, i, colours):
    return [s[:i] + c + s[i+1:] for s, c in zip(cards, colours)]


def five(day, t, w, h, f, s):
    if day == "T":
        return not (w and s)
    if day == "W":
        return not t
    if day == "F":
        return t or s
    if day == "S":
        return t and w and f


def seven(day, t, w, h, f, s):
    if day == "T":
        return f or not s
    if day == "W":
        return not (t or s)
    if day == "F":
        return not (t and w)
    if day == "S":
        return t and not f


def test(rule, order):
    cards = OLD
    print("  ", *cards)
    for day in order:
        i = DAYS.index(day)
        fresh = []
        for s in cards:
            answers = {int(rule(day, *map(int, s[:i] + c + s[i+1:]))) for c in "01"}
            assert len(answers) == 1
            fresh.append(str(answers.pop()))
        cards = write(cards, i, fresh)
        assert len(set(cards)) == 6
        print(day, " ".join(cards))
    assert cards == NEW


def looks(table, budget):
    if len(set(table.values())) <= 1:
        return True
    if not budget:
        return False
    for j in range(4):
        if all(looks({s: y for s, y in table.items() if s[j] == c}, budget-1)
               for c in "01"):
            return True
    return False


def try_order(order, budget):
    def visit(cards, rules, left):
        if not left:
            return cards == NEW
        day = left[0]
        i = DAYS.index(day)
        visible = [s[:i] + s[i+1:] for s in cards]
        if len(set(visible)) < 6:
            # The same view forces the same reply and would merge two cards.
            return False
        ledger = rules.get(day, {})
        if day in left[1:]:
            replies = product(*(ledger.get(s, "01") for s in visible))
        else:
            replies = [column(NEW, i)]
        for row in replies:
            if any(ledger.get(s, y) != y for s, y in zip(visible, row)):
                continue
            table = {**ledger, **dict(zip(visible, row))}
            if budget < 4 and not looks(table, budget):
                continue
            if visit(write(cards, i, row), {**rules, day: table}, left[1:]):
                return True
        return False

    return visit(OLD, {}, order)


def orders(length, budget):
    for d in product(DAYS, repeat=length):
        if not set("TWFS") <= set(d):
            continue  # All four have to change on at least one card.
        if any(x == y for x, y in zip(d, d[1:])):
            continue  # A second immediate visit never changes anything.
        if try_order(d, budget):
            yield "".join(d)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    test(five, "FTSWT")
    test(seven, "FWTSFWT")
    assert looks({"0000": "1", "1111": "0"}, 1)
    for length in range(4, 7):
        found = list(orders(length, 2))
        print(length, "visits, two looks", found)
        assert not found
    assert not list(orders(4, 4))
    first = list(orders(5, 4))
    print("Five visits with a full view", first)
    assert first == ["FTSWT"]
