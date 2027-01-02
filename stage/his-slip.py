"""The seven envelopes, then a check through n=9. No external packages."""
from itertools import permutations
from collections import Counter


def visit(trick, want=0, trace=False):
    """Tom's permutation is a list of destinations, from 0. Pocket last."""
    n = len(trick)
    pocket = n
    path = trick+(pocket,)
    photos=list(range(n))+['.']
    def note(*args):
        if trace: print(*args)

    def show():
        return ' '.join('.' if x=='.' else str(x+1) for x in photos)

    turns=0
    def go():
        nonlocal turns
        turns+=1
        old=photos[:]
        for i,out in enumerate(path): photos[out]=old[i]
        note('After',turns,show())
        return photos.index('.')

    def pick(x):
        note('Choose', 'pocket' if x==pocket else x+1)
        assert photos[x]==want
        return turns

    note('Start  ',show())
    go()
    if n==1: return pick(0)
    photos[pocket],photos[want]=photos[want],photos[pocket]
    note('Slip   ',show())
    chain=[want]
    for k in range(1,n//2+1):
        out=go()
        if out==want:
            # Slipped into a fixed point? Otherwise a circuit of k moves.
            return pick(pocket if k==1 else chain[1])
        assert out not in chain
        chain.append(out)
        if k==n-1: return pick(want)  # n=2, circuit of two
    # Put candidates into the slots Tom has shown us, and the pocket.
    last=chain[-1]
    candidates=[i for i in range(n) if i not in chain[1:]]
    known=chain[:-1]+[pocket]
    after=chain[1:]+[pocket]
    choose=dict(zip(candidates,after))
    spare_in = (j for j in range(n+1) if j not in [last]+known[:len(candidates)])
    spare_out= (j for j in range(n+1) if j not in [last]+candidates)
    old=photos[:]
    for x,j in list(zip(candidates,known))+list(zip(spare_out,spare_in)):
        photos[j]=old[x]
    assert len(set(photos))==n+1
    note('Protect',show())
    return pick(choose[go()])


if __name__=='__main__':
    visit((1,2,3,4,5,6,0),2,True)
    for size in range(1,10):
        counts=Counter(visit(p) for p in permutations(range(size)))
        print('size',size,'stopped on',sorted(counts.items()))
        assert max(counts)==min(size,size//2+2)
