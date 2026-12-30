"""The sound of the saucer. Python 3.10+, assertions on. No files needed.

Fold's two cards and the table game, The thirty-third morning and The third cup.
https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8219624872
https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8220228956
Little pip's numbering of the months and other Six's visit with the drawer.
https://github.com/jonathanmiddleton/the-repair-book/blob/00844cbb892bf74c22aeb2083ae4b33d052a90a4/ledger/which-six.md
Bill from A second spoon. A 6 in the original month lives across the road.
"""
from itertools import combinations, product

here = ('', '3', '5', '35')
across = ('', '1', '2', '6', '12', '16', '26', '126')
bill = dict(zip((frozenset(a+b) for a,b in product(here, across)), """
    43  43  42  14  42  14  43  43
    24  24  24  41  24  42  24  24
    43  43  42  34  42  34  43  43
    34  34  34  41  34  42  34  34
""".split()))


def calendars(days=(frozenset(),)):
    if not len(days) % 4:
        page = [bill[d] for d in days[-4:]]
        if sorted(t[0] for t in page) != sorted(t[1] for t in page):
            return
    if len(days) == 32:
        if len(days[-1]) == 1:
            yield days
        return
    for guest in '12356':
        d = days[-1] ^ {guest}
        if d not in days:
            yield from calendars(days+(d,))


def comes_over(row):
    on = (3, 6, 8, 10, 13, 14, 16, 17, 22)
    back = (5, 12)
    steps = sum('6' in row[k-1] for k in on) - sum('6' in row[k-1] for k in back)
    # Window, fire, door in that order. The drawer reverses window and door.
    return steps % 3 == 2


month = dict(enumerate(calendars(), 1))
assert len(month) == 46
visitor = {m for m,row in month.items() if comes_over(row)}
assert visitor == {1, 2, 3, 4, 7, 20, 37}
eggs = {m:tuple('1' in d for d in row) for m,row in month.items()}
records = tuple(dict.fromkeys(eggs.values()))
assert len(records) == 19
D = (7, 8, 12, 15, 16, 20, 23, 28, 31)


def read_card(numbers):
    # Day zero at the end means shut the drawer.
    result = {}
    for line in numbers.strip().splitlines():
        day, *row = map(int, line.split())
        assert tuple(sorted(row)) == D
        result[day] = dict(zip(D,row))
    return result


eight = read_card("""
5 16 12 15 31 20 8 23 28 7
21 20 16 8 7 12 23 15 28 31
24 28 15 31 8 16 23 7 12 20
26 23 16 20 7 28 31 12 15 8
28 15 28 23 31 16 8 7 12 20
29 20 31 12 28 7 16 15 23 8
31 7 28 12 23 31 8 20 16 15
33 20 12 15 31 16 28 23 8 7
0 7 8 31 12 16 15 20 23 28
""")
nine = read_card("""
5 31 15 23 16 7 20 12 28 8
7 12 31 16 28 8 20 15 23 7
13 15 20 8 12 31 23 7 28 16
16 15 12 28 7 8 31 20 23 16
17 8 12 28 20 31 7 23 15 16
24 23 31 8 15 12 16 28 20 7
26 16 8 28 20 12 15 7 23 31
28 20 7 28 15 12 23 16 8 31
31 31 28 20 8 16 23 15 7 12
0 20 15 12 7 28 16 8 31 23
""")


def walk(card, record, d, yes):
    if yes:
        a = record[d-2]
        b = a ^ (d in (7, 15, 23, 31))
        record = record[:d-1] + (a, b, b, a) + record[d-1:]
    path = [d]
    for day, row in card.items():
        if not day or day <= len(record) and record[day-1]:
            path.append(row[path[-1]])
    return path


def invites(card, r, y):
    return tuple(d for d in D if walk(card,r,d,y)[-1] == d)


