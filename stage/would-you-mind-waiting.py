"""Would you mind waiting? Ordinary Python 3.10+, assertions on.
The first answer is a Yes just when the receipts settle the question.
All the revisions are hypothetical and common to all fillings.
"""
from itertools import combinations
from collections import Counter, defaultdict


def mark(note, letter):
    """Fold's three figures. Clear uses None. A disagreement has strength 0."""
    low, high, s = note
    if letter == '?':
        return max(0, low-1), high+1, 0
    p = {'+': 1, '-': -1, '0': 0}[letter]
    if high+p <= 0 and s == 0:
        s = 1
    elif high+p < 0 and s is not None:
        s += 1
    return max(0, low+p), max(0, high+p), s


def write(note, extra):
    for letter in extra:
        note = mark(note, letter)
    return note


start = (0, 0, None)


def ask(note, page='', mornings=1, singles=0, doubles=0):
    """A No means you can pay both ends.
    With two odd bills and no singles one double can't cross from one to the other.
    """
    x, u, strength = write(note, page)
    if strength is None:
        return True
    other = max(0, x+1-mornings)
    if singles:
        return strength+other > singles+2*doubles
    return (strength+1)//2 + (other+1)//2 > doubles


def lines(note, n):
    return tuple(sum(ask(note, post, 1, c) for c in range(n))
                 for post in ('', '?' + '-'*n))


def read(first, second, n):
    high = n-second
    if first == n:
        return high, high, None
    if first < high:
        return first, high, 0
    assert first > high
    return high, high, first-high


def short_book(x, u, s, n):
    if s is None:
        old = ''
    elif s:
        old = '?' + '-'*s
    else:
        old = '?'*(u-x)
    return (old + '+'*x).rjust(n, '0')


def all_notes(n):
    for x in range(n+1):
        yield x, x, None
        for s in range(n-x-1, 0, -1):
            yield x, x, s
        for u in range(x+1, n+1):
            yield x, u, 0


def plan(n, distance):
    """A single book. Each query adds its page to those already in the book."""
    half = distance//2
    for c in range(n):
        for _ in range(distance-half if c == 0 else distance):
            yield '', c
    if half:
        for j in range(half):
            yield '+?' if j == 0 else '', 0
        move = '-'*(n+1)
    else:
        move = '?' + '-'*n
    for c in range(n):
        for _ in range(distance-half if c == n-1 else distance):
            yield move, c
            move = ''


def run(note, questions):
    answers = 0
    for extra, c in questions:
        note = write(note, extra)
        answers = 2*answers + int(ask(note, singles=c))
    return answers


def check(n):
    population = Counter({start: 1})
    for j in range(n):
        more = Counter()
        for note, count in population.items():
            for s in '-0+?':
                more[mark(note, s)] += count
        population = more
    notes = list(all_notes(n))
    assert len(notes) == n*n+n+1 and set(notes) == set(population)
    assert sum(population.values()) == 4**n
    for note in notes:
        assert write(start, short_book(*note, n)) == note
        assert read(*lines(note, n), n) == note
    grid = {lines(note, n) for note in notes}
    assert grid == {(a,b) for a in range(n+1) for b in range(n+1)
                    if a+b != n or a == n}
    for note, count in population.items():
        hats, mufflers = lines(note, n)
        assert (count == 1) == (hats == n-1 or hats == n and mufflers == 0)
        if hats == n-1:
            assert short_book(*note,n) == '?' + '-'*(n-1-note[0]) + '+'*note[0]
    for r in range(1, 6):
        guests = list(plan(n, r))
        assert len(guests) == 2*n*r-r//2
        assert sum(len(w) for w, c in guests) == n+(3 if r > 1 else 1)
        answers = [run(note, guests) for note in notes]
        assert min((x ^ y).bit_count() for x,y in combinations(answers, 2)) == r
    if n == 12:
        useful = defaultdict(set)
        for i, (x, u, s) in enumerate(notes):
            useful[sum(lines((x,u,s),n))-n].add(i)
        print('Numbers of notes with a gap, a fit, an overlap',
              *(sum(len(v) for j,v in useful.items() if (j>0)-(j<0)==k)
                for k in (-1,0,1)))
        print('Only one visible album', [(i, short_book(*z,n)) for i,z in enumerate(notes)
                                          if population[z] == 1])


if __name__ == '__main__':
    for n in range(1, 17):
        check(n)
    print('Lengths 1 through 16, distances 1 through 5')
