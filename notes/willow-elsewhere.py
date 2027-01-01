"""The soloist may pick any one cell. Python 3.8+, with assertions on.
No NumPy, optimization or floating-point assumptions in the check.
"""
from willow import (I, D, isqrt, K, TIME, N, M, parent, data, mode, trig, inv,
                    whole, normal, absmax, transpose)

B=10**10

def candidates():
    rows=[list(map(int,line.split())) for line in (parent/'willow-seven.txt').read_text().splitlines()]
    assert rows and all(len(a)==15 and 1<=a[0]<N*M for a in rows)
    indices,*ys=transpose(rows)
    assert len(indices)==len(set(indices))
    return [(m%N,m//N) for m in indices],ys[:7],ys[7:]

def matrix(u):
    # Inner products of centred trigonometric sequences.
    # Cache sin and cos to avoid evaluating the series for every pair.
    a=[(trig(t*K/2),trig(t*K/2,False),trig(t/2),trig(t/2,False)) for t in u]
    n=len(u)
    C=[[None]*n for _ in u]
    S=[[None]*n for _ in u]
    for i,(s,c,h,g) in enumerate(a):
        for j,(t,d,r,f) in enumerate(a[:i+1]):
            add=(s*d+c*t)*inv(h*f+g*r)
            sub=whole(K) if i==j else (s*d-c*t)*inv(h*f-g*r)
            C[i][j]=C[j][i]=(sub+add)/2
            S[i][j]=S[j][i]=(sub-add)/2
    return C,S

def dot(weights,values):
    return I(sum(w*(v.lo if w>=0 else v.hi) for w,v in zip(weights,values)),
             sum(w*(v.hi if w>=0 else v.lo) for w,v in zip(weights,values)))

def ceiling(Q,gram):
    # Q rows are numerators of the test weights, with common divisor B.
    # Absolute row sums bound the largest eigenvalue of their time Gramian.
    bound=0
    for q in Q:
        col=[dot(q,row) for row in gram]
        bound=max(bound,sum(absmax(dot(other,col)) for other in Q))
    assert 0<bound
    return bound # in units D*B**2

def required(indices,target,u):
    # Required moments if we divide by the onsite cosine factors afterwards.
    tol=46*D//10**8
    miss=I(-tol,tol)
    C=[];S=[]
    for (i,j),t in zip(indices,u):
        a=t*(2*TIME-K+1)/2
        s=trig(a);c=trig(a,False)
        H=target[j][i]+miss
        vel=miss*inv(t)
        C.append(-(s*H+c*vel)*inv(t))
        S.append((c*H-s*vel)*inv(t))
    return C,S

def minimum(Q,moments):
    total=0
    for q in Q:
        d=dot(q,moments)
        total+=max(0,d.lo,-d.hi)**2
    return total # in units D**2*B**2

def check(target):
    indices,Q,R=candidates()
    u=[mode(i,j)[0] for i,j in indices]
    C,S=matrix(u)
    bound=max(ceiling(Q,C),ceiling(R,S))
    print('Gram row bound',bound/(D*B**2),flush=True)
    F,G=required(indices,target,u)
    # If zero were included in any divisor, inv would halt the check.
    X=[[inv(normal(N,i,x)) for i in range(N)] for x in range(N)]
    Y=[[inv(normal(M,j,y)) for j in range(M)] for y in range(M)]
    results=[]
    for y in range(M):
        for x in range(N):
            scale=[X[x][i]*Y[y][j] for i,j in indices]
            c=minimum(Q,[a*b for a,b in zip(F,scale)])
            s=minimum(R,[a*b for a,b in zip(G,scale)])
            results.append((c+s,x,y))
    value,x,y=min(results)
    print('positions',len(results),'smallest bound at',x,y)
    print('lower bound on solo pressure RMS',isqrt(value*10**12//(K*D*bound))/10**6)
    assert len(results)==M*N and value>14**2*K*D*bound
    print('Every fixed cell needs more than 14.')

if __name__=='__main__':
    t,_=data()
    check(t)
