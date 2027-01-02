"""Can Lou identify her print one go early? Python 3, standard library.

A state lists (Tom's move, current position) for each compatible move.
The pocket is the extra position n. Tom always leaves it alone.
"""
from itertools import permutations
from math import factorial


def early(n):
    slots = tuple(range(n+1))
    moves = [p + (n,) for p in permutations(range(n))]

    def visit(state, left, first=False):
        locs = sorted({x for p, x in state})
        if len(locs) == 1:
            return True
        if left == 0:
            return False

        # Choose the slip's input m. At the first decision, the print
        # started at 0. All other ordinary inputs can be renamed.
        for m in ((0, 1, n) if first else slots):
            groups = {}
            for p, x in state:
                groups.setdefault(p[m], []).append((p, x))
            available = tuple(i for i in slots if i != m)
            if left == 1 and not maybe(groups):
                continue

            # Assign distinct inputs to all possible current places.
            # At the first decision any ordering of Tom's output labels
            # is as good as any other. Thereafter try all assignments.
            choices = ([available] if first
                       else permutations(available, len(locs)))
            for target in choices:
                where = dict(zip(locs, target))
                if all(visit([(p, p[where[x]]) for p, x in group], left-1)
                       for group in groups.values()):
                    return True
        return False

    # He's already moved once.
    return visit([(p, p[0]) for p in moves], n//2, True)


def maybe(groups):
    # Optional last-go shortcut. Replace this whole function by return True
    # for the slower test. Each group consists of all r! completions
    # after the slip comes back. For success on a group either the print
    # came from just one place, or it had to reach a fixed unresolved
    # output. In the latter case its input must have ranged equally often
    # over all r unresolved inputs. Its place before Lou's rearrangement
    # must have the same counts.
    for group in groups.values():
        r = 1
        while factorial(r) < len(group):
            r += 1
        assert factorial(r) == len(group)
        freq = {}
        for p, x in group:
            freq[x] = freq.get(x, 0) + 1
        if len(freq) > 1 and (len(freq) != r or len(set(freq.values())) != 1):
            return False
    return True


if __name__ == '__main__':
    for size in (3, 4, 5, 6):
        answer = early(size)
        print(size, 'prints in', size//2 + 1, 'goes?', answer, flush=True)
        assert not answer
