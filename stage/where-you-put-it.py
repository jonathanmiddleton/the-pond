"""A hand in the other pocket. Python 3.8+. Number the places from One.

Check the whole of the little card. No other files. Seven envelopes, four
goes already, the slip having come back at Seven, Six and Five.
"""
from collections import defaultdict,Counter
from itertools import permutations

ALL = "1234567"
TOMS = ["765"+''.join(t) for t in permutations("1234")]
MOVES = [''.join(m) for m in permutations(ALL)]
TURN = "2314567"
FIFTH = "4612357"

# Reply on the fifth go. For the first and the last photograph give
# the slip's next input, the rearrangement, and the three final places
# in the order of the three remaining answers.
CARD = {
    "1":("6 1234567 614","6 1234567 777"),
    "2":("5 1264537 425","6 4231765 621"),
    "3":("5 1234567 333","5 1234567 567"),
    "4":("4 5264137 117","4 1534276 314")
}


def move(pack,how):
    slots=['']*7
    for who,where in zip(pack,how):
        slots[int(where)-1]=who
    return ''.join(slots)


def through(pack,tom,slip):
    if not slip:
        return move(pack,tom),''
    i=int(slip)-1
    pocket=pack[i]
    seen=move(pack[:i]+'*'+pack[i+1:],tom)
    return seen.replace('*',pocket),str(seen.index('*')+1)


def play():
    trials=[]
    for tom in TOMS:
        p,_=through(ALL,tom,None)
        p,u=through(p,tom,"1")
        p,v=through(move(p,TURN),tom,"2")
        p,w=through(p,tom,"3")
        assert u+v+w=="765"
        trials.append(p)
        five,y=through(move(p,FIFTH),tom,"7")
        print(tom,p,five,y,end="    ")
        for wanted,line in zip("17",CARD[y]):
            slip,gap,answers=line.split()
            done,z=through(move(five,gap),tom,slip)
            pos=answers["1234".replace(y,'').index(z)]
            assert done[int(pos)-1]==wanted
            print(z,pos,end="    " if wanted=="1" else "\n")
    assert all({p[i] for p in trials}==set(ALL) for i in range(7))
    print(len(set(trials)),'packs. Every print still possible everywhere.')
    return trials


def allowed(six,person,used):
    # six is a list of (Tom's move, actual pack at five)
    choices=''
    for q in "4567".replace(used,''):
        meet=defaultdict(set)
        for tom,pack in six:
            hear=tom[int(q)-1]
            meet[hear].add(pack.index(person))
        assert len(meet)==3
        single=set()
        pair=set()
        for group in meet.values():
            (single if len(group)==1 else pair).update(group)
        if not single & pair and len(pair)<=2:
            choices+=q
    return choices


def test(trials):
    # It is enough to try these orders. Giving three places to the
    # three known arrows in any other order would rename the same
    # three outputs in every pack. Lou can undo that at the next turn.
    gaps=[a for a in MOVES if a.index('1')<a.index('2')<a.index('3')]
    print(len(gaps),'orders per question. Orders that keep each choice open')
    print("ask order    answer 1   2   3   4   (first / last)")
    costs=Counter()
    for q in "4567":
        for a in gaps:
            groups=defaultdict(list)
            for tom,p in zip(TOMS,trials):
                now,y=through(move(p,a),tom,q)
                groups[y].append((tom,now))
            options={y:tuple(allowed(groups[y],x,q) for x in "17") for y in "1234"}
            if all(all(row) for row in options.values()):
                print(q,a,'  ','   '.join('/'.join(t) for t in options.values()))
                costs[q,options['2']]+=1
    print(dict(costs))
    assert costs=={('7',('5','6')):8}


if __name__=='__main__':
    test(play())
