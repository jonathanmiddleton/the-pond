"""Read only the list of dishes. Maintain Kit's connected components
without knowing any intended block or release date. Check every new path.
"""
from itertools import islice,combinations
import math

def verify(pairs,r,kit_first,show=(28,40,100,1000,5000,20000)):
    who={}
    seen={}
    m={}
    prev=()
    count=0
    last=0
    for night,p in enumerate(pairs,1):
        assert len(p)==2 and p[0]<p[1] and p not in seen and not set(p)&set(prev),(night,prev,p)
        seen[p]=night;prev=p
        a,b=p
        for c in p:
            if c not in who:who[c]=c;m[c]=[c]
        kit=bool(night%2)==kit_first
        assert kit==(a%r!=b%r),(night,kit,p)
        u=who[a];v=who[b]
        if kit:
            if u!=v:
                for x in m[u]:
                    for y in m[v]:
                        if (x-y)%r:continue
                        k=min(x,y),max(x,y)
                        t=seen.get(k,night)
                        assert 2*t<night,('too soon',night,p,t,k)
                        count+=1
                if len(m[u])<len(m[v]):u,v=v,u
                for x in m[v]:who[x]=u
                m[u]+=m.pop(v)
        else:
            assert u!=v
        if night in show:
            while all((y,last)in seen for y in range(last)):last+=1
            print(night,len(who),'recipes',last,'initial recipes complete',len(m),'components',count,'same-kind pairs now joined')
    return len(who)

if __name__=='__main__':
    from three import suppers
    print('Three shelves')
    verify(islice(suppers(),1000000),3,False,show=[28,40,100,1000,5000,10000,100000,1000000])
