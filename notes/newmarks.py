"""The best bound if x, y, t cards in the rack are true on some mornings."""
from almost import L,R,card,strip,bag,left,four,both,nine,try_rack,weight,plain
from itertools import product,combinations
R2 = set(R[2:])

def hweight(c):
    return sum(h in c and len(c^card(h,n))<=1 for h in R2 for n in L)
def does_A(c):
    return [q for q in R[:2] if q in c and len(c^card(q))<=1]

def bound(s):
    for x,y,t in product(range(3),range(6),range(21)):
        if 4*x+y>5*s-42: continue
        a = 2 if x or (5*s-42-y<3) else 1
        if 5*(s-a-y-t)+t<20: continue
        yield (10*x+4*y+2*t,x,y,t)

def best(s,chosen='BW'):
    if s==9: return nine
    a = {card('AW'),card('AK')}
    def all_five(h):
        return {card(z,h) for z in L}
    if s==10: return a|(four-{card(chosen)})|all_five(chosen)
    rack = left|a|four
    d,r = divmod(s-11,4)
    for h in R[2:2+d]:
        rack -= {card(h)}
        rack |= all_five(h)
    if r: rack |= {card(q,R[2+d]) for q in L[:r]}
    return rack

if __name__=='__main__':
    for k in range(12):
        for c in map(lambda z:card(*z),combinations(strip,k)):
            if does_A(c): assert hweight(c)==0
            if len(does_A(c))==2: assert c==both and weight(c)==2
            if c in left: assert weight(c)==4 and hweight(c)==0
            if c==card('AW') or c==card('AK'): assert weight(c)==1
            if c in plain and len(c)==2: assert hweight(c)==1
            assert hweight(c)<=5
            if hweight(c)==5: assert c in four
    exact, transcript = [], []
    for s in range(9,28):
        rack = best(s)
        assert len(rack)==s
        choices = sorted(bound(s))
        x = max(choices)[0]
        opt = [t[1:] for t in choices if t[0]==x]
        exact.append({i for i,(t,n,r) in enumerate(bag) if r in rack})
        assert len(exact[-1])==x
        if s>=11: assert x==40+2*((5*(s-11))//4)
        print(f'{s}. At most {x}, {opt}')
        transcript.append(try_rack(rack,1,'first'))
    protected = (nine-{card('0A','AW')})|{card('0A'),card('AW')}
    assert len(protected)==10
    protect = {i for i,(t,n,r) in enumerate(bag) if r in protected}
    assert len(protect)==26 and exact[0]<protect<exact[2]
    assert max(total for total,x,y,t in bound(10) if y>=1)==26
    transcript.append(try_rack(protected,1,'first'))
    assert all(x==transcript[0] for x in transcript)
    assert all(a<b for a,b in zip(exact[2:],exact[3:]))
    for h in R[2:]:
        rack = best(10,h)
        assert not any(c in nine for c in rack if c in plain)
        assert len(rack&best(11)&plain)==2
        try_rack(rack,1,'home')
    print('Of the first twelve, kept at ten:',len(exact[0]&exact[1]))
    print('Of the next thirty, lost at eleven:',len(exact[1]-exact[2]))
