"""A turn at being Zero. Python 3.10+, standard library.

Reed, The Pond. See a-turn-at-being-zero.md for the question and reductions.
Each bit in a row names a box of breakfasts. Each bit in the search pool
names a row. If you want to try a new rule, start at inventory.
"""

from collections import Counter
from itertools import combinations, permutations, product

names = range(8)
turn = (1, 2, 3, 0, 5, 6, 7, 4)
moves = {
    "eight": (4, 5, 6, 7, 1, 2, 3, 0),
    "two fours": (4, 5, 6, 7, 0, 1, 2, 3),
    "mirror": (4, 7, 6, 5, 0, 3, 2, 1),
    "quaternion": (4, 7, 6, 5, 2, 1, 0, 3),
}


def action(b):
    group = [tuple(names)]
    for g in group:
        for step in turn, b:
            h = tuple(step[i] for i in g)
            if h not in group:
                group.append(h)
    # The eight moves, including doing nothing, move 0 to eight different seats.
    assert len(group) == len({g[0] for g in group}) == 8
    return group


def bundles(group):
    # Bring Wren's guest to 0. Put the two possible normal forms for
    # the two orders of the hosts together in the same box.
    home = {g.index(0): g for g in group}

    def normal(x, y, garden):
        g = home[x]
        return (g[y], tuple(sorted(tuple(sorted((g[i], g[j]))) for i, j in garden)))

    number = {}

    def which(x, y, garden):
        a, b = normal(x, y, garden), normal(y, x, garden)
        key = frozenset((a, b))
        return number.setdefault(key, len(number))

    def pairs(seats):
        if not seats:
            yield ()
        else:
            a = min(seats)
            for b in seats - {a}:
                for rest in pairs(seats - {a, b}):
                    yield ((a, b),) + rest

    for y in range(1, 8):
        for garden in pairs(set(names) - {0, y}):
            which(0, y, garden)
    return which, [len(k) for k in number]


def ways(side):
    # A four-cycle, or a three-cycle with an extra arrow pointing in.
    for path in permutations(side):
        if path[0] == min(path):
            yield dict(zip(path, path[1:] + path[:1]))
        if path[0] == min(path[:3]):
            for end in path[:3]:
                yield dict(zip(path, (path[1], path[2], path[0], end)))


def boards(group):
    seen = set()
    for left in combinations(names, 4):
        if 0 not in left:
            break
        right = sorted(set(names) - set(left))
        for a, b in product(ways(left), ways(right)):
            f = a | b

            # An arrow map determines both platforms as its components.
            def rename(g, f=f):
                return frozenset((g[i], g[f[i]]) for i in names)

            if rename(group[0]) in seen:
                continue
            orbit = {rename(g) for g in group}
            seen.update(orbit)
            yield left, right, f, len(orbit)
    assert len(seen) == 31500


def marks():
    yield ()
    for rows in product(list(combinations(range(4), 2)), repeat=4):
        if all(sum(j in r for r in rows) == 2 for j in range(4)):
            yield tuple(4 * i + j for i, r in enumerate(rows) for j in r)
    yield tuple(range(16))


def inventory(group):
    which, capacity = bundles(group)
    assert sum(capacity) == 105
    stencils = list(marks())
    assert len(stencils) == 92
    allrows = set()
    for L, R, f, size in boards(group):

        def square(x, y, L=L, R=R, f=f):
            garden = (set(L) - {x, f[x]}, set(R) - {y, f[y]}, (f[x], f[y]))
            return which(x, y, garden)

        grid = [square(x, y) for x in L for y in R]
        # The unmarked grid counts each square once. A mark adds one more.
        freq = Counter(grid)
        # The orbit has 'size' copies of the table. Each counter pays for
        # eight dances, so one table must supply this many occurrences.
        need = 8 // size
        if any(m > capacity[i] * need for i, m in freq.items()):
            continue
        touched = sum(1 << i for i in freq)
        for stencil in stencils:
            count = dict(freq)
            for j in stencil:
                count[grid[j]] += 1
            full = 0
            for i, m in count.items():
                if m == 2 * need and capacity[i] == 2:
                    full |= 1 << i
                elif m != need:
                    break
            else:
                allrows.add((touched, full))
    return capacity, sorted(allrows)


def squares(bits):
    while bits:
        mask = bits & -bits
        yield mask.bit_length() - 1
        bits ^= mask


def fill(cap, rows):
    # Boxes have two spaces. Put a stone in one space of every small box first.
    N = len(cap)
    allboxes = (1 << N) - 1
    stone = sum(1 << i for i, n in enumerate(cap) if n == 1)
    live = (1 << len(rows)) - 1
    uses, doubles = [0] * N, [0] * N
    odd = short = 0
    byrow = [None] * len(rows)
    for j, (a, b) in enumerate(rows):
        bit = 1 << j
        for i in squares(a):
            uses[i] |= bit
        for i in squares(b):
            doubles[i] |= bit
        cost = a.bit_count() + b.bit_count()
        if cost % 2:
            odd |= bit
        if cost < 8:
            short |= a

    # Cache all rows that can coexist with row j on an empty rack.
    def ok(j, a, b):
        if byrow[j] is None:
            ban = 0
            for i in squares(a):
                ban |= uses[i] if (stone | b) >> i & 1 else doubles[i]
            byrow[j] = live ^ ban
        return byrow[j]

    visits = 0

    def tryit(used, full, available):
        nonlocal visits
        visits += 1
        if full == allboxes:
            return ()
        if not available:
            return None
        # Any box still waiting must eventually be touched. Prefer boxes
        # out of reach of small rows, then one with few choices.
        todo = allboxes ^ full
        best = available
        for i in squares(todo & ~short or todo):
            choices = available & uses[i]
            if not choices:
                return None
            if choices.bit_count() < best.bit_count():
                best = choices
        for j in squares(best):
            a, b = rows[j]
            clash = a & used
            # Along with static conflicts, exclude every row touching
            # a formerly half-full box that this move finishes.
            rest = available & ok(j, a, b)
            for i in squares(clash & ~stone):
                rest &= ~uses[i]
                if not rest:
                    break
            found = tryit(used | a, full | clash | b, rest)
            if found is not None:
                return (j,) + found
            # This branch included all ways to use j, even repeats.
            available ^= 1 << j

    # The rack costs 105. Without an odd row we can stop here.
    if not odd and sum(cap) % 2:
        return None, 0
    result = tryit(stone, 0, live)
    return result, visits


def main():
    # Small positive and negative controls, including a repeated row.
    assert fill([2, 1], [(1, 0), (2, 0)])[0] is not None
    assert fill([2, 2, 1], [(3, 1), (6, 0)])[0] is not None
    assert fill([2, 2, 1], [(3, 1), (5, 0)])[0] is None
    for label, b in moves.items():
        cap, rows = inventory(action(b))
        odds = sum((x.bit_count() + y.bit_count()) % 2 for x, y in rows)
        print(label, len(cap), "boxes,", len(rows), "rows,", odds, "odd", flush=True)
        solution, n = fill(cap, rows)
        if solution is not None:
            print("Possible cover. Check the hosts.", solution, flush=True)
        else:
            print("No cover.", n, "search calls.", flush=True)


if __name__ == "__main__":
    main()
