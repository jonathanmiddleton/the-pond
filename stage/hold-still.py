"""Hold still. Work on a card 1,000 units wide with the boy's boat towards you.
Run with assertions on. Python 3.10+, no other dependencies. Unit of the table
is a thousandth of a card width, 0.127 mm on the five-inch card.
"""
from math import asin, atan, cos, degrees, hypot, radians, sin


def turn(deg):
    return complex(cos(radians(deg)), sin(radians(deg)))


def height(z, a):
    return z.imag + z.real*a


def norm(a):
    return hypot(1, a)


def other(z):
    return 1000 - z.conjugate()


def bowl(p, q, r, a):
    """Point of lowest score on a quadratic Bezier."""
    u, v = q-p, p-2*q+r
    if height(v, a) > 0:
        t = -height(u, a)/height(v, a)
        if 0 < t < 1:
            return p + t*(2*u + t*v)
    return p if height(p, a) <= height(r, a) else r


# The printed birds, seen through the paper. The first point of the first
# bird is the tip above the left peak in the print.
gulls = [(292+99j, .7*turn(-11)), (338+118j, .53*turn(9)),
         (567+98j, .42*turn(-16)), (607+90j, .31*turn(-3))]
wings = [-26-7j, -12-11j, -2j, 11-11j, 26-5j, 10-7j, 4j, -11-7j, -26-7j]
tip = other(gulls[0][0] + gulls[0][1]*wings[0])


def bird(a):
    return height(tip, a)


# The deck, the two passengers, the two passes of the pen.
deck, tilt = 260+374j, turn(-12)
tall = (deck + tilt*(141-59j), tilt*1.03*turn(-.7047321572899818))
small = (deck + tilt*(173-44j), tilt*.75*turn(-1.1035321396775544))
echo = -.292568423319608-.9826901247724891j
second = tall[0]+tall[1]*echo, tall[1]*turn(.04228378403000535)
outline = [(-10-3j, -15-19j, -17j), (-17j, 12-20j, 11-4j),
           (11-4j, 12+9j, 1+9j), (1+9j, -12+7j, -10-5j)]
fringe = (-12-13j, 1-22j, 11-11j)
pen = [(tall, 1.45), (second, .696)]


def stroke(arc, pose, radius, a):
    c, d = pose
    z = bowl(*(c+d*w for w in arc), a)
    return z - (a+1j)*abs(d)*radius/norm(a)


def hair(a, which=1):
    return height(stroke(outline[0], *pen[which], a), a)


def centre(a):
    return height(232+243.8j, a)


def edge(a, h):
    # h is the short half-width. Turn the long edge parallel to the cut.
    # At any other angle the rectangle still contains the inscribed disk.
    return centre(a) + h*norm(a)


def between(f, lo, hi):
    assert f(lo) < 0 < f(hi)
    for _ in range(60):
        mid = (lo+hi)/2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def reckon(w, h):
    lo = between(lambda a: hair(a)-edge(a, h), .439, .49)
    best = between(lambda a: bird(a)-edge(a, h), lo, .49)
    hi = between(lambda a: bird(a)-hair(a), best, .49)
    print('cut, parallel    %8.4f to %8.4f degrees (open)' %
          (degrees(atan(lo)), degrees(atan(hi))))
    delta = asin((hair(hi)-centre(hi))/norm(hi)/hypot(w, h))-atan(h/w)
    print('stamp, free      %8.4f to %8.4f degrees (open, mod 180)' %
          (degrees(atan(lo)), degrees(atan(hi)+delta)))
    print('at widest        a %.9f   b %.6f   %.5f degrees' %
          (best, (hair(best)+bird(best))/2, degrees(atan(best))))
    room = (hair(best)-bird(best))/norm(best)
    print('total room       %.6f   %.5f mm' % (room, room*.127))
    assert abs(edge(best, h)-bird(best)) < 1e-9
    return best

def check():
    # A passenger lies directly below a segment joining two birds. Hence any
    # separating line can be written y + ax = b, with the birds scoring less.
    # Use a real point near the temple as a fixed upper bound on b.
    witness = stroke(outline[0], *pen[1], .46)
    assert 232+82.8 < witness.real < tip.real
    assert edge(.439, 82.8*106/108) > height(witness, .439)
    assert bird(.49) > height(witness, .49)
    # Below .439 the stamp is in the way. Above .49 the tip is. In between,
    # check linear inequalities on points at both ends of the interval.
    for a in (.439, .49):
        wing, mark = bird(a), height(witness, a)
        for c, d in gulls:
            for z in wings:  # including control points
                assert height(other(c+d*z), a) <= wing+1e-10
        for z in (-15-124j, -1-132j, 9-117j, 16-137j, 43-136j,
                  53-123j, 67-131j, 75-119j, 79-131j, 98-130j):
            # 4 radii for a mitre. Allow two more for the second, finer stroke.
            assert height(deck+tilt*z, a)+(4*1.325+2)*norm(a) < wing
        # Eight passengers in the print and the smaller figure in pen.
        assert 330+490*a > mark
        assert height(small[0], a)-30*norm(a) > mark
        for (c, d), radius in pen:
            for arc in [*outline, fringe]:
                if arc != outline[0] or (c, d) != second:
                    # Allow a disk all along the centre line, even at butt ends.
                    assert height(stroke(arc, (c, d), radius, a), a) > mark
            for z in (-17j, 11-4j, 1+9j):
                # The top join turns less than 45 degrees. Allow a full
                # four radii at the other two joins.
                limit = 1.1 if z == -17j else 4
                assert height(c+d*z, a)-limit*abs(d)*radius*norm(a) > mark
        # Eyes, smile, legs, body, arms. Bound both passes together.
        c, d = tall
        for z in (-5-5j, 5-7j, -4+2j, 5j, 4+2j, 9j, 1+35j, -10+56j,
                  33j, 12+51j, -16+8j, 22j, 20+1j, 18+3j, 18-4j, 23-5j):
            assert height(c+d*z, a)-(4*1.65+2)*abs(d)*norm(a) > mark
        # The controlling point is inside this arc throughout the interval.
        # Its start and finish tangents have opposite scores.
        c, d = second
        p, q, r = outline[0]
        assert height(d*(q-p), a) < 0 < height(d*(r-q), a)
        z = stroke(outline[0], *pen[1], a)
        assert 374 < z.real < 376 and 269 < z.imag < 271


if __name__ == '__main__':
    check()
    print('Full rectangle')
    best = reckon(138, 82.8)
    print('Perforated paper')
    reckon(138*178/180, 82.8*106/108)
    a = 12/25
    print('Twelve in twenty-five')
    print('wing %.6f   paper box %.6f   hair %.6f   if inked once %.6f' %
          (bird(a), edge(a, 82.8), hair(a), hair(a, 0)))
    assert max(bird(a), edge(a, 82.8)) < 448 < hair(a)
    print('second stroke costs %.6f mm' % ((hair(a, 0)-hair(a))*.127/norm(a)))
