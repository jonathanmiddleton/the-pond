"""The keeper's die. A finite check for every n = 7, 10, 13, ... .
Use Python 3. No packages or input files. A printed count of zero bad
pairs, with the final check reached, is a pass. See the accompanying
letter for the correspondence between paths and best weeks.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product


@lru_cache(None)
def press(memory, digit):
    """Read one strip digit. Return new memory, net turn and tap parity."""
    tail, odd = memory
    s = tail + str(digit)
    turn = int(s.endswith(('02', '10', '11'))) - int(s.endswith(('13', '22', '32')))
    small = digit in (1, 2)
    taps = int(small and not odd)
    for pattern in ('23', '121', '213', '2.3', '3.3', '01.3'):
        suffix = s[-len(pattern):]
        if len(suffix) == len(pattern) and all(y == '.' or x == y for x, y in zip(suffix, pattern)):
            taps += 1
    return (s[-3:], odd ^ small), turn, taps % 2


def face(strip):
    v, score, flip = ('', False), 0, 0
    for d in strip:
        v, m, f = press(v, int(d))
        score += m
        flip ^= f
    top = score % 3 + 1
    return 7 - top if flip else top


def calendars():
    """Pair of triples, ranked according to their joint list of distinct dates."""
    for r in range(1, 7):
        words = combinations_with_replacement(range(1, r+1), 3)
        for a, b in combinations_with_replacement(words, 2):
            if len(set(a+b)) == r:
                yield a, b


def templates(a, b):
    # The slot regions have lengths T1, T2-T1, ..., n-Tr.
    # Single internal gaps stand alone. For every other entry we can
    # append 0, 3, 6, ... more slots, maintaining the chosen residues.
    sizes = [[1, 2, 3]]
    for j in range(1, max(a+b)):
        same = sum(v <= j for v in a) == sum(v <= j for v in b)
        sizes.append([1, 2, 3, 4] if same else [1])
    for initial in product(*sizes):
        yield initial + (3 + (1 - sum(initial)) % 3,)


def moves(dates, r):
    # Slip at p, then at p+1. Entry h of a slip is the date that
    # petal p+h crosses from p to p-1. Slots and petals start at 0.
    slips = sorted(set(permutations(dates)))
    outgoing = []
    for u in slips:
        row = []
        for k, v in enumerate(slips):
            if v[0] <= u[1] and v[1] <= u[2]:
                # Net label arriving at p after each of the r-1
                # nonterminal dates, given as an offset from p.
                offsets = tuple(sum((h+1)*(v[h] <= j) - h*(u[h] <= j)
                                    for h in range(3)) for j in range(1, r))
                row.append((k, offsets))
        outgoing.append(row)
    return slips, outgoing


def graph(a, b):
    r = max(a+b)
    left, A = moves(a, r)
    right, B = moves(b, r)
    nodes = list(product(left, right))
    links = []
    for X, Y in product(A, B):
        row = []
        for (i, x), (j, y) in product(X, Y):
            differs = {t for t in range(1, r) if x[t-1] != y[t-1]}
            row.append((len(right)*i+j, differs))
        links.append(row)
    return nodes, links


def test(nodes, links, lengths):
    r = len(lengths)-1
    at = [0] + [sum(lengths[:j]) % 3 for j in range(1, r+1)]
    # At each record keep a bit for every possible starting node.
    # Each reader carries its last three digits, a toggle, and amounts
    # owed to the current and following petal by earlier slips.
    empty = (('', False), 0, 0)
    frontier = {(u, empty, empty, 0, 0, False): 1 << u for u in range(len(nodes))}
    phase = 0
    for k, length in enumerate(lengths):
        # k marks have passed. Slot p is heard at mark j unless
        # (p - Tj) mod n is divisible by three, taking residue 0..n-1.
        # On a long gap the whole state has to agree.
        routes = []
        for p in range(3):
            heard = {j for j in range(1, r)
                     if lengths[j] > 1 or (p-at[j]+int(k < j)) % 3}
            routes.append([[q for q, diff in row if not heard & diff] for row in links])

        def read(info, slip):
            memory, here, following = info
            digit = here + int(slip[0] <= k)
            mem, turn, tap = press(memory, digit)
            return (mem, following + int(slip[1] <= k), int(slip[2] <= k)), turn, tap

        def advance(states, pos):
            next_states = {}
            destinations = routes[pos]
            for (u, x, y, m, f, different), starts in states.items():
                if not destinations[u]:
                    continue
                a, b = nodes[u]
                X, da, fa = read(x, a)
                Y, db, fb = read(y, b)
                for v in destinations[u]:
                    key = (v, X, Y, (m+da-db) % 3, f ^ fa ^ fb, different or a != b)
                    next_states[key] = next_states.get(key, 0) | starts
            return next_states

        for _ in range(length):
            frontier = advance(frontier, phase)
            if not frontier:
                return False
            phase = (phase+1) % 3

        if k == 0 or length > 1:
            fresh = frontier
            while fresh:
                # One more block. Once a starting bit has been seen at a
                # record, all its future continuations are already available.
                for step in range(3):
                    fresh = advance(fresh, (phase+step) % 3)
                new = {}
                for s, bits in fresh.items():
                    extra = bits & ~frontier.get(s, 0)
                    if extra:
                        new[s] = extra
                        frontier[s] = frontier.get(s, 0) | extra
                fresh = new
    if phase != 1:
        raise RuntimeError('lengths')
    duet = False
    for (u, x, y, m, f, different), starts in frontier.items():
        if different and starts & (1 << u):
            duet = True
            if m == 0 and f == 0:
                raise ValueError('two different weeks with the same reports and face')
    return duet


def main():
    cases, nonempty = Counter(), Counter()
    for a, b in calendars():
        g = graph(a, b)
        r = max(a+b)
        for t in templates(a, b):
            cases[r] += 1
            try:
                nonempty[r] += int(test(*g, t))
            except ValueError as e:
                raise ValueError(a, b, t) from e
    print('Dates / templates / admitting a distinct pair')
    for r in range(1, 7):
        print(r, cases[r], nonempty[r])
    if sum(cases.values()) != 1482:
        raise RuntimeError('template count')
    print('All 1,482 templates checked. Zero bad pairs.')


if __name__ == '__main__':
    main()
