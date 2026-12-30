"""Which two spots can I ask about first? Python 3.10+. No other packages.
Use with nineteen-prints.txt, beside this file or in ../letters.
Run with assertions enabled. Everything is computed from the colour-change lists.
"""
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path

here=Path(__file__).resolve().parent
file=here/'nineteen-prints.txt'
if not file.exists():
    file=here.parent/'letters'/file.name
names={}
questions=[]
for line in file.read_text().splitlines()[1:]:
    x,y,word=line.split()
    if x=='P':
        assert word[0]=='0' and len(word)==19 and int(y)==len(questions)+1
        mask=int(word[::-1],2)
        assert mask and mask not in questions
        questions.append(mask)
    else:
        place=int(x),int(y)
        assert place not in names and 0<=place[0]<1280 and 0<=place[1]<520
        assert len(bytes.fromhex(word))==3
        names[place]=mask
assert len(questions)==36 and len(names)==2970

notice=[(187,82),(375,87),(794,54),(1186,126),(155,406),(457,507),(758,320),(1168,433)]
pins=tuple(names[xy] for xy in notice)
all_prints=(1<<19)-1
def card(i):
    return ''.join('-' if 1<<(i-1)&b else a for a,b in zip('gonehome',pins))

def split(parts,q):
    return tuple(s for pile in parts for s in (pile&q,pile&~q) if s)
def divide(choices,pile=all_prints):
    parts=(pile,)
    for x in choices:
        parts=split(parts,x)
    return parts
def separated(i,j):
    return {k for k,m in enumerate(questions,1) if (m>>(i-1)^m>>(j-1))&1}

def report(places):
    @cache
    def price(pile,limit):
        # Number of spots on the second slip. Try all sets up to the limit.
        count=pile.bit_count()
        if count==1:
            return 0
        if limit==0 or count>1<<limit:
            return 99
        # Asking twice about the same place cannot refine the answer.
        best=99
        for k in range((count-1).bit_length(),limit+1):
            for answer in combinations(places,k):
                if len(divide(answer,pile))==count:
                    return k
        return best
    records=[]
    for k in range(1,5):
        for choice in combinations(places,k):
            piles=divide(choice)
            if any(x.bit_count()>1<<(5-k) for x in piles):
                continue
            cost=sum(price(x,5-k) for x in piles)
            if cost>=99:
                continue
            first=tuple(questions.index(x)+1 for x in choice)
            size=[x.bit_count() for x in piles]
            smallest=min(piles,key=int.bit_count)
            assert size.count(min(size))==1 and smallest&(1<<13)
            records.append((cost+k,first,sorted(size,reverse=True)))
    print(len(places),'places',Counter(cost for cost,c,p in records))
    for line in sorted(records):
        print(*line)
    return sorted(records)

if __name__=='__main__':
    for i in range(1,20):
        print(i,card(i))
    assert len(divide(pins))==19
    used=set()
    for i,j in [(2,3),(12,15),(3,5),(10,15),(8,13),(8,12),(7,9),(2,4)]:
        need=separated(i,j)
        assert need and not need&used
        used.update(need)
        print('To tell',i,'from',j,'ask at least one of',sorted(need))
    small=report(pins)
    assert len(small)==1 and small[0][:2]==(13,(1,26))
    full=report(tuple(questions))
    assert Counter((len(f),price) for price,f,s in full)=={(2,11):4,(2,12):9,(2,13):4}
    assert all(s[-1]==cost-10 for cost,f,s in full)
