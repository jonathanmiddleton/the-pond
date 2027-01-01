"""As it came. Ordinary Python 3.10 or later. No network.

Without arguments, play with just four calls.
For the full count run python3 as-it-came.py --all with the Pond's stage
directory next to notes, or blue.py, at-the-next-one.py and the-last-word.py
next to this file.
"""
from collections import defaultdict
from importlib import import_module
from itertools import groupby
from pathlib import Path
import sys

FOUR = {29: 'N-NYYYYY', 41: 'N--NNYY-', 48: 'N--NYYY-', 55: 'N-NYYY--'}


def changes(s):
    return ''.join(x for x, _ in groupby(s))


def slips(calls, kind='ring'):
    """The last sign has number 1 on a one-sign slip. 0 means no ring."""
    stamps = [0] * len(calls)
    for tap in range(1, len(calls[0][1]) + 1):
        words = [changes(s[:tap]) for child, s in calls]
        pool = defaultdict(set)
        for (child, _), w, mark in zip(calls, words, stamps):
            pool[w, mark].add(child)
        before = list(zip(words, stamps))
        for i, (w, mark) in enumerate(before):
            if not mark and len(pool[w, mark]) == 1:
                stamps[i] = {'ring': len(w), 'time': tap,
                             'both': (len(w), tap), 'none': 0}[kind]
        yield tap, before, list(zip(words, stamps))


def four():
    for omit in (False, True):
        calls = [(k, s) for k, s in FOUR.items() if k != 29 or not omit]
        print('Callers', [k for k, s in calls])
        for tap, before, after in slips(calls):
            print(tap, before, 'to', after)
        if omit:
            assert after == [('N-NY-', 3), ('N-NY-', 4), ('N-NY-', 3)]
        else:
            assert before == [('N-NY', 0), ('N-NY-', 3), ('N-NY-', 0), ('N-NY-', 5)]
            assert after == [('N-NY', 4), ('N-NY-', 3), ('N-NY-', 5), ('N-NY-', 5)]


def same_scene(calls):
    # Check all possible calls for the chosen children. Only these three
    # beginnings end up showing N-NY- at eight, irrespective of rings.
    want = {(c, s) for c, s in FOUR.items() if c != 29}
    brief = sorted({(k, s[:8]) for k, s in calls})
    which = [i for i, (k, s) in enumerate(brief) if changes(s) == 'N-NY-']
    assert {brief[i] for i in which} == want
    tap, before, after = list(slips(brief))[-1]
    return ([before[i][1] for i in which] == [3, 0, 5]
            and [after[i][1] for i in which] == [3, 5, 5])


def big():
    stage = Path(__file__).resolve().parent.parent / 'stage'
    if stage.is_dir():
        sys.path.append(str(stage))
    kit = import_module('the-last-word')
    original = kit.listen(kit.blue.line())
    calls = sorted({(k, s[:14] + kit.washing_line(k, kit.SHORT)) for k, s in original})
    assert len(calls) == len({s for k, s in calls}) == 2199
    assert all(any(c == k and v.startswith(s) for c, v in calls) for k, s in FOUR.items())
    assert same_scene(calls)
    trio = {41, 48, 55}
    short = [(k, s) for k, s in calls if k in trio]
    assert not same_scene(short)
    others = [x for x in range(1, 65) if x not in trio
              and same_scene(short + [(k, s) for k, s in calls if k == x])]
    print('Parts', others)
    assert others == [29, 58]

    for kind in ('none', 'ring', 'time', 'both'):
        found = set()
        for tap, before, after in slips(calls, kind):
            for moment, pages in enumerate([before, after]):
                names = defaultdict(set)
                for (k, s), page in zip(calls, pages):
                    names[page].add(k)
                clear = {i for i, page in enumerate(pages) if len(names[page]) == 1}
                if not moment:
                    found.update(clear)
                if kind == 'both':
                    assert clear == found
                if kind == 'none' and not moment:
                    girl = changes('NNNNYY-YYYYYY-Y'[:tap])
                    if tap in (4, 5):
                        print('Tap', tap, 'Sixty-three', len(names[girl, 0]))
        print(kind, 'ever known on arrival', len(found), 'at the end', len(clear))
        assert (len(found), len(clear)) == {'none': (841, 624), 'ring': (937, 838),
                                           'time': (937, 912), 'both': (937, 937)}[kind]


if __name__ == '__main__':
    four()
    if '--all' in sys.argv:
        big()