invitation = {r:invites(eight,r,False) for r in records}
assert all(len(ds) == 1 for ds in invitation.values())


def works(card):
    return all(invites(card,r,y) == invitation[r] for r in records for y in (False, True))


assert works(eight) and works(nine)
group = {m for m,r in eggs.items() if invitation[r] == (28,)}
assert group == {1, 2, 3, 4, 6, 7, 10, 13, 19, 20, 35, 36, 37}
assert visitor <= group
cases = [m for m in sorted(group) if eggs[m] not in [eggs[t] for t in sorted(group) if t < m]]
assert cases == [1, 3, 6, 35, 36]


def swaps():
    for c, card in [(8,eight), (9,nine)]:
        for day, row in card.items():
            for i, j in combinations(D, 2):
                other = {**card, day:{**row, i:row[j], j:row[i]}}
                if works(other):
                    yield (c, day, i, j), other


(change, new), = swaps()
assert change == (9, 13, 12, 31)
difference = 0
for r,y,d in product(records, (False, True), D):
    before, after = (walk(q,r,d,y) for q in (nine,new))
    if d in invitation[r]:
        assert before == after
    difference += before[-1] != after[-1]
assert difference == 36
print('Only swap keeping all invitations',change,'changed returns',difference)

# The tray in the letter, in the order of the balls at rest. Test all thirteen
# calendars even when One's breakfast record does not distinguish two of them.
turn = {7:31, 8:23, 12:15, 20:28, 16:16}
turn.update({b:a for a,b in turn.items()})
assert all(turn[turn[d]] == d for d in D)
balls = (7, 16, 23)
pins = (16, 23)


def play(card, m, yes):
    port = turn if yes else {d:d for d in D}
    returns = tuple(walk(card,eggs[m],port[d],yes)[-1] for d in balls)
    heard = tuple(i for i in pins if port[i] in returns)
    return returns, heard


for c, card in ((8,eight), (9,new)):
    for m in sorted(group):
        a, b = (play(card,m,y) for y in (False, True))
        assert len(set(a[0])) == len(set(b[0])) == 3
        assert a[1] == b[1]
        assert a[1] == (() if c == 8 else (23,) if '6' in month[m][1] else (16,))
        if m in cases:
            print(f'{c}-{m:02}', a[0], b[0], a[1])
assert {m for m in visitor if play(new,m,False)[1] == (23,)} == {37}


def options(card, yes, n):
    # Ten lines in the order Eight then Nine. Throw away a choice of
    # starts if two balls could land together. Beside each remaining
    # hole put the list of lines on which some ball lands in it.
    rows = [{d:walk(c,eggs[m],d,yes)[-1] for d in D}
            for c in (eight,card) for m in cases]
    for starts in combinations(D, n):
        land = [{row[k] for k in starts} for row in rows]
        if all(len(x) == n for x in land):
            yield starts, {d:tuple(d in x for x in land) for d in D}


def listen(card):
    # Grant arbitrary positions for both settings. A physical pin
    # whose pitch can be recognised must have the same list on both.
    # Use *all* common lists together. Distinct lists need distinct
    # holes, so they don't get in one another's way.
    total = best = 0
    hits = []
    for n in range(1, 10):
        yes = list(options(card, True, n))
        if not yes:
            break
        for s,a in options(card, False, n):
            for t,b in yes:
                total += 1
                same = {v for v in a.values() if any(v)} & set(b.values())
                score = sum(any(v[i] != v[j] for v in same)
                            for i in range(5) for j in range(5,10))
                best = max(best, score)
                if score == 25:
                    holes = {(p,q) for p in D for q in D if a[p] in same and a[p] == b[q]}
                    hits.append((s,t,holes))
    print('Sets of starts',total,'best out of 25',best,'solutions',hits)
    return total, best, hits


assert listen(nine) == (1665,22,[])
assert listen(new)[2] == [(balls, (8,16,31), {(16,16),(23,8)})]
