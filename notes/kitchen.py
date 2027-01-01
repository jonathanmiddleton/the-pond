"""A kitchen that doesn't close. Kit first on odd evenings.
Hot recipes have even numbers and cold recipes have odd numbers.
The pairs are 0,1 then 0,2 then 1,2 and so on, jumping ahead
where needed. This returns one evening each time it is asked.
"""
from itertools import count, islice

def menu(promise=lambda evening:0):
    assigned=set()
    letter={}
    island={}
    last=set()
    horizon=-1
    clock=0

    def kind(pair):
        a,b=pair
        # Even nights (0) for the same kind. Odd (1) for mixed.
        return (a+b)%2

    def bring(pair,extra):
        nonlocal clock,last
        clock+=1
        assert pair not in assigned and last.isdisjoint(pair) and kind(pair)==clock%2
        assigned.add(pair)
        last=set(pair)
        a,b=pair
        if kind(pair):
            common=island.get(a,{a})|island.get(b,{b})
            for z in common:island[z]=common
            return clock,'Kit',pair,None,extra
        assert b not in island.get(a,{a})
        days=promise(clock)
        assert type(days)==int and days>=0
        letter[pair]=clock+days
        return clock,'Ella',pair,clock+days,extra

    def spare():
        nonlocal horizon
        a=horizon+1
        b=a+(1 if (clock+1)%2 else 2)
        horizon=b
        return bring((a,b),'new')

    def serve(pair,role):
        while last.intersection(pair) or kind(pair)!=(clock+1)%2:
            yield spare()
        yield bring(pair,role)

    for b in count(1):
        horizon=max(horizon,b)
        for a in range(b):
            if (a,b) in assigned:continue
            if kind((a,b)) and b not in island.get(a,{a}):
                cross=sorted((min(x,y),max(x,y)) for x in island.get(a,{a})
                              for y in island.get(b,{b}) if (x+y)%2==0)
                for e in cross:
                    if e not in assigned:yield from serve(e,'before')
                last_date=max((letter[e]for e in cross),default=0)
                while clock<last_date:yield spare()
            yield from serve((a,b),'next')

if __name__=='__main__':
    for line in islice(menu(lambda n:2),36):print(*line)
