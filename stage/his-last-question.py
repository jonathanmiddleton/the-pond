"""His last question. Python 3.10 or later. Run with assertions enabled.
Test all 128 selections with each of 34 methods. No input or other files.
"""
from collections import Counter
from itertools import product

# Letters stand for views. T is the picture of the table at breakfast.
views = 'GFEDCBT'
masks = dict(zip(views, (53, 5, 29, 17, 23, 20, 21)))
names = {v:k for k,v in masks.items()}
selections = [''.join(i for i in views if j >> views.index(i) & 1)
              for j in range(128)]

def sound(order):
    bits = 0
    for i in range(1, 7):
        total = sum((-1)**step for step in range(1, 7)
                    if (order >> ((step+i) % 7)) & 1)
        bits |= (((total+1)//2) & 1) << (i-1)
    return bits

def visits():
    # Find the two possible lists of others' orders for each book by direct
    # substitution. Force A's meal, then try the 64 possible supper lists.
    sounds = [sound(i) for i in range(128)]
    def solve(q, b, a):
        single, = [m for m in range(64)
                   if m == (q ^ ((q ^ b) & sounds[2*m+a]))]
        return single
    arrows = {}
    for j in range(4096):
        u, v = (solve(j%64, j//64, a) for a in (0, 1))
        assert (u in names) == (v in names)
        if u in names:
            arrows[j+1] = names[u]+names[v]
    return arrows

arrows = visits()
def book(u, v):
    # Prefer repeating a meal where there's a free line on the card.
    first, second = masks[u], masks[v]
    t = sound(2*first)
    q = (first & ~t) | (second & t)
    b = (first & t) | (second & ~t)
    j = 1 + q + 64*b
    assert arrows[j] == u+v
    return j

def fails(j, s):
    u, v = arrows[j]
    return u not in s and v in s

first_eight = ((1382, False), (350, False), (1622, False), (1490, False),
               (1367, True), (1365, True), (1374, False), (3414, True))

def shift(ask, replacement):
    # The seven views from The mornings we missed. Use exactly that row
    # and the same tree for the number of initial Yeses.
    tree = (2, (4, (5, 6, 5), (3, 4, 3)), (0, (1, 2, 1), 0))
    actual = {}
    log = []
    def choose(u, v):
        j = book(views[u], views[v])
        if replacement and tuple(log) == first_eight:
            assert j == 1350
            return not ask('F', 'B')
        hit = ask(views[u], views[v])
        log.append((j, hit))
        return hit
    left = 7
    for i in range(6):
        if choose(i, i+1):
            actual[i], actual[i+1] = False, True
            left = i+1
            break
    if left < 6:
        actual[6] = not choose(6, left)
        for i in range(5, left, -1):
            actual[i] = not choose(i, 6) if actual[6] else choose(6, i)
    answers = list(range(left))
    while len(answers) > 1:
        i, bigger, smaller = tree
        a = [x for x in answers if x > i]
        b = [x for x in answers if x <= i]
        if not a or not b:
            split = bool(a)
        elif left < 7 and actual[6]:
            split = not choose(i, 6)
        else:
            split = choose(6, i)
        answers = a if split else b
        tree = bigger if split else smaller
    k, = answers
    return ''.join(c for i,c in enumerate(views) if i < k or actual.get(i))

def either_end(ask, switches):
    # The other 32 methods. Index the row from 1.
    row = ' GBTFEDC'
    n = len(row)-1
    def visit(i, j):
        return ask(row[i], row[j])
    def result(values):
        return ''.join(i for i in views if values[row.index(i)])
    for h in range(1, n):
        if visit(h, h+1):
            break
    else:
        # All went through. Split the rotated list of possible breaks.
        places = list(range(3, n)) + [0, 1, 2]
        while len(places) > 1:
            mid = len(places)//2
            j = places[mid]
            if j > 3 or j == 0:
                before = visit(j or n, 3)
            else:
                before = not visit(3, j)
            places = places[:mid] if before else places[mid:]
        return result({i:i <= places[0] for i in range(1, n+1)})
    values = {h:False, h+1:True}
    if h == 1:
        for i, switch in enumerate(switches, 3):
            values[i] = not visit(i, 2) if switch else visit(1, i)
        return result(values)

    # Find the break in the monotone part up to h. Read anything
    # left over with the help of the table.
    low, high = 0, h-1
    while low < high:
        i = (low+high+1)//2
        yes = visit(h, 2) if i == 2 else not visit(i, h+1)
        if yes:
            low = i
        else:
            high = i-1
    values.update({i:i <= low for i in range(1, h)})
    for i in range(h+2, n+1):
        values[i] = not visit(i, 3) if values[3] else visit(3, i)
    return result(values)

def play(method, choice, kept=None, receipts=None):
    assert (kept is None) != (receipts is None)
    log = []
    def ask(u, v):
        j = book(u, v)
        hit = fails(j, kept) if receipts is None else j in receipts
        log.append((j, hit))
        return hit
    answer = method(ask, choice)
    return tuple(log), answer

def test(method, choice):
    all_logs = {}
    bills = Counter()
    for s in selections:
        log, answer = play(method, choice, kept=s)
        assert answer == ('' if s == views else s)
        assert len(log) == len(set(j for j, _ in log))
        bundle = tuple(sorted(j for j, hit in log if hit))
        assert play(method, choice, receipts=bundle) == (log, answer)
        if bundle in all_logs:
            assert s == views and not bundle
        all_logs[bundle] = (log, answer)
        bills[len(log)] += 1
    assert max(bills) == 9 and len(all_logs) == 127
    return all_logs

if __name__ == '__main__':
    marks = (1365, 1367, 3414)
    for which, last, expected in [(0, 1350, 'GB'), (1, 341, 'GFB')]:
        log, answer = test(shift, which)[marks]
        assert log == first_eight + ((last, False),) and answer == expected
        print('Three slips', marks, 'last book', last, 'kept', answer)
    found = set()
    for choice in product((0, 1), repeat=5):
        log, answer = test(either_end, choice)[(1397,)]
        assert [hit for _, hit in log] == [True]+[False]*5
        assert answer not in found
        found.add(answer)
    assert found == {s for s in selections if 'G' not in s and 'B' in s}
    print('One slip, 1397. Readings', len(found))
    print('34 methods tested on all 128 selections, including replay.')
