"""The second snail. Python 3.10 or later. Keep assertions on.
Try 'python3 the-second-snail.py' for the films and the post alone.
Add the argument 'dance' with the other three files from the stage alongside.
"""
from collections import Counter
from importlib import import_module
from itertools import combinations, permutations, product
import sys

positions = 'HTEW'
handles = dict(A='HTWE', B='TEHW', C='EHWT', D='WHTE')
letters = ('', 'a', 'b', 'c', 'ab', 'ac', 'bc', 'abc')


def roll(k, two, leave, kept):
    # 4k photographs. Number the 4k-1 pulls from 1.
    n = 4*k
    program = ['A'] * (n-1)
    program[0:2] = 'CA' if two else 'BB'
    program[-1] = 'C' if two else 'B'
    program[-2] = 'D'
    if leave:
        program[-2] = 'A'
        for tag, turn, change in zip('abc', (3, 2*k, 2*k+1), 'CDC'):
            if tag in kept:
                program[turn-1] = change
    row = 'H'
    for lever in program:
        row += handles[lever][positions.index(row[-1])]
    return row


def arc(row, start, length):
    return (row+row)[start:start+length]


def readings(row):
    for h in range(len(row)):
        group = arc(row, h, len(row)//2)
        yield group.count('H'), group.count('T')


def films(k):
    n = 4*k
    for x, y in [(0, 0), (1, 0), (0, 1)]:
        old = 'HT'+'EW'*(2*k-2)+'EH'
        if x:
            old = old[::-1]
        assert all(a != b for a, b in zip(old, old[1:]))
        assert all(roll(k, x, y, u) == old for u in letters)
    tries = {u: roll(k, 1, 1, u) for u in letters}
    assert {u for u, f in tries.items() if f[-1] == 'H'} == {'a', 'b', 'c'}
    assert [tries[u].count('T') for u in 'abc'] == [4*k-4, 2*k-1, 2*k-2]
    run, test = tries['c'], tries['abc']
    begin, long, short = 'HEW', 'EW'*(k-1)+'T', 'T'*(2*k-3)+'H'
    assert run == begin+long+short and test == begin+short+long
    assert Counter(run) == Counter(test)
    assert run[:2*k-1] == test[2*k:-1]
    perimeter = {(x, y) for x in range(3) for y in range(2*k-1)
                 if x != 1 or y in (0, 2*k-2)}
    inside = {(1, t) for t in range(1, 2*k-2)}
    assert set(readings(run)) == perimeter and len(perimeter) == n
    assert set(readings(test)) == inside
    for length in range(1, n+1):
        a, b = [{tuple(sorted(arc(f, i, length))) for i in range(n)}
                for f in (run, test)]
        assert bool(a & b) == (length != 2*k)
    for bits in product((0, 1), repeat=4):
        colour = dict(zip(positions, bits))
        a, b = [{sum(colour[c] for c in arc(f, i, 2*k)) for i in range(n)}
                for f in (run, test)]
        assert a & b
    print(n, 'photographs,', len(perimeter), 'hours,', len(inside), 'interior readings')
    if k == 3:
        for u in letters:
            print(u or '-', tries[u])
    return run


def ballroom():
    dance = import_module('a-dance-with-three')
    knife = import_module('the-photographers-knife')
    album, events, old = {}, [], set()
    for name in dance.nights:
        for heard, i, j in product((False, True), repeat=3):
            marks, _, left, words, _ = dance.trial(name, heard, i, j)
            two, leave = knife.hands(dance, name, words)
            good = heard == (name in dance.clicks)
            if good:
                assert album.setdefault(marks, name) == name
                old.add((name, left))
                assert not (two and leave)
            events.append((name, heard, left, marks, good, two, leave))
    assert (len(album), len(events), len(old)) == (256, 2048, 267)
    for k in (2, 3, 15):
        for kept in letters:
            added = set()
            for name, heard, left, marks, good, two, leave in events:
                reel = roll(k, two, leave, kept)
                send = album.get(marks) in dance.clicks and reel[-1] == 'H'
                if good:
                    assert send == heard
                elif send == heard:
                    added.add((name, heard, left))
            assert added == ({('1312', True, (4,))} if len(kept) == 1 else set())
        print(4*k, 'pictures.', len(old), 'old evenings checked for all eight books.')


def alphabet(n):
    return [''.join(map(str, p)) for p in permutations(range(1, n+1))
            if all(abs(a-b) <= 1 for a, b in enumerate(p, 1))]


def digits():
    rows = [alphabet(n) for n in (2, 6, 4)]
    assert list(map(len, rows)) == [2, 13, 5]
    code = [''.join(packet) for packet in product(*rows)]
    assert code[128:] == ['212143652134', '212143652143']
    return code


def prefixes(code):
    # At which picture could the receiver tell it was personal?
    # At which one could the receiver identify the message?
    by_prefix = Counter(line[:i] for line in code for i in range(1, 13))
    def known(v, w):
        for i in range(1, 13):
            first = v[:i]
            if by_prefix[first] == 1+(first == w[:i]):
                return i
    def which(v):
        return next(i for i in range(1, 13) if by_prefix[v[:i]] == 1)
    early, alone = [], []
    for x, y in combinations(code, 2):
        early.append((max(known(x, y), known(y, x)), x, y))
        alone.append(max(which(x), which(y)))
    assert min(t for t, _, _ in early) == 9
    first = [(a, b) for t, a, b in early if t == 9]
    assert len(first) == 26
    assert all(a[:10] == b[:10] and which(a) == which(b) == 11 for a, b in first)
    assert min(alone) == 10
    print('Out of', len(early), 'pairs,', len(first), 'always announce a letter at Two.')
    print('All of those distinguish the words at Four. The earliest possible for both words is Three.')


def choices(line):
    # Convert arrival numbers to indices in the pile still held, oldest first.
    take = []
    for group in (line[:2], line[2:8], line[8:]):
        rest = sorted(group)
        for digit in group:
            take.append(rest.index(digit))
            rest.remove(digit)
    return take


def post(run, code):
    # Each individual photograph has its own number, starting with One.
    faces = ('-' + run).replace('W', 'E')
    movements = [choices(line) for line in code]
    shows = [Counter(arc(faces[1:], i, 6)) for i in range(12)]
    assert len(set(readings(run))) == 12
    for left, right in product(range(130), repeat=2):
        # Just before Four's noon. Both have been returning in order.
        piles = [[(i, a-6) for a, i in enumerate(row)]
                 for row in ([12, 1, 2, 3, 4, 5], [6, 7, 8, 9, 10, 11])]
        log = [[], []]
        for t in range(18):
            moves = []
            for s, message in enumerate((left, right)):
                hour = (t+6*s) % 12
                kind = 'HHEEEEEETTTT'[hour]
                active = 6*s <= t < 6*s+12
                index = movements[message][hour] if active else 0
                present = [p for p in piles[s] if faces[p[0]] == kind]
                item = present[index]
                piles[s].remove(item)
                mark, entered = item
                assert 5 <= t-entered <= 7
                moves.append(mark)
                if active:
                    start = 0 if hour < 2 else 2 if hour < 8 else 8
                    # Receiver can read this from the date they handed this number over.
                    log[s].append(str(entered-(6*s+start-6)+1))
            for s in (0, 1):
                piles[s].append((moves[1-s], t))
                assert Counter(faces[q] for q, _ in piles[s]) == shows[(t+6*s) % 12]
            if left == 128 and right == 129:
                print('At', t % 12 or 12, (t+6) % 12 or 12,
                      'exchange', *moves, 'read', ''.join(log[0]) or '-', ''.join(log[1]) or '-')
        assert [''.join(p) for p in log] == [code[left], code[right]]
    print('All', len(code)**2, 'two-way exchanges. Both clocks kept time.')


if __name__ == '__main__':
    for k in (2, 3, 4, 5, 15):
        films(k)
    if 'dance' in sys.argv[1:]:
        ballroom()
    code = digits()
    prefixes(code)
    post(roll(3, True, True, 'c'), code)
