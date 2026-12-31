"""Thirty-one readings. Python 3. No data files needed."""
from itertools import combinations


def fresh(text):
    joins = list(zip(text, text[1:]))
    return all(x != y for x, y in joins) and len(set(joins)) == len(joins)


def cast(score):
    """Capitals supply the intended reading. Put a new spacer between
    neighbours that are equal or whose join has been heard before.
    """
    old, chosen, pairs = [], [], set()
    for i, token in enumerate(score):
        c = token.upper()
        if old:
            edge = old[-1], c
            if edge in pairs or edge[0] == c:
                old.append(str(i))
            else:
                pairs.add(edge)
        if token.isupper():
            chosen.append(len(old))
        old.append(c)
    return old, tuple(chosen)


def read(sheet, slip):
    def more(prefix, start):
        if len(prefix) == len(slip):
            yield prefix
            return
        for j in range(start, len(sheet) - len(slip) + len(prefix) + 1):
            if sheet[j] == slip[len(prefix)]:
                yield from more(prefix + (j,), j + 1)

    return list(more((), 0))


def check(score, fingers, total, witnesses=None):
    old, p = cast(score)
    slip = [c for c in score if c.isupper()]
    assert fresh(old) and fresh(slip)
    ways = read(old, slip)
    assert p == ways[0] and len(ways) == total
    assert [q for q in ways if q[-1] == p[-1]] == [p]
    losses = [
        {j for j, a in enumerate(p, 1) if a not in q}
        for q in ways
    ]
    # All chosen As suffice. One fewer finger anywhere fails.
    chosen = {j for j, c in enumerate(slip, 1) if c == 'A'}
    assert len(chosen) == fingers
    assert all(chosen & lost for lost in losses[1:])
    test = losses[1:] if witnesses is None else [losses[i-1] for i in witnesses]
    assert all(test)
    for marks in combinations(range(1, len(slip) + 1), fingers - 1):
        assert any(lost.isdisjoint(marks) for lost in test)
    print(''.join(slip), len(slip), 'word,' if len(slip) == 1 else 'words,',
          total, 'readings,', fingers, 'finger' if fingers == 1 else 'fingers')
    if witnesses:
        for i in witnesses:
            print('   Reading', i, 'misses', sorted(losses[i-1]))


if __name__ == '__main__':
    check('Aa', 1, 2)
    check('ABAba', 2, 4)
    check('ABCDAbCdAca', 3, 8)
    check('ABCDADCBcdAdCbAca', 4, 16, [2, 4, 10, 11, 13, 16])
    check('ABCDECBAbcEDecbAbceDeCbaEdAdCeAca', 5, 189)
    check('ABCDEFGHIJKLMAbCGDeFgHiJkLmAcGdFhJlAgFjAfa', 5, 31, [2, 4, 8, 17, 24, 31])
