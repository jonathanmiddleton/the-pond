"""The bit you keep. Python 3.9+, standard library. No inputs or files.
Four toss pairs per shop and note. We count successes in all 1,024 games.
"""
from collections import Counter, defaultdict
from itertools import product

OTHER = (1, 2, 3, 5, 6, 7)
GAMES = tuple((s, ' '+''.join(x), a, b) for s in (4,5)
              for x in product("HL", repeat=7) for a,b in product((0,1), repeat=2))


def odd(note, places):
    return sum(note[i] == "H" for i in places) % 2


def bell(s, x):
    if x[2] == x[s]:
        return odd(x, (3,6,7))
    return odd(x, (1,3,4,5,7))


def kit(six, a, b, rate):
    # No fourth letter, bell or shop. 1 for Heads. Send 1 for Odd.
    if rate == 8 or (rate == 9 and six[2] == six[5]):
        return a
    last = 1 if a and b else 6
    return odd(six, (2,3,5,7,last))


def piles(games, view):
    out = defaultdict(list)
    for g in games:
        out[view(*g)].append(g)
    return out


def best(games, view, target):
    # Pick whichever answer to the target occurs more often in each pile.
    return sum(max(Counter(target(*g) for g in pile).values())
               for pile in piles(games, view).values())


def results(rate):
    def pair(s,x,a,b):
        return bell(s,x),kit({i:x[i] for i in OTHER},a,b,rate)
    def guess(s,x,a,b):
        heard,sent = pair(s,x,a,b)
        return 5 if heard==sent else 4
    won = sum(guess(*game)==game[0] for game in GAMES)
    assert won == rate*64 == best(GAMES, pair, lambda s,x,a,b:s)
    print('Shop',rate,won,'out of',len(GAMES))

    for truth in (False,True):
        # Given her guess, a verdict is equivalent to the name of the shop.
        def view(s,x,a,b):
            return pair(s,x,a,b)+(s if truth else 0,)
        for i in range(1,8):
            assert best(GAMES,view,lambda s,x,a,b:x[i])==512
        print('   shop told?', truth,'   today 512 at every single place')
        totals = Counter()
        adaptive = 0
        for (heard,sent,label),group in sorted(piles(GAMES,view).items()):
            choices = {j:best(group,lambda s,x,a,b:x[j],lambda s,x,a,b:x[4])
                       for j in OTHER}
            adaptive += max(choices.values())
            totals.update(choices)
            print('  ',heard,sent,label or '-',len(group),'in Five',
                  sum(s==5 for s,x,a,b in group),
                  'best at 4 after seeing 1 2 3 5 6 7',*choices.values())
        print('   by fixed choice',*[totals[j] for j in OTHER],
              'by best choice',adaptive)
        assert adaptive == (rate if truth else max(8,rate-1))*64
    copy = [sum((x[j]==x[4])==(guess(s,x,a,b)==5) for s,x,a,b in GAMES)
            for j in (2,5)]
    informed = sum((x[5]!=x[4])==(guess(s,x,a,b)==s) for s,x,a,b in GAMES)
    assert informed == won
    assert sum(copy) >= 2*(won-64)
    print('   copy on Five, reverse on Four',copy)
    print('   reverse fifth if right, same if wrong',informed)


if __name__=="__main__":
    for _,x,_,_ in GAMES:
        assert (bell(4,x)!=bell(5,x))==(x[4]!=x[5] and x[1]==x[6])
    print('Maximum with whole note and bell',
          best(GAMES,lambda s,x,a,b:(x,bell(s,x)),lambda s,x,a,b:s))
    for n in (10,9,8):
        results(n)
