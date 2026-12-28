"""A quarter of an eye. A check in real balls, using python-flint 0.9.0.
No data files. Run without -O. See the proof for the analytic estimates.
"""
import math
from flint import ctx,arb as A,arb_poly as P
ctx.prec=128
if not __debug__:raise RuntimeError("Please enable assertions")
pi=A.pi()
R=A(209)/100
H=A(154)/100
r=A(3)/2
g=A("6.160349507921")
Y=2/(3*(6*(A(71)/20)**2-32)).sqrt()
Z=(A(4)/3-Y**2).sqrt()
T=A(7)/2/A(3).sqrt()
rate=pi/T
B=Z*rate**2/2
d=g-B
passes=512
mail=4096
degree=24

def zero(i):
    # Newton only proposes a bracket. Verify a sign change at its ends.
    x=(pi*(4*i-1)/4).mid()
    for _ in range(7):
        j=x.bessel_j(1)
        dj=x.bessel_j(0)-j/x
        x=(x-dj/(-dj/x+(1/x**2-1)*j)).mid()
    eps=A("1e-26")
    lo=(x-eps).lower();hi=(x+eps).upper()
    def f(t):return t.bessel_j(0)-t.bessel_j(1)/t
    assert f(lo)*f(hi)<0
    return lo.union(hi)

def modes(n):
    prev=A(0)
    for i in range(1,n+1):
        x=zero(i)
        assert prev<x and x-prev<2*pi and x>1
        if i==1:assert x<pi
        prev=x
        k=x/R
        lam=k*(k*H).tanh()
        yield x,lam,(g*lam).sqrt()

def delays(rows):
    # Distinct fractional frequencies with both signs. This tests
    # pairwise orthogonality, not arbitrary integer combinations.
    w=rows[0][2]
    phases=[A(0)]
    for _,_,x in rows[1:]:
        a=x/w
        f=a.floor()
        assert f.is_exact()
        phases.extend((a-f,1-(a-f)))
    phases.sort(key=float)
    gaps=[y-x for x,y in zip(phases,phases[1:]+[A(1)])]
    assert all(v>0 for v in gaps)
    return min(gaps,key=float)

def tail():
    # Uniform for all j=n-1 >= 256, both lifts, either bow.
    h=256*pi;u=r/R
    Q=(1/(u*(1-3/(4*(h*u)**2)))).sqrt()
    shape=2*R*Q/(pi**2*(1-1/h**2))
    assert shape<A(".504")
    w=(d*pi/R*(h*H/R).tanh()).sqrt()
    assert w>A("2.66")
    assert (g+B)/d<A("1.59")
    def norm(x,y):return (x*x+y*y).sqrt()
    J=2*rate**2*(norm(A(7)/40,Y/2)/(g+B)+norm(A(3)/40,Y/2)/d)
    a0=rate**2*norm(A(3)/16,Y/2)
    a1=2*rate**2*(A(1)/4+A(28)/160+Y/2)
    a2=2*rate**3*(A(1)/2+A(82)/160+Y/2)
    I=2*(a2/d+2*rate*B*a1/d**2+2*rate*B*a0/d**2+4*rate*B*B*a0/d**3)
    assert J<A(".244") and I<A("4.8")
    assert shape*(g+B)/d*(J+I/(16*w))<A(".29")
    return A(".29")

def trig(i,n,k):
    # Coefficients on the unit step, followed by uniform remainder.
    l=pi*k/n
    s,c=(l*i).sin_cos()
    v=[c,-l*s]
    for m in range(2,degree+1):v.append(-v[-2]*l*l/((m-1)*m))
    return P(v),l**(degree+1)/math.factorial(degree+1)

def material(n):
    for i in range(n):
        x,e=trig(i,n,1);y,f=trig(i,n,2);z,h=trig(i,n,3)
        yield ((P([g])+x*B,B*e),
               ((y*(A(1)/8)+(z*9-x)*(A(1)/160))*rate**2,
                (f/8+(9*h+e)/160)*rate**2),
               (x*(rate**2*Y/2),e*rate**2*Y/2))

def mag(p):return sum(x.abs_upper() for x in p.coeffs())

def trial(q,v,G,F,K,H):
    # A candidate polynomial on [0,1]. No accuracy is assumed of the
    # floating-point operations used to obtain it.
    c=[float(q),float(v*H)]
    for j in range(degree-1):
        acc=sum(a*b for a,b in zip(G,c[-2::-1]))
        c.append(-K*(acc+F[j])/((j+1)*(j+2)))
    return P(c)

