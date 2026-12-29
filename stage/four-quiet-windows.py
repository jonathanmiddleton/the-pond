"""Four quiet windows. Python 3.10 or later with assertions on.

    python four-quiet-windows.py           # the prices and both rotas
    python four-quiet-windows.py 540       # also play one setting twice
    python four-quiet-windows.py --post    # include the extra trip
    python four-quiet-windows.py --turns   # include the longer turn count

Little pip's printing office. The ninth line gives the two strings and
three ties. Seven questions gives the two stops for each meeting.
The new rule lets one slip go through the office before the errands.
"""
from collections import Counter
from functools import cache, lru_cache, reduce
from itertools import combinations, product
from operator import and_, or_
import sys

DRAWER = 'VO OP PL LK KC YC YL YP OT YG GV VT GT VC TK GK TL'.split()
UPPER = 'OP PL LK KC YC YL YP YG GV VC'.split()
LOWER = 'VO OT VT GT TK GK'.split()
WINDOWS = (1, 4, 7, 9)
MEET = 'KV VL PY GP LG CO TC YT OK'.split()
HIS = 'VT LK YG PL GK OT YC TL GK'.split()
HERS = 'TK VT PL GT YL VC TK YG OT'.split()


def interleave(a=0, b=0, extra=False, prefix=()):
    if len(prefix) == 17:
        yield prefix
        return
    # The upper and lower lines may be interleaved. TL comes after TK.
    if a < len(UPPER):
        yield from interleave(a+1, b, extra, prefix+(UPPER[a],))
    # OP before OT, GV before VT.
    if b < len(LOWER) and (b != 1 or a >= 1) and (b != 2 or a >= 9):
        yield from interleave(a, b+1, extra, prefix+(LOWER[b],))
    if b >= 5 and not extra:
        yield from interleave(a, b, True, prefix+('TL',))


def serial(types):
    return tuple(DRAWER.index(t) for t in types)


# The printer numbers the settings 1 through 670.
orders = [None] + sorted(interleave(), key=serial)
tickets = range(1, len(orders))
clock = range(1, 18)
locations = {k: {p: i for i, p in enumerate(orders[k], 1)} for k in tickets}
assert len(locations) == len(set(orders[1:])) == 670


def colour(k, t):
    where = locations[k]
    return 'O' if t < where['VO'] else 'V' if t < where['OT'] else 'T'


def four(k):
    return ''.join(colour(k, t) for t in WINDOWS)


def turn(k, card='VOVO'):
    return sum(a == b for a, b in zip(four(k), card)) % 2


def blank(k):
    a, b, c, d = four(k)
    dark = a == 'V' or b == 'O'
    if c == 'O':
        dark = False      # turn once to the unmarked back
    return int(dark or d == 'O')


def answer(k, question):
    his, hers = question
    d = locations[k]
    return sum(1 << j for j in range(9)
               if d[HIS[j]] <= his and d[HERS[j]] <= hers)


def read(value):
    return ' '.join(s for j, s in enumerate(MEET) if value >> j & 1) or 'none'


# Use all 289 addresses to form the sounds, including addresses giving
# a constant reply. A sound is what remains of a setting without the slip.
addresses = list(product(clock, repeat=2))
piles = {}
for k in tickets:
    row = tuple(answer(k, q) for q in addresses)
    piles.setdefault(row, []).append(k)
group = list(piles.values())
number = {k: i for i, same in enumerate(group) for k in same}
universe = (1 << len(group)) - 1
twins = sum(1 << i for i, same in enumerate(group) if len(same) == 2)
third = sum(1 << number[k] for k in tickets if locations[k]['VO'] == 3)
assert Counter(map(len, group)) == {1: 198, 2: 236}
assert not third & twins and third.bit_count() == 98


