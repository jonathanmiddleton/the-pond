"""The missing Yes. Python 3.10+ alongside blue.py.
Two pointers, one following the printed circle and one going back.
A start pair identifies a walk. No assignment to left and right hands.
The line and switch for all the other blankets are Fold's, as in
What time did we meet? in the Repair Book, comment 8212360922.
No network. Run with assertions on.
"""
from collections import Counter, defaultdict
import blue

edge = [1, 2, 8, 4, 5, 10, 14, 20, 25, 24, 18, 22, 21, 16, 12, 6]
moon = {6, 7, 9, 10, 13, 16, 18, 25, 28, 29, 32, 33, 34, 36, 37, 39,
        42, 43, 44, 45, 46, 47, 48, 49, 50, 53, 55, 57, 59, 60, 62, 64}
moves = dict(zip(edge, edge[1:]+edge[:1]))
undo = {v:k for k,v in moves.items()}


def read(book):
    for i, b in enumerate(book, 1):
        for a in edge:
            walks = []
            for z in edge:
                x, y = a, z
                path = []
                raw = ''
                left = ''
                right = ''
                for _ in range(16):
                    path.append((x,y))
                    left += 'N' if x in b else 'Y'
                    right += 'N' if y in b else 'Y'
                    raw += left[-1] if left[-1] == right[-1] else '-'
                    x, y = moves[x], undo[y]
                assert (x, y) == (a, z)
                walks.append((i, raw, tuple(path), left, right))
            minimum = min(w[1].count('-') for w in walks)
            for w in walks:
                if w[1].count('-') == minimum:
                    yield w


def old(i, raw):
    types = 'YY YN NY NN -- Y- -Y N- -N'.split()
    menu = '?NYY-YYNN' if i in moon else '-YNNYNN--'
    out = menu[types.index(raw[14:])]
    if out != '?':
        return {raw[:14]+out}
    return {raw[:14] + ('N' if raw[a-1] == raw[b-1] else 'Y')
            for a, b in [(1,4), (12,13)]}


def appointments(w):
    return tuple((t,x) for t,(x,y) in enumerate(w[2],1) if x == y)


def say(w, spare=False):
    i, raw, steps, _, _ = w
    if i != 59:
        calls = old(i, raw)
        if spare and i == 60 and raw[:14] in ('YYYYYYNYYYYYYY','YYYYYYYNYYYYYY'):
            return {s[:13]+'-'+s[-1] for s in calls}
        return calls
    q = raw.index('N')
    prefix = list(raw[:14])
    if steps[q][0] != steps[q][1]:
        prefix[12] = '-'
    elif q >= 6 and not spare:
        prefix[13] = '-'
    upper = appointments(w)[0][1] <= 10
    v = ''.join(prefix)
    return {v + ('Y' if upper else 'N'), v+'-'}


def directory(ws, spare=False):
    d = defaultdict(set)
    altered = Counter()
    for w in ws:
        first = {s[:14] for s in say(w, spare)}
        assert len(first) == 1
        p = first.pop()
        if p != w[1][:14]:
            assert sum(a!=b for a,b in zip(p,w[1])) == 1
            altered[w[0]] += 1
        for s in say(w, spare):d[s].add(w)
    kept = 0
    for s, calls in d.items():
        assert len(s) == 15
        assert len({(w[0],w[1]) for w in calls}) == 1
        assert len({tuple(t for t,v in appointments(w)) for w in calls}) == 1
        if len(calls) == 1:continue
        assert len(calls) == 2 and all(w[0] == 59 for w in calls) and s[-1] == '-'
        a, b = calls
        assert a[3:] == b[3:]
        assert all(x+u == y+v == 26 for (x,y),(u,v) in zip(a[2],b[2]))
        # She can have one of two precise reports, or leave both open.
        yes, no = (d[s[:-1]+t] for t in 'YN')
        assert len(yes) == len(no) == 1 and yes | no == calls
        assert {appointments(w)[0][1] for w in yes} <= {2,10}
        assert {appointments(w)[0][1] for w in no} <= {16,24}
        kept += 1
    assert kept == 16
    assert altered == ({59:16,60:2} if spare else {59:20})
    print('Changes before Fifteen',dict(altered),'sounds',len(d),'pairs left open',kept)
    return d


