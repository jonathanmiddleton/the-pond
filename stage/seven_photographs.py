"""Somebody else. All possible destinations for seven and for one arrangement of eight.
No outside data needed. Coordinates on turned paper. Positive y is up.
"""
from itertools import combinations, permutations
from collections import Counter

seven = ('.OoO', '.o.o', 'oXoO', 'O.O.', 'oOo.')
eight = ('OoOo', 'o..O', 'XoOo', 'o..O', 'OoOo')

def points(rows):
    p = {'X':[], 'O':[], 'o':[]}
    for j,r in enumerate(rows):
        for i,u in enumerate(r):
            if u!='.':
                p[u].append((i,-j))
    return tuple(p['X']+p['O']),tuple(p['o'])

def back(x):
    # Twice the coordinates in stamp widths and heights.
    a,b=x
    return (a-b,a+b)

def reaches(x,y):
    a,b=back(x)
    c,d=back(y)
    return abs(a-c)==abs(b-d)==1

def collision(x,y,z,w):
    # At time t in [0,1], separation is (1-t) * (x-z) + t * (y-w).
    # The endpoints have even separations in half stamp units, and the slopes are 0 or ±2.
    # The inequalities for an overlap cannot switch in the open interval.
    p,q=back(x),back(y)
    r,s=back(z),back(w)
    return all(abs(a+b-c-d)<4 for a,b,c,d in zip(p,q,r,s))

def show(rows,verbose=True):
    s,f=points(rows)
    n=len(s)
    assert len(f)==n and len(set(s+f))==2*n
    for x,y in combinations(s+f,2):
        if (x in s)==(y in s):
            assert max(abs(a-b) for a,b in zip(back(x),back(y)))>=2
    choices=[]
    for p in permutations(f):
        if not all(reaches(x,y) for x,y in zip(s,p)):continue
        if any(collision(s[i],p[i],s[j],p[j]) for i,j in combinations(range(n),2)):continue
        choices.append(tuple(f.index(x) for x in p))
    assert len(choices)==3 and len(set(c[0] for c in choices))==3
    places=[Counter(col) for col in zip(*choices)]
    witnesses=[[j for j in range(1,n) if places[j][c[j]]==1] for c in choices]
    again=[]
    for i,c in enumerate(choices):
        others=[k for k,w in enumerate(witnesses) if w==witnesses[i]]
        next_time=[j for j in range(1,n) if len(set(choices[k][0] for k in others if choices[k][j]==c[j]))==1]
        assert len(next_time)==n-1
        again.append(next_time)
    if verbose:
        print('\n'.join(rows))
        print('Starts',*s,'\nPlaces',*f)
        for c,w,a in zip(choices,witnesses,again):
            print(' '.join(str(x+1) for x in c), '  first',w, '  next',a)
    return s,f,choices,witnesses

if __name__=='__main__':
    for board,want in ((seven,[0,3,3]),(eight,[1,3,3])):
        s,f,c,w=show(board)
        assert sorted(map(len,w))==want
