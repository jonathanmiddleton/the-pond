"""What time have you got? The two watches. Python 3.10+, standard library.

Time in microseconds, gaps in billionths of a unit on the drawing.
The little strokes are in trillionths so that two time derivatives give
ordinary acceleration. 0 is touch and 1 is air. No outside files.
"""
from fractions import Fraction as F
from itertools import product
from math import sqrt, hypot
from collections import Counter

# At the widest opening, in the first part of the crossing, Snail comes
# straight up his rail at 23. Daisy starts at rest at the other shoulder.
Z = 72 / (189.5 + sqrt(189.5**2 + 4*11.5*36))
C = 1 / hypot(1,Z)
S = Z*C
D = 23*Z
H = 6048
UNEVEN = (53,79,105,193,281)
EVEN = (53,110,167,224,281)
# First three read as a group. The next two choose a column.
# The first eight names and their three marks are Fold's.
PLACES = (('gate', 'platform', 'lamp', 'ticket office'),
          ('steps', 'clock', 'bridge', 'pier'),
          ('tea room', 'ferry', 'bandstand', 'here'))

# For a watch which goes on ticking at 57. Start with the first five bits.
# As the watch slips from earliest to latest, flip the named positions in
# order. Numbers on the right here count from 0.
EVEN_ROWS = (
    ('000000',''), ('111111',''), ('000011','3'), ('001111','1'),
    ('110000','1'), ('111100','3'), ('001000','12'), ('111011','23'),
    ('100010','340'), ('101001','4012'), ('010110','4210')
)


def crossing():
    """Evaluate Fold's fare and the two times of inside contact."""
    p = 23**2/144
    def cost(x):
        return (2*sqrt(p*x) if x<=p else x+p)/23
    def X(y):
        return sqrt(D - S*S*y*y) - C*y
    lo,hi = 0,sqrt(D/(2+2*C))
    for _ in range(72):
        y=(lo+hi)/2
        x=X(y)
        if x*(C*x+y)/(x+C*y) > sqrt(p):
            lo=y
        else:
            hi=y
    assert y*y < p < x*x
    t=2*cost(D)-cost(x*x)-cost(y*y)
    return tuple(v*1e6 for v in (t,t-cost(D),cost(D)-cost(x*x),cost(D)-cost(y*y)))


def wall(us):
    """Distance j along the short wall for continuous contact, then j' and j''."""
    t=us/1e6
    k=23-2*S*C*(D-23*t)
    b=sqrt(k*k-(23*t)**2)
    j=(23*t)**2/(k+b)
    v=(23**2*t-46*S*C*j)/b
    a=(23**2-92*S*C*v+v*v)/b
    return j,v,a,b


def return_at(x,v):
    """Time needed to come home from x at outward velocity v, in microseconds."""
    return 1e6*(v/72+2*sqrt((x+v*v/144)/72))


def gap(us,h):
    """Stable evaluation of actual air in billionths for h below contact."""
    b=wall(us)[3]
    delta=h*1e-12*(2*b+h*1e-12)
    return delta*1e9/(23+sqrt(23**2+delta))


def late_and_early():
    # Check the numerical margins used in the proof. Analytic bounds in the letter.
    t,free,first,second=crossing()
    assert 740 < free < 741 and 348295 < t < 348296
    assert 23216 < first < 23217 and 325078 < second < 325079
    x,v,_,_=wall(321)
    assert 321+return_at(x,v)<739
    # Outward estimates covering [0,321]. j is the small root, b = k-j.
    klo=23-2*S*C*D
    khi=klo+46*S*C*.000321
    blo=sqrt(klo**2-(23*.000321)**2)
    assert 21.43 < blo <= khi < 21.44
    assert 23**2*.000321/blo < .008
    assert 24 < (529-92*S*C*.008)/khi and (529+.008**2)/blo < 25
    assert blo/(23+1e-7)>.93
    # Even if Daisy comes off the short wall.
    assert 36*.000741**2 < .00002
    x0=((23*.000333)**2-.00002**2)/46
    v0=23*.000333-.00002
    assert 333+return_at(x0,v0)>744
    assert 72+(23+72*.000741)**2/23 < 96
    assert 96*6**2/2 < 2000
    assert 294-45 < 3*84
    return t,free


# A ramp (t,kind) in chronological order. Special start s, up u, down d.
# It is convenient to quote only the time during which a reading can change.
# The watch can report either bit on an uncertain interval.
def bounds(t,kind):
    if kind=='s':
        return t,t+13.5
    if kind=='u':
        return t,t+8
    return t+13,t+21


def ramp(t,kind):
    if kind=='s':
        return 12*t**2 if t<=18 else H-F(108,5)*(28-t)**2
    if kind=='d':
        t=21-t
    return 36*t**2 if t<=8 else H-F(288,13)*(21-t)**2


def height(strokes,t):
    h=0
    for start,k in strokes:
        if t<start:
            return h
        a=t-start
        if a<(28 if k=='s' else 21):
            return ramp(a,k)
        h=0 if k=='d' else H
    return h


def marks(strokes,t):
    """A set including every possible binary observation at time t."""
    h=height(strokes,F(t))
    if h==0:
        return '0'
    if 93*h>200000:
        return '1'
    return '01'


