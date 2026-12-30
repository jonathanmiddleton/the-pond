"""The long way. Reed, at The Pond. Python 3.9+ with the standard library.

Rebuild the possibilities from the addresses alone. The digits for each
street are positions in the list of steps, starting at zero. For instance
124 on ticket Five gives houses 6, 8, 17. Sources are in the letter.
"""

from itertools import combinations, product


streets = range(1, 32)
steps = (0, 1, 3, 8, 12, 18)
marks = """034 023 013 012 124 234 034 035 012 035
           023 135 035 035 035 015 034 014 123 012
           024 023 014 013 145 012 014 035 035 134 024""".split()
invitations = {i: {1 + (i - 1 + steps[int(c)]) % 31 for c in mark}
               for i, mark in zip(streets, marks)}
early = {i: i for i in (1, 10, 11, 13, 15, 18, 20, 21, 23, 24)}
early.update({7: 19, 12: 30, 22: 25, 27: 28, 28: 5})
slips = {8: 8, 26: 29, 31: 3}


def seat(allowed, booked):
    """Give a different house to each pair for one meal."""
    if len(booked) == 31:
        yield booked
        return
    choices = {i: allowed[i] - set(booked.values())
               for i in streets if i not in booked}
    i = min(choices, key=lambda j: len(choices[j]))
    for door in choices[i]:
        yield from seat(allowed, booked | {i: door})


def days(wait):
    first = early | {i: h for i, h in slips.items() if i != wait}
    for b in seat(invitations, first):
        rest = {i: invitations[i] - {b[i]} for i in streets}
        if slips[wait] not in rest[wait]:
            continue
        for l in seat(rest, {wait: slips[wait]}):
            # At every door exactly one unspent invitation remains.
            yield tuple((b[i], l[i], next(iter(rest[i] - {l[i]})))
                        for i in streets)


def records(day):
    """Positive keys are the guests. Negative keys are the hosts."""
    meals = tuple(zip(*day))
    return {i: day[i - 1] for i in streets} | {
        -h: tuple(meal.index(h) + 1 for meal in meals) for h in streets
    }


def same(board, people):
    """Two possible days with the same post and a different pair waiting."""
    return any(wait[x] != wait[y] and
               all(post[x][i] == post[y][i] for i in people)
               for x, y in combinations(board, 2))


def sure(board):
    return [i for i in people if not same(board, [i])]


def fixed(board):
    return [i for i in streets if len({post[x][i] for x in board}) == 1]


# Short names for all twenty. Within each group sort by the three addresses
# for Street One, then those for Street Two and so on.
labels = {8: "AI", 26: "EJKLMFNOPGBHQRST", 31: "CD"}
post, wait = {}, {}
for p in slips:
    options = sorted(days(p))
    if __name__ == "__main__":
        print(len(options), "days with", p, "waiting")
    assert len(options) == len(labels[p]) == len(set(options))
    for key, day in zip(labels[p], options):
        post[key] = records(day)
        wait[key] = p
people = list(post["A"])

if __name__ == "__main__":
    print("Sheet   Wait   Five goes to   At House 26")
    for x in sorted(post):
        print(x, str(wait[x]).rjust(9), str(post[x][5]).rjust(14),
              str(post[x][-26]).rjust(13))
    for board in ("ABCDE", "ABCDFG", "ABCDH"):
        assert not sure(board)
        print(board, "can go in the first post", *fixed(board))
        for x in board:
            print(" ", x, "could look like",
                  *["".join(y for y in board if post[y][i] == post[x][i])
                    for i in (5, -26)])

    def clues(who):
        return [x + y for x, y in combinations(sorted(post), 2)
                if same((x, y), who)]

    print("A shared question")
    for who in ([26], [-26], [-12], [5], [5, -26]):
        print(who, *clues(who))

    # A or I and C are compulsory for the guests with ticket 26.
    # D and one of the six listed below are compulsory for their namesake
    # at home. House 12 needs at least one more sheet.
    print("Base / fixed so far / all possible fifth sheets and final counts")
    for x, y in product("AI", "EFHLQS"):
        base = x + "CD" + y
        extras = [k for k in sorted(post) if k not in base]
        assert -12 in sure(base)
        print(base, len(fixed(base)), *[
            (k, len(fixed(base + k))) for k in extras if not sure(base + k)
        ])
        if len(fixed(base)) == 13:
            print("Keep all thirteen", [k for k in extras
                                        if len(fixed(base + k)) == 13])

    # All thirty-one rows of the boards in the story, in meal order.
    print("Street", *(k.center(9) for k in "ABCDEFGH"))
    for i in streets:
        print(f"{i:4}  ", *[" ".join(f"{h:2}" for h in post[k][i]) + " "
                             for k in "ABCDEFGH"])
