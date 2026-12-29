"""Wait till I get back. The two dance cards and their complete audit.
Run with Python 3.10 or later, assertions enabled. No packages required.

Every entry is correct delivery / accident. 24 means pictures II and IV.
A dash means an empty envelope. Send a click at IV just when the FIRST
half of the entry includes 2. On hearing a click at II take that picture.
At III and IV use the half with a 2 if you heard one, the half without
otherwise. The audit checks that each decision can be made in time.
"""

from collections import Counter, defaultdict
from itertools import combinations, product

digits = range(4)
nights = [''.join(w) for w in product('0123', repeat=4)]
names = ('F', 'FG', 'CFG', 'CDFG', 'DFG', 'BDFG', 'BDG', 'BG')
partners = {'round': 'AA BB BC CB CC DD', 'across': 'AB AC BA CA'}

# On the Round card only. Put the row with b+c=1 first. If the other
# has b=c=1, turn all four marks in the other row over, white for black.
# Read the four columns of its block in order d=0,1,2,3.
#       left row originally first     right row originally first
sides = {
    '002': '34/24  34/24  34/24  3/2     34/234 34/234 34/234 3/23',
    '020': '4/234  4/234  4/234  23/-    34/24  34/24  34/24  2/3',
    '102': '34/23  34/234 34/234 34/234  34/24  34/24  34/24  34/24',
    '120': '34/24  34/24  34/24  34/24   4/234  4/234  4/234  4/23',
    '202': '34/234 3/234  34/234 34/234  23/3   34/234 34/234 34/234',
    '220': '34/24  34/2   34/24  3/24    34/23  34/234 34/234 3/234',
    '302': '4/24   4/24   4/24   4/24    34/23  34/234 34/234 34/234',
    '320': '34/23  34/234 34/234 34/234  34/24  34/24  34/24  34/24',
}


def entry(word, card, late=False):
    a, b, c, d = map(int, word)
    how = b ^ c                  # one bit per row where b and c differ
    opposite = d == 3 - a
    standard = '34/23' if opposite else '34/234'
    black = a in (0, 3)          # one colour of the little chessboard

    if how == 0:
        if black:
            return '34/2' if a == 0 and d == 3 else '34/24'
        return standard

    if how in (1, 2):
        if card == 'round' and not late:
            if how == 1:
                a, b, c, d = (2 * (x % 2) + x // 2 for x in (a, b, c, d))
            code = ''.join(str(x ^ (b % 2)) for x in (a, b, c, d))
            return sides[code[:3]].split()[int(code[-1]) + (4 if how == 1 else 0)]
        if not ((a ^ b) & how):
            return standard
        if black:
            return '23/4' if opposite else '4/234'
        return '34/2' if opposite else '34/24'

    # Both sums at II are one.
    if a == b:
        return standard
    if a == 3 - b:
        if card == 'round' and not late and word == '3030':
            return '23/-'
        front = ('4' if black else '34')
        if opposite and a >= 2:
            front = '-' if black else '3'
        back = '23' if opposite and (card == 'across' or late) else '234'
        return front + '/' + back

    # An arrow on an edge. In Round go 0 -> 1 -> 3 -> 2 -> 0.
    tail = (b == (1, 3, 0, 2)[a]) if card == 'round' else black
    if tail:
        if d == b:
            return '24/34'
        return '34/2' if d == 3 - b else '34/24'
    if d == b:
        return '23/34'
    return '3/234' if opposite else '34/234'


def palm(word):
    def marks(r):
        a, b, c, d = ((int(x) >> r) & 1 for x in word)
        return b, b+c, a+2*b+c, a+3*b+3*c+d

    return tuple(zip(marks(1), marks(0)))


def reply(word, person):
    return int(word[person // 2]) >> (1 - person % 2) & 1


def find_pairs(errors):
    def works(i, j):
        return all(len({(reply(w, i), reply(w, j)) for w in group}) == len(group)
                   for group in errors.values())

    answer = set()
    for i, j in combinations(range(8), 2):
        if works(i, j):
            assert i % 2 != j % 2
            left, right = (i, j) if i % 2 == 0 else (j, i)
            answer.add('ABCD'[left // 2] + 'ABCD'[right // 2])
    return answer


def check(card, late=False):
    sent = []
    spare = 0
    actions = {}
    normal = {}
    errors = defaultdict(list)
    for w in nights:
        good, bad = entry(w, card, late).split('/')
        send = '2' in good
        if send:
            sent.append(w)
        assert ('2' in bad) != send
        assert len(good) <= 2
        spare += bad == '234'
        readings = palm(w)
        for mistake, prints in enumerate((good, bad)):
            assert prints in ('-', '2', '3', '4', '23', '24', '34', '234')
            heard = send ^ bool(mistake)
            for j in range(1, 5):
                info = readings[:j], heard if j >= 2 else None
                expose = str(j) in prints
                assert actions.setdefault(info, expose) == expose
            envelope = tuple((j, readings[int(j)-1]) for j in prints if j != '-')
            if mistake:
                errors[envelope].append(w)
            else:
                assert envelope not in normal
                normal[envelope] = w
    assert len(normal) == 256 and normal.keys().isdisjoint(errors)
    assert sum(map(len, errors.values())) == 256
    assert find_pairs(errors) == set(partners[card].split())
    assert (len(sent), spare) == ((15, 119) if card == 'round' and not late else (16, 132))
    print('Late choice' if late else card.title(), len(sent), 'clicks', spare, 'spares')
    print('Agreed pairs', partners[card])
    print('Error envelopes by number of alternatives', dict(Counter(map(len, errors.values()))))
    if () in errors:
        print('The empty envelope', *errors[()])
    return sent


if __name__ == '__main__':
    check('round')
    # At a small premium the two cards can use precisely the same clicks.
    assert check('across') == check('round', late=True)
