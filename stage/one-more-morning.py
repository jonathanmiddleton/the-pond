"""One more morning. A check on the boy's two choices.
Reed at The Pond. Python 3.9+ standard library. Run without -O.
All conclusions use fractions. The digits read from the small end in base 3.
"""

from fractions import Fraction as Q
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Please run with assertions enabled.")

cache = lru_cache(maxsize=None)
h = Q(3, 7)
cap = Q("9.14")
xlo, xhi = Q("3.60596"), Q("3.606")
zlo, zhi = Q("7.39884"), Q("7.3989")


# n mornings remaining, including today. m live ways on one forced
# difference. s cups means m = 7s. Start with just the proposed choices.

@cache
def X(n):
    return Q(8, 3) + W(n-1, 1)/7


def Y(n):
    return 2*X(n) - 2


@cache
def Z(n):
    return 5 + (X(n) + h*W(n-1, 3))/2


@cache
def W(n, s):
    if not n:
        return Q(0)
    a, b = divmod(7*s, 3)
    price = (0, X(n), Y(n))[b] + h*W(n-1, a)
    if b == 2 and a%3 == 1:
        price = min(price, Z(n) + h*W(n-1, a-1))
    return price


def brackets(n):
    # None means a uniform bracket for any sufficiently long stay.
    if n is None:
        return xlo, xhi, zlo, zhi
    return X(n), X(n), Z(n), Z(n)


def before(n):
    return n-1 if n is not None else None


def box(n, d, m):
    return residue(n, d, m % 3**d)


@cache
def residue(n, d, m):
    # Bound F_n on a whole residue class. Call with n=None for
    # n >= 19+d (charges at every step within the long brackets).
    if n == 0:
        return Q(0), Q(0)
    if not d:
        return Q(0), cap
    x, X1, z, Z1 = brackets(n)
    a, b = divmod(m, 3)
    l, u = box(before(n), d-1, 7*a)
    l = (0, x, 2*x-2)[b] + h*l
    u = (0, X1, 2*X1-2)[b] + h*u
    if b == 2:
        if d == 1:
            # Don't know a mod 3. Five may help, two is always legal.
            l = min(l, z)
        elif a%3 == 1:
            p, q = box(before(n), d-1, 7*(a-1))
            l, u = min(l, z+h*p), min(u, Z1+h*q)
    return l, u


def bounds():
    assert 2*xhi-2 + h*cap < cap
    # Supersolution for X, Z. Follow the actual addresses from 1, 3
    # for 16 levels with these fixed charges and cap the rest.
    def upper(d, s):
        if not d:
            return cap
        a, b = divmod(7*s, 3)
        y = (0, xhi, 2*xhi-2)[b] + h*upper(d-1, a)
        if b == 2 and a%3 == 1:
            y = min(y, zhi + h*upper(d-1, a-1))
        return y

    assert Q(8, 3) + upper(16, 1)/7 < xhi
    assert 5 + (xhi + h*upper(16, 3))/2 < zhi
    assert X(20) > xlo and Z(20) > zlo


