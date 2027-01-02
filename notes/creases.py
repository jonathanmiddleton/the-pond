"""The two numbers on the crease. Python 3.9 or later, no packages."""
from collections import Counter
from itertools import product

visitors = '01234ABC'
corners = visitors[:5]

def arrow(m, sign):
    other = 'ABC'
    f = {c: other[(i+sign)%3] for i,c in enumerate(other)}
    f[str(m)] = 'A'
    for u in (1,2,3,4):
        f[str((m+u)%5)] = str((m+2*u)%5)
    return f

def pair(a,b):
    return ''.join(sorted((a,b)))

def ticket(m, sign):
    a = sorted(set(corners)-{str(m)})
    b = str(m)+'ABC'
    f = arrow(m, sign)
    question = {x: ''.join(sorted(set(side)-{x,f[x]}))
                for side in (a,b) for x in side}
    assert len(set(question.values())) == 8
    lines = set()
    for x,y in product(a,b):
        wren_takes_x = ((int(x)-m)%5 in (1,4)) == (y in b[:2])
        w,k = (x,y) if wren_takes_x else (y,x)
        garden = tuple(sorted((question[x],question[y],pair(f[x],f[y]))))
        assert ''.join(sorted(w+k+''.join(garden))) == visitors
        for z in visitors:
            assert (question[z] in garden) == (z in (w,k))
        lines.add((w,k,garden))
    assert len(lines)==16
    for j in (0,1):
        assert Counter(d[j] for d in lines) == Counter({x:2 for x in visitors})
    for x in visitors:
        assert sorted(Counter(k if x==w else w for w,k,_ in lines
                              if x in (w,k)).values()) == [1]*4
    return lines

def book(sign):
    slips = {}
    for m in range(5):
        for dance in ticket(m,sign):
            assert dance not in slips
            slips[dance]=m
    return slips

if __name__ == '__main__':
    left, right = book(1), book(-1)
    assert left.keys() == right.keys() and len(left) == 80
    for a,b in product(range(5),repeat=2):
        bowl = [set(w+k) for w,k,g in left if left[w,k,g]==a and right[w,k,g]==b]
        assert len(bowl)==(4 if a==b else 3)
        assert set.intersection(*bowl)=={str((3*(a+b))%5)}
        print(a,b,'->',*set.intersection(*bowl),'in',len(bowl),'dances')
    print('The same 80. All 25 pairs of numbers. One certain guest each.')
