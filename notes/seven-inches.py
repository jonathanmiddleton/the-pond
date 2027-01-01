# Rational lower bounds for the circle and all continuous clearance estimates.
# Only integer arithmetic and fractions.
from fractions import Fraction as F
from math import isqrt
d=10**12
def floorRoot(x):
    return F(isqrt(x.numerator*d*d//x.denominator),d)
def ceilRoot(x):
    return floorRoot(x)+F(1,d)
def show(description,x,y):
    assert x>y,(description,x,y)
    print(description,'>',float(y),'  lower bound',float(x))
R=F(171,125)
A=F(7,12)
B=2*A
S=F(3,100)
D=8+R
# Positive series for arcsin(1/R), through x^35.
x=1/R
v=x
arc=x
for i in range(1,18):
    v*=x*x*F(2*i-1,2*i)
    arc+=v/(2*i+1)
show('Perimeter of required convex hull',4*(floorRoot(R*R-1)+arc),F('7.013'))
E=A+3*R/4
G=B-3*R/2
assert G<0
show('Concavity numerator',E+G*ceilRoot(F(2)),0)
for p in [F(1,2),F(17,25)]:
    q=floorRoot(1-p*p)
    u=ceilRoot(1-p*p)
    h=12*(p-F(1,2))
    show('Positive sine', (R-1/q)/8,0)
    show('Room to increase sine',S-(R-1/u)/8,0)
    show('Moving roof endpoint',q*(A+B*p)-1-(R*u-1)*h/8,F('.008'))
    show('Moving side endpoint',B*q+h/D,F('1.010'))
show('Last height, h=10',q*(A+B*p)-1-(R*u-1)*F(10,8),F('.005'))
show('Side bound',F('1.008')-ceilRoot(1+1/(D*D))-A*S/D,0)
loss=F(7,4)*(1-floorRoot(1-S*S))
show('Roof margin left on changing tilt',F('.005')-loss,F('.0042'))
show('After last frame',F('9.56')-S*F(7,4)-D,0)
show('Before first frame',F('2.55')-F('1.36')-1,0)
