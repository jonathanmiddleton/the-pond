"""At the next one. Ordinary Python 3.10 or later, assertions enabled.

Put blue.py from The rest of the call alongside this file. No network.
N is plain blue. Y is a star. A dash occupies a beat.
"""
from collections import Counter, defaultdict
import blue

HEM = (1, 2, 8, 4, 5, 10, 14, 20, 25, 24, 18, 22, 21, 16, 12, 6)
EDGE = (1, 2, 3, 4, 5, 10, 15, 20, 25, 24, 23, 22, 21, 16, 11, 6)


def travel(row):
    for s in (row, row[::-1]):
        for j in range(len(s)):
            yield s[j:]+s[:j]


def bracelet(row):
    return min(travel(row))


def stars(b, path):
    return ''.join('N' if p in b else 'Y' for p in path)


def check_hanging():
    # Turn either face to the front, then turn any edge up.
    for side in (False, True):
        for r in range(4):
            path = []
            for p in HEM:
                y, x = divmod(p-1, 5)
                if side:
                    x = 4-x
                for _ in range(r):
                    x, y = 4-y, x
                path.append(5*y+x+1)
            path = tuple(path)
            assert bracelet(path) == bracelet(HEM)
            assert (path[1] == HEM[(HEM.index(path[0])+1) % 16]) != side


def choices(word):
    # Try a fresh backward reading from each of the sixteen positions.
    for i in range(16):
        other = word[::-1][i:]+word[::-1][:i]
        heard = ''.join(x if x == y else '-' for x, y in zip(word, other))
        # The same row of beats is possible in the other direction.
        assert heard[::-1] in [heard[j:]+heard[:j] for j in range(16)]
        yield heard, other


def cost(s):
    longest = 0
    for roll in travel(s):
        longest = max(longest, len(roll.split('-')[0]))
    return s.count('-'), -longest


def best(word, level=2):
    trials = list(choices(word))
    need = min(cost(w)[:level] for w, _ in trials)
    return [(w, o) for w, o in trials if cost(w)[:level] == need]


def mixtures(groups):
    return sorted(tuple(sorted(set(g))) for g in groups.values() if len(set(g)) > 1)


def raw(book):
    hem, edge, calls = defaultdict(set), defaultdict(set), defaultdict(set)
    different = Counter()
    wrist = defaultdict(list)
    for j, b in enumerate(book, 1):
        s = stars(b, HEM)
        different[len(set(travel(s)))] += 1
        hem[bracelet(s)].add(j)
        edge[bracelet(stars(b, EDGE))].add(j)
        calls[bracelet(s), 13 in b].add(j)
        for w in travel(s):
            wrist[w[:4]].append((j, w))
    assert len(edge) == 54 and len(mixtures(edge)) == 10
    assert len(hem) == 61 and mixtures(hem) == [(10, 56), (29, 58), (49, 54)]
    assert len(calls) == 64
    for i, j in mixtures(hem):
        assert 13 not in book[i-1] and 13 in book[j-1]
    assert different == {32: 55, 16: 8, 8: 1}
    assert sorted(wrist['NNNN']) == [(63, 'NNNNYYNYYYYYYYYY'), (63, 'NNNNYYYYYYYYYNYY')]
    print('On the hem', mixtures(hem), 'with the centre', mixtures(calls))
    print('Four Nos', wrist['NNNN'])


def quiet(book):
    all_calls = defaultdict(set)
    before_centre = defaultdict(set)
    first_rule = defaultdict(set)
    counts, pauses = {}, Counter()
    both = Counter()
    for j, b in enumerate(book, 1):
        s = stars(b, HEM)
        hear = best(s)
        counts[j] = len(hear)
        pauses[hear[0][0].count('-')] += 1
        for w, _ in best(s, 1):
            first_rule[bracelet(w), 13 in b].add(j)
        for w, other in hear:
            all_calls[bracelet(w), 13 in b].add(j)
            before_centre[bracelet(w)].add(j)
            # The same fold can start anywhere. Count both directions.
            f = Counter(w[t:]+w[:t] for t in range(16))
            r = Counter(w[::-1][t:]+w[::-1][:t] for t in range(16))
            assert f == r
            both[j] += sum(f.values()) + sum(r.values())
            if j == 46:
                assert w == 'YY-N-YYNYYNYNYYN'
            if j == 47:
                assert w == 'YY-N-YYNY-NYN-YN'
                # Allow a missed answer anywhere we heard nothing.
                possible = {k for k, c in enumerate(book, 1)
                            if (13 in c) == (13 in b)
                            for v in travel(stars(c, HEM))
                            if all(x == '-' or x == y for x, y in zip(w, v))}
                assert possible == {46, 47}
            if j == 63:
                assert w[8:]+w[:8] == 'NNNNYY-YYYYYY-YY'
    wrong = '-YYY-YY-NYNYN-YY'
    assert 13 not in book[18]
    assert wrong in [s for s, _ in best(stars(book[18], HEM), 1)]
    assert all_calls[bracelet(wrong), False] == {6}
    assert [j for j in range(1,65) if j != 6 and any(
        6 in all_calls.get((bracelet(s), 13 in book[j-1]), set())
        for s, _ in best(stars(book[j-1], HEM), 1))] == [19]
    assert mixtures(first_rule) == [(6, 19)]
    assert mixtures(before_centre) == [(4, 9), (10, 56), (29, 58), (49, 54)]
    assert len(all_calls) == 66 and not mixtures(all_calls)
    assert {i: n for i, n in counts.items() if n > 1} == {6: 2, 33: 2, 59: 2}
    assert pauses == {0: 9, 2: 38, 4: 17}
    assert sum(both.values()) == 2144
    print('Fewest silences and centre', mixtures(first_rule))
    print('Both rules, before centre', mixtures(before_centre))
    print('Both rules and centre', mixtures(all_calls), 'silences', dict(pauses))


if __name__ == '__main__':
    blankets = blue.line()
    assert len(blankets) == 64 and blankets[46] == (4, 6, 8, 18, 20, 21, 24)
    check_hanging()
    raw(blankets)
    quiet(blankets)
