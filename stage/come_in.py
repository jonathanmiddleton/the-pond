"""Four questions every time, then one more. Python 3.10 or later.
Run with six numbers between 1 and 19 to leave them out.
With no numbers, check every party. Work with assertions on.
"""
from itertools import combinations
import sys

letters = 'COMEIN?'
stars = {}
for number in range(16):
    if number.bit_count() % 2 == 0:
        door = f'{number:04b}'
        paint = f'{min(number, 15-number)//2:02b}'
        for pin in '01':
            stars[len(stars)+1] = door + paint + pin
stars[17] = '0001' + '000'
stars[18] = '0010' + '010'
stars[19] = '0100' + '100'


def differences(x, y):
    return [k for k in range(len(x)) if x[k] != y[k]]


def make_seats():
    out = []
    for j in range(16):
        if j.bit_count() % 2 == 0:
            continue
        address = f'{j:04b}'
        local = [i for i, s in stars.items() if s[:4] == address]
        routes = {}
        for m, s in stars.items():
            diff = differences(address, s[:4])
            if not diff:
                # Two readings for the person already here. Reverse the pin.
                routes[m] = 6
            elif len(diff) == 1 and (not local or s[4:] != stars[local[0]][4:]):
                routes[m] = diff[0]
        for chair in range(2-len(local)):
            out.append((address, routes))
    return out


seats = make_seats()


def give(party):
    who = {}

    def move(person, tried):
        for k, (address, ways) in enumerate(seats):
            if person in ways and k not in tried:
                tried.add(k)
                if k not in who or move(who[k], tried):
                    who[k] = person
                    return True
        return False

    for n in party:
        if not move(n, set()):
            raise ValueError(party)
    assert len(who) == len(seats) == 13
    cups = {}
    for k, n in who.items():
        s = stars[n]
        at = seats[k][1][n]
        cups[n] = s[:at] + ('0' if s[at] == '1' else '1') + s[at+1:]
    return cups


def instructions(cups):
    buckets = {f'{k:04b}': [] for k in range(16)}
    for group, label in [(stars, ''), (cups, '+')]:
        for i, s in group.items():
            buckets[s[:4]].append((s[4:], str(i) + label))
    page = {}
    for address, pair in buckets.items():
        (a, first), (b, second) = pair
        k = differences(a, b)[0]
        if a[k] == '1':
            first, second = second, first
        page[address] = (k+4, first, second)
    return page


def visit(party):
    cups = give(party)
    page = instructions(cups)
    assert sorted(cups) == sorted(party)
    for i, s in cups.items():
        assert len(differences(stars[i], s)) == 1
    for group, label in [(stars, ''), (cups, '+')]:
        for i, s in group.items():
            at, white, dark = page[s[:4]]
            assert (white if s[at] == '0' else dark) == str(i) + label
    return cups, page


def example(omit):
    party = [m for m in stars if m not in omit]
    cups, page = visit(party)
    print('        Star      Cup     Change')
    for i, star in stars.items():
        invitation = cups.get(i, '')
        change = letters[differences(star, invitation)[0]] if invitation else ''
        print(f'{i:3}   {star}   {invitation}   {change}'.rstrip())
    print()
    print(' COME  Ask   White  Dark')
    for address, (k, white, dark) in page.items():
        print(f' {address}   {letters[k]}    {white:>4}  {dark:>4}')


if __name__ == '__main__':
    if len(sys.argv) > 1:
        omit = [int(k) for k in sys.argv[1:]]
        if len(omit) != 6 or len(set(omit) & stars.keys()) != 6:
            raise SystemExit('Give six different numbers from 1 to 19 to omit.')
        example(omit)
    else:
        n = 0
        for party in combinations(stars, 13):
            visit(party)
            n += 1
        assert n == 27132
        print(n, 'parties checked, all 32 readings in each.')
