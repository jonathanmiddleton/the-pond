"""The hand you did it with. Python 3.10 or later, assertions on.

Blue squares only. A move exchanges two closed envelopes.
Nobody on Ella's side can tell a star by touch.
"""
from collections import Counter, defaultdict
from itertools import combinations

squares = range(1, 26)
original = frozenset((1, 5, 13, 14, 17, 23, 24))
pictures = {'Down': original ^ {12, 17}, 'Up': original ^ {19, 14}}
questions = {'Down': ((2, 6), (4, 10), (16, 22), (20, 24)),
             'Up': ((4, 16), (2, 20), (6, 24), (10, 22))}
work = (((9, 14), (17, 18)), ((7, 12), (18, 19)),
        ((7, 8), (14, 19)), ((8, 9), (12, 17)))


def place(i, turn, back):
    y, x = divmod(i-1, 5)
    if back:
        x = 4-x
    for _ in range(turn):
        x, y = 4-y, x
    return 5*y+x+1


def lay(picture, turn, back):
    return frozenset(place(q, turn, back) for q in picture)


def reply(picture, pair):
    return ('YN' if len(pair) == 1 else 'Y-N')[len(picture.intersection(pair))]


def sew(before, directions):
    picture = before
    moves = []
    for h, (left, right) in enumerate(directions):
        if (left in picture) != (right in picture):
            moves.append((h, right, left) if left in picture else (h, left, right))
            picture = picture ^ {left, right}
        else:
            assert left not in picture
    move, = moves
    return picture, move


def play():
    logs = defaultdict(list)
    hands = defaultdict(list)
    for name, c in pictures.items():
        for turn in range(4):
            for side in (0, 1):
                p = lay(c, turn, side)
                first = reply(p, (7, 19))
                assert first in 'Y-'
                card = 'Down' if first == 'Y' else 'Up'
                assert card == name
                answers = ''.join(reply(p, q) for q in questions[card])
                assert Counter(answers) == Counter('YYY-')
                log = (first, questions[card][:3], answers[:3])
                # Commit the slip using just the first three replies on the card.
                line = (answers[:3] + '-').index('-')
                slip = work[line]
                p2, (h, a, b) = sew(p, slip)
                assert p2 == lay(original, turn, side)
                assert log[2] == 'YYY' if line == 3 else '-' in log[2]
                logs[log].append((side, h, turn))
                hands[line].append((h, a, b, name, side, turn))
    # In the front room, both faces produce each complete call.
    # Hearing which hand was needed would identify the face.
    assert len(logs) == 8
    for entries in logs.values():
        assert sorted(r[0] for r in entries) == [0, 1]
        assert sorted(r[1] for r in entries) == [0, 1]
    # In the back room, each slip has both jobs on both hands.
    # Either face remains possible after the second conversation,
    # so long as Ella has no other knowledge of which job it was.
    for j, slip in enumerate(work):
        rows = hands[j]
        assert len(rows) == 4
        assert {(a,b) for _,a,b,*_ in rows} == {p for q in slip for p in (q,q[::-1])}
        for h in (0, 1):
            assert {side for z,_,_,_,side,_ in rows if z == h} == {0, 1}
            assert {name for z,_,_,name,_,_ in rows if z == h} == set(pictures)
        print(slip)
        for h, a, b, name, side, turn in sorted(rows, key=lambda row: row[1]):
            print(' ', 'LR'[h], a, 'to', b, name, ('front','back')[side],
                  ('top','right','bottom','left')[turn])
    assert (1, 17, 12, 'Down', 0, 0) in hands[3]


def post():
    groups = {}
    for name, c in pictures.items():
        print(name, 'reflecting in V, /, H, then backslash')
        print('before', [len(c & lay(c, r, True)) for r in range(4)])
        print('after ', [len(original & lay(original, r, True)) for r in range(4)])
        pairs = []
        for r in range(4):
            f, target = lay(c, r, 0), lay(original, r, 0)
            # One possible partner, if the same exchanges are to work.
            partner, = [lay(c, s, 1) for s in range(4)
                        if len(f & lay(c, s, 1)) == len(target & lay(original, s, 1))]
            pairs.append((f, partner))
        groups[name] = pairs
    first = []
    for size in (1, 2):
        for q in combinations(squares, size):
            if not all(reply(a, q) == reply(b, q)
                       for pairs in groups.values() for a,b in pairs):
                continue
            result = []
            for pairs in groups.values():
                answer, = {reply(a, q) for a,_ in pairs}
                result.append(answer)
            print(q, *result)
            first.append(q)
    assert first == [(13,), (1,25), (5,21), (7,19), (8,12), (8,14),
                     (9,17), (12,18), (14,18)]


if __name__ == '__main__':
    play()
    post()
