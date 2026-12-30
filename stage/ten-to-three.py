"""Ten to three · Reed at The Pond · Python 3.10 or later, assertions on.

Print the open doors, the seventeen kinds of help, and the three faces.
The town uses six differences mod 31. Each call is a pair of guests.
"""
from collections import Counter
from itertools import combinations, product


def label(x):
    return (x - 1) % 31 + 1


town = set(range(1, 32))
street = {i: {label(i + d) for d in (0, 1, 3, 8, 12, 18)} for i in town}
house = {j: {i for i in town if j in street[i]} for j in town}
asked = {i: i for i in (4, 7, 8, 10, 11, 13, 14, 16, 17, 18, 20, 21,
                        23, 24, 27, 30)}
asked[31] = 3
glass = [5, 29, 15, 23, 31, 8, 1, 2, 26, 3, 11, 19]
yellow = [31, 3, 15, 2, 5, 8, 26, 29, 1, 19]
blue = [31, 3, 11, 19]


def calls():
    for chart in (street, house):
        assert all(len(line) == 6 for line in chart.values())
        assert all(len(a & b) == 1 for a, b in combinations(chart.values(), 2))
    count = Counter()
    for i, j in product(town, repeat=2):
        if i != j:
            count.update(street[i] & street[j])
    assert all(count[h] == 30 for h in town)
    assert len(set(asked.values())) == len(asked) == 17
    assert all(j in street[i] for i, j in asked.items())
    people = town - asked.keys()
    doors = town - set(asked.values())
    print('Street   Doors                   House    Streets')
    for i, j in zip(sorted(people), sorted(doors)):
        a = sorted(street[i] & doors)
        b = sorted(house[j] & people)
        assert min(len(a), len(b)) >= 2
        print(f'{i:3}      {str(a):24} {j:3}     {b}')
    crowd = {2, 3, 5, 6, 9, 12, 15}
    assert crowd <= people
    assert set.union(*(street[i] for i in crowd)) & doors == crowd - {3}


def fill(guests, doors):
    if not guests:
        assert not doors
        yield {}
        return
    i = min(guests, key=lambda i: (len(street[i] & doors), i))
    for j in sorted(street[i] & doors):
        for rest in fill(guests - {i}, doors - {j}):
            yield {i: j, **rest}


def complete(paid):
    for rest in fill(town - paid.keys(), town - set(paid.values())):
        book = paid | rest
        assert set(book.values()) == town
        assert all(j in street[i] for i, j in book.items())
        yield book


def changes(book):
    return sum(x != y for x, y in book.items())


def offers():
    assert not list(complete(asked))
    print('\nOffer   Books   Going to see her   Fewest off their numbers')
    records = []
    for v in sorted(asked):
        part = dict(asked)
        del part[v]
        ways = list(complete(part))
        assert ways and all(w[v] != asked[v] for w in ways)
        going = sum(w[26] == 29 for w in ways)
        assert (going == 0) == (v == 11)
        assert (going == len(ways)) == (v == 8)
        assert {w[26] for w in ways} <= {26, 29}
        print(f'{v:4}   {len(ways):5}   {going:10}           {min(map(changes, ways)):4}')
        records.extend(ways)
    assert len({tuple(w[i] for i in sorted(town)) for w in records}) == 268
    assert sum(w[26] == 29 for w in records) == 84
    return records


def ring(book):
    if book[31] != 3:
        return None
    route = [31]
    while book[route[-1]] != 31:
        route.append(book[route[-1]])
    if len(route) == changes(book):
        return tuple(route)
    return None


def read(route, sign, shift):
    # Rotate or turn over. The crayon has no arrows.
    shown = [glass[(sign * glass.index(x) + shift) % 12] for x in route]
    if 31 not in shown:
        return ()
    k = shown.index(31)
    shown = shown[k:] + shown[:k]
    if shown[1] != 3:
        shown[1:] = reversed(shown[1:])
    return tuple(shown)


def turns(records):
    rings = {c for w in records if (c := ring(w))}
    assert Counter(map(len, rings))[4] == 2
    assert Counter(map(len, rings))[10] == 14
    print('\nSign, step, yellow, blue')
    pairs = {}
    for sign, j in product((1, -1), range(12)):
        a, b = read(yellow, sign, j), read(blue, sign, j)
        if a in rings and b in rings:
            print(sign, j, a, b)
            assert a[a.index(26) + 1] == 29 and 26 not in b
            pairs[sign, j] = (a, b)
    assert set(pairs) == {(1, 0), (-1, 1), (-1, 8)}
    assert pairs[-1, 1] == (tuple(yellow), (31, 3, 15, 23))
    assert pairs[-1, 8] == ((31, 3, 15, 2, 5, 23, 26, 29, 1, 19), tuple(blue))
    return rings


def any_dial(rings):
    # Try any reflection, even before the twelve numbers are set out.
    def candidates(face):
        for r in rings:
            if len(r) != len(face):
                continue
            for k, d in product(range(len(r)), (1, -1)):
                yield [(x, r[(k + d * i) % len(r)]) for i, x in enumerate(face)]

    found = set()
    for a, b in product(candidates(yellow), candidates(blue)):
        images = {}
        for u, v in a + b:
            if images.get(u, v) != v or images.get(v, u) != u:
                break
            images[u] = v
            images[v] = u
        else:
            if sum(u == v for u, v in images.items()) <= 2:
                found.add(tuple(sorted(images.items())))
    print('\nTurnings possible on a circular dial')
    for pairs in sorted(found):
        print([(u, v) for u, v in pairs if u <= v])
    assert found == {tuple(sorted((x, glass[(j-i) % 12]) for i, x in enumerate(glass)))
                     for j in (1, 8)}


if __name__ == '__main__':
    calls()
    any_dial(turns(offers()))
