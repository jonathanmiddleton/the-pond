"""Five waves. Run with Python 3.10+ and no packages.

An ant takes eleven neighbouring steps around an eleven-site ring from 0.
The kitchen gets the final counts of landings and the last site. Additional
waves are bits. Each sender has only the current piles and the allowed
previous waves. Times and response rules are fixed before the dance.
"""
from collections import Counter, defaultdict
from itertools import product, combinations, combinations_with_replacement

TIMES = (2, 3, 5, 6, 8)
HEAR = (0, 1, 2, 1, 2)


def dances():
    for moves in product((0, 1), repeat=11):
        pos, piles, history = 0, [0]*11, []
        for bit in moves:
            pos = (pos + (1 if bit else -1)) % 11
            piles[pos] += 1
            history.append(tuple(piles))
        yield moves, tuple(history), (tuple(piles), pos)


def directions(moves):
    # Letters a through h denote directions on the first eight steps.
    a,b,c,_,e,f,_,h = moves[:8]
    reverse_six = (a == b and b != c)
    reverse_eight = (a != c and (b == c or f == a))
    return (b, c, e, f ^ reverse_six, h ^ reverse_eight)


def teach():
    # The formulas use a hypothetical route, NOT a visitor's extra knowledge.
    # Compile them into tables indexed only by the visitor's permitted data.
    tables = [{} for t in TIMES]
    for moves, history, _ in dances():
        waves = directions(moves)
        for i,(when,depth) in enumerate(zip(TIMES,HEAR)):
            key = history[when-1], waves[i-depth:i]
            assert tables[i].setdefault(key, waves[i]) == waves[i]
    assert [len(t) for t in tables] == [4,8,32,54,208]
    return tables


def play(tables):
    records = {}
    beaches = Counter()
    for moves, history, beach in dances():
        received = ()
        for table,when,depth in zip(tables,TIMES,HEAR):
            heard = received[len(received)-depth:]
            received += (table[history[when-1],heard],)
        key = beach, received
        assert key not in records
        records[key] = moves
        beaches[beach] += 1
    assert len(records) == 2048 and max(beaches.values()) == 18
    print(len(records), 'dances recovered. Largest beach', max(beaches.values()))
    print('Local table sizes', [len(t) for t in tables])
    return records


def hard_pairs():
    # A subset suffices for a lower bound. Only buttons -2,-1,0,1,2.
    groups = defaultdict(set)
    for _,history,beach in dances():
        if not any(beach[0][3:9]):
            groups[beach].add(history)
    print(sum(map(len,groups.values())), 'walks on the short beach')
    return [pair for group in groups.values() for pair in combinations(sorted(group),2)]


def obligations(pairs,times):
    # Each pair that finishes alike requires at least one differing wave.
    # Drop trailing identical views. If all prior waves agree, the two
    # paths are indistinguishable from that point on.
    out = set()
    ids = {}
    def view(h):
        return ids.setdefault(h,len(ids))
    for a,b in pairs:
        p = [(view(a[t-1]),view(b[t-1])) for t in times]
        while p and p[-1][0] == p[-1][1]:
            p.pop()
        if not p:
            return None
        out.add((0,tuple(p)))
    return out


def possible(rows):
    """Can the remaining visitors separate all these pairs with just one echo?

    A row contains a common previous wave and successive pairs of pile views.
    A visitor has a binary answer for every (previous wave, pile view).
    """
    if not rows:
        return True
    required = defaultdict(set)
    waiting = []
    for prev, pair in rows:
        left, right = pair[0]
        u, v = (prev,left), (prev,right)
        if len(pair) == 1:
            # Last chance. These two answers must differ.
            required[u].add(v)
            required[v].add(u)
        else:
            required[u]
            required[v]
            waiting.append((u,v,pair[1:]))

    # Two-colour each connected component, including isolated views.
    side = {}
    blocks = []
    for root in sorted(required):
        if root in side:
            continue
        comp = [root]
        side[root] = 0
        for x in comp:
            for y in required[x]:
                if y in side:
                    if side[x] == side[y]:
                        return False
                else:
                    side[y] = 1 - side[x]
                    comp.append(y)
        blocks.append(comp)
    if not waiting:
        return True

    # Branch on the orientation of each component. Process large blocks first.
    weight = Counter(z for a,b,_ in waiting for z in (a,b))
    blocks.sort(key=lambda c: -sum(weight[z] for z in c))
    idx = {v:i for i,block in enumerate(blocks) for v in block}
    ready = [[] for _ in blocks]
    for row in waiting:
        u,v,_ = row
        ready[max(idx[u],idx[v])].append(row)
    assigned = {}

    def extend(j,carry):
        if j == len(blocks):
            return possible(carry)
        # Complementing every answer at this visit is harmless. The next
        # visitor can exchange its two input labels. Fix the first orientation.
        for turn in range(1 if j == 0 else 2):
            for u in blocks[j]:
                assigned[u] = side[u] ^ turn
            extra = {(assigned[u],rest) for u,v,rest in ready[j]
                     if assigned[u] == assigned[v]}
            todo = carry | extra
            # Later choices must work even on the subset already passed on.
            if extra and j+1 < len(blocks) and len(todo)>2 and not possible(todo):
                continue
            if extend(j+1,todo):
                return True
        return False
    return extend(0,set())


def test_one_wave():
    pairs = hard_pairs()
    # A wave at 0 is constant. At 11 the kitchen already knows the piles
    # and the previous wave, so can supply such a terminal answer itself.
    calendars = count = 0
    for times in combinations_with_replacement(range(1,11),5):
        calendars += 1
        rows = obligations(pairs,times)
        if rows is None:
            continue
        count += 1
        assert not possible(rows), times
        print(*times, 'ruled out')
    assert (calendars,count) == (2002,20)
    print('All', calendars, 'schedules fail with one previous wave.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so the checks are active.')
    play(teach())
    test_one_wave()