def enclosure(lam,n,blocks):
    h=T/n;K=lam*h*h
    wmin=(lam*d).sqrt()
    free=(P([0]),A(0))
    # homogeneous columns, then the two columns forced from rest
    runs=[(A(q),A(v),A(0))for q,v in ((1,0),(0,1),(0,0),(0,0))]
    for (G,E),X,V in blocks:
        L=[float(c)for c in G.coeffs()]
        for j,(F,D) in enumerate([free,free,X,V]):
            m=[float(F[k]) for k in range(degree+1)]
            q,v,err=runs[j]
            u=trial(q,v,L,m,float(K),h)
            du=u.derivative()
            join=abs(q-u(0))+abs(v-du(0)/h)/wmin
            defect=mag(du.derivative()+(G*u+F)*K)+K*(E*mag(u)+D)
            err+=join+defect/(h*wmin)
            runs[j]=(u(1),du(1)/h,err)
    values=[]
    for q,v,err in runs:
        # The error in (q,q'/w(t)) grows by < 2 over the whole ascent.
        e=2*err
        assert e<A("1e-7"),(n,lam,e)
        values.append((q+A(0,e),v+A(0,e*(lam*(g+B)).sqrt())))
    return values

def free_day(lam,w,values,wait):
    (a,c),(b,d),xx,yy=values
    # Exact determinant is one. The descending run is the rising
    # propagator backwards, with the first forcing negated.
    assert (a*d-b*c).contains(1)
    s,t=(w*(wait/A(3).sqrt()-T)).sin_cos()
    def send(q,v,mirror):
        Q=t*q+s*v/w-mirror*q
        V=-t*v+w*s*q-mirror*v
        return d*Q-b*V,(c*Q-a*V)/w
    return send(*xx,-1),send(*yy,1)

def shape(x):
    return 2*R*(r*x/R).bessel_j(1)/((x*x-1)*x.bessel_j(1))

def table(rows):
    cache={}
    for x,lam,w in rows:
        n=max(18,math.ceil(float(w*T/2)))
        if n not in cache:cache[n]=list(material(n))
        V=enclosure(lam,n,cache[n])
        b=shape(x)
        yield tuple(tuple((q*b,v*b)for q,v in free_day(lam,w,V,wait))
                    for wait in (20,4))

def lens(values):
    (x,X),(y,Y)=values
    # Largest singular value of the two-by-two real coefficient matrix.
    D=(x*x+X*X-y*y-Y*Y)**2+4*(x*y+X*Y)**2
    return ((x*x+X*X+y*y+Y*Y+D.nonnegative_part().sqrt())/2).sqrt()

def bounded(values):
    rest=tail()/(passes-1)
    sums=[sum(lens(p[i])for p in values[i:])+rest for i in (0,1)]
    print('Long lift and short after the first',*[v.str(10)for v in sums])
    assert sums[0]<A(".031") and sums[1]<A(".0189")

def pair(values):
    # The fundamental can be matched in phase by reflection. For
    # higher waves use independent integer numbers of extra periods.
    (x,X),(y,Y)=values[0][1]
    def f(U):return U[0]**2+U[1]**2
    C,D=[sum(f(p[1][i])for p in values[1:])for i in (0,1)]
    print('Sum of squared amplitudes on each axis',C.str(11),D.str(11))
    # Each component is at most the operator norm. Beyond the
    # computed modes, bound the sum of fourth inverse powers.
    gap=tail()**2/(3*(passes-1)**3)
    rest=2*tail()/(mail-1)
    # For lamps travelling with the water, the emission time deviates
    # a little from its value with only the first wave. No correction
    # is needed on fixed paths. Allow for both signs in the bound.
    z=A(".180")*A(".580")
    extra=2*z*A(".0189")/(7-z)
    assert extra<A(".00058")
    rest+=extra
    parts=8192
    big=A(0)
    for i in range(parts):
        theta=pi*A(A(i)+A(1)/2,A(1)/2)/(2*parts)
        s,c=theta.sin_cos()
        def amplitude(sign):return ((sign*c*x+s*y)**2+(sign*c*X+s*Y)**2).sqrt()
        bias=abs(amplitude(1)-amplitude(-1))
        var=C*c**2+D*s**2+gap
        sd=var.sqrt()
        # A shift by more than sd from the admissible boundary gives
        # a strictly less than 1/2 exclusion by a quadratic majorant.
        assert 2*sd+rest<A(".020")
        u=bias+sd+rest
        assert u<A(".02")
        big=big.max(u.upper())
    print('Upper bound on bias + sd + tail + lamp correction',big.str(10))

