"""Everybody danced. A check of both nights, including all 4,096 books.
Standard Python 3.10+. Run with no arguments. Use --print to typeset the dance cards.
"""
from functools import lru_cache
from collections import Counter
import json
import sys

# Each person's number is the set of stars, B in the low bit through G in the high.
# The breakfasts on a card are that number XOR 42. One star more, one meal changed.
def name(mask):
    return ''.join(c for i,c in enumerate('BCDEFG') if mask>>i&1)

def card(x):
    return name(x^42) or 'Nobody'

def slip(x):
    return (x.bit_count()-2)//2

def mark(x):
    return int(any(x&v==v for v in (3,5,24,40,54)))

def red(x,code):
    # Bits 0, 1, 2 give A's choice on slips -1, 1, 2.
    s=slip(x)
    return mark(x) if s==0 else code>>max(s,0)&1

# The evening with twenty at a time sitting out. Four lists in each colour
# under 'next', giving the partners for the people named in 'go', in order.
close=[
    dict(go=[3,5,24,40],
         seats=[11,19,35,7,13,21,37,25,26,28,56,41,42,44],
         next=[[11,7,25,56],[19,13,26,41],[35,21,28,42],[7,37,56,44]]),
    dict(go=[1,47,2,31,4,55,32,62,59,16,61,8,14,22,38,50,52,49],
         seats=[46,23,36,54,51,48,60,57,17,9,45,10,30,6,39,34,58,27,20,53,33,63,43,0,15,18,29,12],
         next=[[0,15,18,23,36,54,48,60,57,17,45,10,30,6,39,58,53,33],[9,39,34,27,20,53,33,63,43,18,29,12,46,23,36,51,60,17],[17,45,10,30,6,39,34,58,27,20,63,0,15,18,46,54,48,57],[33,43,0,29,12,23,36,54,51,48,60,9,10,30,6,34,20,53]])
]

# The other evening. Every two neighbours round either circle can dance.
# Take somebody on your right, then on your left, then on your right again.
blue=[9,8,10,14,12,4,36,52,20,22,6,38,34,2,18,50,48,32,0,16,17,49,33,1]
orange=[54,62,46,42,40,44,60,56,58,26,24,28,30,31,15,11,3,35,51,19,27,25,57,41,43,59,63,47,45,13,29,61,53,37,5,21,23,7,39,55]
def circle(row):
    v=row[1::2]
    return dict(go=row[::2],seats=v,next=[v,v[-1:]+v[:-1]]*2)
open_floor=[circle(blue),circle(orange)]

guests=range(64)
def neighbours(x):
    return [x^1<<i for i in range(6)]

def inspect(night,code):
    heard=Counter()
    count=Counter()
    assert sorted(x for g in night for x in g['seats']+g['go'])==list(guests)
    for g in night:
        positions=g['seats'].index
        for t,r in enumerate(g['next']):
            assert len(set(r))==len(g['go'])==len(r)
            assert sum(positions(a)>positions(b) for a,b in zip(r,r[1:]+r[:1]))==1
            for i,j in zip(g['go'],r):
                assert (i^j).bit_count()==1
                assert red(i,code)==red(j,code)
                count[i]+=1
                count[j]+=1
                heard[name(i^j)]+=1
        if code==0:
            assert all(len(set(col))==4 for col in zip(*g['next']))
            if len(g['go'])>4:
                for x in g['seats']:
                    assert count[x] in (2,3)
                    assert all(x in a+b for a,b in zip(g['next'],g['next'][1:]))
    assert len(count)==64 and min(count.values())>0 and len(heard)==6
    print('Evening',code,'turns per guest',dict(Counter(count.values())))

def asks_all(f):
    # Has every method of learning the answer by asking for one order
    # at a time got a branch requiring all six?
    @lru_cache(None)
    def forced(x,free):
        group=[f[y] for y in guests if y&~free==x]
        if len(set(group))==1:return False
        if free.bit_count()==1:return True
        return all(forced(x,free^i) or forced(x|i,free^i)
                   for i in (1<<j for j in range(6)) if i&free)
    return forced(0,63)

