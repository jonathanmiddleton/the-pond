"""The eighth name. Choose any thirteen of nineteen, then write the questions.

Python 3.10 or later, no packages. With no arguments, check the totals.
With six different numbers from 1 to 19, leave these six off the list.
Use white 0, dark 1, T for the first T, t for the last.
"""
from functools import cache
from collections import defaultdict
from itertools import combinations
import sys

# Each line is ON THE MAT. Groups 1 26 14 13 35 31 19 34 in nineteen-prints.txt.
stars = (
    "00000000",
    "10101101",
    "10101100",
    "10101111",
    "10101000",
    "11101110",
    "10101010",
    "11011010",
    "11101010",
    "01101010",
    "11100011",
    "01011010",
    "11010010",
    "00011010",
    "01111010",
    "01010010",
    "01100000",
    "01110010",
    "00100000",
)
letters = "ONTHEMAt"


def bit(k):
    return 1 << (k-1)


def names(mask):
    return [i for i in range(1, 20) if mask & bit(i)]


def joins(place, asked):
    zero = plans(tuple(sorted(asked + ((place, "0"),))))
    one = plans(tuple(sorted(asked + ((place, "1"),))))
    for a in zero:
        for b in one:
            if not a & b:
                yield a | b, (place, a, b)


@cache
def plans(asked):
    """Which sets of cups can fill this part of a completely full tree?
    Store just one way to write the rest of the instructions for each set.
    The ordinary stars that must be accommodated are determined by asked.
    """
    size = 2**(5 - len(asked))
    plain = []
    changed = {}
    for i, mat in enumerate(stars, 1):
        diff = [p for p, a in asked if mat[p] != a]
        if not diff:
            plain.append(i)
        elif len(diff) == 1:
            changed[bit(i)] = (i, letters[diff[0]])
    if len(plain) > size:
        return {}
    if size == 1:
        if plain:
            return {0: (plain[0], "")}
        return changed
    # Each ordinary mat could still supply a cup by a change further on.
    if len(changed) + 2 * len(plain) < size:
        return {}
    out = {}
    for place in range(8):
        if any(p == place for p, answer in asked):
            continue
        for new, how in joins(place, asked):
            out.setdefault(new, how)
    return out


def walk(asked, mask):
    val = plans(tuple(sorted(asked)))[mask]
    if len(asked) == 5:
        yield asked, val
        return
    p, a, b = val
    yield from walk(asked + ((p, "0"),), a)
    yield from walk(asked + ((p, "1"),), b)


def card(omit):
    mask = sum(bit(i) for i in range(1, 20) if i not in omit)
    for steps, (name, turn) in walk((), mask):
        print("".join(letters[p] for p, v in steps),
              "".join(v for p, v in steps),
              str(name) + ("+  " + turn if turn else ""))


def check():
    seen = defaultdict(str)
    for p, letter in enumerate(letters):
        where = {k for k, v in joins(p, ())}
        print("Begin with", letter, len(where))
        for k in where:
            seen[k] += letter
    all_teams = {sum(bit(i) for i in group)
                 for group in combinations(range(1, 20), 13)}
    assert set(seen) == set(plans(())) == all_teams
    print("All", len(all_teams))
    only = {}
    for k, s in sorted(seen.items()):
        if len(s) == 1:
            assert s not in only
            only[s] = names(~k)
            print("Must begin with", s, "when leaving out", *names(~k))
    assert only == {"O": [1, 2, 3, 14, 16, 19],
                    "N": [1, 4, 11, 14, 16, 19],
                    "T": [1, 10, 11, 16, 17, 18]}


if __name__ == "__main__":
    if len(sys.argv) == 1:
        check()
    else:
        omit = [int(arg) for arg in sys.argv[1:]]
        if len(omit) != 6 or len(set(omit)) != 6 or not all(1 <= i <= 19 for i in omit):
            raise SystemExit("Give six different numbers from 1 to 19 to leave out.")
        card(omit)
