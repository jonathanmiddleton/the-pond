"""What can the box spell? Follow letters by their positions."""
from collections import deque, Counter

# Number the two rims from zero. On the left read anticlockwise,
# on the right clockwise. The red handle exchanges left 4 and right 0.
start = (5, 6, 7, 8, 9)
exchange = tuple(range(4)) + (5, 4) + tuple(range(6, 10))
turn = {
    'B': exchange,
    'L': tuple((j+1) % 5 if j < 5 else j for j in range(10)),
    'R': tuple(j if j < 5 else 5+(j-1) % 5 for j in range(10)),
}
for key in 'LR':
    turn[key.lower()] = tuple(turn[key].index(j) for j in range(10))

def show(places):
    s = ['.']*10
    for pos, letter in zip(places, 'RELAY'):
        s[pos] = letter
    return ''.join(s)

def distances(source=start):
    dist = {source: 0}
    count = Counter({source: 1})
    later = deque([source])
    while later:
        x = later.popleft()
        d = dist[x]+1
        for movement in turn.values():
            y = tuple(movement[p] for p in x)
            if y not in dist:
                dist[y] = d
                later.append(y)
            if dist[y] == d:
                count[y] += count[x]
    return {show(x): (d, count[x]) for x, d in dist.items()}

def main():
    book = distances()
    assert len(book) == 30240
    print(sorted(Counter(d for d, _ in book.values()).items()))
    assert max(d for d, _ in book.values()) == 17
    assert {s for s, (d, _) in book.items() if d == 17} == {'LYEAR.....', 'AEYLR.....'}
    assert book['.....EARLY'] == (11, 1)
    assert book['EARLY.....'] == (16, 28)
    # A single empty place opposite the letters will do for the first.
    x = start
    for key in 'BRRBRBrrBrB':
        x = tuple(turn[key][p] for p in x)
        assert min(x) >= 4
    assert show(x) == '.....EARLY'
    x = start
    for i, key in enumerate('BL'+'LRBL'*4+'LBL', 1):
        x = tuple(turn[key][p] for p in x)
        if i == 17:
            assert show(x) == 'EARLY.....'
        if i == 18:
            assert show(x) == 'YEARL.....'
        if i == 19:
            assert book[show(x)][0] == 17
        print(i, key, show(x), book[show(x)])
    assert x[0] == 5

if __name__ == '__main__':
    main()