def direction(rows,values):
    # At radius 1.5 the heights are a single first angular harmonic.
    # Its crest turns strictly with the same sign at every instant.
    (x,X),(y,Y)=values[0][1]
    w=rows[0][2]
    L=lens(values[0][1])
    assert (g*pi*(passes+2)/(R*passes)).sqrt()<A("3.06")
    rest=sum(lens(p[1])*row[2]for row,p in zip(rows[1:],values[1:]))
    rest+=2*tail()*A("3.06")/A(passes-1).sqrt()
    slow=sum(lens(p[0])*row[2]for row,p in zip(rows,values))
    slow+=2*tail()*A("3.06")/A(passes-1).sqrt()
    assert slow<A(".4")
    det=w*(x*Y-X*y)
    print('Crest',det.str(10),L.str(10),rest.str(10))
    assert det>A(".050") and L<A(".160") and w*L<A(".350")
    assert rest<A(".230")
    assert det-A(".020")*w*L-(L+A(".020"))*rest>0

def stencil(w,values):
    (x,X),(y,Y)=values[0][1]
    def port(i,hand):
        c=(pi*i/6).sin()*hand;s=(pi*i/6).cos()
        p=x*c+y*s;q=X*c+Y*s
        l,k=(w*(i-1)/2).sin_cos()
        return p*k-q*l,p*l+q*k
    def basis(hand):
        a,b,c=(port(i,hand)for i in range(1,4))
        P=tuple((r-t)/2 for r,t in zip(a,c))
        Q=tuple(s-(r+t)/2 for r,s,t in zip(a,b,c))
        return a,b,c,P,Q
    def low(a,b):
        # product of singular values = absolute determinant
        return abs(a[0]*b[1]-a[1]*b[0])/lens((a,b))
    def peak(p):return (p[0]**2+p[1]**2).sqrt()
    a,b,c,p,q=basis(1)
    U=[peak(p),peak(q),peak([i-j for i,j in zip(a,b)]),
       peak([i-j for i,j in zip(b,c)])]
    assert all(t<A(u) for t,u in zip(U,(".074",".016",".076",".076")))
    bounds=[low(a,c)/A(2).sqrt()]
    a,b,c,p,q=basis(-1)
    bounds.append(low(a,b)/A(2).sqrt())
    assert all(v>A(".073") for v in bounds)
    assert low(p,q)>A(".153")
    assert A(".14")**2+A(".06")**2<A(".153")**2
    print('Quiet test',*[v.str(9)for v in bounds])
    print('First bow',*[v.str(9)for v in U])
    print('Reverse',low(p,q).str(9))


def examples(rows,values):
    for lift,secs,late,hand,written in [
            (1,'191.67',0,1,[14,8,0]),(1,'191.67',0,-1,[14,8,0]),
            (1,'191.67',1,1,[14,14,13]),(1,'191.67',1,-1,[14,-8,-13]),
            (0,'1.5',1,1,[0,0,0]),(0,'1.5',1,-1,[0,0,0])]:
        for i,label in enumerate(written):
            t=A(secs)-A(i)*late/2
            x,y=(pi*(i+1)/6).sin_cos()
            value=A(0)
            for (_,_,w),p in zip(rows,values):
                (a,b),(c,d)=p[lift]
                s,z=(t*w).sin_cos()
                value+=hand*x*(a*z+b*s)+y*(c*z+d*s)
            assert abs(value*100-label)+100*tail()/(passes-1)<1
        print('Possible marks at',secs,'delay',late,'bow',hand,written)

