"""Excuse me. A pair of disks behind two copies of a railway ticket.

Run with Python 3.9 or later. Positions are in the plane of the drawing,
origin at the pin, y down. The two holders travel at up to one diameter
per second. The proof in the letter gives the continuous bounds. The
numerical replay here checks my directions and some particular journeys.
"""
from math import cos, sin, hypot, pi, isclose
from dataclasses import dataclass

W, T = 59, 178
A = .186337962582
R = 11.5
V = 2*R


def critical():
    # q(b) cos(b) = R. With z = tan b the equation is
    # R z^2 + (T+R) z - (W-2R) = 0.
    from math import atan, sqrt
    z = 2*(W-2*R)/((T+R)+sqrt((T+R)**2+4*R*(W-2*R)))
    return atan(z)


B = critical()
S, C = sin(B), cos(B)
Q = R/C
D = 2*Q*S
M = Q*S/(1+C)
PRICE = 2*(D-M)/V


@dataclass
class Gap:
    angle: float
    radius: float = R

    def __post_init__(self):
        s, c, r = sin(self.angle), cos(self.angle), self.radius
        self.s, self.c = s, c
        self.q = (W-r)*c-(T+r)*s
        self.y = (T+r)*c+(W-r)*s
        self.top, self.foot = (0, (T+r)/c), (0, (W-r)/s)
        self.length = self.q/s
        self.d = 2*self.q*s
        self.miss = 2*(r-self.q*c)

    def side(self, sign, u=0):
        return sign*(self.q-self.s*u), self.y+self.c*u

    def margin(self, p):
        x, y = abs(p[0]), p[1]
        return min(W-x*self.c-y*self.s, y*self.c-x*self.s-T,
                   330-y*self.c-x*self.s) - self.radius


rest, best = Gap(A), Gap(B)


def line(p, q, t):
    return tuple(x+(y-x)*t for x,y in zip(p,q))


def curve(x):
    return .5-.5*cos(pi*x)


def runup(t):
    # Daisy visits the right shoulder. Snail approaches from below.
    if t <= .91:
        return A, line(rest.top, rest.side(1), curve(t/.91)), rest.foot
    if t <= 4.71:
        return A, rest.side(1), line(rest.foot, rest.side(-1,rest.d+3.8),
                                     curve((t-.91)/3.8))
    return opening(-1+(t-4.71)/.60)


LEAD = 5.31


def opening(v):
    a = B+(A-B)*v*v
    g = Gap(a)
    return a, g.side(1), g.side(-1,g.d-3.8*v)


def visit(t):
    # First of two passes. On reaching b, keep going.
    if t<=LEAD:
        return runup(t)
    if t<=LEAD+.60:
        return opening((t-LEAD)/.60)
    u = (1-curve((t-LEAD-.60)/.10))*(rest.d-3.8)
    return A, rest.side(1), rest.side(-1,u)


def mirror(frame):
    a, (x,y), (h,k) = frame
    return a, (-h,k), (-x,y)


def cross(t):
    # Shortest hold. The two middle strokes overlap.
    h = t*V
    left = max(0, D-h)
    right = min(D,max(0, h-D+2*M))
    return B, best.side(1,right), best.side(-1,left)


def journey(t, hold=0, twice=False, wait=2.0):
    # Returns angle, Daisy, Snail. If time runs short, turn back.
    if twice:
        half = LEAD+.70
        total = 2*half+wait
        assert 0<=t<=total
        if t <= half:
            return visit(t)
        return mirror(visit(max(0,min(half,total-t))))
    total = 2*LEAD+hold
    assert 0<=t<=total and hold>=0
    good = hold>=PRICE
    if t <= LEAD:
        return runup(t)
    if t >= LEAD+hold:
        ret = runup(max(0,total-t))
        return mirror(ret) if good else ret
    elapsed = t-LEAD
    if not good:
        return cross(min(elapsed,hold-elapsed))
    return cross(min(PRICE,elapsed))


