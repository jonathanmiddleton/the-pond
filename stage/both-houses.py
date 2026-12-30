"""Both houses. All the mornings of a week with one spindle and one post.
Python 3.10 or later. No files required. Keep assertions on.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement as choose, product

# 0 Me, 1 Us, 2 You. A list of words that cost the cook a fourth call.
lists = ('M', 'U', 'Y', 'MU', 'MY', 'UY')
rooms = list(product(lists, repeat=2))
dials = [''.join(w) for w in product('012', repeat=3)]


def enter(pair, orders):
    return ''.join(str((int(x) + ('MUY'[int(x)] in slow)) % 3)
                   for x, slow in zip(pair,orders))


def answers(dial, orders):
    for pair in product('012',repeat=2):
        a,b = map(int, enter(pair,orders))
        if (dial[b],dial[a]) == pair:
            yield ''.join(pair)


heard = {d: [tuple(answers(d,s)) for s in rooms] for d in dials}
can_start = [d for d in dials if all(heard[d])]
opening = ('020', '110', '122')
sides = (('101','220'), ('100','221'))  # picture, address


def book(plan, who=range(36)):
    pages = defaultdict(set)
    for i in who:
        for page in product(*(heard[d][i] for d in plan)):
            pages[page].add(i)
    return {p:tuple(sorted(v)) for p,v in pages.items()}


def marks(page):
    return ''.join('-' if a == b else 'L' if int(a) == j else 'R'
                   for j,(a,b) in enumerate(page))


def counter(page):
    s = marks(page)
    if s.count('-') == 2:
        return (0,1)
    odd = '-' if '-' in s else 'L' if s.count('L') == 1 else 'R'
    assert s.count(odd) == 1
    return ((0,), (0,1), (1,))[s.index(odd)]


def ending(who, options):
    pages = defaultdict(dict)
    for code,dials_ in enumerate(options):
        for tail, numbers in book(dials_,who).items():
            assert len(numbers) == 1
            n, = numbers
            pages[tail][code] = n
        assert all(heard[d][i] for i in who for d in dials_)
    return pages


def our_week():
    first = book(opening)
    assert len(first) == len(set(map(marks,first))) == 24
    result = Counter()
    for page in sorted(first,key=marks):
        paths = counter(page)
        outcome = ending(first[page],[sides[i] for i in paths])
        promise = True
        for tail,ways in outcome.items():
            n, = set(ways.values()) # the fitter can find both lists
            if len(paths) == 1:
                continue
            slips = ''.join(enter(day,rooms[n]) for day in tail)
            private = len(ways) == 2
            assert private == (tail[1] == '22') == ('2' not in slips)
            result['both' if private else 'one'] += 1
            if not private:
                promise = False
        if len(paths) == 2:
            assert promise == (marks(page)[:2] == '--')
            result['free'] += 1
            result['promises'] += promise
        if marks(page).lstrip('-').startswith('R'):
            continue
        entry = ''.join('PA'[i] for i in paths)
        def label(t):
            a, = set(outcome[t].values())
            return ''.join(t) + ' ' + '/'.join(rooms[a])
        print(marks(page),entry.ljust(2),'  '.join(label(t) for t in sorted(outcome)))
    assert result == Counter(one=36, both=14, free=12, promises=2)
    print(result)


# The apprentice can send two prepared instructions for the two days.
# Order does not affect which lists can be told apart for a given side.
pairs = list(choose(dials,2))


@lru_cache(None)
def good(group):
    yes = set()
    for k,p in enumerate(pairs):
        if not all(heard[d][n] for d in p for n in group):
            continue
        if all(len(v) == 1 for v in book(p,group).values()):
            yes.add(k)
    return frozenset(yes)


def count():
    totals = Counter()
    viable = []
    for start in choose(can_start,3):
        desks = [good(ns) for ns in book(start).values()]
        desk = min(desks,key=len)
        # Each possible page needs a working continuation. One of the two
        # continuations must work on a page with the fewest choices.
        any_ = False
        for x in sorted(desk):
            ys = set(range(len(pairs)))
            for z in desks:
                if x not in z:
                    ys.intersection_update(z)
            for y in sorted(ys):
                if y in desk and y < x:
                    continue
                any_ = True
                assert x != y
                # Up to exchanging the last two days on both programmes.
                for b in {pairs[y], pairs[y][::-1]}:
                    free = promises = 0
                    for ns in book(start).values():
                        if x not in good(ns) or y not in good(ns):
                            continue
                        free += 1
                        end = ending(ns,(pairs[x],b))
                        # For every pair that made it here even a reader
                        # missing the card can decode either continuation.
                        assert all(len(set(k.values())) == 1 for k in end.values())
                        promises += all(len(k) == 2 for k in end.values())
                    totals[free,promises] += 1
        if any_:
            viable.append(start)
    assert viable == [opening, ('100','121','220')]
    assert max(k[0] for k in totals) == 12
    assert max(k[1] for k in totals) == 2
    print('Possible starts',viable)
    print('(Free, promises)',totals)


if __name__ == '__main__':
    our_week()
    count()
