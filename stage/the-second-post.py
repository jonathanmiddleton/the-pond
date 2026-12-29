"""The second post. Use Python 3.10 or newer. No other packages.
Two rounds for the street in Two mistakes running.
T W H F stand for Tuesday, Wednesday, Thursday and Friday.
"""
from collections import Counter, deque
from itertools import product

N, Y = False, True
days = "TWHF"
books = tuple(product("TL", repeat=2))
histories = tuple(product(books, repeat=2))


def our_card(tuesday, wednesday, old):
    t, w, h, f = old
    a, b = tuesday
    c, d = wednesday
    t1 = (a != b) != (w != f)
    if h == (d == "T"):
        w1 = h if c == d else t
    else:
        w1 = h == f
    return t1, w1, w != f, w != h


def fold(tuesday, wednesday, old):
    t, w, h = old
    a, b = tuesday
    c, d = wednesday
    t1 = (a != b) != (w and h)
    w1 = N if c == d else (t if d == "T" else h)
    return t1, w1, t != w


def tickets():
    """One girl on Wednesday. The spare goes home unused that evening."""
    dairy = "111111777777"
    stair = "188884722224"

    def morning(i, lid, boy):
        milkman = "T" if dairy[i] == "1" else "L"
        number = stair[i]
        word = "T" if boy == 14 else "L"
        if number == "4":
            return (milkman, lid), word
        wrote = "T" if number in "18" else "L"
        if number in "17":
            lid = "L" if word == "T" else "T"
        return (milkman, wrote), lid

    counts = {orders: Counter() for orders in histories}
    for boy, lid, i, j in product([14, 16], "TL", range(12), range(12)):
        first, left = morning(i, lid, boy)
        second, _ = morning(j, left, 14)
        counts[first, second][boy] += 1
    assert sum(c.total() for c in counts.values()) == 576
    return counts


def explore(answer, size, clean_round, old_round):
    counts = tickets()
    forms = tuple(product((N, Y), repeat=size))
    slots = range(size)
    final = []
    steps = []
    envelopes = {}
    for orders in histories:
        next_answers = [answer(*orders, form) for form in forms]
        fixed, = [a for a, b in zip(forms, next_answers) if a == b]
        final.append(forms.index(fixed))
        envelopes.setdefault(fixed, Counter()).update(counts[orders])
        if size == 4:
            name = 16 if fixed[0] else 14
            assert counts[orders][name] > counts[orders][30 - name]
            assert fixed[3] == (len(counts[orders]) == 1)
        calls = []
        for k in slots:
            visits = []
            for old, new in zip(forms, next_answers):
                visits.append(forms.index(old[:k] + (new[k],) + old[k+1:]))
            calls.append(visits)
        steps.append(calls)

    right = sum(max(c.values()) for c in envelopes.values())
    ink = Counter()
    for c in envelopes.values():
        if len(c) == 1:
            ink.update(c)
    print(answer.__name__, len(envelopes), "cards", right, "right", dict(ink), "in ink")
    assert right == (296 if size == 4 else 290)
    assert ink == {14: 2, 16: 2}

    for start, route in [(range(1), clean_round), (range(len(forms)), old_round)]:
        # At each set of books, keep every card we could still be carrying.
        initial = (frozenset(start),) * len(histories)
        target = tuple(frozenset([i]) for i in final)

        def visit(state, k):
            return tuple(frozenset(table[k][i] for i in possible)
                         for table, possible in zip(steps, state))

        state = initial
        for letter in route:
            state = visit(state, days.index(letter))
        assert state == target

        # Check for a shorter round under these particular rules.
        queue = deque([(initial, 0)])
        known = {initial}
        while queue:
            state, d = queue.popleft()
            if state == target:
                assert d == len(route)
                print(" shortest", route, d)
                break
            for k in slots:
                new = visit(state, k)
                if new not in known:
                    queue.append((new, d+1))
                    known.add(new)
        else:
            raise AssertionError("Missing route")


if __name__ == "__main__":
    explore(fold, 3, "TWHWT", "WTWHTWT")
    explore(our_card, 4, "WTHWF", "WFWTHWF")