def letter(mark):
    # Keep Snail on the left, Daisy on the right. The holders touch.
    # The two end stops can be reached by first moving to the middle
    # of the shoulders, then sliding the pair up or down.
    g = rest
    drift = (g.q-R) * (g.c/g.s if mark else -g.s/g.c)
    return A, (R,g.y+drift), (-R,g.y+drift)


def limits():
    s,c = sin(A),cos(A)
    d = W*c-T*s
    return d/(c+s+2*s*c), d/(1+c+s), d*c/(1+c*(s+c))


def norms(frame):
    a,first,second=frame
    g = Gap(a)
    x,y=first
    u,v=second
    return g.margin(first), g.margin(second), hypot(x-u,y-v)-V


def agree(left,right):
    return abs(left[0]-right[0])<1e-12 and all(
        hypot(x-u,y-v)<1e-10 for (x,y),(u,v) in zip(left[1:],right[1:]))


def replay(h,twice=False):
    duration = (LEAD+.70)*2+2 if twice else 2*LEAD+h
    # Add the joins to a 10,000 per second grid. Avoid an ill-conditioned
    # velocity quotient at an accidental near-coincidence.
    joins = [0,.91,4.71,LEAD,duration]
    if twice:
        joins += [LEAD+.6, LEAD+.7]
    elif h>=PRICE:
        joins += [LEAD+(D-2*M)/V, LEAD+(D-M)/V, LEAD+D/V, LEAD+PRICE]
    else:
        joins += [LEAD+h/2]
    joins += [duration-t for t in joins]
    grid = sorted(set(joins + [k/10000 for k in range(int(duration*10000)+1)]))
    def at(t):
        return journey(t,hold=h,twice=twice)
    first = at(0)
    last = at(duration)
    assert agree(last,mirror(first) if twice or h>=PRICE else first)
    v = 0
    spare = 200
    prev = first
    time = 0
    for t in grid:
        if t<0 or t>duration:
            continue
        now=at(t)
        assert B-1e-13<=now[0]<=A+1e-13
        spare = min(spare,*norms(now))
        if t-time>1e-9:
            for (x,y),(u,z) in zip(now[1:],prev[1:]):
                v=max(v,hypot(x-u,y-z)/(t-time))
            time=t
            prev=now
    print('two' if twice else 'one', 'hold',h,'ticks',len(grid),
          'least gap',round(spare,10),'peak speed',round(v,7))
    assert spare>=-1e-10 and v<V+.00001


def checks():
    print('Both fit, abreast, pass in permanent space',*limits())
    print('Widest turn in radians',A,'threshold',B)
    print('Extra in seconds of arc',(A-B)*648000/pi)
    print('First sloping stance',opening(0))
    print('Second',mirror(opening(0)))
    print('Time on the level',PRICE)
    assert 0.280<PRICE<0.281
    assert 0<A-B<.000669
    assert isclose(best.q*C,R)
    assert agree(opening(0),cross(0))
    assert agree(mirror(opening(0)),cross(PRICE))
    assert agree(visit(LEAD+.70),mirror(visit(LEAD+.70)))
    assert 0<2*M<D<best.length
    assert 137.94<(A-B)*648000/pi<137.95
    # Conservative bound through the opening, including the gap itself.
    assert 8*R*209*(A-B)<3.8**2
    assert 2*rest.q*S>3.8
    # The two right-angle shoulders and the bottleneck.
    for g in (rest,best):
        for e in (-1,1):
            assert abs(g.margin(g.side(e)))<1e-10
            assert abs(g.margin(g.foot))<1e-10
            x,y=g.side(e)
            u,v=g.side(-e,g.d)
            assert isclose(hypot(x-u,y-v),2*g.q*g.c)
        assert isclose(g.length,(g.foot[1]-g.top[1])*g.c)
    assert rest.q>R and rest.miss>0
    assert all(min(norms(letter(state)))>-1e-10 for state in (False,True))
    delta = letter(True)[1][1]-letter(False)[1][1]
    print('Space for a letter',delta)
    assert isclose(delta,(rest.q-R)/(rest.s*rest.c))
    assert delta<V/50
    for h in (0,.280,PRICE,.281,.4):
        replay(h)
    replay(0,True)


if __name__=='__main__':
    checks()
