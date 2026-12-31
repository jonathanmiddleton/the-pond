"""A page with all its stamps. Python 3.10+, no dependencies.

Line numbers start at one. Keep only stamps containing no shorter stamp.
A free choice i says whether the hand changes from i to i+1.
"""
from fractions import Fraction

def ledger(n,stamps):
    """Return blocks of ink, followed by all the free choices."""
    assert n>=2
    blocks=sorted((a+1,b-1) for a,b in stamps)
    h=0
    free=[]
    for l,r in blocks:
        assert 1<l<=r<n and h<l
        free.extend(range(h+1,l-1))
        h=r
    free.extend(range(h+1,n))
    return blocks,tuple(free)

def write(n,blocks,free,changes):
    """Reconstruct a page, calling the first two hands A and B."""
    assert changes<=set(free)
    turns={l for l,r in blocks}
    cuts=changes|{i for l,r in blocks for i in (l-1,r)}
    names='ABC'
    w=['A']
    cur,prev,start=0,None,1
    for i in range(1,n):
        if i in cuts:
            nxt=1 if prev is None else (3-cur-prev if start in turns else prev)
            start,prev,cur=i+1,cur,nxt
        w.append(names[cur])
    return ''.join(w)

def question(blocks):
    """Return False (never), () (always) or tests which must all pass.
    ('some', a, b) asks for at least one change on edges a through b.
    ('odd'/'even', a, b) asks for odd/even parity of their total.
    """
    if len(blocks)<4:return False
    gap=[l-r-1 for (_,r),(l,_) in zip(blocks,blocks[1:])]
    # First and last turn far enough from the outer turns.
    p=1+int(gap[0]==0)
    r=len(gap)-1-int(gap[-1]==0)
    if r<=p:return False
    middle=p+1+int(gap[p]==0)
    if middle<r and (middle+1<r or gap[middle]):return ()
    spans=[i for i in range(p,r) if gap[i]]
    assert len(spans)<=1
    # Smallest distance between first and last, before free changes.
    d=r-p+len(spans)
    tests=[]
    def edges(i):
        return blocks[i][1]+1,blocks[i+1][0]-2
    if spans and gap[spans[0]]>1:
        tests.append(('odd' if d%2 else 'even',*edges(spans[0])))
    elif d%2:return False
    # A mark one in can save an end only with room for a different
    # middle letter. If d can rise from 2, there is no such mark.
    if d==2 or gap[p]:
        if gap[p-1]<1+int(p==1):return False
        if p==1:tests.append(('some',*edges(0)))
    if d==2 or gap[r-1]:
        if gap[r]<1+int(r==len(gap)-1):return False
        if r==len(gap)-1:tests.append(('some',*edges(r)))
    return tuple(tests)

def answer(tests,changes):
    if tests is False:return False
    for want,a,b in tests:
        k=sum(a<=i<=b for i in changes)
        if not {'odd':k%2,'even':1-k%2,'some':k}[want]:return False
    return True

def show(w,blocks):
    """For a page forcing a meeting, give up to two pairs of equal
    signatures which suffice to prove it together with the ledger.
    Pass the written page and the blocks from its own ledger.
    """
    tests=question(blocks)
    if tests==():return ()
    assert tests and answer(tests,{i for i in range(1,len(w)) if w[i]!=w[i-1]})
    p=1+int(blocks[0][1]+1==blocks[1][0])
    r=len(blocks)-2-int(blocks[-2][1]+1==blocks[-1][0])
    left=blocks[p][0]
    right=blocks[r][1]
    proof=[]
    for kind,a,b in tests:
        if kind!='some':
            if len(tests)!=3:
                proof.append((blocks[p][1]+1,blocks[r][0]-1))
        else:
            mark=left if a<left else right
            if len(tests)==3:mark=right if mark==left else left
            j=next(i for i in range(a,b+2) if w[i-1]==w[mark-1])
            proof.append(tuple(sorted((j,mark))))
    return tuple(proof)

def share(tests):
    if tests is False:return Fraction(0)
    f=Fraction(1)
    for want,a,b in tests:
        assert a<=b
        f*=1-Fraction(1,2**(b-a+1)) if want=='some' else Fraction(1,2)
    return f

if __name__=='__main__':
    for n in (11,12,17,100):
        centers=2,3,5,n-4,n-2,n-1
        z,t=ledger(n,[(i-1,i+1)for i in centers])
        q=question(z)
        print('Lines',n,'books',2**len(t),'question',q,'fraction',share(q))
        for c in (set(),set(t[:1])):
            print(write(n,z,t,c),answer(q,c))
