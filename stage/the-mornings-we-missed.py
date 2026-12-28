"""The mornings we missed. Check a porter's method, with Python 3.10 or later.
No input or other files needed. Each trial is an actual book of reply cards.
Bit 0 of a six-bit word means supper in B, bit 1 supper in C, and so on.
"""
from collections import Counter
from functools import lru_cache
from itertools import product

# Stars, not suppers. 1 for B, ... 6 for G. A dot for the empty list.
ROWS = [
    "6 5 4 3 2 1 .",
    "123 23 13 136 36 236 26 16 126 12 125 15 156 135 35 356 56 "
    "256 235 25 245 24 234 34 345 45 456 346 246 46 146 145 134 124 14",
    "2345 12345 1345 1245 1235 1234 12346 1236 12356 1256 1246 "
    "12456 1456 1356 1346 13456 3456 2456 2356 2346 23456",
    "123456"
]

def parse(s):
    return [sum(1 << (int(j)-1) for j in word if j != '.') ^ 21
            for word in s.split()]

def number(order, guest=0):
    value = 0
    for step in range(1, 7):
        if order >> ((guest+step) % 7) & 1:
            value += 1 if step % 2 == 0 else -1
    return (value+1)//2

def sound(order):
    return sum((number(order, i) % 2) << (i-1) for i in range(1, 7))

def both_visits():
    # Evaluate every book twice. Each trial list fixes one line at each place.
    # Each of the remaining lines can say either meal.
    trials = []
    for meal in (0, 1):
        f = {}
        for u in range(64):
            rings = sound(2*u+meal)
            for free in range(64):
                quiet = (u & ~rings) | (free & rings)
                bell = (free & ~rings) | (u & rings)
                assert (quiet, bell) not in f
                f[quiet, bell] = u
        assert len(f) == 4096
        trials.append(f)
    return {b:(u, trials[1][b]) for b, u in trials[0].items()}

def card(u, v):
    # Make a book to realise the arrow. Repeat a meal on any unused line.
    a, b = sound(2*u), sound(2*v+1)
    assert (u ^ v) & ~(a ^ b) == 0
    return (u & ~a) | (v & a), (u & a) | (v & ~a)

def neighbours(row):
    pos = {u:i for i, u in enumerate(row)}
    return [[pos[x] for bit in range(6) if (x:=u ^ (1 << bit)) in pos]
            for u in row]

def divide(row, adj):
    # Break j means j initial Yeses, 0 <= j < n.
    # For a link i < k, a disagreement means i < j <= k.
    # Store a node [i, k, on_disagree, on_agree]. An integer is a leaf.
    n = len(row)
    links = [(i, k) for i in range(n) for k in adj[i] if i < k]
    @lru_cache(None)
    def branch(js, depth):
        if len(js) == 1:
            return js[0]
        if depth == 0:
            return None
        options = []
        for i, k in links:
            yes = tuple(j for j in js if i < j <= k)
            big = max(len(yes), len(js)-len(yes))
            if big >= len(js) or big > 1 << (depth-1):
                continue
            options.append((big, i, k, yes))
        for _, i, k, yes in sorted(options):
            a = branch(yes, depth-1)
            if a is None:
                continue
            b = branch(tuple(j for j in js if not (i < j <= k)), depth-1)
            if b is not None:
                return (i, k, a, b)
        return None
    answer = branch(tuple(range(n)), (n-1).bit_length())
    assert answer is not None
    return answer

def certify_breaks(tree, adj, js, depth):
    if isinstance(tree, int):
        assert js == [tree]
        return
    i, k, fail, ok = tree
    assert depth and i < k and k in adj[i]
    # Just try all possible monotone rows, without reasoning about splits.
    bucket = {0:[], 1:[]}
    for j in js:
        q = [p < j for p in range(len(adj))]
        bucket[q[i] ^ q[k]].append(j)
    assert min(map(len, bucket.values())) > 0
    certify_breaks(fail, adj, bucket[1], depth-1)
    certify_breaks(ok, adj, bucket[0], depth-1)

def plan(books):
    groups = []
    for s, slip in zip(ROWS, (-1, 0, 1, 2)):
        row = parse(s)
        n = len(row)
        assert n == len(set(row))
        assert set(row) == {i for i in range(64) if number(2*i) == slip}
        adj = neighbours(row)
        for i, u in enumerate(row):
            if i+1 < n:
                assert books[card(u, row[i+1])] == (u, row[i+1])
                assert any(j > i for j in adj[i])
            for j in adj[i]:
                assert books[card(u, row[j])] == (u, row[j])
        tree = divide(row, adj)
        certify_breaks(tree, adj, list(range(n)), (n-1).bit_length())
        groups.append(dict(row=row, links=adj, tree=tree, slip=slip))
    return groups

def procedure(row, links, tree, slip):
    """Send in True for failure and False otherwise. The result is the
    recovered sequence of answers, or None when constant."""
    n = len(row)
    def probe(i, j):
        return card(row[i], row[j])
    actual = {}
    left = n
    for i in range(n-1):
        if (yield probe(i, i+1)):
            left = i+1
            actual[i], actual[i+1] = False, True
            break
    # In the tail, each new answer costs just one test against a known answer.
    if left < n:
        queue = [left]
        for j in queue:
            for k in links[j]:
                if k >= left and k not in actual:
                    if actual[j]:
                        actual[k] = not (yield probe(k, j))
                    else:
                        actual[k] = (yield probe(j, k))
                    queue.append(k)
        assert len(queue) == n-left
    # Simulate the break finder with No on the covers.
    candidates = list(range(left))
    while not isinstance(tree, int) and len(candidates) > 1:
        i, j, different, same = tree
        a = [x for x in candidates if i < x <= j]
        b = [x for x in candidates if not (i < x <= j)]
        if not a or not b:
            split = not b
        elif j < left:
            split = (yield probe(j, i))
        elif actual[j]:
            split = not (yield probe(i, j))
        else:
            split = (yield probe(j, i))
        candidates = a if split else b
        tree = different if split else same
    assert len(candidates) == 1
    tree = candidates[0]
    if tree == 0 and left == n:
        return None
    return [i < tree if i < left else actual[i] for i in range(n)]

def sample(g, books, q):
    row = g['row']
    value = dict(zip(row, q))
    source = procedure(**g)
    calls, fail = 0, None
    while True:
        try:
            book = source.send(fail)
        except StopIteration as result:
            answer = result.value
            assert answer == (None if len(set(q)) == 1 else list(q))
            return calls
        u, v = books[book]
        fail = not value[u] and value[v]
        calls += 1
        assert calls <= len(row)-1 + (len(row)-1).bit_length()

def examples(n):
    # For large groups try every possible first failure and every possible
    # break, with different tails. Include all no-failure cases.
    if n <= 7:
        yield from product((False, True), repeat=n)
        return
    for j in range(n+1):
        yield [i < j for i in range(n)]
    for h in range(1, n):
        for j in range(h):
            prefix = [i < j for i in range(h)] + [True]
            for a, b in product((True, False), repeat=2):
                yield prefix + [a if i % 2 else b for i in range(h+1, n)]

if __name__ == '__main__':
    books = both_visits()
    assert all(number(2*u) == number(2*v+1) for u, v in books.values())
    groups = plan(books)
    total = 0
    for g in groups:
        n = len(g['row'])
        count = Counter(sample(g, books, q) for q in examples(n))
        price = n-1 + (n-1).bit_length()
        assert max(count) == price
        total += price
        print(g['slip'], n, sum(count.values()), 'trials, most books', max(count))
    assert total == 74
    print('Total in the worst case', total)
