"""Two on the stairs. Python 3. Count questions without listing all 2**64."""
from collections import defaultdict
from itertools import product

def slip(x, i=0):
    v = sum((-1 if d % 2 else 1) * x[(i+d) % len(x)] for d in range(1, len(x)))
    return (v+1)//2

def stair(x):
    return tuple(slip(x, i) for i in range(len(x)))

def flip(u, j):
    return u[:j] + (1-u[j],) + u[j+1:]

def check(n):
    # Guests B onwards. 0 is breakfast. Always keep A's bell.
    others = list(product((0, 1), repeat=n-1))
    slips = {u: stair((0,)+u) for u in others}
    opposite = {u: stair((1,)+u) for u in others}
    graph = defaultdict(set)
    for u in others:
        s = slips[u]
        assert s[0] == opposite[u][0]
        for j in range(n-1):
            v = flip(u, j)
            t = opposite[v]
            # Exactly one bell changes among the two who changed meals.
            assert (s[0]+t[0]+s[j+1]+t[j+1]) % 2
            if s[0] == t[0]:
                graph[u].add(v)
                # The other guest is a possible partner for A.
                assert slips[v][j+1] == s[j+1]
                assert opposite[u][j+1] == t[j+1]
                assert (s[j+1]+t[j+1]) % 2

    # An answer must be constant per component. There is one per slip.
    blocks = {}
    unseen = set(others)
    while unseen:
        todo = [unseen.pop()]
        value = slips[todo[0]][0]
        assert value not in blocks
        blocks[value] = 0
        while todo:
            u = todo.pop()
            assert slips[u][0] == value
            blocks[value] += 1
            for v in graph[u]:
                if v in unseen:
                    unseen.remove(v)
                    todo.append(v)
    assert len(blocks) == (n+1)//2
    print(n, sorted(blocks.items()), 'questions', 2**len(blocks))
    if n == 7:
        assert blocks == {-1: 7, 0: 35, 1: 21, 2: 1}
        assert max(blocks.values()) > len(others)//2

def rooms(reversed_card):
    for x in product((0, 1), repeat=7):
        s = stair(x)
        a = int(all(x[1:])) ^ reversed_card
        c = 1 - s[2] % 2
        if x == (a, 1, c, 1, 1, 1, 1):
            yield x, (s[0], s[2])

if __name__ == '__main__':
    for n in range(3, 16, 2):
        check(n)
    pair = list(rooms(False))
    assert pair == [((0, 1, 0, 1, 1, 1, 1), (0, 1)), ((1,)*7, (0, 0))]
    assert not list(rooms(True))
    print('In the play', pair)
    print('Reverse A', list(rooms(True)))
