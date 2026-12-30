"""Try the three bells in If I want to. Python 3, no packages.

A ticket is (join, height, mistake). 0 in the last place means all true.
The first answer is already on the page when the gentleman hears the bell.
"""
from collections import Counter
from itertools import combinations, product

CARDS = 'P345678'
ORDERS = {
    'Pip':   '5 37 5 P468 5 37',
    'Fold':  '5 37 5 P468 37 5',
    'Reed':  '5 357 P468 5 37 5',
    'Chalk': '368 5 P47 5 368 5',
    'Yours': '37 5 P468 5 357 5',
    'If':    '357 5 P468 5 37 5',
}

TICKETS = list(product(range(8), 'HL', range(8)))
NOTES = {''.join(row) for row in product('HL', repeat=7)}


def exchange(s):
    return {'H':'L', 'L':'H'}[s]


def write(name, ticket):
    join, height, slip = ticket
    crossed = set()
    letters = []
    for i, turns in enumerate([''] + ORDERS[name].split(), 1):
        crossed.symmetric_difference_update(turns)
        at = height
        for card in CARDS[join:]:
            if card in crossed:
                at = exchange(at)
        letters.append(exchange(at) if i == slip else at)
    return ''.join(letters)


book = {name: {write(name, t): t for t in TICKETS} for name in ORDERS}
for name, inverse in book.items():
    assert inverse.keys() == NOTES


def pairs(s):
    return [s[i] != s[i+1] for i in (1,3,5)]


def ends_high(s):
    return s[-1] == 'H'


def two_changes(s):
    return sum(pairs(s)) >= 2


def odd(s):
    return len(set(pairs(s))) == 1 and sum(s[i] == 'L' for i in (0,1,3,5))%2 == 1


# In each pair of orders, the first is for silence.
games = [(('Reed','Yours'), ends_high), (('Chalk','Yours'), two_changes),
         (('Yours','If'), odd)]


def play(game, quiet, ringing):
    """Allow the boy a different plan for each sound."""
    orders, call = games[game-1]
    out = []
    for ring, ticket in enumerate([quiet, ringing]):
        s = write(orders[ring], ticket)
        if call(s) == ring:
            out.append(s)
    return out


def count(game, how):
    # A pair is one possible outcome for each of two sounds, given the same
    # start. After that sound the boy can carry out the corresponding plan.
    n = Counter()
    for a,b in product(TICKETS, repeat=2):
        if how == 'ticket' and a != b:
            continue
        if how == 'slip' and a[0] != b[0]:
            continue
        if a[1] != b[1] or (a[2]==1) != (b[2]==1):
            continue
        n[len(play(game,a,b))] += 1
    return tuple(n[k] for k in (0,1,2))


def possible_rules(a, b, how):
    """Count yes/no rules on all notes, with the freedoms indicated.

    For each available alternative a boy can arrange to write s if quiet,
    t if ringing. The bell rule must agree on s and t. If it differs,
    either both messages work or neither does. Each connected component
    of these equalities gets a choice of one bit.
    """
    index = {}
    for name in (a,b):
        for s,(join,h,e) in book[name].items():
            start = {'ticket':(join,h,e), 'slip':(join,h,e==1),
                     'hands':(h,e==1)}[how]
            index.setdefault(start,set()).add(s)
    parts = []
    for group in index.values():
        old = []
        for part in parts:
            if part & group:
                group |= part
            else:
                old.append(part)
        parts = old + [group]
    assert set.union(*parts) == NOTES and sum(map(len,parts)) == 128
    return 2**len(parts)


if __name__ == '__main__':
    print(' ', ' '.join(n.ljust(7) for n in ORDERS).rstrip())
    for j in range(8):
        print(j, ' '.join(write(n,(j,'H',0)) for n in ORDERS))
    for i,(names,call) in enumerate(games,1):
        read = {s:book[names[call(s)]][s] for s in NOTES}
        assert set(read.values()) == set(TICKETS)
        for t in TICKETS:
            s, = play(i,t,t)
            assert read[s] == t
            for name in names:
                if i==2:
                    assert two_changes(write(name,t)) == (t[0] < 4)
                if i==3:
                    assert odd(write(name,t)) == (t[2]==1)
        print('\nGame',i, names, 'no ending / one / two')
        for how in ['ticket','slip','hands']:
            rules = possible_rules(*names,how)
            print(how, count(i,how), f'2^{rules.bit_length()-1} possible rules')
    h = (0,'H',0)
    wrong = (0,'H',7)
    right = (4,'H',0)
    assert play(1,h,h) == ['HHLLHLH']
    assert play(1,wrong,wrong) == ['HLHHLLL']
    assert play(1,h,wrong) == []
    assert play(1,wrong,h) == ['HLHHLLL','HHLLHLH']
    assert play(2,h,right) == []
    assert play(2,right,h) == ['HHHLLLL','HHLLHLH']
    assert play(3,h,h) == ['HHLLHLH']
    assert play(3,(3,'H',1),(3,'H',1)) == ['LHLLHLH']
    for t in TICKETS:
        j,h,e = t
        assert write('If',t) == write('Yours',(3-j if j<4 else j,h,e))
    for a,b in combinations(ORDERS,2):
        same = all(book[a][s][1] == book[b][s][1] for s in NOTES)
        assert same == ({a,b} == {'Yours','If'})
        assert possible_rules(a,b,'hands') == (16 if same else 4)
    print('\nAll checks passed.')
