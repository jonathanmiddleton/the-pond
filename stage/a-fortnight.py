"""A fortnight. After Fold's Will you boil one for me? (the Repair Book,
comment 8213578304). Run on Python 3.10+ with assertions enabled.
An order is a string of the room letters that asked for an egg.
"""
from collections import Counter, defaultdict
from itertools import combinations, product

rooms = 'ABCDEFG'
colours = 'BBGGGRR'
paint = dict(zip(rooms,colours))


def tickets(order):
    # The two queues, each in alphabetical order.
    queue = order + ''.join(i for i in rooms if i not in order)
    return {r:(r in order,queue.index(r)+1) for r in rooms}


def phone(t):
    # At each step the cook has accounted for both ends of the list.
    lo, hi = 0,len(t)
    left = right = 0
    heard = []
    while lo != hi:
        i = (lo+hi)//2
        yes, place = t[rooms[i]]
        heard.append((rooms[i],yes,place))
        if yes:
            left = place
            lo = i+1
        else:
            right = place-i-1
            hi = i
    assert len(heard)==3
    return tuple(heard),left+right


def board(order):
    """Use the whole morning here, then check the cook can do it
    from the phone calls alone, even when several orders fit."""
    n = len(order)
    if n==1:
        return 'A' if 'A' in order else 'B'
    if n==3:
        return 'AB'+min(order[-1],'E')
    if n==4:
        first = next(i for i in rooms if i not in order)
        return 'ABCDE'.replace(max(first,'C'),'')
    if n==6:
        return 'ABCDEG' if 'G' in order else 'ABCDEF'
    return rooms[:n]


def lesson(room, place, slate):
    return paint[room],colours[place-1],room in slate


def give(door,ticket,written):
    if ticket == door:
        return written
    return 'BGR'.index(ticket) < 'BGR'.index(door)


def main():
    kitchen = defaultdict(set)
    sound = defaultdict(list)
    examples = set()
    lesson_book = {}
    labels = {}
    aligned = set()
    for choice in product((0,1),repeat=7):
        order = ''.join(r for r,b in zip(rooms,choice) if b)
        t = tickets(order)
        heard,total = phone(t)
        assert total==len(order)
        slate = board(order)
        assert len(slate)==total
        kitchen[heard].add(slate)
        sound[heard].append(order)
        colours_in_hand = ''.join(colours[t[i][1]-1] for i in rooms)
        labels[order] = colours_in_hand
        if colours_in_hand == colours:
            assert slate==order
            aligned.add(order)
        cases = set()
        for i in rooms:
            key = lesson(i,t[i][1],slate)
            cases.add(key)
            before = give(*key)
            assert before==(i in order)
            # One late caller, wanting two in place of the old order.
            revised = len(slate) + 2 - int(before)
            assert revised == len(order.replace(i,''))+2
        lesson_book[order] = cases
        examples.update(cases)

    assert len(kitchen)==64
    assert all(len(possible)==1 for possible in kitchen.values())
    assert len(aligned)==14
    assert aligned == {board(x) for x in labels}
    assert Counter(map(len,sound.values())) == {1:32, 3:32}
    print('Boards', sorted(aligned,key=lambda x:(len(x),x)))
    print('Mornings per conversation', Counter(map(len,sound.values())))
    for morning in ['ABE','DFG','ADG','BDG','CDG']:
        heard,count = phone(tickets(morning))
        print(morning,heard,board(morning),labels[morning])
    fold = sound[(('D',True,2),('F',False,7),('E',False,6))]
    assert set(fold)=={'ADG','BDG','CDG'}
    assert all(board(o)=='ABE' for o in fold)
    assert sound[(('D',True,1),('F',True,2),('G',True,3))]==['DFG']
    assert board('DFG')=='ABE' and all(x!=y for x,y in zip(labels['DFG'],colours))

    def visit(mornings):
        return set.union(*(lesson_book[m] for m in mornings))
    course = ['G','DFG','BCDEFG']
    assert len(examples)==14 and len(visit(aligned))==6
    assert visit(course)==examples
    print('At the door', len(examples),'kinds of knock')
    for o in course:
        print(o,board(o),labels[o])
    most = max(len(visit(g)) for g in combinations(labels,2))
    options = sum(visit(g)==examples for g in combinations(labels,3))
    print('Best two mornings',most,'complete unordered sets of three',options)
    assert most==12 and options==168


if __name__ == '__main__':
    main()
