"""A day of white cotton. Python 3.10 or later, assertions on.
Run to check both lists and all the mends. An optional number from 2 to 79
prints the new promises with that many red marks. Nothing is saved.
The route is the procession of holders I computed from Little pip's
nine weeks and twelve meal pages. The two lists of promises are Reed's.
House stamps are negative here. Street stamps are positive.
"""
from collections import Counter
import sys

# Breakfast, lunch and supper on the first Wednesday through the last Sunday.
route = (
    (29, -29, 28), (-5, 18, -26), (14, -22, 4), (-7, 6, -24),
    (24, -11, 8), (-8, 5, -17), (17, -18, 10), (-10, 9, -9),
    (6, -7, 30), (-31, 19, -20), (20, -1, 31), (-12, 25, -25),
    (22, -30, 27), (-28, 10, -18), (18, -5, 24), (-24, 21, -8),
    (5, -17, 17), (-4, 23, -31), (19, -22, 14), (-26, 26, -27),
    (9, -10, 7), (-19, 1, -13), (13, -21, 20), (-20, 2, -3),
    (3, -4, 23), (-23, 11, -19), (7, -25, 25), (-12, 31, -1),
    (1, -19, 11), (-11, 24, -5), (28, -15, 14), (-26, 26, -27),
    (9, -10, 7), (-19, 1, -13), (13, -21, 20), (-20, 2, -3),
    (31, -12, 12), (-30, 22, -23), (23, -4, 17), (-17, 16, -28),
    (27, -14, 13), (-13, 12, -12), (25, -2, 15), (-15, 14, -22),
    (14, -26, 18), (-18, 17, -17), (5, -8, 21), (-21, 13, -14),
    (2, -20, 19), (-31, 23, -4), (3, -3, 2), (-14, 27, -30),
    (12, -13, 1), (-1, 20, -21), (21, -24, 6), (-9, 8, -11),
    (11, -23, 22), (-25, 7, -10), (10, -18, 17), (-17, 5, -6),
    (29, -29, 28),
)
# Payments in order, two per day. The boy who comes to breakfast can pay all.
complete = (
    -16, 29, -29, -5, 18, 14, -22, -7, 6, 24, -11, -8,
    5, 17, -18, -10, 9, -17, 6, -31, 19, 20, -1, -12,
    25, 22, -30, -26, -28, 18, -20, -5, 21, 5, -17, -4,
    23, 19, -22, -26, 26, 9, -10, -19, 1, 13, -21, -20,
    2, 3, -4, -23, 11, 7, 7, -19, -12, 1, -19, 28,
    -11, 28, -15, 14, 27, -26, -13, -10, 1, 13, -21, -20,
    23, 2, -12, -30, 22, 23, -4, -13, -17, 27, -14, -13,
    17, 12, -18, -8, 17, 14, 12, -18, 17, 11, 5, -24,
    -21, 8, 24, 20, -23, 2, 25, -9, -17, 10, -25, -31,
    -25, 13, -1, -3, 10, 20, 21, -14, 7, -27, 31, -24,
    14, 31,
)
loose = (
    -16, 29, -29, -5, 18, 14, -22, -7, 6, 24, -11, -8,
    5, 17, -18, -10, 9, 6, -7, -31, 19, 20, -1, -12,
    25, 22, -30, -26, -28, 18, -17, -20, -5, 5, -17, -4,
    23, 19, -22, -26, 26, 9, -10, -19, 1, 13, -21, -20,
    2, 3, -4, -23, -19, 31, 11, -12, 31, 1, -19, 23,
    27, -11, -15, -26, 26, 9, -10, -19, 1, 13, -21, -20,
    2, 31, -12, -30, 22, 23, -4, -17, 16, 27, 12, -14,
    13, 12, -2, -31, -18, -15, -26, -8, -18, 5, -8, -21,
    13, 2, -20, -31, 23, -14, 3, -14, 27, 8, 12, 11,
    -1, -9, -1, -9, 8, 11, 18, -23, -17, -23, -18, -17,
    5, 29,
)
places = ('30B', '29B', '17L', '16B', '11B')
kinds = set(sum(route,())) | {-16}
def name(i):
    return str(3+i//2)+'BL'[i%2]
def stamp(k):
    return str(k) if k>0 else '('+str(-k)+')'

def play(promises,late):
    book = Counter({-16:1})
    marks = []
    for i,wanted in enumerate(promises):
        offered = route[i//2][i%2]
        assert offered != wanted and wanted in kinds
        if late and (i==0 or not book[wanted]):
            marks.append(i)
        else:
            assert book[wanted]>0,(name(i),wanted)
            book[wanted]-=1
            book[offered]+=1
        if i%2:
            book[route[i//2][2]]+=1
    assert book.total()==62 and -16 not in set(sum(route,()))
    return +book, marks

def check(promises):
    early,none=play(promises,False)
    late,marks=play(promises,True)
    assert not none and len(marks)>=2 and marks[:2]==[0,1]
    assert late-early==Counter({-16:1})
    spare=early-late
    assert spare.total()==1
    return early,late,marks,next(iter(spare))

def cotton():
    s=list(complete)
    old=None
    long=[]
    length=0
    for n in range(79,1,-1):
        early,late,m,spare=check(s)
        assert len(m)==n and len(early)==61 and len(late)==62
        if old is not None:
            assert old[:-1]==m
        yield n,tuple(s),m,spare
        old=m
        if n==2:
            assert name(s.index(28))=='4B' and spare==-29
            break
        if n==79:
            assert name(s.index(28))=='32L' and spare==-3
        i=m[-1]
        j=i+(2 if name(i) in places else 1)
        length+=j-i
        if j-i==2:
            assert s[j]==28
            long.append(name(i))
        assert s[i]!=s[j] and s[j]!=route[i//2][i%2]
        s[i],s[j]=s[j],route[i//2][i%2]

    assert tuple(long)==places and length==82

def count():
    assert len(route)==61 and len(complete)==len(loose)==122
    assert kinds==set(range(-31,0))|set(range(1,32))
    rows=[(str(d)+meal,k) for d,r in enumerate(route,3) for meal,k in zip('BLS',r)]
    last={x:t for t,x in rows}
    assert sum(m[-1]!='S' for m in last.values())==39
    early=[t for t,x in rows[:rows.index(('32B',-11))+1] if t[-1]!='S' and t==last[x]]
    assert early==['11L']
    nine=[];stock=set()
    for t,x in rows:
        if t.endswith('S'):
            stock.add(x)
        elif x in stock:
            nine.append((t,x))
            assert last[x]!=t
        if t=='31L':break
    assert len(nine)==len(set(x for t,x in nine))==9
    assert 28 not in [x for t,x in nine]
    assert [t for t,x in rows if t in ('32B','33B','33L','34B','46L','48B','48L') and last[x]!=t]==['32B','33B','33L','34B','46L','48B','48L']
    assert last[24]=='32L' and route[4-3][0]==-5
    assert last[14]=='47B' and route[46-3][1]==route[47-3][0]==14
    assert route[0][2]==28 and route[33-3][0]==28
    assert sum(v==28 for r in route[:30] for v in r)==1
    # Greedily pair suppers with the latest unused later swap of that kind.
    available={x:[] for x in kinds}
    strings=[]
    for t,x in reversed(rows):
        if not t.endswith('S'):
            available[x].append(t)
        elif available[x]:
            strings.append((t,available[x].pop(0)))
    rank={name(i):i for i in range(122)}
    assert len(strings)==len(set(a for a,b in strings))==len(set(b for a,b in strings))==35
    assert [b for a,b in strings if rank[b]<=rank['32B']]==['29B']
    assert max(rank[b] for a,b in strings)==rank['62B']
    return strings

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O to keep the checks.')
    want=int(sys.argv[1]) if len(sys.argv)>1 else None
    if want is not None and want not in range(2,80):
        raise SystemExit('Please choose 2 through 79.')
    print('Lengths of cotton',len(count()))
    a,b,m,x=check(loose)
    assert len(m)==102 and len(a)==len(b)==33
    print('Untidy book',len(m),'red marks,',len(b),'kinds')
    plans=list(cotton())
    print(len(plans),'complete books, from 79 marks down to two.')
    print('Five longer reaches',*places)
    for n,s,m,spare in plans:
        if n!=want:continue
        print('Early boy lacks the door. Spare',stamp(spare))
        print('Day     Breakfast     Lunch     Red marks')
        for i in range(0,122,2):
            print(f'{i//2+3:3}{stamp(s[i]):>13}{stamp(s[i+1]):>10}     '+ ' '.join(name(j) for j in (i,i+1) if j in m))
