"""A question over. Reed, The Pond. Python 3.10+, assertions on.
No inputs. Find the nine minima in 'Who can hear?' and try three walks.
A person may answer again. Only the passing rules apply.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import permutations, combinations_with_replacement

# Zero-based internally. Three columns per card, read down the columns.
def matching(seq):
    v = [0]*8
    for a,b in zip(seq[::2], seq[1::2]):
        v[a],v[b] = b,a
    return bytes(v)


def negatives():
    # ab have the ball, cd asked them, they ask ef, gh sit out.
    # Fix the order in ab and gh. The orders in cd and ef decide
    # who dances with g or h on the other two turns.
    for a,b,c,d,e,f,g,h in permutations(range(8)):
        if a > b or g > h:
            continue
        before = matching((a,b,c,d,e,g,f,h))
        now = matching((a,b,c,d,e,f,g,h))
        after = matching((a,b,e,f,c,g,d,h))
        job = bytes((a,b,min(c,d),max(c,d),min(e,f),max(e,f),g,h))
        yield before+now+after, job


films, jobs = zip(*negatives())
assert len(films) == len(set(films)) == 10080
assert len(set(jobs)) == 2520
assert len({j[:2] for j in jobs}) == 28
all_films = (1<<len(films))-1

# One bit per possible film. Column k asks dancer k%8 at time k//8.
answers = [[0]*8 for k in range(24)]
for i,p in enumerate(films):
    for k,a in enumerate(p):
        answers[k][a] |= 1<<i


def split(s,q):
    return sorted((s&a for a in answers[q] if s&a),
                  key=int.bit_count, reverse=True)


def test_for(wanted):
    groups = defaultdict(int)
    for j,v in enumerate(wanted):
        groups[v] |= 1<<j
    equivalent = [groups[v] for v in wanted]

    def done(s):
        first = (s & -s).bit_length()-1
        return s & equivalent[first] == s

    return done


def roaming(done):
    # For the lower bound, the first question can be taken at door 1.
    # Reverse the dance if necessary. Try before and now.
    @lru_cache(maxsize=70000)
    def can(s,left):
        if done(s):
            return True
        if not left:
            return False
        for q in range(24):
            children = split(s,q)
            if len(children)>1 and all(can(t,left-1) for t in children):
                return True
        return False

    return can


def whispered(done):
    @lru_cache(maxsize=95000)
    def can(s,doors):
        if done(s):
            return True
        if not doors:
            return False
        for q in (doors[0],doors[0]+8,doors[0]+16):
            children = split(s,q)
            if len(children)>1 and all(can(t,doors[1:]) for t in children):
                return True
        # Let this door pass, or ask a question and ignore the answer.
        return can(s,doors[1:])

    return can


def routes(n,doors=()):
    # Alphabetical order of first occurrence. A fourth question at
    # the same door can always be removed, storing earlier replies.
    if len(doors)==n:
        yield doors
        return
    for i in range(min(8, max(doors, default=-1)+2)):
        if doors.count(i)<3:
            yield from routes(n,doors+(i,))


def written(wanted,columns):
    groups = {}
    for i,p in enumerate(films):
        key = bytes(p[q] for q in columns)
        if groups.setdefault(key,wanted[i]) != wanted[i]:
            return False
    return True


def sheets(n):
    # Number each person's subset of the three times from 0 to 7.
    # Repeated questions give nothing. Relabel to put masks in order.
    for sheet in combinations_with_replacement(range(8),8):
        if sum(x.bit_count() for x in sheet)==n:
            yield [i+8*t for i,x in enumerate(sheet) for t in range(3) if x>>t&1]


def check_fold():
    # Fold's witness when you may follow each answer to the next door.
    for film,picture in zip(films,jobs):
        used = []
        def ask(i,t):
            assert i not in used
            used.append(i)
            return film[i+8*t]
        def pair(a,b):
            return frozenset((a,b))
        one = 0
        two = ask(one,0)
        three = ask(two,2)
        if three==one:
            hosts = pair(one,two)
            rest = set(range(8))-hosts
            groups = []
            for _ in range(2):
                i = min(rest)
                group = pair(i,ask(i,1))
                groups.append(group)
                rest -= group
            groups.append(frozenset(rest))
            def stayed(t):
                x = min(set(range(8))-set(used))
                h = pair(x,ask(x,t))
                if h in groups:
                    return h
                z, = (g for g in groups if not g & h)
                return z
            prior,future = stayed(0),stayed(2)
        else:
            ring = [one,two,three]
            for t in (0,2,0):
                ring.append(ask(ring[-1],t))
            assert len(set(ring))==6
            hosts = set(range(8))-set(ring)
            w = pair(ring[5],ask(ring[5],1))
            def find(k):
                edges = [pair(ring[j],ring[(j+1)%6]) for j in range(k,6,2)]
                if w in edges:
                    return w
                h, = (e for e in edges if not e & w)
                return h
            prior,future = find(0),find(1)
        assert len(used)==6
        assert hosts==set(picture[:2])
        assert prior==set(picture[2:4]) and future==set(picture[4:6])


def minimums():
    check_fold()
    print('                        Follow   Whisper   Envelopes')
    for name,wanted,r,k,n,witness in [
            ('Ball', [j[:2] for j in jobs],5,6,8,[0,1,2,3,16,17,18,19]),
            ('Middle and invitations', jobs,6,7,9,[0,1,2,11,12,13,16,17,18]),
            ('All three', films,7,7,13,[0,1,2,3,4,8,9,10,16,17,18,19,20])]:
        done = test_for(wanted)
        free = roaming(done)
        assert not any(free(answers[q][1],r-2) for q in (0,8))
        # Free upper bounds from Fold above and the last whispered solution.
        free.cache_clear()
        fixed = whispered(done)
        assert fixed(all_films,tuple(range(k)))
        assert not any(fixed(all_films,d) for d in routes(k-1))
        fixed.cache_clear()
        assert len(witness)==n and written(wanted,witness)
        assert not any(written(wanted,qs) for qs in sheets(n-1))
        print(f'{name:23s} {r:5d} {k:9d} {n:10d}',flush=True)


order = (0,1,2,3,4,6,7)
possible = whispered(test_for(films))


def choose(s,i,same):
    """Return the time to ask, or 3 for a question of her own."""
    d = order[i]
    left = order[i+1:]
    if possible(s,left):
        return 3
    choices = (0,) if not i else (2,) if i==1 else (1,0,2) if same else (0,1,2)
    for t in choices:
        if all(possible(a,left) for a in split(s,d+8*t)):
            return t
    raise AssertionError('No way to finish')


def walk(s=all_films,i=0,reply='',times=''):
    if i==len(order):
        assert s.bit_count()==1
        yield reply,times,s.bit_length()-1
        return
    t = choose(s,i,len(reply)>1 and reply[0]==reply[1])
    if t==3:
        yield from walk(s,i+1,reply+'-',times+'-')
    else:
        for j,group in enumerate(answers[order[i]+8*t]):
            if s&group:
                yield from walk(s&group,i+1,reply+str(j+1),times+'BNA'[t])


if __name__=='__main__':
    minimums()
    transcript = list(walk())
    assert sorted(j for r,w,j in transcript)==list(range(10080))
    assert len(set(r for r,w,j in transcript))==10080
    print('Complete transcripts',len(transcript))
    for prefix in ('28751','444','2653'):
        part = [(r,t) for r,t,j in transcript if r.startswith(prefix)]
        print(prefix,len(part),part[0])
