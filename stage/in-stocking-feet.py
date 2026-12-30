"""In stocking feet. Four pennies, three tosses, two stairs.
Run with Python 3.10 or newer. No random sampling.
"""
from collections import Counter
from itertools import combinations, product


STAFF = 'CABD'
WINDOWS = 'ABD'
HOUSES = list(product((0, 1), repeat=3))
PAIRS = [''.join(pair) for pair in combinations(STAFF, 2)]


def appointments(opening, address, upstairs, tosses):
    # Toss 0 means the earlier visit. Toss 1 means the later one.
    a, b, d = tosses
    wrong = int(opening[1] != address[0])
    mine = address == upstairs
    early_call = 4 + (wrong + b + d) % 2
    late_call = 10 if bool(a) == mine else 8
    return {
        'C': (1, 2, early_call, 6, 7, late_call, 9),
        'A': (3, 5, 9 + a, 11),
        'B': (2 + b, 4, 5, 8),
        'D': (2 + d, 6, 7, 10),
    }


def deliver(opening, address, visits):
    coins = dict(zip(STAFF, opening))
    strips = []
    for bell in range(1, 12):
        names = ''.join(w for w in STAFF if bell in visits[w])
        assert 1 <= len(names) <= 3
        strips.append(names)
        old = coins.copy()
        for w in names:
            others = sum(old[v] for v in STAFF if v != w)
            exception = w == 'C' and tuple(old[k] for k in WINDOWS) != address
            coins[w] = (others + int(exception)) % 2
    assert Counter(''.join(strips)) == Counter(C=7, A=4, B=4, D=4)
    assert tuple(coins[k] for k in WINDOWS) == address
    assert sum(coins.values()) % 2 == 0
    return strips


def sound(strips, ears):
    # A whole morning on each of the stairs in ears, with the bells labelled.
    return tuple(tuple(n for n, group in enumerate(strips, 1) if w in group) for w in ears)


def check():
    deliveries = 0
    for upstairs in HOUSES:
        for opening in product((0, 1), repeat=4):
            distributions = {}
            for address in HOUSES:
                mine = address == upstairs
                counts = {o: Counter() for o in list(STAFF) + PAIRS}
                for tosses in product((0, 1), repeat=3):
                    visits = appointments(opening, address, upstairs, tosses)
                    morning = deliver(opening, address, visits)
                    tenth = morning[9]
                    assert (('A' in tenth) == ('C' in tenth)) == mine
                    for ears in counts:
                        counts[ears][sound(morning, ears)] += 1
                    deliveries += 1
                for ears, tally in counts.items():
                    group = (ears, mine if ears == 'CA' else None)
                    if group in distributions:
                        assert distributions[group] == tally
                    distributions[group] = tally
            assert not (distributions['CA', True].keys() & distributions['CA', False].keys())
    print(f'{deliveries:,} deliveries. All correct. All eleven bells paid.')
    print('For each single stair the distribution is the same at all eight destinations.')
    print('Likewise for each pair except C and A. They distinguish the chosen house.')


if __name__ == '__main__':
    check()
