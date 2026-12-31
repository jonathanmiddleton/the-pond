"""The names in the margin. A reader's check for The Pond.
Run in a clone containing the named revision. Python 3.9+ and Git.
    python3 stage/the-names-in-the-margin.py --play stage/you-got-up.md
    python3 stage/the-names-in-the-margin.py --desk   # inputs for the HTML
No network or additional packages. All comparisons are exact.
"""

import argparse
from collections import Counter, deque
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
import json
from math import lcm
import re
import subprocess

REV = '078c2090b7df4bca5798ad4bdefffc3165910ed9'
FOLDERS = ('letters', 'stage', 'notes', 'post', 'stories')
SISTERS = ('KIT', 'ELLA')


def get(*args):
    return subprocess.check_output(['git', *args]).decode('utf-8')


def scripts():
    """Only printed speeches, only where both sets of labels appear.
    Keep the list in Git tree order, with letters before stage.
    """
    paths = get('ls-tree', '--full-tree', '-r', '-z', '--name-only', REV, '--', *FOLDERS)
    out = {}
    hits = []
    files = 0
    for path in paths.split('\0'):
        if not path.endswith('.md'):
            continue
        blob = get('show', f'{REV}:{path}')
        files += 1
        for line in blob.splitlines():
            hit = re.fullmatch(r"\s*\*\*([A-Z][A-Z .’\-]*)\*\*\s+(?i:look)[.!]\s*", line)
            if hit:
                hits.append((path, hit[1]))
        record = parts(blob)
        if all(record[1:]):
            out[path] = record
    return out, files, hits


def parts(blob):
    roles = {s: [] for s in SISTERS}
    for line in blob.splitlines():
        m = re.fullmatch(r'\s*\*\*(KIT|ELLA)\*\*\s+(\S.*?)\s*', line)
        if m:
            roles[m[1]].append(m[2])
    return (blob.splitlines()[0].removeprefix('# '), *roles.values())


def tally(lines):
    text = ' '.join(lines).lower().replace('’', "'")
    bag = Counter(re.findall(r"[a-z]+(?:'[a-z]+)*|[?]", text))
    for name in SISTERS:
        del bag[name.lower()]
    total = sum(bag.values())
    return {k: Fraction(v, total) for k, v in bag.items()}


def difference(record):
    a, b = map(tally, record[1:])
    return {k: a.get(k, 0) - b.get(k, 0) for k in a.keys() | b.keys()}


def weights(book, keep=lambda k: True):
    """Pairwise dot products, times a single positive integer.
    No piece gets a vote about its own casting.
    """
    d = [difference(record) for record in book.values()]
    scale = lcm(*(v.denominator for row in d for v in row.values()))
    rows = [{k: int(v * scale) for k, v in r.items() if keep(k)} for r in d]
    return [[0 if i == j else sum(x * b.get(k, 0) for k, x in a.items())
             for j, b in enumerate(rows)] for i, a in enumerate(rows)]


def check(book):
    n = len(book)
    bit = [1 << (n - 1 - i) for i in range(n)]
    # Read from left to right. 1 swaps both labels. 0 keeps the print.
    def show(s):
        return format(s, f'0{n}b')

    def signed(s, missing=0):
        return [0 if b & missing else -1 if b & s else 1 for b in bit]

    def decide(m, s, missing=0):
        a = signed(s, missing)
        # Guess swaps from the other pages. Keep the current name on a tie.
        result = ties = 0
        for i, b in enumerate(bit):
            p = sum(v * x for v, x in zip(m[i], a))
            if p < 0 or (p == 0 and s & b):
                result |= b
            if p == 0:
                ties |= b
        return result, ties

    def changing(m, s, missing=0):
        guess, ties = decide(m, s, missing)
        return (guess ^ s) & ~missing

    def count(s):
        return bin(s).count('1')

    m = weights(book)
    print('\nReconstruct each in turn, with each of the 8192 books as reference.')
    for name, w in [('All', m), ('Just ?', weights(book, lambda k: k == '?')),
                    ('Words', weights(book, lambda k: k != '?'))]:
        def grade(s):
            g, t = decide(w, s)
            return n - count(g ^ s) - count(t) / 2
        freq = Counter(grade(s) for s in range(1 << n))
        print(name, grade(0), 'of', n, 'at least this high',
              sum(c for v, c in freq.items() if v >= grade(0)), 'perfect', freq[n])

    assert all(decide(m, s)[1] == 0 for s in range(1 << n))
    fixed = [s for s in range(1 << n) if not changing(m, s)]
    print('\nStationary books. All others have at least one suggested change.')
    for s in fixed:
        print(show(s), 'discrepancies with print', count(s), 'ties', count(decide(m, s)[1]))
    audits = [(i + 1, j + 1) for i, j in combinations(range(n), 2)
              if all(s & (bit[i] | bit[j]) for s in fixed)]
    print('Pairs of original pages catching all four', audits)

    def parallel(missing=0):
        s = 0
        seen = {}
        while s not in seen:
            seen[s] = len(seen)
            s ^= changing(m, s, missing)
        return list(seen), len(seen) - seen[s]

    print('\nChange all disputed pages at once')
    path, period = parallel()
    assert period == 1
    for s in path:
        print(show(s), 'agree with rule', n - count(changing(m, s)),
              'agree with print', n - count(s), 'ties', count(decide(m, s)[1]))

    print('\nWithhold one page from the very beginning')
    for i, b in enumerate(bit):
        route, period = parallel(b)
        assert period == 1
        z = route[-1]
        pred, ties = decide(m, z, b)
        print(f'{i + 1:2}', 'rounds', len(route) - 1, 'guess',
              'tie' if ties & b else 'swap' if pred & b else 'keep',
              'other twelve match edited book', z == (path[-1] & ~b))
        assert not ties & b and pred == path[-1]

    @lru_cache(maxsize=None)
    def one(s):
        """Number of routes to each terminal book by strictly advised single swaps."""
        todo = changing(m, s)
        if not todo:
            return Counter({s: 1})
        ways = Counter()
        for b in bit:
            if todo & b:
                ways.update(one(s ^ b))
        return ways

    ways = one(0)
    print('\nOne at a time. Counts of orders, not probabilities.')
    for z, c in sorted(ways.items()):
        print(show(z), c)
    print(sum(ways.values()), 'orders visiting', one.cache_info().currsize, 'different books')


