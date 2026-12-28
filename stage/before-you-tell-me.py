"""Before you tell me. The first look on a five-word journey.
Run with Python 3.10+, assertions on. No libraries needed.
Chair numbers and the return rule from Fold's letter at The Repair Book,
issue 7, comment 8150862555. The three coupons are an addition.
"""
from itertools import product, combinations

# First visits in order. Number signing visits from zero.
place=('08','14','12','02','00')
words=('come','tonight','back','Please','Stay')
count=(2,2,2,3,3)
trips=list(product(*(range(k)for k in count)))
rule='''234 111 111
004 002 003
030 020 040
022 022 043
244 443 333
344 442 111
111 423 333
322 422 111'''.split()

def back(x):
    a,b,c,d,e=x
    return (4,3,0,1,2)[int(rule[3*(4*a+2*b+c)+e][d])]

def put(x,i,u):
    return x[:i]+(u,)+x[i+1:]

def see(x,j):
    """The words already written at writer j's first call, as a bit string."""
    return ''.join('1' if a==0 else '0' for a in x[:j])

def real(j):
    return {see(x,j) for x in trips if back(x)!=j}

# omit 0, 1 or 2. None keeps every ticket. Everything else is covered.
shows={
 (3,0):('000',),
 (3,1):('101',),
 (3,2):('110',),
 (4,0):('1110','1111'),
 (4,2):('0000','1000')
}
def window(j,h,p):
    return p if p in shows.get((j,h),()) else '*'

def tickets(j,h):
    return [a for a in range(count[j]) if a!=h]

def edges(j):
    """Move j's signing time and watch for a change of address to or from i.
    Return edges between the two views made by moving i first to last.
    Record j's exceptional time, or * if there were only two times.
    """
    edges={}
    for i in range(j):
        for x in trips:
            if x[i] or x[j]:continue
            flags=[back(put(x,j,u))==i for u in tickets(j,None)]
            if len(set(flags))==1:continue
            key=(see(x,j),see(put(x,i,1),j))
            t=flags.index(sum(flags)==1) if count[j]==3 else '*'
            edges.setdefault(key,{})[t]=x
    return edges

def lines(j,h=None):
    P={v:{v}for v in real(j)}
    for (a,b),e in edges(j).items():
        if set(e)-{h}:
            G=P[a]|P[b]
            for w in G:P[w]=G
    return sorted({tuple(sorted(g)) for g in P.values()})

def paper():
    for j in range(5):
        # The return to j is independent of j's own time.
        for x in trips:
            assert len({back(put(x,j,a))==j for a in tickets(j,None)})==1
        print(place[j],len(real(j)),'possible sheets, links',len(edges(j)))
        assert len(lines(j))==1
        for h in ([None]if j<3 else [None,0,1,2]):
            P=lines(j,h)
            print(' ',h,'  '.join(','.join(g)for g in P) or '(no words)')
            for p,q in combinations(real(j),2):
                must=any(p in g and q in g for g in P)
                assert must==(window(j,h,p)==window(j,h,q))
            # A free look at a singled out sheet. All allowed times
            # return the SAME name there with everybody else held fixed.
            for x in trips:
                if window(j,h,see(x,j))!='*':
                    assert len({back(put(x,j,u))for u in tickets(j,h)})==1
    print('Missing at Midnight',sorted(set(map(lambda x:see(x,4),trips))-real(4)))
    for j in (3,4):
        for (a,b),d in sorted(edges(j).items()):
            print(a,b,''.join(map(str,sorted(d))))

def pair_test():
    # All unmarked writers have a free choice of a promise. Marked writers
    # can see everything. For any two trips with different returns, some
    # writer unmarked in BOTH must have to sign differently on the same view.
    need=0
    for x,y in combinations(trips,2):
        if back(x)==back(y):continue
        diff=[j for j in range(5)if x[j]!=y[j] and j not in (back(x),back(y))]
        def separate(j):
            for h in [None,0,1,2] if j>2 else [None]:
                if h in (x[j],y[j]):continue
                if window(j,h,see(x,j))!=window(j,h,see(y,j)):return True
            return False
        assert any(not separate(j)for j in diff),(x,y)
        need+=1
    print(need,'pairs needing protection')
    # With the mark for neither one, the two real peeks.
    both=[]
    for x,d,e in product(trips,range(3),range(3)):
        if back(x)in (3,4) or x[3]==d or x[4]==e:continue
        if '*'not in (window(3,d,see(x,3)),window(4,e,see(x,4))):
            both.append((x,d,e))
    print('Both read',both)
    assert set(both)=={((1,1,1,j,k),0,2) for j in (1,2)for k in (0,1)}
    assert all(back(x)==0 for x,_,_ in both)

def moon():
    # Another bargain. Both promise in advance, even with the feather.
    menu=((0,1),)*3+((1,2),(0,1))
    trains=list(product(*menu))
    assert len(trains)==32
    def through(p,j):
        if j<3 or p[:3] not in ('100','000'):return '*'
        return p
    # Both right-hand frames line up with the first three gates.
    lit=[]
    for x in trains:
        d,e=[through(see(x,j),j) for j in (3,4)]
        if d!='*':
            assert e==d+'0' and back(x)==0
            lit.append(x)
        else:assert e=='*'
    assert len(lit)==8
    assert {back(x) for x in trains}==set(range(5))
    for j in range(5):
        # A pair of responses j can choose after seeing a frame
        # goes to the same address.
        for x in trains:
            if through(see(x,j),j)!='*':
                assert len({back(put(x,j,u)) for u in menu[j]})==1
        # Test all twenty directed messages in the smaller book, even
        # when nobody looks. Print one example per ordered pair.
        for i in range(5):
            if i==j:continue
            x=next(x for x in trains if x[j]==menu[j][0] and
                   (back(x)==i)!=(back(put(x,j,menu[j][1]))==i))
            print(place[j],'to', place[i],''.join(map(str,x)),
                  place[back(x)],place[back(put(x,j,menu[j][1]))])
        # Join reports as above. In this smaller timetable there is
        # only one pair of calls per person.
        views={see(x,j) for x in trains if back(x)!=j}
        P={p:{p} for p in views}
        for i in range(j):
            for x in trains:
                if len({back(put(x,j,a))==i for a in menu[j]})==1:continue
                G=set.union(*(P[see(put(x,i,u),j)]for u in menu[i]))
                for p in G:P[p]=G
        for s,t in combinations(views,2):
            assert (t in P[s])==(through(s,j)==through(t,j))
        print('Moon',place[j],sorted({tuple(sorted(y))for y in P.values()}))
    for x,y in combinations(trains,2):
        if back(x)==back(y):continue
        assert any(x[j]!=y[j] and through(see(x,j),j)==through(see(y,j),j)
                   for j in range(5) if j not in (back(x),back(y)))
    # The train in the play without the extra fold.
    assert all(back((1,1,1,d,e))==0 for d,e in product(*menu[3:]))
    # If Midnight can keep her last call, Two must not be able to tell
    # 'Come' from 'Come tonight' when only his first call is gone.
    assert [back((0,1,1,d,2))for d in (1,2)]==[2,1]
    assert [back((0,0,1,d,2))for d in (1,2)]==[4,1]

if __name__=='__main__':
    paper()
    pair_test()
    moon()
