"""Who wrote to C? Python 3.10+, standard library, no flags required.
The dance cards are copied from everybody-danced.py.
One full C is sixteen sixteenths.
"""
from collections import Counter
from fractions import Fraction
from math import gcd,lcm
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

def ordinary(g):
    return [list(zip(g["go"],ps))for ps in g["next"]]

def schedule(night):
    return [sum(fig,[])for fig in zip(*map(ordinary,night))]

def alternate():
    # Change the partners of two couples in figures I and III only.
    # The second and fourth figures are taken directly from the old dance.
    out=[]
    for g,i,j in zip(open_floor,[3,16],[8,19]):
        seats=g["seats"][:]
        seats[i],seats[j]=seats[j],seats[i]
        out.append(dict(go=g["go"],seats=g["seats"],next=[seats,g["next"][1]]*2))
    return out

def take(a,amount=16):
    return [(amount if j in a else 0,0)for j in guests]

def press(step,hands):
    copy=hands[:]
    for i,j in step:
        f,b=hands[i]
        g,c=hands[j]
        assert (f+c)%2==(b+g)%2==0
        copy[i]=(f+c)//2,(b+g)//2
        copy[j]=copy[i][::-1]
    return copy

def play(night,a):
    x=take(a)
    yield x
    for s in schedule(night):
        x=press(s,x)
        yield x

def tracks(night):
    # Columns give the two directions of writing for each of the 64 hands.
    return [list(zip(*list(play(night,[i]))[-1])) for i in guests]

def null(A):
    """Eliminate over the rationals. Integer directions for the free columns."""
    mat=[list(map(Fraction,row))for row in A if any(row)]
    keep=[]
    cols=range(len(A[0]))
    for c in cols:
        h=len(keep)
        p=next((i for i in range(h,len(mat))if mat[i][c]),None)
        if p is None: continue
        mat[h],mat[p]=mat[p],mat[h]
        scale=mat[h][c]
        q=mat[h]=[x/scale for x in mat[h]]
        for i,r in enumerate(mat):
            if i!=h and r[c]:
                mat[i]=[x-r[c]*y for x,y in zip(r,q)]
        keep.append(c)
    for j in cols:
        if j in keep: continue
        v=[Fraction(int(i==j)) for i in cols]
        for k,c in enumerate(keep):
            v[c]=-mat[k][j]
        n=lcm(*(x.denominator for x in v))
        v=[int(n*x)for x in v]
        assert gcd(*v)==1
        assert all(sum(x*y for x,y in zip(r,v))==0 for r in A)
        yield v

def columns(night):
    for step in schedule(night):
        flat=[x for pair in step for x in pair]
        assert len(set(flat))==len(flat)
        assert all((x^y).bit_count()==1 and red(x,0 if night is close else 6)==red(y,0 if night is close else 6) for x,y in step)
    a=tracks(night)
    for k,(f,b) in enumerate(a):
        assert sum(f)+sum(b)==16
        assert not any(f[i] if (i^k).bit_count()%2 else b[i] for i in guests)
    m=list(zip(*(f+b for f,b in a)))
    assert len(m)==128 and len(m[0])==64
    return m

def cycles(g):
    # Go there by the first partner and come back by the second.
    a=dict(zip(g['go'],g['next'][0]))
    b=dict(zip(g['next'][1],g['go']))
    left=set(a)
    while left:
        k=min(left)
        row=[]
        while k in left:
            left.remove(k)
            row.extend([k,a[k]])
            k=b[a[k]]
        assert k==row[0]
        yield row

def illustrate(night):
    for row in (blue,orange):
        for i in (0,1):
            a,b=map(lambda j:row[j::4],(i,i+2))
            pa,pb=list(play(night,a)),list(play(night,b))
            result=[sum(x!=y for x,y in zip(f,g))for f,g in zip(pa,pb)]
            print(card(a[0]),'or',card(b[0]),result)
            if night is open_floor:
                assert result==[len(a)*2,len(row),0,0,0]
                for h in pa[2:]:
                    assert {h[x]for x in row}=={(4,0),(0,4)}
            else:
                assert result[-1]>0

