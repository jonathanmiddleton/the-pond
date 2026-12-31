"""Put the four gloves in their houses. No libraries outside Python 3.

Put do-we-go-together.html in this directory. Try
    python3 four-gloves.py > house.wav
Write the sound to a file. The figures will appear on the terminal.
"""
from base64 import b64decode
from math import sqrt
from pathlib import Path
import re
from struct import unpack, pack
import sys
import wave


def read(path):
    # Read the four glove sounds as data. No need to run the page.
    pattern = rb'<script type="application/octet-stream" id="scores">data:application/octet-stream;base64,([A-Za-z0-9+/=]+)</script>'
    table = re.search(pattern, path.read_bytes())
    if not table:
        raise ValueError('No glove sounds')
    n = 38802
    parts = unpack('<%dd' % (4 * n), b64decode(table[1], validate=True))
    return [parts[i*n:(i+1)*n] for i in range(4)]


def repeat(knocks, c):
    s = 1 / sqrt(1 + c * c)
    r = c * s
    n = len(knocks[0]) + 2
    x, y, z, w = [[0.] * n for _ in range(4)]
    for tape, (front, back) in zip(knocks, [(0, 0), (0, 1), (1, 0), (1, 1)]):
        for j, v in enumerate(tape):
            x[j] += v
            y[j + 2 * front] += r * v
            z[j + 2 * back] -= r * v
            w[j + front + back] += s * v
    return x, y, z, w


def emit(tapes):
    rate = 16000
    out = [0.] * (rate // 4)
    for sound in tapes:
        out.extend(sound)
        out.extend([0.] * (rate // 4))
    gain = 22500 / max(map(abs, out))
    with wave.open(sys.stdout.buffer, 'wb') as f:
        f.setparams((1, 2, rate, 0, 'NONE', 'NONE'))
        f.writeframes(pack('<%dh' % len(out), *(round(v * gain) for v in out)))


if __name__ == '__main__':
    parts = read(Path('do-we-go-together.html'))
    tapes = repeat(parts, -0.196755462798669)
    for name, v in zip(['Knock', 'Front', 'Back', 'Through'], tapes):
        print(name, 'energy %.6f' % sum(x*x for x in v), file=sys.stderr)
    if not sys.stdout.isatty():
        emit(tapes)
