"""Under Remarks. Python 3.10 or later, assertions on. No imports beyond Python.
Run as a script for the counts. Ask for plates(6) to see the actual calls.
A guest gets a ticket by standing in a queue. Positive number for a Yes,
negative for a No. No information from which word arrived in the pipe.
"""
from collections import Counter, defaultdict
from itertools import combinations, product


def tickets(n):
    rooms = range(1, n + 1)
    answers = {}
    for day in product('NY', repeat=n):
        line = sorted(rooms, key=lambda i: day[i - 1] == 'N')
        answers[''.join(day)] = {
            i: place if day[i - 1] == 'Y' else -place
            for place, i in enumerate(line, 1)
        }
    return answers


def piles(days, read):
    by_answer = defaultdict(list)
    for day in days:
        by_answer[read(day)].append(day)
    return by_answer.values()


def last_call(n, word, heard, possible, replies):
    # Take a question with a different answer on every remaining day if possible.
    for i in range(1, n + 1):
        if i not in heard and len({replies[d][i] for d in possible}) == len(possible):
            return i
    if word == 'Odd':
        if all(a < 0 for a in heard.values()):
            return 1
        return 1 if heard[n - 1] > 0 else 2
    if all(a > 0 for a in heard.values()):
        return n - 1
    two, four = heard[2], heard[4]
    if two < 0 and (four == 3 or (four < 0 and two == four + 1)):
        return n - 1
    return n


def plates(n):
    """For each day and word give the calls, what they leave and a spare call."""
    assert n >= 6 and n % 2 == 0
    replies = tickets(n)
    book = {day: {} for day in replies}
    for word, start in [('Even', 2), ('Odd', 3)]:
        inside = tuple(range(start, n, 2))
        for days in piles(replies, lambda d: tuple(replies[d][i] for i in inside)):
            heard = {i: replies[days[0]][i] for i in inside}
            last = last_call(n, word, heard, days, replies)
            assert last not in heard
            for left in piles(days, lambda d: replies[d][last]):
                assert 1 <= len(left) <= 2
                extra = None
                if len(left) == 2:
                    a, b = left
                    extra = next(i + 1 for i in range(n) if a[i] != b[i])
                    assert extra not in (*inside, last)
                    assert replies[a][extra] != replies[b][extra]
                for d in left:
                    calls = tuple((i, replies[d][i]) for i in (*inside, last))
                    book[d][word] = calls, tuple(left), extra
    return book


def give(day):
    # A boy choosing a single good word by the egg cups.
    word = 'Even' if day[-2] == 'N' else 'Odd'
    if day[1:3] != 'NY':
        return word
    room = 'Y' if len(day) == 6 else day[-1] if word == 'Even' else day[0]
    if room == 'Y':
        return 'Odd' if word == 'Even' else 'Even'
    return word


def count(n):
    m = n // 2
    misses = 3 ** (m - 1) + 2 ** m - 1
    records = plates(n)
    fixed, work, one = Counter(), {}, Counter()
    for day, ways in records.items():
        good = []
        for word, (calls, left, extra) in ways.items():
            assert len(calls) == m
            other = 'Odd' if word == 'Even' else 'Even'
            sent = word if extra is None else other
            if sent == word:
                fixed[word] += 1
                good.append(word)
        assert good and give(day) in good
        one[give(day)] += 1
        work[day] = tuple(good)
    assert Counter(map(len, work.values())) == {1: 2 * misses, 2: 2 ** n - 2 * misses}
    assert fixed == {'Even': 2 ** n - misses, 'Odd': 2 ** n - misses}
    assert one == {'Even': 2 ** (n - 1), 'Odd': 2 ** (n - 1)}
    print(n, 'rooms,', len(records), 'breakfasts,', sum(fixed.values()),
          'sheets,', 2 * misses, 'with only one word')
    if n == 6:
        # What can be inferred from the three cups?
        for group in piles(work, lambda d: d[1:3] + d[4]):
            assert len({give(d) for d in group}) == 1
            assert {len(work[d]) for d in group} == {1, 2}
        for day in ['NNNNNN', 'YNNNNN', 'YYYYYY']:
            print(day, work[day], records[day])


def four():
    # Try every first call. For each answer independently pick one second call.
    # A policy is represented by the set of days it can establish with certainty.
    table = tickets(4)
    days = set(table)
    rooms = range(1, 5)
    policies = set()
    for first in rooms:
        options = []
        for group in piles(table, lambda d: table[d][first]):
            success_sets = set()
            for second in rooms:
                if second == first:
                    continue
                results = piles(group, lambda d: table[d][second])
                success_sets.add(frozenset(p[0] for p in results if len(p) == 1))
            options.append(success_sets)
        for choices in product(*options):
            policies.add(frozenset().union(*choices))
    best = [a for a in policies if not any(a < b for b in policies)]
    assert not any(a | b == days for a, b in product(best, repeat=2))
    assert any(a | b | c == days for a, b, c in combinations(best, 3))
    print('Four rooms. Three possible words needed.', len(best), 'maximal sets.')


if __name__ == '__main__':
    four()
    for n in range(6, 15, 2):
        count(n)
