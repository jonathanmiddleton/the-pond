"""Three shelves. Ella opens. Count dishes and positions from zero,
dinners from one. See Three shelves for the recipe and its proof.
"""
from itertools import count, islice

def inside(n):
    """Number of Ella pairs on recipes strictly below n."""
    q,r=divmod(n,3)
    return 3*q*(q-1)//2+r*q

def by_height(same):
    for large in count(1):
        for small in range(large):
            if ((large-small)%3==0)==same:
                yield small,large

def ella_order():
    e=by_height(True)
    opening=list(islice(e,5))
    for i in [0,3,1,4,2]:yield opening[i]
    yield from e

START=[(4,5),(3,5),(0,5),(0,4),(3,4),(2,6),(1,5),
       (0,1),(1,3),(1,2),(0,2),(2,4),(2,3),(1,6)]

def fit(kit,ella):
    """Ella has one extra offer. Take out adjacent repeated dishes."""
    def good(i,pair):
        a,b=pair
        return (a not in ella[i] and b not in ella[i]
                and a not in ella[i+1] and b not in ella[i+1])
    changes=[]
    for i,x in enumerate(kit):
        if good(i,x):continue
        j=next(j for j,y in enumerate(kit) if good(i,y) and good(j,x))
        kit[i],kit[j]=kit[j],kit[i]
        changes.append((i,j))
    return changes

def groups():
    E=ella_order()
    K=by_height(False)
    a=2*inside(8)
    assert sorted(START)==sorted(islice(K,a))
    e=list(islice(E,a+1))
    yield 7,[],e,START[:]
    for n in count(8):
        length=2*(n//3)
        assert a==2*inside(n)
        k=list(islice(K,length))
        m=length//2
        assert all(t==n-2 for s,t in k[:m]) and all(t==n-1 for s,t in k[m:])
        e=e[-1:]+list(islice(E,length))
        changes=fit(k,e)
        yield n,changes,e,k
        a+=length

def suppers():
    for _,_,e,k in groups():
        for a,b in zip(e,k):
            yield a
            yield b

if __name__=='__main__':
    for n,changes,e,k in islice(groups(),14):
        print(n, len(k), ' '.join('%s/%s'%p for p in changes) or '–')
    for t,pair in enumerate(islice(suppers(),28),1):
        print(t,['Kit ','Ella'][t%2],*pair)
