"""A length of cotton. Run beside blue.py with Python 3.10+, assertions on.
Try "python3 a-length-of-cotton.py book" to see the first trees.
No network. Each tuple in a tree is a question, its No branch, its Yes
branch. A one-item tuple is a request for the two ends, in that turn.
Numbers on their own are names. Fold's list and seam are in the Repair
Book, What size is the hole?, comment 8212537194.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
import sys
import blue

places = range(1, 26)
moon = {6, 7, 9, 10, 13, 16, 18, 25, 28, 29, 32, 33, 34, 36, 37, 39,
        42, 43, 44, 45, 46, 47, 48, 49, 50, 53, 55, 57, 59, 60, 62, 64}
everyone = set(range(1, 65))
kite = everyone - moon


def lines():
    fixed = kite - {2, 52, 31, 34, 43, 61, 15, 53}
    for a, b, c, d, e in product([0,2], [0,52], [31,34], [43,61],
                                 [(15,), (53,), (15,53)]):
        yield frozenset(fixed | (set((a,b,c,d)+e) - {0}))


def turn(q, r):
    for _ in range(r):
        y,x = divmod(q-1,5)
        q = 1 + 5*x + (4-y)
    return q


def hang(b, r, back):
    def flip(q):
        return q + 4 - 2*((q-1)%5)
    return frozenset(turn(flip(q) if back else q, r) for q in b)


def pictures(book):
    return {(n,r,side):hang(b,r,side) for n,b in book.items()
            for r in range(4) for side in (0,1)}


# The four entrances to Four and Forty. Drop the entry for Two
# (square Eight in the upright picture) when Two's gone to Moon.
paths = ((1,13,5,8,18), (1,25,13,5,12,14),
         (1,25,13,5,21,8,18), (1,13,5,21,12,14))


def binder(before):
    plain = {q:frozenset(i for i,p in before.items() if q in p) for q in places}

    @cache
    def balanced(rows):
        sides = defaultdict(int)
        for n,r,back in rows:
            sides[n] += 1 if back else -1
        if all(v==0 for v in sides.values()):
            return len(sides)
        return 0

    @cache
    def finish(rows, left):
        size = balanced(rows)
        if not size or size > 2**left:
            return None
        if size == 1:
            return next(iter(rows))[0]
        choices = []
        for q in places:
            no = rows & plain[q]
            k = balanced(no)
            if not k or k > 2**(left-1):
                continue
            yes = rows - no
            j = balanced(yes)
            if j and j <= 2**(left-1):
                choices.append((max(k,j), k+j, q, no, yes))
        for _,_,q,no,yes in sorted(choices):
            u = finish(no, left-1)
            if u:
                v = finish(yes, left-1)
                if v:
                    return q,u,v
        return None

    def make(line):
        guide = [tuple(q for q in p if 2 in line or q != turn(8,r))
                 for r,p in enumerate(paths)]

        def follow(rows, depth):
            assert balanced(rows)
            turns = {r for n,r,side in rows if n == 4}
            if not turns:
                t = finish(rows,9-depth)
                assert t
                return t
            if all(len(guide[r]) == depth for r in turns):
                r, = turns
                assert rows == {(n,k,b) for b in (0,1)
                                for n,k in ((4,r),(40,(r+2)%4))}
                return (r,)
            q, = {guide[r][depth] for r in turns}
            no = rows & plain[q]
            return q,follow(no, depth+1),follow(rows-no, depth+1)

        return follow(frozenset(i for i in before if i[0] in line),0)

    return make


def read(t, b, at):
    questions = []
    answers = ''
    while isinstance(t,tuple) and len(t)==3:
        q,no,yes = t
        questions.append(q)
        answers += 'N' if q in b else 'Y'
        t = no if q in b else yes
    if isinstance(t,tuple):
        r, = t
        if at:
            q = turn(at,r)
            questions.append(q)
            answers += 'N' if q in b else 'Y'
            t = 4 if q in b else 40
        else:
            ends = (turn(17,r),turn(19,r))
            questions.extend(ends)
            count = sum(q in b for q in ends)
            answers += 'Y-N'[count]
            t = (40,'old Four',4)[count]
    assert len(questions) == len(set(questions)) <= 9
    return t, answers, tuple(questions)


def check(trees, before, after):
    readings = defaultdict(Counter)
    def play(i, book, at):
        n,r,back = i
        t = trees[0 if n in trees[2] else 1]
        return read(t,book[i],at)
    for i in after:
        n,r,back = i
        common = set()
        for at in (23,17,19,0):
            label, answer, questions = play(i,after,at)
            assert label == n
            readings['sewn',at,n,back][answer,questions] += 1
            common.add(answer)
            old = play(i,before,at)
            if n != 4 or at == 23:
                assert old == (label,answer,questions)
            elif at:
                wrong = (at==19 and not back) or (at==17 and back)
                assert old[0] == (40 if wrong else 4)
                assert old[1] == answer[:-1] + ('Y' if wrong else 'N')
                assert old[2] == questions
                if wrong:
                    assert old == play((40,(r+2)%4,back),after,at)
            else:
                assert old == ('old Four', answer[:-1]+'-', questions)
            if at in (0,23):
                readings['old',at,n,back][old[1:]] += 1
        assert len(common) == 1
    for paper,at,n,side in list(readings):
        assert readings[paper,at,n,side] == readings[paper,at,n,1-side]

def one_at_a_time(before):
    # Restrict any proposed book to Four and Fifty-six before the seam.
    # Allow unlimited questions and require only existence of each side.
    rows = frozenset(i for i in before if i[0] in (4,56))
    def legal(a):
        return {n for n,r,k in a if k} == {n for n,r,k in a if not k}

    @cache
    def possible(a):
        """Gather every place one can ever ask the upright, front Four.
        None means there is no successful book from this state.
        """
        found = len({n for n,r,k in a}) == 1
        allowed = set()
        for q in places:
            no = frozenset(i for i in a if q in before[i])
            yes = a - no
            if not no or not yes:
                # At any solvable state a fixed answer can be inserted.
                if (4,0,0) in a:
                    allowed.add(q)
                continue
            if not (legal(no) and legal(yes)):
                continue
            l, r = possible(no), possible(yes)
            if l is not None and r is not None:
                found = True
                if (4,0,0) in a:
                    allowed.add(q)
                    allowed.update(l,r)
        return allowed if found else None

    hidden = set(places) - possible(rows)
    print('Never asked on the old Four as printed',sorted(hidden))
    assert hidden == {12,14,17,19,22,24}


def two_at_a_time(before, after):
    # At the last question with two blue corners along the top.
    three = [(before,4,0),(after,4,0),(after,40,2)]
    def replies(p):
        return [{len(set(p) & book[n,r,side]) for side in (0,1)}
                for book,n,r in three]
    def separate(R):
        return all(len(s)==1 for s in R) and len(set.union(*R))==len(R)
    single = [q for q in places if separate(replies((q,))[1:])]
    pair = [p for p in combinations(places,2) if separate(replies(p))]
    print('Single places on the mended line',single)
    print('Pairs for all three',pair)
    assert single == [17,19,23] and pair == [(17,19)]


def main():
    book = {n:set(b) for n,b in enumerate(blue.line(),1)}
    assert book[4] == {1,5,13,14,17,23,24}
    before = pictures(book)
    after = pictures(book | {4:book[4] ^ {14,19}})
    one_at_a_time(before)
    two_at_a_time(before,after)
    make = binder(before)
    pegs = set(lines())
    assert len(pegs) == 48 and kite in pegs
    for line in sorted(pegs,key=lambda s:sorted(s)):
        a,b = make(line),make(everyone-line)
        check((a,b,line),before,after)
        if line == kite and 'book' in sys.argv:
            print('Kite',a)
            print('Moon',b)
    print('All',len(pegs),'arrangements. Both turns of the seam. Four books apiece.')


if __name__ == '__main__':
    main()
