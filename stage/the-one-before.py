"""The one before. Keep this file beside while-hes-listening.py.
Python 3.10 or later. Run with assertions. The question is at N N.
"""
from itertools import product, combinations
from collections import defaultdict
from pathlib import Path
from runpy import run_path

score = run_path(str(Path(__file__).with_name('while-hes-listening.py')))
five = ('___', '_n_', 'yny', 'nyy', 'nn_')
# The face of each envelope. Order 1622, 1490, 1110. Blank is _.
letters = 'ABCDE'


def read(key):
    book = score['hotel'](*key[:2])
    book['nny'] = key[2]
    taps, _, _, _ = score['walk'](book)
    return ''.join(t[1] for t in taps)


def opening():
    # The route N is already at Yes. This first gather leaves NN and
    # everything under it alone. On the return from NY we open NN.
    parts = score['parts']
    bring = score['bring']
    assert bring['n'] == bring['nn'] == 'gather n'
    h, local, ends, word, rows = parts['gather n']
    assert (h, local, ends, word) == ('n', ['', 'n', 'y', 'yn'], [], 'nnynnyy')
    assert {row for k, row in rows.items() if k[0] == 'y'} == {'0010011'}
    def length(p):
        return len(score['tour'](p, set(), set()))
    assert 1 + length('y') + 2 + 7 + 1 + length('ny') + 2 == 333
    def play(k, digits):
        hand = list(h+k)
        sound = ''
        for c, j in zip(word, map(int, digits)):
            assert hand[j] in ('_', c)
            sound += '+' if hand[j] == '_' else '-'
            hand[j] = c if hand[j] == '_' else '_'
        return sound
    groups = defaultdict(set)
    for k, moves in rows.items():
        tune = play(k, moves)
        # The way back starts at 755. These two fingers come back
        # down on the same slips with the direction reversed.
        assert 334 + 7 + 4 + length('nny') + length('nnn') == 755
        groups[k[0], k[1]].add(tune[1:4])
        answer = ('n' if tune[3] == '+' else 'y') if tune[2] == '-' else (
            'n' if tune[1] == '-' else '_')
        assert answer == k[0]
        b = score['hotel'](k[0], k[1])
        b['nny'], b['nnyn'] = k[2:]
        run = score['walk'](b)[0]
        actual = ''.join(d for _, d, _ in run)
        assert actual[333:340] == tune
        assert all(actual[i-1] != actual[1095-i-1] for i in range(334, 341))
        assert all(run[i-1][2] == run[1095-i-1][2] for i in range(334, 341))
    return groups


def splits():
    columns = defaultdict(list)
    for i, row in enumerate(zip(*(read(card) for card in five)), 1):
        # Describe a question by the side that doesn't have A on it.
        side = ''.join(letter for letter, tone in zip(letters, row) if tone != row[0])
        columns[side].append(i if row[0] == '-' else -i)
    assert {k: len(v) for k, v in columns.items()} == {
        '': 738, 'E': 2, 'CD': 2, 'D': 4, 'BCD': 24}
    return columns


def game():
    answer = {c: k[0] for c, k in zip(letters, five)}
    d = splits()
    x = {abs(i): set(side) if i > 0 else set(letters)-set(side)
         for side, indexes in d.items() for i in indexes}
    def settled(pile):
        return len({answer[t] for t in pile}) <= 1
    def both(pile, heard):
        return settled(pile & heard) and settled(pile - heard)
    all_five = set(letters)
    def solutions(first, later):
        aloud = x[first]
        remaining = range(first+1 if later else 1, 771)
        a = [i for i in remaining if both(aloud, x[i])]
        b = [i for i in remaining if both(all_five - aloud, x[i])]
        assert set(a).isdisjoint(b)
        return list(product(a, b))
    branches = [(i, *v) for i in x for v in solutions(i, True)]
    assert set(branches) == {(336, 760, i) for i in (337, 338, 757, 758)}
    # With free access to previous knocks, 335 is available too.
    replay = [(i, *v) for i in x for v in solutions(i, False)]
    assert (336, 335, 337) in replay and len(replay) == 16
    keep = [r for r in replay if min(r[1:]) >= r[0]-1]
    assert len(keep) == 9 and min(map(max, keep)) == 337
    # The letter of the card is a different question. To get that
    # from fixed appointments each card needs a different signature.
    reps = [abs(v[0]) for side, v in d.items() if side]
    def together(knocks):
        return len({tuple(s in x[j] for j in knocks) for s in letters}) == 5
    assert together(reps)
    assert not any(map(together, combinations(reps, 3)))
    exact = [(c in x[335], c in x[336], c in x[486 if c in x[336] else 337])
             for c in letters]
    assert len(set(exact)) == 5
    useful = sorted(abs(i) for side, indexes in d.items() if side for i in indexes)
    for j in range(16):
        a, b = x[useful[j]], x[useful[31-j]]
        assert a == (all_five - b if j < 10 else b)
    return sorted(branches), useful


def absent():
    # Keep a referee's copy of the entire physical book after each tap.
    def history(k):
        book = score['hotel'](k[0], k[1])
        book['nny'] = k[2]
        taps = score['walk'](book)[0]
        states = [book.copy()]
        for c, d, place in taps:
            book[place] = c if d == '+' else '_'
            states.append(book.copy())
        return states, taps
    item = [history(k) for k in five]
    for i, j in combinations(range(5), 2):
        name = letters[i] + letters[j]
        start, end = dict(AE=(335,759), BC=(339,755), BD=(339,755),
                          CD=(338,756)).get(name, (1,0))
        (a, x), (b, y) = item[i], item[j]
        same = [q for q in range(771) if a[q] == b[q]]
        assert same == list(range(start, end+1))
        if same:
            assert x[start:end] == y[start:end]
            print(name, 'all folds equal after', start, 'through', end)
    return item


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Please run with assertions on.')
    score['check']()
    print('Directions at 335, 336, 337 for each setting of 1622 and 1490')
    for p, col in sorted(opening().items()):
        print(''.join(p), sorted(col))
    for s, v in splits().items():
        if s:
            print(s.rjust(3), '  '.join(map(str, v)))
    branches, useful = game()
    print('First, after click, after no click')
    for row in branches:
        print(*row)
    absent()
    print('The five strips')
    for name, k in zip(letters, five):
        s = read(k)
        print(name, k, ''.join(s[i-1] for i in useful))
