"""A penny a hand. Reed, The Pond. Python 3.10 or later, assertions on.
The cast on each night in speaking order. Follow the lines in the file
a-penny-a-hand.md. Run without arguments.
"""
from collections import Counter
from itertools import product

names = dict(zip('34568BEGIKLM',
                 'Three Four Five Six Eight Boy Ella Grace Ida Kit Girl Mother'.split(),
                 strict=True))

allowed = ['46', '5M', 'BI', '36G', 'E6', 'BK', 'IK', 'EG', 'LK', '8L', 'BI']

nights = """
45B6EKIGL8B  45I6EKIGL8B  45I6EKKGL8B  45I6EBKGL8B  45I6EBKGL8I  4MI6EBKGL8I
4MB6EBKGL8I  45B6EBKGL8I  45B3EBKGL8I  45B36BKGL8I  45I36BKGL8I  45I36BKEL8I
45I36BKEL8B  45I36KKEL8B  45I36KKGL8B  45I3EKKGL8B  65I3EKKGL8B  6MI3EKKGL8B
4MI3EKKGL8B  4MI6EKKGL8B  4MI6EBKGL8B  4MI3EBKGL8B  4MI36BKGL8B  45I36BKGL8B
45I3EBKGL8B  65I3EBKGL8B  6MI3EBKGL8B  6MI3EBKGL8I  6MB3EBKGL8I  4MB3EBKGL8I
4MB36BKGL8I  4MI36BKGL8I  4MI3EBKGL8I  45I3EBKGL8I  65I3EBKGL8I  65B3EBKGL8I
65B3EKKGL8I  45B3EKKGL8I  45B36KKGL8I  45B36KIGL8I  45B36KIEL8I  45BG6KIEL8I
45BG6KIEL8B  45B36KIEL8B  45B36KIGL8B  45B3EKIGL8B  65B3EKIGL8B  65B3EKIGL8I
45B3EKIGL8I  4MB3EKIGL8I  4MB3EKKGL8I  6MB3EKKGL8I  6MB3EKIGL8I  6MB3EKIGL8B
4MB3EKIGL8B  4MB36KIGL8B  4MB36KIEL8B  4MI36KIEL8B  4MI36KIGL8B  4MI36KKGL8B
4MI36KKEL8B  4MI36BKEL8B  4MI36BKEL8I  4MIG6BKEL8I  45IG6BKEL8I  45BG6BKEL8I
45B36BKEL8I  45B36KKEL8I  45BG6KKEL8I  4MBG6KKEL8I  4MBG6BKEL8I  4MB36BKEL8I
4MB36KKEL8I  4MB36KKGL8I  4MB36KIGL8I  4MB36KIEL8I  4MBG6KIEL8I  4MBG6KIEL8B
4MIG6KIEL8B  4MIG6KKEL8B  4MIG6BKEL8B  45IG6BKEL8B  45IG6KKEL8B  45IG6KIEL8B
45I36KIEL8B  45I36KIGL8B  45I3EKIGL8B  65I3EKIGL8B  6MI3EKIGL8B  4MI3EKIGL8B
4MI6EKIGL8B  4MB6EKIGL8B  4MB6EKIGL8I  4MB6EKKGL8I  45B6EKKGL8I  45B6EKIGL8I
""".split()

def check():
    all_casts = [''.join(cast) for cast in product(*allowed)]
    count = Counter(len(set(cast)) for cast in all_casts)
    print('Number speaking, number of casts')
    for k, v in sorted(count.items()):
        print(k, v)
    assert len(all_casts) == 3072 and max(count) == 10
    first = 'Four Five Boy Six Ella Kit Ida Grace Girl Eight Boy'.split()
    assert [names[s] for s in nights[0]] == first
    assert len(nights) == len(set(nights)) == 96
    assert set(nights) == {s for s in all_casts if len(set(s)) == 10}
    changes = Counter()
    print('After night, line, from, to')
    for i, old in enumerate(nights, 1):
        new = nights[i % len(nights)]
        k, = [j for j, (x, y) in enumerate(zip(old, new, strict=True)) if x != y]
        changes[k+1] += 1
        print(i, k+1, names[old[k]], names[new[k]])
    totals = [changes[k] for k in range(1, 12)]
    print('Changes on each line', *totals)
    assert totals == [12, 12, 10, 12, 10, 10, 10, 10, 0, 0, 10]


if __name__ == '__main__':
    check()