def indexes(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m -= b


def names(m):
    return sorted(k for i in indexes(m) for k in group[i])


def divide(q):
    parts = {}
    for i, same in enumerate(group):
        v = answer(same[0], q)
        parts[v] = parts.get(v, 0) | (1 << i)
    return parts


by_answer = {q: divide(q) for q in addresses}
same_parts = {}
for q, parts in by_answer.items():
    if len(parts) > 1:
        same_parts.setdefault(tuple(sorted(parts.values())), q)
assert len(same_parts) == 98


@lru_cache(maxsize=4096)
def branches(m):
    """Each different division on this pool. Keep one address per division."""
    unique = {}
    for buckets, q in same_parts.items():
        pieces = tuple(sorted(r for h in buckets if (r := m & h)))
        if len(pieces) > 1:
            unique.setdefault(pieces, q)
    opts = [(q, tuple(sorted(x, key=int.bit_count, reverse=True)))
            for x, q in unique.items()]
    return sorted(opts, key=lambda z: (z[1][0].bit_count(), -len(z[1])))


@cache
def enough(m, d):
    """Can we identify one sound in at most d further errands?"""
    n = m.bit_count()
    if n <= 1:
        return True
    if d < 1:
        return False
    if n <= d + 1:
        # Any two distinct sounds have an address telling them apart.
        return True
    options = branches(m)
    # In each branch the chosen division becomes constant and no other
    # division can gain answers. Even the d largest have to suffice.
    sizes = sorted((len(x) for _, x in options), reverse=True)
    bound = 1
    for size in sizes[:d]:
        bound *= size
    if n > bound:
        return False
    return any(all(enough(x, d-1) for x in kids) for q, kids in options)


def sides(fun):
    each = [0, 0]
    for k in tickets:
        r = int(fun(k))
        b = 1 << number[k]
        assert each[r] & b == 0
        each[r] |= b
    assert each[0] & each[1] == twins and each[0] | each[1] == universe
    return tuple(each)


def admits(code, d=6):
    return all(enough(m, d) for m in sorted(code, key=int.bit_count, reverse=True))


def old_prices():
    counts = Counter()
    for same in group:
        if len(same) != 2:
            continue
        a, b = same
        t, = [j for j in clock if colour(a, j) != colour(b, j)]
        assert t in WINDOWS and locations[a]['OT'] == locations[b]['OT']
        assert (locations[a]['VO'], locations[b]['VO']) == (t, t+1)
        counts[t] += 1
    assert counts == {1: 110, 4: 74, 7: 38, 9: 14}
    assert {locations[a]['OT'] for a, b in (s for s in group if len(s) == 2)
            if locations[a]['VO'] == 1} == set(range(3, 13))
    assert not enough(twins, 5) and enough(twins, 6)
    assert not enough(twins | third, 6) and enough(universe, 7)
    assert not admits(sides(blank)) and admits(sides(turn))
    print('Twin differences by line', sorted(counts.items()))
    print('Clean on both sides needs seven errands. A spot in advance needs six.')


def four_windows():
    # Allow any binary report on the 14 four-letter strings, not just turns.
    words = sorted({four(k) for k in tickets})
    assert len(words) == 14
    edges = {(four(a), four(b)) for a, b in (s for s in group if len(s) == 2)}
    assert len(edges) == 10
    for i in range(1 << (len(words)-1)):
        table = {s: i >> j & 1 for j, s in enumerate(words)}
        if all(table[a] != table[b] for a, b in edges):
            yield table


class Counterfoil:
    """m is a set of sounds. For each sound keep all its possible settings
    until the envelope is opened. Count envelopes left closed, not errands.
    """
    def __init__(self, masks):
        self.masks = masks

    def possible(self, m, d):
        return all(enough(side & m, d) for side in self.masks)

    def errands(self, m, d):
        if d:
            for q, kids in branches(m):
                if all(self.possible(h, d-1) for h in kids):
                    yield q, kids

    @cache
    def keep(self, m, d):
        """Every largest possible set of closed envelopes at this point."""
        if not self.possible(m, d):
            return frozenset()
        if m & twins == m:
            return frozenset([0])
        if not m & twins and enough(m, d):
            return frozenset([m])
        result = {0}  # open now
        best = 0
        for q, kids in self.errands(m, d):
            choices = [self.keep(h, d-1) for h in kids]
            count = sum(next(iter(z)).bit_count() for z in choices)
            if count < best:
                continue
            if count > best:
                result.clear()
                best = count
            # An errand splits the pool into disjoint parts.
            result.update(sum(row) for row in product(*choices))
        return frozenset(result)


def account():
    seen = wins = 0
    previous = None
    for table in four_windows():
        seen += 1
        code = sides(lambda k: table[four(k)])
        ok = admits(code)
        assert ok == (table['VVVT'] != table['VVTT'])
        if not ok:
            continue
        wins += 1
        agent = Counterfoil(code)
        # Test all addresses here, even equivalent ones.
        starts = [q for q, parts in by_answer.items()
                  if all(agent.possible(h, 5) for h in parts.values())]
        assert starts == [(3, 13)]
        parts = by_answer[starts[0]]
        must = [read(v) for v, h in parts.items() if not any(agent.errands(h, 5))]
        assert must == ['GP']
        saved = agent.keep(universe, 6)
        assert len(saved) == 2 and all(x.bit_count() == 114 for x in saved)
        assert previous is None or saved == previous
        previous = saved
    assert (seen, wins) == (8, 4)
    shared = reduce(and_, saved)
    assert shared.bit_count() == 112
    assert sorted(names(x ^ shared) for x in saved) == [[525, 537], [528, 540]]
    print(wins, 'of', seen, 'possible assignments can do it in six.')
    print('First errand with the seal intact', starts[0])
    agent = Counterfoil(sides(turn))
    assert agent.keep(universe, 6) == saved
    print('First reply     settings     twins*2     left sealed')
    for v, m in parts.items():
        total = len(names(m))
        doubled = 2 * (m & twins).bit_count()
        spared, = {(x & m).bit_count() for x in saved}
        print(f'{read(v):15}{total:6}{doubled:12}{spared:14}')
    print('112 always spared', *names(shared))
    print('Also spared', 'either 525 and 537 or 528 and 540.')
    return agent, saved


# Witnesses. Internal nodes give both stops and a dictionary by reply.
# Zeroes in place of both stops mean open. A leaf is a setting number.
FORK = [(3, 13), (5, 15), (17, 6)]
ROUTES = {
    8: {540: [(8, 12), (7, 12), (16, 7)], 537: [(8, 12), (16, 9), (8, 13)]},
    9: {540: [(9, 12), (8, 12), (16, 7)], 537: [(9, 12), (16, 8), (7, 13)]},
}


def rota(book, saved, via):
    # Fix the addresses on the two walks in the letter. Check along the
    # way that the children still attain this exact set of unbroken seals.
    required = {}
    for k, further in ROUTES[via].items():
        trail = ()
        for q in FORK + further:
            assert required.setdefault(trail, q) == q
            trail += answer(k, q),

    def ask(m, q, after):
        out = {v: after(h, v) for v, part in by_answer[q].items()
               if (h := part & m)}
        return [*q, out]

    def opened(m, d, bit):
        if m.bit_count() == 1:
            only, = [k for k in names(m) if turn(k) == bit]
            return only
        assert d > 0
        q = next(q for q, kids in branches(m) if all(enough(h, d-1) for h in kids))
        return ask(m, q, lambda h, v: opened(h, d-1, bit))

    def fits(h, d):
        return (saved & h) in book.keep(h, d)

    def closed(m, d, trail):
        assert fits(m, d)
        q = required.get(trail)
        if q is None:
            if not m & saved:
                return [0, 0, {bit: opened(h, d, bit)
                               for bit, side in enumerate(book.masks)
                               if (h := side & m)}]
            if m.bit_count() == 1:
                only, = names(m)
                return only
            q = next(q for q, kids in book.errands(m, d)
                     if all(fits(h, d-1) for h in kids))
        assert d > 0
        return ask(m, q, lambda h, v: closed(h, d-1, trail+(v,)))

    return closed(universe, 6, ())


def walk(k, node, face=turn, limit=6):
    asked = []
    when = None
    while type(node) is not int:
        p, q, table = node
        if p:
            v = answer(k, (p, q))
            asked.append(((p, q), read(v)))
        else:
            assert when is None
            when = len(asked)
            v = face(k)
        node = table[v]
    assert node == k and len(asked) <= limit
    return asked, when


def witnesses(book, saved):
    trees = {}
    for via, tag in [(8, 540), (9, 537)]:
        target, = [m for m in saved if m >> number[tag] & 1]
        tree = rota(book, target, via)
        records = {k: walk(k, tree) for k in tickets}
        kept = [k for k in tickets if records[k][1] is None]
        assert kept == names(target) and len(kept) == 114
        for k in (537, 540):
            asked, when = records[k]
            assert [q for q, word in asked] == FORK + ROUTES[via][k]
            assert when == (None if tag == k else 6)
        trees[via] = tree
    for k in (537, 540):
        left, right = (walk(k, tree)[0] for tree in trees.values())
        assert [a for _, a in left] == [a for _, a in right]
    print('Both rotas checked at all 670 settings. 556 seals broken on each.')
    return trees


def show(k, trees):
    print('Setting', k, four(k), ['plain', 'GP'][turn(k)])
    for via, tree in trees.items():
        moves, when = walk(k, tree)
        print('Route via', via)
        for t in range(len(moves)+1):
            if t == when:
                print('   Open', ['plain', 'GP'][turn(k)])
            if t < len(moves):
                (a, b), v = moves[t]
                print(f'   {a:2}/{b:<2}    {v}')
        if when is None:
            print('   Keep it shut')


def turns_only():
    """Optional. Pay also for each turn, allowing all seventeen hands.
    Any turn at 12 or later wastes 670, since all colours there are T.
    """
    assert {colour(k, j) for k in tickets for j in range(12, 18)} == {'T'}
    visit = [1, 4, 7, 9, 2, 3, 5, 6, 8, 10, 11]
    choices = {}
    for t in visit:
        choices[t] = []
        page = [colour(k, t) for k in tickets]
        for n in range(len(set(page))+1):
            for letters in combinations(sorted(set(page)), n):
                # A pair of twins agrees everywhere else.
                if t in WINDOWS and (('O' in letters) == ('V' in letters)):
                    continue
                hits = [int(x in letters) for x in page]
                choices[t].append((sum(hits), ''.join(letters), hits))

    def build(i=0, price=0, actions=(), counts=(0,)*670):
        if i == len(visit):
            yield price, max(counts), actions, counts
            return
        j = visit[i]
        for fee, marks, is_on in choices[j]:
            if price+fee <= 742:
                plan = actions+((j, marks),) if fee else actions
                updated = tuple(a+b for a, b in zip(counts, is_on))
                yield from build(i+1, price+fee, plan, updated)

    # The best possible without a ceiling, at most three, at most two.
    result = {}
    candidates = sorted(build())
    assert len(candidates) == 279
    for fee, worst, plan, times in candidates:
        assert worst >= 2
        jobs = [p for p in (17, 3, 2) if p >= worst and p not in result]
        if jobs and admits(sides(lambda k: times[k-1] % 2)):
            for p in jobs:
                result[p] = fee
                print('At most', p, 'turns per setting.', fee, 'in all.',
                      sorted(plan), dict(sorted(Counter(times).items())))
        if len(result) == 3:
            break
    assert result == {2: 742, 3: 712, 17: 710}


def crowd(m):
    return m.bit_count() + (m & twins).bit_count()


def mask(*ids):
    return sum(1 << number[k] for k in ids)


def ninth(k):
    """One change. Also turn the round for teal at nine."""
    return turn(k) ^ int(colour(k, 9) == 'T')


def classes():
    # Flip on teal at neither, either or both of windows 4 and 9.
    for x, y in product((0, 1), repeat=2):
        def report(k, x=x, y=y):
            return (turn(k) ^ (x * (colour(k, 4) == 'T'))
                    ^ (y * (colour(k, 9) == 'T')))
        yield x, y, report


@cache
def after(m, d):
    """Fewest further errands across a pool, once we know the side."""
    if m.bit_count() < 2:
        return 0
    return m.bit_count() + min(
        sum(after(h, d-1) for h in kids) for q, kids in branches(m)
        if all(enough(h, d-1) for h in kids))


class Book(Counterfoil):
    def __init__(self, face):
        super().__init__(sides(face))
        self.face = face
        self.tag = [{number[k]: k for k in tickets if face(k) == s} for s in (0, 1)]

    @cache
    def before(self, m, d, want):
        """Fewest further errands, subject to this particular best set."""
        if not want:
            return sum(after(m & h, d) for h in self.masks)
        if want == m:
            return after(m, d)
        return crowd(m) + min(
            sum(self.before(h, d-1, h & want) for h in kids)
            for q, kids in self.errands(m, d)
            if all(h & want in self.keep(h, d-1) for h in kids))

    @cache
    def best(self, m, d, promise):
        """Keep the named promises. Return one largest set, or None."""
        if not self.possible(m, d):
            return None
        if not promise:
            return min(self.keep(m, d))
        if not m & twins and enough(m, d):
            return m
        record = None
        for q, kids in self.errands(m, d):
            choices = [self.best(h, d-1, h & promise) for h in kids]
            if None not in choices:
                total = sum(choices)
                if record is None or total.bit_count() > record.bit_count():
                    record = total
        return record

    @cache
    def open_late(self, m, d, bit):
        """All possible late pairs after opening. This pool cannot finish
        on time. Save one way to proceed for each late pair.
        """
        assert not enough(m, d)
        out = {}
        if d == 0:
            if m.bit_count() == 2:
                k = tuple(sorted(self.tag[bit][j] for j in indexes(m)))
                out[k] = branches(m)[0][0]
            return out
        for q, kids in branches(m):
            missed = [h for h in kids if not enough(h, d-1)]
            if len(missed) == 1:
                for pair in self.open_late(missed[0], d-1, bit):
                    out.setdefault(pair, q)
        return out

    @cache
    def late(self, m, d, promise):
        """The closed version. Exactly two settings may need the seventh
        errand. For each pair keep a largest set of unbroken seals and
        the first move attaining it. Zeroes mean open before going on.
        """
        assert self.best(m, d, promise) is None
        out = {}
        if not promise:
            failed = [(m & a, i) for i, a in enumerate(self.masks)
                      if not enough(m & a, d)]
            if len(failed) == 1:
                z, i = failed[0]
                for pair in self.open_late(z, d, i):
                    out[pair] = (0, (0, 0))
        if d == 0:
            if crowd(m) == 2 and not m & twins:
                out[tuple(names(m))] = (m, branches(m)[0][0])
            return out
        for q, kids in branches(m):
            kept = [self.best(h, d-1, h & promise) for h in kids]
            if kept.count(None) != 1:
                continue
            late = kids[kept.index(None)]
            rest = sum(v for v in kept if v is not None)
            for pair, (saved, _) in self.late(late, d-1, late & promise).items():
                total = rest | saved
                if pair not in out or total.bit_count() > out[pair][0].bit_count():
                    out[pair] = (total, q)
        return out

    @cache
    def together(self, m, d, pair):
        """Do 487 and 499 stay together until opening? Follow their
        common replies through every feasible route. None means that
        any late pair has already taken a different road.
        """
        tag = mask(487, 499)
        assert m & tag == tag
        if d == 0:
            return pair is None or set(pair) != {487, 499}
        for q, kids in branches(m):
            fail = [z for z in kids if self.best(z, d-1, z & FOUR) is None]
            if pair is None:
                if fail:
                    continue
            elif len(fail) != 1 or pair not in self.late(fail[0], d-1, fail[0] & FOUR):
                continue
            h = next(z for z in kids if z & tag)
            if h & tag != tag:
                return False
            if not self.together(h, d-1, pair if h in fail else None):
                return False
        # If we open at this point the sisters are still together.
        return True

    def tour(self, promise, pair):
        """Build a complete rota, including the two late settings."""
        def visit(m, d, bit=None):
            if bit is not None:
                if m.bit_count() == 1:
                    return self.tag[bit][m.bit_length()-1]
                if enough(m, d):
                    q = next(q for q, kids in branches(m)
                             if all(enough(h, d-1) for h in kids))
                else:
                    q = self.open_late(m, d, bit)[pair]
            else:
                r = promise & m
                kept = self.best(m, d, r)
                if kept is None:
                    _, q = self.late(m, d, r)[pair]
                elif not kept:
                    q = (0, 0)
                elif m.bit_count() == 1:
                    only, = names(m)
                    return only
                else:
                    q = next(q for q, kids in self.errands(m, d)
                             if all(self.best(h, d-1, h & r) == h & kept for h in kids))
            if q == (0, 0):
                return [0, 0, {i: visit(h, d, i) for i, a in enumerate(self.masks)
                               if (h := a & m)}]
            return [*q, {v: visit(h, d-1, bit) for v, a in by_answer[q].items()
                         if (h := a & m)}]

        tree = visit(universe, 6)
        visits = {k: walk(k, tree, self.face, 7) for k in tickets}
        assert [k for k, (moves, _) in visits.items() if len(moves) > 6] == list(pair)
        target = self.late(universe, 6, promise)[pair][0]
        assert [k for k, (_, t) in visits.items() if t is None] == names(target)
        return tree


FOUR = mask(525, 528, 537, 540)
FAMILY = {(487, 525), (490, 528), (525, 537), (525, 587), (528, 540), (528, 590)}
NEIGHBOURS = {(500, 512): 113, (500, 538): 111, (502, 514): 107, (514, 516): 108}


def post():
    for x, y, report in classes():
        # Reverse the rule for T at seven to test the other four
        # assignments. None can keep the promise even with two delays.
        other = Book(lambda k: report(k) ^ int(colour(k, 7) == 'T'))
        assert not other.late(universe, 6, FOUR)
        b = Book(report)
        base = b.keep(universe, 6)
        assert base == Counterfoil(sides(turn)).keep(universe, 6)
        # Minimum total travel comes after minimising openings.
        best = [next(z for z in base if z & mask(k)) for k in (540, 537)]
        fees = [b.before(universe, 6, z) for z in best]
        print('Also turn at teal, windows 4 and 9', x, y, 'least trips', fees)
        assert fees[1]-fees[0] == 19
        assert fees[0] == {(0, 0): 3758, (1, 0): 3762, (0, 1): 3766, (1, 1): 3762}[x, y]
        if not x and not y:
            for i, z in enumerate(best):
                m, bill = universe, 0
                costs = []
                for j, q in enumerate(FORK):
                    bill += crowd(m)
                    for v, a in by_answer[q].items():
                        h = m & a
                        if h and v != answer(540, q):
                            bill += b.before(h, 5-j, h & z)
                    m &= by_answer[q][answer(540, q)]
                    costs.append(bill + b.before(m, 5-j, m & z))
                print('Keeping one, two or three errands alike', costs)
                assert costs == [[3758, 3762, 3779], [3777]*3][i]
        for p, q in product((525, 537), (528, 540)):
            assert b.best(universe, 6, mask(p, q)) is None
        results = b.late(universe, 6, FOUR)
        count = {p: s.bit_count() for p, (s, _) in results.items()}
        expected = dict.fromkeys(FAMILY, 116)
        if y:
            expected.update(NEIGHBOURS)
        assert count == expected
        both = reduce(or_, base)
        for p in FAMILY:
            assert results[p][0] == both
        for other in (487, 499):
            assert set(b.late(universe, 6, FOUR | mask(other))) == FAMILY
        print('Two late settings and the largest number kept', sorted(count.items()))
        for p in results:
            b.tour(FOUR, p)
        if y:
            for p in NEIGHBOURS:
                assert b.together(universe, 6, p)
            s, _ = results[500, 512]
            assert names(both & ~s) == [487, 488, 499, 500, 512]
            assert names(s & ~both) == [526, 538]


def main():
    if not __debug__:
        sys.exit('Please run with assertions on.')
    args = [a for a in sys.argv[1:] if a not in ('--post', '--turns')]
    if any(not s.isdecimal() or int(s) not in tickets for s in args):
        sys.exit('Give setting numbers from 1 to 670, optionally with --turns or --post.')
    old_prices()
    trees = witnesses(*account())
    for n in args:
        show(int(n), trees)
    if '--post' in sys.argv:
        post()
    if '--turns' in sys.argv:
        turns_only()


if __name__ == '__main__':
    main()
