"""The wrong answer. Standalone census of reversible drums.
No imports from the other programs. Only the Python standard library.
A state's first occurrence in each gap gets the next available number.
Unknown labels on quiet/tapping states never visited are immaterial.
"""
from itertools import product, permutations
from collections import Counter
from math import prod

# Eight fixed settings. An ear rings only for Moon behind and Sun ahead.
words=list(product(range(2),repeat=3))
def rings(w,j):return w[j-1]==1 and w[(j+1)%3]==0

def names(n,gate,keep):
    # Equal marks may be followed forward over a shared word and
    # backward over a shared word. They must sound the same along it.
    # Rotate each setting to put this gap first.
    W=[w[gate:]+w[:gate] for w in words]
    def different(v,w):
        if keep and sum(a!=b for a,b in zip(v,w))==1:
            # One changed vote. Meeting in any gap would force the
            # entire pair of paths to coincide along all the other moves.
            return True
        for j in range(3):
            if v[:j]==w[:j] or v[j:]==w[j:]:
                if rings(v,j)!=rings(w,j):return True
        return False
    unequal=[[j for j in range(i)if different(v,W[j])]for i,v in enumerate(W)]
    def extend(p,used):
        if len(p)==8:yield p;return
        for z in range(min(used+1,n)):
            if all(p[j]!=z for j in unequal[len(p)]):
                yield from extend(p+(z,),max(used,z+1))
    return list(extend((),0))

def fill(n,a,b,i,x):
    # Set the map at gate i for the vote x, wherever the log tells us.
    out=[None]*n
    inv=[None]*n
    for k,w in enumerate(words):
        if w[i]!=x:continue
        u,v=a[k],b[k]
        if out[u] not in (None,v)or inv[v] not in (None,u):return
        out[u]=v;inv[v]=u
    unset=[j for j,u in enumerate(out)if u==None]
    unused=[j for j,u in enumerate(inv)if u==None]
    for vals in permutations(unused):
        move=out[:]
        for j,v in zip(unset,vals):move[j]=v
        yield tuple(move)

def unique(G,n):
    # Each prescribed path already returns. Rule out a second one.
    for x,y,z in words:
        A,B,C=G[x],G[2+y],G[4+z]
        if sum(C[B[A[k]]]==k for k in range(n))!=1:return False
    return True

def survey(n,keep):
    allowed=[names(n,i,keep)for i in range(3)]
    table={};valid=Counter();tally=Counter()
    for P in product(*allowed):
        count=len(set(zip(*P)))
        if keep and count<8:continue
        groups=[]
        for i in range(3):
            for x in range(2):
                key=(P[i],P[(i+1)%3],i,x)
                if key not in table:table[key]=list(fill(n,*key))
                groups.append(table[key])
            if not all(groups):break
        if not all(groups):continue
        tally[count]+=prod(map(len,groups))
        for G in product(*groups):
            if unique(G,n):
                use=tuple(len(set(row)) for row in P)
                valid[count,use]+=1
    print(n,'marks. Filled per number of different logs',dict(tally))
    print('Passing by logs and marks actually seen in the gaps',dict(valid))
    return valid

def on_loan():
    # Try changing both wheels at one window. No requirements on the
    # kindness of the news or on the log. Just one day on any cards.
    desks=[((0,2,3,4,1,5),(4,3,2,1,0,5)),
           ((0,2,3,4,5,1),(4,5,2,1,0,3)),
           ((0,2,3,4,5,1),(4,3,2,1,0,5))]
    cards=list(product(product(range(2),repeat=2),repeat=3))
    def paths(trio,w):
        for x in range(6):
            y=trio[0][w[0]][x]
            z=trio[1][w[1]][y]
            if trio[2][w[2]][z]==x:
                yield (x,y,z)
    def suitable(trio):
        log=[(w,tuple(int(k in (1,4)) for k in p))
             for w in words for p in paths(trio,w)]
        for r in cards:
            if sum(all(r[i][t[i]]==w[i] for i in range(3)) for w,t in log)!=1:
                return False
        return True
    for i in range(3):
        work=desks[:]
        options=[]
        for p in permutations(range(6)):
            # The other two votes can be anything. This wheel has to
            # work against each of those four settings independently.
            work[i]=(p,p)
            if all(len(list(paths(work,w)))==1 for w in words if w[i]==0):
                options.append(p)
        safe=set()
        for pair in product(options,repeat=2):
            work[i]=pair
            if suitable(work):safe.add(pair)
        print(('Chalk','Fold','Reed')[i],len(options),'wheels for fixed votes,',
              len(safe),'pairs for all replies')
        assert safe==set(product(desks[i],repeat=2))

if __name__=='__main__':
    results=[survey(n,n==6)for n in range(1,7)]
    assert not any(results[:4])
    assert results[4]=={(5,(5,5,5)):1}
    assert results[5]=={(8,(5,5,5)):6,(8,(6,6,5)):3,
                        (8,(6,5,6)):3,(8,(5,6,6)):3}

    on_loan()
