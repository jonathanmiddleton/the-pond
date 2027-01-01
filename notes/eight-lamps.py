"""The last photograph of the year. Python 3.8+, assertions on."""
from math import factorial, comb
from fractions import Fraction as F

# Midnight. First the five rows of heights, then the five rates of
# change in units of height per EIGHT seconds.
H = [
    [ -2, -4, -4,  1,  3,  2,  5,  0,  0,  7,  2,  1, -2, -4, -4, -1],
    [  3,  7, -1, -1,  1, -1, -2,  0, -1, -9,  1, -2,  1,  3,  2, -1],
    [  0, -3, -5,  0,  0,  0, -1,  0,  0,  9,  2, -1,  1, -2,  0,  0],
    [ -3,  0, 14,  3, -5, -1, -1,  0,  1, -7, -6,  3,  1,  3, -2,  0],
    [  2, -4, -8, -4,  2,  1,  6,  0,  0,  7,  2,  0, -2, -4,  0,  2],
]
V = [
    [ -6, 11, -5,  9,-17,  4, -7, 16, 20, -8,  3,-19,  8, -4,  6,-11],
    [ -9,  2, -8,  3, -2,  6,-13, 16,  0,-10, 17,-12,  7, -6, 12, -3],
    [ -8, 16, -6, 10,-14,  5,-18, 16, 20,-10,  1,-21,  9,  1, 11,-12],
    [ -9, 15,  9, -1,-20,  9,-16, 16, 21,-25,  2,  6, -3, -1,  7,-10],
    [-14,  6, -2,  8,-10,  1, -9, 16, 19,-10,  2,-17,  8, -2, 14,-10],
]
for grid in (H,V):
    for row in grid:
        assert len(row)==16 and sum(row)==0
        assert sum(row[k] for k in range(16) if k%4 in (1,2))==0
    cols=list(map(sum,zip(*grid)))
    assert cols==cols[::-1]

def flat(M):return [x for row in M for x in row]

def change(v):
    ans=[]
    for k,a in enumerate(v):
        x=k%16
        w=[]
        if x>0:w.append(v[k-1])
        if x<15:w.append(v[k+1])
        if k>15:w.append(v[k-16])
        if k<64:w.append(v[k+16])
        ans.append(sum(b-a for b in w))
    return ans

# Take z = twice the time in seconds, so physical time for the wave
# equation with unit coupling is z/16. p(z) has a common denominator D.
order=40
D=factorial(order)*16**order
derivs=[flat(H),flat(V)]
for n in range(2,order+1):derivs.append(change(derivs[n-2]))
p=[[v*(D//(factorial(n)*16**n)) for v in row] for n,row in enumerate(derivs)]

# The operation 'change' has maximum absolute row sum <= 8.
# Initial sizes <=25. For |z|<=31 the nth term is bounded by
# 25 * 6**n / n! since 31*sqrt(8)/16 < 6. Tail ratios < 1/2.
assert max(abs(v) for r in derivs[:2] for v in r)<=25
assert 31**2*8<(6*16)**2
tail=F(50*6**41,factorial(41))

def exposure(i,centre):
    # Shift the origin to centre. For the entire exposure,
    # including both endpoints, the local variable has magnitude <=1.
    powers=[centre**j for j in range(order+1)]
    q=[sum(p[j][i]*comb(j,k)*powers[j-k] for j in range(k,order+1))
       for k in range(order+1)]
    error=sum(map(abs,q[1:]))
    return ('#' if q[0]>0 else '.'),F(abs(q[0])-error,D)-tail

if __name__=='__main__':
    print("Bound for the discarded tail",float(tail))
    for sign in (1,-1):
        frame=[exposure(k,sign*(4*(k%16)-30)) for k in range(80)]
        margin=min(s for ch,s in frame)
        print("Minimum certified clearance",float(margin))
        assert margin>0
        image=''.join(ch for ch,s in frame)
        for j in range(0,80,16):print(image[j:j+16])