# The photographs. A packet includes BDF (all six stars) and seven
# other tickets, every two differing in at least three names.
def pictures():
    def search(v,t):
        if len(v)==8:yield v
        for i,x in enumerate(t):
            yield from search(v+[x],[y for y in t[i+1:] if (x^y).bit_count()>=3])
    return list(search([63],[y for y in range(63) if (63^y).bit_count()>=3]))
photos=[x^42 for x in [3,12,48,63,21,41,38,26]]

def album(M):
    t=pictures()
    assert len(t)==30 and any(set(p)==set(photos)for p in t)
    two,zero=[],[]
    for i in guests:
        two.append([int(i==j) for j in guests])
        two.append([0]*64)
    early=[list(play(open_floor,[j]))[1] for j in guests]
    one=list(zip(*([v for pair in arm for v in pair] for arm in early)))
    def lost(P,k):
        return len(list(null(M+[k[2*i+s]for i in P for s in (0,1)])))
    for packet in t:
        terms=[sum(x in row[i::2]for x in packet)for row in (blue,orange) for i in (0,1)]
        assert sum(terms)==8
        assert lost(packet,one)==0
        assert lost(packet,two)==terms.count(0)
        if not all(terms):
            zero.append(packet)
            assert lost(packet+[42^12],two)==0
            print('One short',*(card(x)for x in packet))
    assert len(zero)==2 and lost(zero[0]+zero[1],two)==1
    assert lost([42^12,42^3],one)==0
    print('Fold’s choices',len(t),'two early after one, DE and BC, suffice')
    return t,zero

def once():
    # Only the first figure altered. With arbitrary strengths there will
    # be one ambiguity in each group. Check its smallest integer scale.
    h=alternate()
    for d,g in zip(h,open_floor):
        d['next'][2]=g['next'][2]
    m=columns(h)
    directions=list(null(m))
    assert len(directions)==4
    for row,u,v in [(blue,3,8),(orange,16,19)]:
        count=len(row)//2
        for parity in (0,1):
            f=[0]*64
            for lo,hi in [(u,v),(v,u+count)]:
                n=hi-lo
                assert n%2==1
                for j in range(1,n+1):
                    i=(lo+j)%count
                    mate={u:v,v:u}.get(i,i)
                    f[row[2*i if parity==0 else 2*mate+1]]=(-1)**i*(2*j-n)
            assert f in directions or [-k for k in f] in directions
            k=max(map(abs,f))
            assert 1 in map(abs,f)
            print('One change. Circle',2*count,'side',parity,'maximum',k)
            assert k==(7 if count==12 else 17)

def main():
    once()
    a=list(play(close,[42]))[-1]
    assert {card(i):p for i,p in enumerate(a)if any(p)}=={'Nobody':(8,0),'C':(0,4),'CD':(4,0)}
    n,=null(columns(close))
    if n[42^8]<0:n=[-x for x in n]
    for x,y in enumerate(n):
        if y:print(card(x),y)
    assert set(n)=={-2,0,1,2}
    m=columns(open_floor)
    assert len(list(null(m)))==4
    size=(2**12-1)**2*(2**20-1)**2
    print('Different final albums',size,'of',2**64)
    illustrate(open_floor)
    changed=alternate()
    for want,g in zip(([10,14],[6,34]),changed):
        assert sorted(len(c)for c in cycles(g))==want
    assert not list(null(columns(changed)))
    illustrate(changed)
    packets,bad=album(m)
    if '--cards' in sys.argv:
        with open('tmp/papers.json','w')as fp:
            json.dump(dict(names=[card(i)for i in guests],circles=[blue,orange],
                nights=[schedule(g)for g in (open_floor,changed,close)],
                packets=packets,bad=bad,album=photos),fp,separators=(',',':'))

if __name__=='__main__':main()
