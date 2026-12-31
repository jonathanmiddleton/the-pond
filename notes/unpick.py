"""Read just the four sets of integer positions from now-and-then.html.
Run from a folder with that page. Does not run the page's scripts.
Writes blue.bow, red.bow, both.bow and free.bow into an empty directory.
"""
import base64
from pathlib import Path
from struct import Struct
import sys
import zlib

ROW=Struct('<1678i')
DELTA=Struct('<1678h')

def rest(page,name):
    prefix='<script type="application/octet-stream" id="trip-'+name+'">data:application/octet-stream;base64,'
    if page.count(prefix)!=1:raise ValueError('Take missing or repeated')
    entry=page.split(prefix,1)[1].split('</script>',1)[0]
    compressed=base64.b64decode(entry,validate=True)
    reader=zlib.decompressobj()
    src=reader.decompress(compressed,4_000_000)
    if not reader.eof or reader.unused_data:raise ValueError('Unexpected length')
    if len(src)<ROW.size or (len(src)-ROW.size)%DELTA.size:raise ValueError('Broken row')
    row=ROW.unpack_from(src)
    yield row
    for delta in DELTA.iter_unpack(src[ROW.size:]):
        row=tuple(x+y for x,y in zip(row,delta))
        yield row

def lengths(a):
    v=sum((a[i]-a[-4+i])**2 for i in (1,2,3))
    return v**.5/4000

def inspect(page,out):
    performances={}
    first=None
    for name in ['blue','red','both','free']:
        rows=list(rest(page,name))
        if first is None:first=rows[0]
        if rows[0]!=first:raise ValueError('Different bows')
        performances[name]=rows
        with (out/(name+'.bow')).open('xb') as f:
            for row in rows:f.write(ROW.pack(*row))
        print(name,len(rows),'frames')
    held=performances['blue']
    loose=performances['free']
    if [r[0] for r in held]!=[r[0] for r in loose]:raise ValueError('Different clocks')
    high=(-1,-1,-1)
    for a,b in zip(held,loose):
        if a[0]>3000:break
        for n in range(559):
            j=1+3*n
            high=max(high,(sum((a[j+d]-b[j+d])**2 for d in range(3)),a[0],n))
    if 3000 not in {r[0] for r in held}:raise ValueError('Half pull not sampled')
    print('Largest squared distance in ticks, through half the pull',high)
    for k in (5460,5750):
        for name,data in [('blue',held),('free',loose)]:
            j=next(i for i,r in enumerate(data) if r[0]>=k)
            x,y=data[j-1],data[j]
            denom=y[0]-x[0]
            values=[(y[0]-k)*a+(k-x[0])*b for a,b in zip(x,y)]
            backwards=[i for i in range(558) if values[1+3*i]>values[4+3*i]]
            print(name,k,'span',round(lengths(values)/denom,6),'backwards',backwards)
if __name__=='__main__':
    page=Path("now-and-then.html").read_text(encoding="utf-8")
    folder=Path(sys.argv[1] if len(sys.argv)>1 else "four-drawings")
    folder.mkdir()
    inspect(page,folder)
