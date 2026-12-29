"""The other spoon. Python 3.9 or later. Use an ordinary full checkout of
The Pond. Run python3 stage/the-other-spoon.py from it, or supply the path
to the checkout as the only argument. No network or extra packages needed.

Walk the links in the first ninety editions, then look at the ink in the
two moving windows. Read local Git objects. Run no code from the objects.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import cos, sin, hypot, radians, degrees
from pathlib import Path
from urllib.parse import unquote
import base64, json, posixpath as pp, re, subprocess, sys

end = '9c0f3f164ce91a9c596718be15619701577ba896'
base = 'https://github.com/jonathanmiddleton/the-pond/'
live = base + 'raw/refs/heads/main/'
index = 'README.md'
pond = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(['git',*args],cwd=pond).decode()


commits=git('rev-list','--reverse',end).splitlines()
assert len(commits)==90
labels={c:i for i,c in enumerate(commits,1)}


def tree(c):
    paths={}
    for line in git('ls-tree','-r',c).splitlines():
        item,path=line.split('\t')
        mode,t,oid=item.split()
        assert t=='blob' and mode.startswith('100')
        paths[path]=oid
    return paths


trees={i:tree(c) for c,i in labels.items()}


def refs(text):
    # Just the syntax on these pages. Includes illustrations and Markdown images.
    # I also compared with a Markdown reader on the 214 distinct texts.
    return re.findall(r'(?:\]\(|<img +src=")([^"\)\s]+)',text)


@lru_cache(None)
def page(oid):
    return git('cat-file','blob',oid)


@lru_cache(None)
def directions(path,oid):
    out=[]
    for address in refs(page(oid)):
        link=unquote(address).split('#')[0]
        if not link:continue
        if link.startswith(live):
            out.append((1,link[len(live):]))
        elif link.startswith(('http:','https:','mailto:')):
            assert not link.startswith(base),(path,link)
        else:
            assert not link.startswith(('/','?')) and ':' not in link
            out.append((0,pp.normpath(pp.join(pp.dirname(path),link))))
    return tuple(out)


def visit(p):
    seen=set()
    links=[]
    pending=[index]
    while pending:
        path=pending.pop()
        if path in seen:continue
        seen.add(path)
        if not path.endswith('.md'):continue
        for rail,q in directions(path,trees[p][path]):
            if q not in trees[p]:raise ValueError((p,path,q))
            if rail:assert not q.endswith('.md')
            elif q not in seen:pending.append(q)
            links.append((path,rail,q))
    return seen,links

def copy(paths, p):
    return {f: trees[p][f] for f in paths}


def book(left, right):
    # Discard the routes used and the numbers of the editions.
    assert all(left[f]==right[f] for f in left.keys() & right.keys())
    return tuple(sorted((left | right).items()))


def shelf():
    paths, front, turns, repeats = [defaultdict(list) for _ in range(4)]
    own, last, one, several = [defaultdict(list) for _ in range(4)]
    both, texts = set(), set()
    for p,files in trees.items():
        frozen, edges = visit(p)
        moving = sorted({q for path,rail,q in edges if rail})
        assert frozen | set(moving) == set(files)
        both.update(frozen.intersection(moving))
        texts.update(files[q] for q in frozen if q.endswith('.md'))
        front[files[index]].append(p)
        paths[tuple(sorted(files))].append(p)
        directions = [(path,q) for path,rail,q in edges]
        turns[tuple(sorted(set(directions)))].append(p)
        repeats[tuple(sorted(directions))].append(p)
        printed = copy(frozen,p)
        for k in range(p,91):
            key = book(printed,copy(moving,k))
            if p==k: own[key].append(p)
            if k==90: last[key].append(p)
            one[key].append((p,k))
        # Make the choices independently, once per moving address.
        choices = [sorted({trees[k][f] for k in range(p,91)}) for f in moving]
        for column in product(*choices):
            key = book(printed,dict(zip(moving,column)))
            several[key].append(p)
    assert (len(trees[90]),len(both),len(texts)) == (422,12,214)
    for ledger, expected in [(front,88),(paths,88),(turns,88),(repeats,89),(own,90),(last,89)]:
        ties = [pages for pages in ledger.values() if len(pages)>1]
        assert (len(ledger),ties)==(expected,[[21,22],[45,46]][:90-expected])
    assert sum(map(len,one.values()))==4095
    assert own.keys() <= one.keys() <= several.keys()
    extra = [v for k,v in one.items() if k not in own]
    split = [v for k,v in several.items() if k not in one]
    assert len(one)==93 and len(several)==97
    assert extra == [[(x,k) for k in range(first,91)] for x,first in [(12,14),(13,14),(45,46)]]
    assert split == [[12],[12],[13],[13]]
    for k in several.keys()-one.keys():
        files=dict(k)
        ed, = (p for p in (12,13) if files[index]==trees[p][index])
        which = []
        for suffix in ('mp4','html'):
            f='stage/a-ticket-to-stay.'+suffix
            which.append([j for j in (12,14) if files[f]==trees[j][f]])
        assert sorted(which)==[[12],[14]]
    print('Fronts, sets of names, routes, routes counting repeats')
    print(*(len(x) for x in (front,paths,turns,repeats)))
    print('As printed, under 90, one date for downloads, several dates')
    print(*(len(x) for x in (own,last,one,several)))
    print('Unprinted, one date',[(v[0],v[-1]) for v in extra])
    print('Need a change mid-visit, starting from',split)

def windows():
    originals = []
    for p, sign, turn in [(12,1,'theta'),(14,-1,'(-theta)')]:
        html = page(trees[p]['stage/a-ticket-to-stay.html'])
        assert "by('pend').setAttribute('transform','rotate('+" + turn + "+')')" in html
        motion = json.loads(re.search(r'const data=(.+)',html)[1])['motion']
        assert len(motion)==1201
        originals.append(motion)
        svg = base64.b64decode(re.findall(r'data:image/svg\+xml;base64,([^"]+)',html)[-1]).decode()
        for bit in ('translate(540 0) ', 'translate(0 353) rotate(8)', 'M-8 -4 8 -4 0 4Z',
                    'translate(367 57)', 'x="-59" y="178" width="118" height="152" rx="9"'):
            assert bit in svg
        assert svg.count('stroke-width="3" stroke-linecap="round" stroke-linejoin="round" d="M12 -17Q21 -8 33 -19')==2
        angle = float(re.search(r'id="pend" transform="rotate\(([^)]+)',svg)[1])
        assert abs(angle - sign*degrees(motion[440][1]))<1e-10
        assert abs(-302.4*sin(radians(angle))-sign*56.02247)<.00001
    assert originals[0]==originals[1]
    return originals[0]


def ink(motion):
    # World coordinates from the pin, y down. The positive sign is
    # the first edition, negative is the correction, zero the first ride.
    c,s = cos(radians(8)),sin(radians(8))
    def dx(k):
        return 173 - 1038*motion[k][0]/motion[-1][0]
    def point(k,x,y):
        return dx(k)+c*x-s*y, 296+s*x+c*y
    def paper(k,x,y,e):
        u,v = point(k,x,y)
        a = e*motion[k][1]
        return u*cos(a)+v*sin(a), v*cos(a)-u*sin(a)
    def margin(k,x,y,e):
        u,v = paper(k,x,y,e)
        return min(59-abs(u),v-187,321-v)

    # The tip is in a straight-sided part of the ticket whenever
    # it can be on the ticket at all. Check that before counting it.
    for k,e in product(range(0,1201,4),(-1,0,1)):
        u,v = paper(k,0,4,e)
        assert abs(u)>59 or 187<v<321
    frames = [k for k in range(0,1201,4) if all(margin(k,0,4,e)>0 for e in (-1,0,1))]
    assert frames==[432,436]
    print('Both papers cover the tip on the 50-frame clock', [k/200 for k in frames])
    # Round caps. The ink stays within 1.5 of the triangle
    # spanned by the two ends and the control point of the curve.
    lid = [(12,-17),(21,-8),(33,-19)]
    clear = [min(-e*paper(436,-e*x,y,e)[0]-60.5 for x,y in lid) for e in (1,-1)]
    assert min(clear)>2.78 and min(margin(436,0,4,e) for e in (1,-1))>.18
    assert margin(432,-12,-17,1)>1 and margin(432,-12,-17,-1)>1
    assert margin(440,12,-17,-1)>1 and margin(440,12,-17,1)>1
    print('At 2.18, left and right eyelid clearances', *clear)
    print('At 2.18, nose point under first paper', margin(436,0,4,1))

    # Two invented cats. Every corner, at each knot. Include Trip I.
    corners = list(product([10,35],[-27,-9]))
    box = min(margin(k,e*x,y,a)
              for k,(x,y),e in product(range(428,443),corners,(-1,1))
              for a in (0,e))
    radius = max(hypot(*point(k,e*x,y))
                 for k,(x,y),e in product(range(428,443),corners,(-1,1)))
    slide = max(abs(dx(k+1)-dx(k))*200 for k in range(428,442))
    swing = max(abs(motion[k+1][1]-motion[k][1])*200 for k in range(428,442))
    loss = (slide+radius*swing)/400
    assert box>4.38 and radius<296 and slide<324 and swing<.033 and loss<.84
    print('Wink, least knot margin and allowance to nearest knot',box,loss)

    # Exchange the two invented cats, keeping the tickets put.
    # The outline of each open eye fits within the convex hull
    # of these points padded by 1.15. Bound each ellipse by a disk.
    outline = [(12,-17),(20,-34),(33,-19),(22,-3),(20,-33)]
    iris = [(22.5,-18,8.6),(21,-18,6.7),(21,-18,6.4),(24,-21.7,1.95)]
    for e in (1,-1):
        for x,y,r in iris + [(x,y,1.15) for x,y in outline]:
            assert -e*paper(436,-e*x,y,e)[0]-59-r>3
            assert -e*point(436,-e*x,y)[0]>r
    print('Both open eyes fit in the two outside halves after the exchange.')

    # One invented cat. Any light on the vertical between the given
    # heights, within a disk of radius 3.5 around its centre.
    angle = max(abs(row[1]) for row in motion)
    assert angle<.187
    assert 294*sin(angle)+3.5<59 and 224*cos(angle)-3.5>187 and 294+3.5<321
    # The centre is on the triangular nose at 2.18.
    x,y = -c*dx(436)-2*s, s*dx(436)-2*c
    assert -4<y<4-abs(x)
    print('Glint, centre at 2.18 in cat coordinates',x,y)


if __name__=='__main__':
    shelf()
    ink(windows())
