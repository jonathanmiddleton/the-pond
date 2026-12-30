"""The two travellers. Whole evenings and the clicks they send back.
No installations. Run with Python 3.10 or newer.
"""
from collections import Counter, defaultdict
from itertools import product

DIGITS = '0123'
EVENINGS = [''.join(n) for n in product(DIGITS, repeat=4)]
CLICKS = set(
    '0103 0121 0202 0203 0213 0312 0313 1030 1202 1203 '
    '1303 1313 2030 2121 2303 3120 3131 3210 3230'.split()
)
# Middle digits to speak on if a click comes, then the tickets on the words.
DESIGNS = {
    'The pair': ({'13'}, {'31'}, {'31'}),
    'Six': ({'03', '12', '30'}, set(), {'03', '21', '30'}),
    'Five': ({'13', '23', '30'}, {'31', '32'}, {'03', '31'}),
}


def interval(w, hear, design, erase=0):
    middles, three, six = DESIGNS[design]
    words = hear and w[1:3] in middles
    if not words:
        return False, 0
    yes3 = bool(erase & 1) or w[:2] in three
    yes6 = bool(erase & 2) or w[2:] in six
    return True, int(yes3) + 2 * int(yes6)


def read(w, gone):
    a, b, c, d = w
    return (c if gone & 1 else a) + b + c + (b if gone & 2 else d)


def hearings(design, erase=0):
    wrong = set()
    seen = {k: defaultdict(set) for k in ('Three', 'Six', 'Four', 'room')}
    tally = Counter()
    for w in EVENINGS:
        # Try each choice of taking or declining each offered ticket.
        for willing in range(4):
            returns = []
            for hear in (False, True):
                words, allowed = interval(w, hear, design, erase)
                result = read(w, allowed & willing)
                if (result in CLICKS) == hear:
                    returns.append(result)
            assert returns.count(w) == 1
            wrong.update((w, result) for result in returns if result != w)
        click = w in CLICKS
        words, allowed = interval(w, click, design, erase)
        tally[allowed] += 1
        seen['Three'][w[:2], words].add(allowed)
        seen['Six'][w[2:], words].add(allowed)
        seen['Four'][w[1:3], click].add(allowed)
        seen['room'][words].add(allowed)
    doubtful = {who: {k for k, v in views.items() if len(v) > 1}
                for who, views in seen.items()}
    return wrong, tally, doubtful


def gloves(gone):
    # F through BG are places 8 to 15 on the circle printed in the letter
    # Who wrote to C? Each hand carries forward marks and backwards marks.
    row = [(0, 0)] * 40
    for i, n in enumerate('3131'):
        row[8+2*i] = (int(n) // 2, 0)
        row[9+2*i] = (int(n) % 2, 0)
    for j in range(4):
        for i in range(j % 2, 40, 2):
            k = (i + 1) % 40
            a, b = row[i]
            c, d = row[k]
            # Doubled units after each dance. A lone partner keeps all the ink.
            if j >= 2 and (i in gone or k in gone):
                row[i], row[k] = (2*a, 2*b), (2*c, 2*d)
            else:
                row[i], row[k] = (a+d, b+c), (c+b, d+a)
    return row


def check():
    all_present = gloves(set())
    for g in (set(), {10}, {13}, {10, 13}):
        evening = gloves(g)
        assert evening[9][0] == 7 - int(10 in g)
        assert evening[14][0] == 3 - int(13 in g)
        assert all(evening[i] == all_present[i] for i in range(40)
                   if i not in (9, 10, 13, 14))
    for name, price in [('The pair', 2), ('Six', 6), ('Five', 5)]:
        wrong, tally, doubtful = hearings(name)
        assert not wrong
        assert not doubtful['Three'] and not doubtful['Six']
        assert doubtful['Four'] == ({('12', True)} if name == 'Six' else set())
        assert bool(doubtful['room']) == (name != 'The pair')
        assert tally[1] + tally[2] + 2 * tally[3] == price
        print(name, 'Three only, Six only, both', *(tally[x] for x in (1, 2, 3)))
    for erase in (1, 2, 3):
        fakes, tally, doubtful = hearings('The pair', erase)
        assert tally == Counter({0: 255, 3: 1})
        assert {r for w, r in fakes} == {'3131'}
        assert len(fakes) == (3 if erase != 3 else 15)
        print('Without', ['','the first check','the last check','either check'][erase],
              'another answer on', *sorted(w for w, r in fakes))


if __name__ == '__main__':
    check()