def direct(w,values):
    # Three independently visible point sources on weightless vertical
    # stems. The camera is at (-8,3), level with their resting tips.
    (x,X),(y,Y)=values[0][1]
    def port(i,hand):
        a,b=(pi*i/6).sin_cos()
        p=x*a*hand+y*b;q=X*a*hand+Y*b
        D=((8+r*a)**2+(3-r*b)**2).sqrt()
        assert D>A("8.90") and D<10
        l,k=(w*D).sin_cos()
        return p*k-q*l,p*l+q*k
    def low(a,b):return abs(a[0]*b[1]-a[1]*b[0])/lens((a,b))
    def peak(p):return (p[0]**2+p[1]**2).sqrt()
    def pieces(hand):
        a,b,c=[port(i,hand)for i in range(1,4)]
        assert low(a,c if hand==1 else b)/A(2).sqrt()>A(".078")
        def linear(t):
            return tuple(sum(A(k)*h for k,h in zip(t,row))for row in zip(a,b,c))
        return [linear(t)for t in [(1,0,-1),(1,-1,0),(0,1,-1),(".307",-1,".807")]]
    e=A(".0296")
    assert A(".0189")+A(".01")+A(".350")*A(".18")**2/(2*A("8.90"))<e
    assert A(".078")-e>A(1)/24
    thresholds=[A(x)for x in (".221",".181",".102",".0627")]
    norm=[2,2,2,A("2.114")]
    inside=[h+z*e for h,z in zip(map(peak,pieces(1)),norm)]
    assert all(u<t for u,t in zip(inside,thresholds))
    print('Three rays. Inside',*[u.str(10)for u in inside])
    other=pieces(-1)
    # Only a half turn is needed. All four tests use absolute values.
    steps=16384
    gap=A(1)
    for i in range(steps):
        s,c=(pi*(2*i+1)/(2*steps)).sin_cos()
        slack=max(((abs(a*c+b*s)-peak((a,b))*pi/(2*steps)-h)/z-e).lower()
                  for (a,b),h,z in zip(other,thresholds,norm))
        assert slack>0
        gap=gap.min(slack)
    print('Three rays. Least certified slack exceeds',gap.str(9))

def photograph(rows,values):
    # Compare at 191.67 seconds from set-down. Absolute errors are
    # pointwise on height. The two lifts agree in the y direction.
    t=A('191.67')
    v=[]
    for (x,lam,w),row in zip(rows,values):
        a,b=row[1][0]
        s,c=(w*t).sin_cos()
        v.append((x/R,(a*c+b*s)/(r*x/R).bessel_j(1)))
    m=rows[0][0]
    assert m.bessel_j(1)<A(".59") and m.bessel_j(1)>0
    x=A(100)
    J=x.bessel_j(1)
    E=x*((x.bessel_j(0)-J/(2*x))**2+(1-3/(4*x*x))*J**2)
    assert E>A(".79")**2
    def beyond(lo,N):
        J=2*rate**2*((A(7)/40)/(g+B)+(A(3)/40)/d)
        assert J<A(".191")
        L=A("1.59")*(A(".191")+A("4.8")/(A("2.66")*A(N).sqrt()))
        if lo==0:
            C=2*R*A(".59")/(A(".79")*pi*pi.sqrt()*(1-1/(pi*N)**2))
            return 2*L*C/A(N-1).sqrt()
        u=lo/R
        assert u*pi*N>1
        Q=1/(u*(1-3/(4*(u*pi*N)**2))).sqrt()
        return L*2*R*Q/(pi**2*(1-1/(pi*N)**2)*(N-1))
    def check(lo,hi,N,count):
        V=v[:N]
        lo=A(lo);hi=A(hi);h=(hi-lo)/count
        tail=beyond(lo,N)
        M=sum(k*k*abs(c)for k,c in V)
        error=M*h*h/8
        top=A(0)
        for i in range(count+1):
            z=lo+i*h
            line=sum(c*(k*z).bessel_j(1)for k,c in V)
            top=top.max(line.abs_upper())
        upper=top+error+tail
        print('Radial band',float(lo),float(hi),N,top.str(7),error.str(7),tail.str(7),upper.str(7),flush=True)
        assert upper<A(".01")
    check("0",".008",2560,80)
    check(".008",".2",512,224)
    check(".2","2.09",256,950)

if __name__=='__main__':
    import sys
    all_radii='--photograph' in sys.argv
    rows=list(modes(mail))
    print('Smallest fractional gap',delays(rows[:mail]).str(9))
    more=list(table(rows[:(2560 if all_radii else passes)]))
    values=more[:passes]
    print('First',values[0][1])
    bounded(values)
    direction(rows,values)
    pair(values)
    stencil(rows[0][2],values)
    examples(rows,values)
    direct(rows[0][2],values)
    if all_radii:photograph(rows,more)