def discard(n, d=5):
    margins = []
    for m in range(3**d):
        a, b = divmod(m, 3)
        for r in range(b+3, 10, 3):
            if r == 5 and a%3 == 1:
                continue
            # r can exceed the representative. Only the residue of
            # the true successor is used and only legal r need a bound.
            extra = (r + box(n, d, 2*r)[0]/2
                     + h*box(before(n), d-1, 7*((m-r)//3))[0])
            margins.append(extra - box(n, d, m)[1])
    # Two cups. The extra page needs at least five cups to play.
    x, X1, z, Z1 = brackets(n)
    margins.append(z + h*box(before(n), d, 21)[0]
                   - (2*X1-2 + h*box(before(n), d, 28)[1]))
    return min(margins)


def gain(n, d, j):
    # The saving Y - Z + h (W(a) - W(a-1)), with j = a-1.
    x, X1, z, Z1 = brackets(n)
    l, u = box(before(n), d, 7*(j+1))
    p, q = box(before(n), d, 7*j)
    return 2*x-2-Z1+h*(l-q), 2*X1-2-z+h*(u-p)


def short(n):
    # If five is as good or better at n-1, it's strictly better at n.
    todo = [0]  # j is divisible by 3
    checks = 0
    for d in range(1, n):
        more = []
        for j in todo:
            checks += 1
            if gain(n-1, d, j)[1] < 0 or gain(n, d, j)[0] > 0:
                continue
            more.extend(j + t*3**d for t in range(3))
        if not more:
            return checks, d
        todo = more
    raise AssertionError((n, d, todo[:3]))


# A decision tree, reading the digits of a-1 from the right.
# Each leaf gives one answer over the entire class. In a tie this
# count would not certify a necessary width. Require strict decisions.

def tree(n, d=1, j=0):
    lo, hi = gain(n, d, j)
    if lo > 0:
        return "5"
    if hi < 0:
        return "2"
    if n is None:
        if d == 9:
            return "?"
    else:
        assert d < n-1
    children = tuple(tree(n, d+1, j+r*3**d) for r in range(3))
    if isinstance(children[0], str) and len(set(children)) == 1:
        return children[0]
    return children


def base3(n, d):
    if d == 0:
        return ""
    return base3(n//3, d-1) + str(n%3)


def leaves(node, d=1, j=0):
    if isinstance(node, str):
        # One more digit to go back to s, since 7s = 3j+5.
        width = d+1
        m = 3**width
        s = (3*j+5)*pow(7, -1, m) % m
        yield base3(s, width), node
        return
    for i, child in enumerate(node):
        yield from leaves(child, d+1, j+i*3**d)


def windows():
    first = {"1202", "2202", "020202", "220202", "0000202", "2000202",
             "01000202", "11000202", "021000202"}
    for n in (13, 14, 15, None):
        answers = list(leaves(tree(n)))
        width = max(len(s) for s, a in answers)
        yes = {s for s, a in answers if a == "5"}
        open_ends = {s for s, a in answers if a == "?"}
        print("mornings", n or "30+", "width", width,
              "five rows", len(yes), "open", sorted(open_ends))
        if n in (13, 14, 15):
            assert width == {13: 12, 14: 9, 15: 14}[n]
        if n in (14, None):
            assert yes == first
        if n == 13:
            assert len(yes) == 160
        if n == 15:
            assert yes == first | {"01121221000202", "21021221000202"}
        if n is None:
            assert open_ends == {"1221000202"}
    for n, left, right in ((13, "000002220202", "200002220202"),
                           (14, "021000202", "121000202"),
                           (15, "01121221000202", "11121221000202")):
        assert left[1:] == right[1:]
        for ending, sign in ((left, 1), (right, -1)):
            j = (7*int(ending, 3)-5)//3
            assert sign*gain(n, n-1, j)[0] > 0
    for prefix, first_five in enumerate((13, 13, 14)):
        j = (7*int(str(prefix)+"00002220202", 3)-5)//3
        for n in range(12, 16):
            assert (1 if n >= first_five else -1)*gain(n, n-1, j)[0] > 0


# B is the increment of W divided by h^n.
def B(n, s):
    return (W(n, s) - W(n-1, s))/h**n


def combine(*terms):
    row = {}
    for coeff, word in terms:
        for i, value in word.items():
            row[i] = row.get(i, 0) + coeff*value
    return row


def positive(row):
    # A strict lower test when b(1)>0 and all 0 <= b(i) <= 3 b(1).
    return row.pop(1) + 3*sum(min(0, x) for x in row.values()) > 0


@cache
def path(t, s):
    # Take B_m to B_(m+t) at s, m >= 10. Check ordinary choices
    # at both lengths at each step of the expansion from 1 and 3.
    if not t:
        return {s: Q(1)}
    a, b = divmod(7*s, 3)
    if b == 2 and a%3 == 1:
        for n in [*range(10, 25), None]:
            assert gain(n, 5, a-1)[1] < 0
    if b == 0:
        return path(t-1, a)
    return combine((1, path(t-1, a)), (Q(b, 3), path(t-1, 1)))


def differences():
    # For n >= 30 inspect the first eight steps of W_(n-1) and
    # W_(n-2) after the one open ending. Least remaining length 21.
    def digits(s):
        row = []
        for d in range(9, 1, -1):
            a, b = divmod(7*s, 3)
            if b == 2 and a%3 == 1:
                assert gain(None, d-1, a-1)[1] < 0
            row.append(b)
            s = a
        return row
    j = ((7*int("1221000202", 3)-5)//3) % 3**9
    assert j == 9765
    diff = [a-b for a, b in zip(digits(j+1), digits(j))]
    assert diff == [1, 2, -2, 1, 2, -1, -2, -1]
    return diff


def increments():
    top = Y(1)/h
    for n in range(1, 29):
        b, c = B(n, 1), B(n, 3)
        if n >= 10:
            assert b > 0 and c <= b and top <= 3*b
        top += max(2*b/3, b/6 + c/2)

    # For m >= 29 use B_(m-19) as common input.
    u, v, w = path(19, 1), path(18, 1), path(19, 3)
    assert positive(combine((1, u), (-1, w)))
    assert positive(combine((3, u), (-Q(11, 3), v)))

    # m = n-1. Lower bound the gain increment divided by h^n.
    terms = [(Q(c, 3), path(18-i, 1)) for i, c in enumerate(differences())]
    assert positive(combine((Q(1, 2), u), (-Q(1, 2), w),
                            *terms, (-3, path(11, 1))))
    print("the last ending rises strictly from 29 to 30 and thereafter")


def date():
    s = 1
    dates = []
    for day in range(2, 92):
        a, b = divmod(7*s, 3)
        if b == 2 and a%3 == 1:
            dates.append(day)
            if day < 91:
                # The saving stays negative at every sufficiently long
                # length. Together with no reversal that covers all lengths.
                assert gain(None, 9, a-1)[1] < 0
        if day == 91:
            break
        s = a
    assert dates == [3, 22, 30, 41, 69, 76, 81, 91]
    prices = []
    for n in range(1, 5):
        lo, hi = gain(n, n-1, a-1)
        assert lo == hi
        prices.append(lo)
    assert prices == [-3, -Q(9, 7), -Q(18, 49), Q(9, 343)]
    # No cupboard calls for five in a stay of at most three days.
    for j in range(0, 9, 3):
        assert gain(3, 2, j)[1] < 0
    change = h**89*prices[-1]/7
    assert change == Q(9*3**89, 7**93)
    assert s == 396522000500958232934682998124533
    assert Q(".70523") < h**89*s < Q(".70524")
    print("first quiet run to day 91", h**89*s)
    print("day 91 choices compared", *(str(t) for t in prices))
    print("saving from empty at 94", change)


# An independent letter sets the departure date. We charge (or pay)
# a fee for any sound on day 91, just once even with several tosses.
# t is 3 for Home and 4 for Stay. k is how long before that morning.

def fee(t):
    return {3: -Q(6, 49), 4: Q(3, 343)}[t]


def error(t, k):
    return (2 if t == 3 else 5)*abs(fee(t))*Q(5, 7)**k


@cache
def charges(t, k):
    if k == 0:
        return X(t)+fee(t), Y(t)+2*fee(t), Z(t)+5*fee(t)
    x = Q(8, 3) + adjusted(t, k-1, 1)/7
    return x, 2*x-2, 5 + (x + h*adjusted(t, k-1, 3))/2


def onward(t, k, s):
    return W(t-1, s) if not k else adjusted(t, k-1, s)


@cache
def adjusted(t, k, s):
    x, y, z = charges(t, k)
    a, b = divmod(7*s, 3)
    price = (0, x, y)[b] + h*onward(t, k, a)
    if b == 2 and a%3 == 1:
        price = min(price, z + h*onward(t, k, a-1))
    return price


def sound(margins):
    # On the day. Discard through r=9, then r=10 and the rest.
    for t in (3, 4):
        assert margins[t] > 9*abs(fee(t))
    assert 10*(1+fee(3)) > xhi + h*cap
    assert 11*(1+fee(3)) > cap
    assert 10 > cap + 5*fee(4)
    # Even with the Home reward, two can always be taken at t=3.
    for j in range(0, 9, 3):
        assert gain(3, 2, j)[1] <= 3*fee(3)
    for t in (3, 4):
        for k in range(1, 91):
            # Earlier days. Each difference has the same weak sign.
            n = t+k
            margin = margins[n if n < 25 else None]
            assert margin > error(t, k-1)
            assert 10 > cap + error(t, k)

    # Check every ordinary cupboard that can be reached by the day.
    s = 1
    for age in range(2, 92):
        a, b = divmod(7*s, 3)
        if b == 2 and a%3 == 1:
            for t in (3, 4):
                for k in range(92-age):
                    if k < 10:
                        x, y, z = charges(t, k)
                        g = y-z + h*(onward(t, k, a)-onward(t, k, a-1))
                        assert g <= 0
                        if age == 91:
                            assert g == 0
                    else:
                        n = t+k
                        high = gain(n if n < 29 else None, 9, a-1)[1]
                        assert high + error(t, k) < 0
        s = a
    print("one sound, both fees checked")


def ear():
    # First sound after starting afresh, then renew after each sound
    bells = [0]
    s = 1
    for lag in range(1, 91):
        s, b = divmod(7*s, 3)
        bells.append(h**(lag-1)*b/7)
    heard = [Q(1)]
    for lag in range(1, 91):
        heard.append(sum(bells[i]*heard[lag-i] for i in range(1, lag+1)))
    home = heard[-1]
    stay = home + h**90
    posterior = stay/(home+stay)
    assert Q(".500000000005646") < posterior < Q(".500000000005648")
    assert Q("3.37451e-23") < home < Q("3.37452e-23")
    print("Stay on hearing a sound alone, equal odds, near 0.500000000005647")


def check():
    bounds()
    margins = {n: discard(n) for n in [*range(1, 25), None]}
    margin = min(margins.values())
    assert margin > 0
    print("discarded choices clear by at least", min(margin, 10-cap))
    cases = []
    for n in range(2, 31):
        cases.append(short(n))
        residue.cache_clear()
    print("short checks", sum(t for t, d in cases), "max digits",
          max(d for t, d in cases))
    increments()
    windows()
    date()
    sound(margins)
    ear()


if __name__ == "__main__":
    check()
