"""Two shelves. Kit chooses first. Recipes 2j, 2j+1 are twins."""
from itertools import count, islice

def plain():
    for j in count(1):
        for i in range(j):yield 2*i,2*j;yield 2*i+1,2*j+1

def suppers():
    E=plain()
    prev=()
    # Number of twin indices whose within-kind offers have all expired.
    free=0
    bank=[]
    first=0
    held=set()
    for s in count(1):
        pair=next(E)
        ban={z//2 for z in prev+pair}
        while 2*free*(free+1)<s:
            j=free
            for i in range(j):
                bank.extend([(2*i,2*j+1),(2*i+1,2*j)])
            free+=1
        t=next((k for k,(a,b)in enumerate(bank) if a//2 not in ban and b//2 not in ban),None)
        if t is not None:
            yield bank.pop(t)
        else:
            while first in held:
                held.remove(first)
                first+=1
            j=first
            while j in held or j in ban:j+=1
            held.add(j)
            yield 2*j,2*j+1
        yield pair
        prev=pair

if __name__=='__main__':
    from read_dinners import verify
    verify(islice(suppers(),100000),2,True,show=[28,40,100,1000,5000,10000,100000])
