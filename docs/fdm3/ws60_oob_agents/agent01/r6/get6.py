"""round 6: build every member fresh, both tables, read only -> agent01/r6/preds/<src>.json.

python3 -B get5.py <src>     (one subprocess per src; module names clash across agents)

src:
  C12 C16 C41c C47 C56 B41   from their AUTHORS' code, through r3/get3.py build() (OUT redirected here)
  A10i52 A10T4 MYTL:<lines>  through r4/get4.py build() (agent10's own i52 / ex_rows; my own turn build from the rule text)
  A10TL:<lines>              agent10's own h10y.ex_rows(d, lines, rule='turn') filtered by h10x.beyond (dp 10), any line set
C1 and C52 are built in score5.py from my own code (agent01 h5 / r1/new.py), as in rounds 2-4.
"""
import contextlib
import io
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
OUT = ROOT + '/agent01/r6/preds'


def a10tl(src):
    lines = tuple(src.split(':', 1)[1].split(','))
    sys.path.insert(0, ROOT + '/agent10')
    sys.path.insert(1, ROOT)
    out = {}
    with contextlib.redirect_stdout(io.StringIO()):
        import h10 as H, h10x as X, h10y as Y
        sys.path.insert(0, ROOT + '/agent01/r4')
        import get4 as G
        for k in ('1min', '3min'):
            d = H.load(k)
            i, kk, r, v, l = Y.ex_rows(d, lines, rule='turn')
            m = X.beyond(d, i, kk)
            out[k] = G.norm(d, (i[m], kk[m]))
    return out


if __name__ == '__main__':
    src = sys.argv[1]
    os.chdir(ROOT + '/agent01/r6')
    if src.startswith('A10TL:'):
        out = a10tl(src)
        json.dump(out, open(os.path.join(OUT, src + '.json'), 'w'))
        print(src, {k: len(v) for k, v in out.items()})
    elif src.startswith('A10') or src.startswith('MYT'):
        sys.path.insert(0, ROOT + '/agent01/r4')
        import get4 as G
        G.OUT = OUT
        G.build(src)
    else:
        sys.path.insert(0, ROOT + '/agent01/r3')
        import get3 as G
        G.OUT = OUT
        G.build(src)
