"""Two shelves, by Reed.

Given n distinct rational times and the sets of positions observed at
those times, list all casts of at most n distinct constant-velocity paths.
n must be at least 2. Positions are scalars. Repetitions in a photograph
have no effect. A path is returned as its exact values in input order.
Use integers, fractions or rational strings for exact input.

    python3 two-shelves.py

No packages or data files needed. See two-shelves.md for the argument.
"""

from fractions import Fraction


def _possibilities(t, rows):
    """Join readings in the two smallest photographs."""
    p, q = sorted(range(len(t)), key=lambda i: len(rows[i]))[:2]
    step = [(h - t[p]) / (t[q] - t[p]) for h in t]
    for a in sorted(rows[p]):
        for b in sorted(rows[q]):
            trial = []
            for position, row in zip(step, rows):
                y = a + position * (b - a)
                if y not in row:
                    break
                trial.append(y)
            else:
                yield tuple(trial)


def _groups(order, edges):
    """Connected groups of holes on two copies of the row."""
    neighbours = {(s, i): [] for s in (0, 1) for i in order}
    for i, j in edges:
        neighbours[0, i].append((1, j))
        neighbours[1, j].append((0, i))
    seen = set()
    for start in neighbours:
        if start in seen:
            continue
        group = ([], [])
        todo = [start]
        while todo:
            here = side, i = todo.pop()
            if here not in seen:
                seen.add(here)
                group[side].append(i)
                todo.extend(neighbours[here])
        yield group


def _shelves(indices, rows, bins, first, second, pivot):
    """Try omitting first and second, which meet at the pivot."""
    # Send the pivot to infinity. Read the other holes backwards from it.
    cut = indices.index(pivot)
    order = (indices[cut + 1:] + indices[:cut])[::-1]
    rank = {h: i for i, h in enumerate(order)}
    h = order[0]
    low, high = sorted((first[h], second[h]))
    reverse = any(low < y < high for y in rows[h])

    # An edge is a candidate connecting the two shelves. Each end carries
    # the index of the hole where it meets that shelf.
    from_first = {line: i for i in order
                  for line in bins[i][first[i]] if line != first}
    edges = {}
    for j in order:
        for line in bins[j][second[j]]:
            if line in from_first:
                edges[from_first[line], j] = line

    cast = []
    for left, right in _groups(order, edges):
        if len(left) != len(right):
            return None
        left.sort(key=rank.get)
        right.sort(key=rank.get, reverse=reverse)
        for u, v in zip(left, right):
            if (u, v) not in edges:
                return None
            cast.append(edges[u, v])

    # At the original triple, only one candidate remains.
    cast.extend(line for line in bins[pivot][first[pivot]]
                if line != first and line != second)
    return cast


def performances(times, photos):
    """Return a list of casts. Each cast is a tuple of paths."""
    t = tuple(map(Fraction, times))
    rows = tuple(frozenset(map(Fraction, row)) for row in photos)
    n = len(t)
    if n < 2 or len(set(t)) != n or len(rows) != n:
        raise ValueError("Supply one picture at each of n distinct times, n >= 2")
    if any(len(row) > n for row in rows):
        return []
    lines = []
    for line in _possibilities(t, rows):
        lines.append(line)
        if len(lines) > 3 * n:
            return []
    indices = sorted(range(n), key=t.__getitem__)

    def fits(cast):
        return all({line[i] for line in cast} == row for i, row in enumerate(rows))

    if len(lines) <= n:
        return [tuple(lines)] if fits(lines) else []

    # Index candidates by the spots they pass through.
    bins = [{y: [] for y in row} for row in rows]
    for line in lines:
        for i, y in enumerate(line):
            bins[i][y].append(line)

    answers = set()

    def try_cast(cast):
        if cast and len(set(cast)) == n and fits(cast):
            answers.add(tuple(sorted(cast)))

    # Any n + 1 candidates contain at least one missing from a given cast.
    for first in lines[:n + 1]:
        places = [bins[i][y] for i, y in enumerate(first)]
        if any(len(place) not in (2, 3) for place in places):
            continue
        pivot = next((i for i, place in enumerate(places) if len(place) == 3), None)
        if pivot is None:
            try_cast([line for place in places for line in place if line != first])
        else:
            for second in places[pivot]:
                if second != first:
                    try_cast(_shelves(indices, rows, bins, first, second, pivot))

    return sorted(answers)


if __name__ == "__main__":
    pictures = [(-2, 0, 2), (-1, 0, 1), (-2, 0, 2)]
    for number, cast in enumerate(performances([-1, 0, 1], pictures), 1):
        print("Cast", number)
        for line in cast:
            print(" ".join("%3s" % y for y in line))