def at_window(s):
    """She can use only what she's heard so far. Try for Fifty-nine,
    whoever it is. A question mark is a beat she didn't listen to.
    """
    heard = ''
    finger = 16
    visits = []
    for k, answer in enumerate(s,1):
        first = heard.find('N')+1
        spare = None
        if first:
            delay = k-first
            step = moves if delay in range(1,5) or delay in range(9,13) else undo
            finger = step[finger]
            if first in (5,6,7,8) and delay == 4 and heard == 'Y'*(first-1)+'NYYY':
                assert finger == 2
                spare = 24
        visits.append((finger,spare))
        heard += '?' if spare else answer
    assert heard.count('?') <= 1
    return heard, visits


def window(d):
    keep = {}
    past = defaultdict(set)
    with_one = set()
    all_meet = set()
    for s, calls in d.items():
        record, _ = at_window(s)
        assert record not in keep
        keep[record] = s
        past[record[:14]].update(calls)
        for w in calls:
            if w[0] != 59:continue
            for last in 'YN-':
                _, visit = at_window(s+last)
                seen = [(t,v) for t,v in appointments(w) if v in visit[t-1]]
                assert len(seen) == 1
                all_meet.add(w)
                t, v = seen[0]
                if v == visit[t-1][0]:with_one.add(w)
    assert len(keep) == 2441
    starts = [v for v in past.values() if any(w[0] == 59 for w in v)]
    assert len(starts) == 16
    for v in starts:
        assert len(v) == 2 and {w[0] for w in v} == {59}
        assert len({tuple(k for k,x in appointments(w)) for w in v}) == 1
        assert len({appointments(w)[0][1] for w in v}) == 2
    assert len(with_one) == 28 and len(all_meet) == 32
    print('One finger, sometimes two',len(with_one),len(all_meet))
    print('Put down at',dict(sorted(Counter(s.find('?')+1 for s in keep if '?' in s).items())))
    sample = 'YYYYNYYY?YYYNY-'
    for k in (9,12,13,14,15):
        full = [v for u,v in keep.items() if u[:k] == sample[:k]]
        ids = {w[0] for t in full for w in d[t]}
        print(k,'remaining children',sorted(ids),'missed',sorted({t[8] for t in full}))
    assert len(d[keep[sample]]) == 2
    print('The two appointments in the play')
    for w in sorted(d[keep[sample]]):print(w[2][0],appointments(w))
    for t in range(1,5):
        cluster = [w for w in all_meet if appointments(w)[0][0] == t]
        assert len(cluster) == 4
        # No distinction at all before the first appointment, two
        # branches before the second, each still needing two squares.
        assert len({s[:t-1] for w in cluster for s in say(w)}) == 1
        assert len({appointments(w)[0][1] for w in cluster}) == 4
        seen = defaultdict(set)
        for w in cluster:
            for z in say(w):
                seen[z[:t+7]].add(appointments(w)[1][1])
        assert len(seen) == 2 and all(len(v)==2 for v in seen.values())


def main():
    ws = list(read(blue.line()))
    known = Counter((i,raw) for i,raw,*_ in ws)
    assert len(ws) == 2224 and len(known) == 2200
    assert {i for (i,z),size in known.items() if size>1} == {59}
    assert Counter(known.values()) == {1:2192,4:8}
    fold = defaultdict(set)
    for i,v,*_ in ws:
        for s in old(i, v):fold[s].add((i,v))
    assert len(fold) == 2403 and all(len(v)==1 for v in fold.values())
    print('Walks, pairs of child and raw call, Fold sounds',len(ws),len(known),len(fold))
    # How many pairs have to move if each reserves all of Fifteen?
    initial = defaultdict(list)
    for w in ws:
        initial[w[1][:14]].append(w[0])
    common = Counter(tuple(sorted(ids)) for ids in initial.values() if 59 in ids)
    assert common == {(59,)*4:6, (59,)*4+(60,):2}
    window(directory(ws))
    assert len(directory(ws,True)) == 2441

if __name__ == '__main__':main()