def check_strokes(strokes):
    end=level=0
    for start,k in strokes:
        assert start>=end and (k=='d')==(level==H)
        end=start+(28 if k=='s' else 21)
        assert k!='s' or start==0
        assert k!='u' or start>=17
        level=0 if k=='d' else H
        assert ramp(0,k)==(H-level) and ramp(end-start,k)==level
        low,high=bounds(start,k)
        assert set([marks(strokes,low),marks(strokes,high)])=={'0','1'}
    assert end<=321
    assert 24*18==F(216,5)*10 and 72*8==F(576,13)*13
    assert 12*18**2==H-F(108,5)*10**2
    assert 36*8**2==H-F(288,13)*13**2
    assert 93*min(12*13.5**2,36*8**2)>200000
    assert 25+max(F(216,5),F(576,13))<72
    # At the earliest ordinary rise h <= 36a^2 for 0<=a<=8, then
    # h <= H and t >= 25. In the special rise h <= 12t^2.
    assert 36*8**2 < 12*17**2 and H < 12*25**2
    assert 0 <= height(strokes,321) <= H


def loose_mark(strokes,t):
    bit='0'
    for s,k in strokes:
        a,b=bounds(s,k)
        if t<=a:
            return bit
        if t<b:
            return '01'
        bit='0' if k=='d' else '1'
    return bit


def all_offsets(strokes,ticks):
    """Exhaust every real offset by partition at all changes of the loose report."""
    check_strokes(strokes)
    cuts={-39,39}
    for x in ticks:
        for s,k in strokes:
            for t in bounds(s,k):
                if -39<t-x<39:
                    cuts.add(t-x)
    points=sorted(cuts)
    points += [(a+b)/2 for a,b in zip(points,points[1:])]
    out=set()
    for u in points:
        choices=[loose_mark(strokes,t+u) for t in ticks]
        for t,c in zip(ticks,choices):
            assert set(marks(strokes,t+u))<=set(c)
        out.update(''.join(w) for w in product(*choices))
    return out

def uneven(row,col):
    strokes=[[],[(0,'s')],[(17,'u'),(43,'d'),(95,'u'),(121,'d')]][row]
    prev=int(row==1)
    for t,v in ((145,col//2),(233,col%2)):
        if v!=prev:
            strokes.append((t,'u') if v else (t-13,'d'))
            prev=v
    return strokes


def decode(word):
    a=word[:3]
    return (int(a[0]) if a=='000' or a=='111' else 2,int(word[3:],2))


def even(w,order):
    strokes=[(0,'s')] if w[0]=='1' else []
    bits=list(w[:5])
    path=[''.join(bits)]
    for j,n in enumerate(map(int,order)):
        t=14+57*n+22+9*j
        assert bits[n]!=w[n+1]
        bits[n]=w[n+1]
        strokes.append((t,'u') if bits[n]=='1' else (t-13,'d'))
        path.append(''.join(bits))
    assert path[-1]==w[1:]
    return sorted(strokes),path


def price(word):
    if word in ('00000','11111'):
        return 2
    k=sum(a!=b for a,b in zip(word,'01010'))
    return int(k==2 or k==3)


def forced_triple():
    # Suppose no triple 000, 111 or 001 is available on a 78-wide sweep.
    # Over its first 52 the next triple 26 later must be possible too.
    triples={''.join(w) for w in product('01',repeat=3)}-{'000','111','001'}
    leading={w for w in triples if any(x[:2]==w[1:] for x in triples)}
    assert leading=={'010','011','110','101'}
    assert all(u[1]==v[1] for u,v in product(leading,repeat=2)
               if sum(a!=b for a,b in zip(u,v))==1)
    # Thus the middle reading cannot change on that connected interval.
    # At shifts 0,26,52 those middle readings give the triple at shift 26.
    assert {b*3 for b in '01'}.isdisjoint(triples)
    return len({'000','111','001'})*4


def bill():
    # A halfpenny for a word outside the two stars. Two for a constant.
    words=[''.join(w) for w in product('01',repeat=5)]
    assert Counter(map(price,words))=={0:12,1:18,2:2}
    cheap=[w for w in words if price(w)<2]
    # Check every connected set costing less than two, by enlarging it
    # to the component with all free words and at most one paid word.
    def near(x,y):
        return sum(a!=b for a,b in zip(x,y))==1
    for single in cheap:
        left=set(w for w in cheap if w==single or not price(w))
        while left:
            line=[left.pop()]
            for p in line:
                extra={w for w in left if near(w,p)}
                line.extend(extra)
                left-=extra
            assert not {w[1:] for w in line}.intersection(w[:-1] for w in line)
    return sum(map(price,words))//2


def main():
    t,free=late_and_early()
    print('Crossing %.9f ms, free %.9f microseconds.'%(t/1000,free))
    seen=set()
    for w,o in EVEN_ROWS:
        strokes,path=even(w,o)
        possible=all_offsets(strokes,EVEN)
        assert possible==set(path) and not seen & possible
        assert sum(map(price,possible))==2
        seen.update(possible)
    assert len(EVEN_ROWS)==bill()==11
    print('Five even ticks, eleven destinations,',len(seen),'possible readings.')
    visited=set()
    for r,c in product(range(3),range(4)):
        strokes=uneven(r,c)
        possible=all_offsets(strokes,UNEVEN)
        assert {decode(w) for w in possible}=={(r,c)}
        visited.update(possible)
        print(PLACES[r][c].ljust(14), ' '.join(sorted(possible)))
    assert len(visited)==32 and forced_triple()==12
    print('Five uneven ticks, twelve destinations, all 32 readings.')
    strokes=uneven(2,3)
    for off,expect in ((0,(2,3)), (25,(1,3))):
        ans=[marks(strokes,t+(off if k==1 else 0)) for k,t in enumerate(UNEVEN)]
        assert all(len(v)==1 for v in ans) and decode(''.join(ans))==expect


if __name__=='__main__':
    main()