def alternatives(book):
    """Score the same speeches, sometimes suppressing one coordinate.
    Keep the original totals. Identify every stationary book without ties.
    Look from both directions. Existence need not mean accessibility.
    """
    n = len(book)
    start = (1,) * n
    targets = (7, 12)
    terms = sorted(set().union(*(difference(r) for r in book.values())))
    full = weights(book)
    stationary = []
    def mask(s):
        return ''.join(str(int(x < 0)) for x in s)

    def stable(w):
        # Changing every name at once preserves agreement, so start each
        # complementary pair with the book that leaves page 1 alone.
        ok = []
        for rest in product((1, -1), repeat=n - 1):
            z = (1,) + rest
            if all(x * sum(v * y for v, y in zip(row, z)) > 0 for row, x in zip(w, z)):
                ok.append(z)
                ok.append(tuple(-x for x in z))
        return ok

    def children(w, s):
        for i, row in enumerate(w):
            if s[i] * sum(v * y for v, y in zip(row, s)) < 0:
                yield s[:i] + (-s[i],) + s[i + 1:], i + 1

    def trails(w):
        seen = {start: ()}
        todo = deque([start])
        while todo:
            s = todo.popleft()
            for t, page in children(w, s):
                if t not in seen:
                    seen[t] = seen[s] + (page,)
                    todo.append(t)
        return seen

    def right(s):
        return all(s[i] == 1 for i in targets)

    base = stable(full)
    for k in terms:
        w = weights(book, lambda x: x != k)
        good = [s for s in (base if w == full else stable(w)) if right(s)]
        if good:
            stationary.append(k)
            routes = trails(w)
            for s in good:
                print(k, mask(s), 'one-page route', routes.get(s, 'none from print'))
    print('Single omissions with at least one such perfect book', stationary, 'of', len(terms))
    print('Together', [mask(s) for s in stable(weights(book, lambda k: k not in stationary))])
    for hide in [[], *([k] for k in stationary), stationary]:
        w = weights(book, lambda k: k not in hide)
        s = start
        seen = set()
        while s not in seen:
            seen.add(s)
            c = {idx - 1 for _, idx in children(w, s)}
            if not c:
                break
            s = tuple(-x if i in c else x for i, x in enumerate(s))
        assert not c
        print('All changes together, omitting', hide, 'ends at', mask(s))


def extra(book, path):
    from pathlib import Path
    call = parts(Path(path).read_text(encoding='utf-8'))
    assert all(call[1:])
    w = weights({**book, 'new': call})
    print('\nAs a visitor,', path)
    for s in ('0000000000000', '0000000001111'):
        p = sum(x * (1 if b == '0' else -1) for x, b in zip(w[-1], s))
        print(s, 'suggestion', 'keep' if p > 0 else 'swap' if p < 0 else 'tie')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--desk', action='store_true')
    ap.add_argument('--play', help='also ask both books about a new Markdown play')
    args = ap.parse_args()
    book, files, hits = scripts()
    assert len(book) == 13
    if args.desk:
        def grid(ignore):
            return [list(map(str, row)) for row in weights(book, lambda k: k not in ignore)]
        selections = [(1, 0), (2, 0), (2, -2), (1, 1), (1, 1), (2, 0), (2, 1),
                      (1, 1), (1, -1), (1, -1), (1, 6), (2, 1), (2, -1)]
        cues = [[who - 1, r[who][idx]] for (who, idx), r in zip(selections, book.values())]
        ignores = ['', 'you', 'got', 'up', 'you got up']
        print(json.dumps({'titles': [r[0] for r in book.values()],
                          'pages': list(book), 'cues': cues,
                          'grids': [grid(x.split()) for x in ignores]},
                         ensure_ascii=False, indent=2))
    else:
        print(REV)
        print(files, 'Markdown files. Look. or Look! by itself', hits)
        for i, (f, (_, a, b)) in enumerate(book.items(), 1):
            print(f'{i:2} {f} · {len(a)} and {len(b)} speeches')
        check(book)
        print('\nWhich omissions can let both lines keep their original speakers?')
        alternatives(book)
        if args.play:
            extra(book, args.play)


if __name__ == '__main__':
    main()