def bookings():
    # Rebuild directly, with morning meal 0 and supper 1.
    def dial(order,i):
        terms=[(-1 if j%2 else 1) for j in range(1,7) if order>>((i+j)%7)&1]
        return (sum(terms)+1)//2
    books=[]
    for b in range(4096):
        hit=[]
        for a in (0,1):
            good=[]
            for x in guests:
                u=x^21
                order=2*u+a
                bell=sum((dial(order,i)%2)<<(i-1) for i in range(1,7))
                if u==((b&63)&~bell | (b>>6)&bell):good.append(x)
            assert len(good)==1
            hit.append(good[0])
        i,j=hit
        assert slip(i)==slip(j)
        books.append((i,j))
    arrows=set(books)
    assert all((i,j) in arrows for i in guests for j in neighbours(i) if slip(i)==slip(j))
    return books

def failures(f,books):
    return [j for j,(x,y) in enumerate(books,1) if not f[x] and f[y]]

def guests_of(books):
    plans=[[red(x,code)for x in guests]for code in range(8)]
    for i,x in enumerate(guests):assert plans[6][i]==mark(x)
    got=[failures(f,books) for f in plans]
    assert all(v==got[0]for v in got)
    print('Failed bookings for all eight',len(got[0]))
    for k,f in enumerate(plans):
        counts=[sum(f[x]for x in guests if x.bit_count()==h)for h in range(7)]
        deficit=sum((-1)**i*t for i,t in enumerate(counts))
        lonely=sum(not any(f[x]==f[y]for y in neighbours(x))for x in guests)
        print('Order',k,'by stars',counts,'without a choice',lonely,'even less odd',deficit)
        assert (deficit==0)==(k==6)
        assert (lonely==0)==(k in (0,6))
    for k in (0,6):assert asks_all(plans[k])
    return got[0]

def the_pairs(books):
    def pair(y):return any(y&v==v for v in (3,12,48))
    f=[pair(x^42)for x in guests]
    g=[bool(f[x] or (x^42)&21==21)for x in guests]
    assert [x for x in guests if f[x]!=g[x]]==[63]
    assert failures(f,books)==failures(g,books)
    for rule in (f,g):
        assert all(any(all(rule[y]==rule[x]for y in guests if y&k==x&k)
                       for k in guests if k.bit_count()==3)for x in guests)
        assert max(sum(rule[x]!=rule[y]for y in neighbours(x))for x in guests)==3
    print('Pairs of guests, with or without B D F. Same bill of',len(failures(f,books)))


def door():
    # Keep the odd part on all but the first question.
    last=Counter()
    def reach(opts,free):
        r=sum(mark(v)for v in opts)
        assert r%2 and 0<r<len(opts)
        if len(free)==1:
            last[tuple(sorted(opts))]+=1
            return
        for j in free:
            pieces=[[v for v in opts if v>>j&1==i]for i in (0,1)]
            reach(next(x for x in pieces if sum(mark(v)for v in x)%2),free-{j})
    for j in range(6):
        line=[]
        for k in (1,0):
            s=[x for x in guests if (x^42)>>j&1==k]
            line.append(sum(mark(v)for v in s))
            reach(s,set(range(6))-{j})
        print(name(1<<j),*line)
    print(sum(last.values()),'orders and first answers',len(last),'different last pairs')
    assert (sum(last.values()),len(last))==(1440,36)

def main():
    door()
    inspect(close,0)
    inspect(open_floor,6)
    books=bookings()
    lost=guests_of(books)
    the_pairs(books)
    if '--print' in sys.argv:
        with open('tmp/cards.json','w')as fp:
            json.dump(dict(nights=[close,open_floor],failed=lost),fp,separators=(',',':'))
if __name__=='__main__':main()
