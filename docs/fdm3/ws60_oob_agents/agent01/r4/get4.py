"""round 4: build the turn-rule fence parts of C78 / C79 two ways, both tables, read only.

python3 -B get4.py <src>   -> writes agent01/r4/preds/<src>.json = {'1min': [[ts_utc, kind], ...], '3min': [...]}

src:
  A10i52   agent10's own i52.gen (turn rule, dp 10, on ws3r ws5r ws10r, kept while ws60r is beyond 23 / 77)  -> C78's added part
  A10T4    agent10's own h10y.ex_rows(d, ('ws3r','ws10r','ws15r','ws30r'), rule='turn') filtered by h10x.beyond -> C79's added part
  MYT3     my own build of the turn rule from its rule text, on ws3r ws5r ws10r, from data.py D.load (no agent10 code, no cache)
  MYT4     the same, on ws3r ws10r ws15r ws30r
  MYT3dp<x>, MYT4dp<x>   my build at another dp (points off the running extremum)
  MYTL:<lines>[dp<x>]    my build on any line set, e.g. MYTL:ws3r,ws15r,ws30r or MYTL:ws3rdp7.5

The turn rule, as stated in C78 / C79: a stretch below 50 runs from a cross under 50 (row a: x[a-1] >= 50 > x[a]) to the
next cross over 50 (row b: x[b-1] <= 50 < x[b]). Its trough is KNOWN at the first row t >= a where x[t] is dp points or
more above the running min of x[a..t], or at b if that comes first. The value is the min of x over [t - 2 h, t], rows
after the previous extremum's row. A peak mirrors it. A trough known while ws60r[t] < 23 calls over77; a peak known
while ws60r[t] > 77 calls under23. Every read at row t uses rows <= t (asserted below).
"""
import contextlib
import io
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
OUT = ROOT + '/agent01/r4/preds'


def norm(d, P):
    if isinstance(P, tuple) and len(P) == 2 and hasattr(P[0], 'dtype'):
        P = list(zip(P[0].tolist(), P[1].tolist()))
    kk = lambda k: {1: 'over77', -1: 'under23'}[int(k)] if not isinstance(k, str) else k
    return sorted({(str(d['ts_utc'][int(p[0])]), kk(p[1])) for p in P})


def my_turn(d, lines, dp=10.0, allx=False):
    """my own build of the turn rule + the fence read. Returns [(known row, 'over77' | 'under23')].
    allx=True returns every turn-rule extremum with no fence read (the base)."""
    lb = {'1min': 120, '3min': 40}[d['_k']]                 # 2 h lookback in rows
    w = d['ws60r']
    out = []
    for ln in lines:
        x = d[ln]
        n = len(x)
        cr = []
        for i in range(1, n):
            if x[i - 1] >= 50 > x[i]:
                cr.append((i, -1))
            elif x[i - 1] <= 50 < x[i]:
                cr.append((i, 1))
        prev_row = 0
        for j, (a, s) in enumerate(cr):
            b = cr[j + 1][0] if j + 1 < len(cr) else n
            t = None
            run = x[a]
            for u in range(a, b):                            # walk forward: IF this row is dp off THEN known
                run = min(run, x[u]) if s == -1 else max(run, x[u])
                if (s == -1 and x[u] - run >= dp) or (s == 1 and run - x[u] >= dp):
                    t = u
                    break
            if t is None:
                if b >= n:
                    continue
                t = b
            lo = max(t - lb, prev_row + 1, 0)
            seg = x[lo:t + 1]
            r = lo + int(np.argmin(seg) if s == -1 else np.argmax(seg))
            assert lo <= r <= t
            prev_row = r
            if allx:
                out.append((t, 'over77' if s == -1 else 'under23'))
            elif s == -1 and w[t] < 23:
                out.append((t, 'over77'))
            elif s == 1 and w[t] > 77:
                out.append((t, 'under23'))
    return out


def build(src):
    out = {}
    q = io.StringIO()
    with contextlib.redirect_stdout(q):
        if src in ('A10i52', 'A10T4'):
            sys.path.insert(0, ROOT + '/agent10')
            sys.path.insert(1, ROOT)
            import h10 as H, h10x as X, h10y as Y, i52
            for k in ('1min', '3min'):
                d = H.load(k)
                if src == 'A10i52':
                    P = i52.gen(d)
                else:
                    i, kk, r, v, l = Y.ex_rows(d, ('ws3r', 'ws10r', 'ws15r', 'ws30r'), rule='turn')
                    m = X.beyond(d, i, kk)
                    P = (i[m], kk[m])
                out[k] = norm(d, P)
        elif src.startswith('MYT'):
            sys.path.insert(0, ROOT)
            import data as D
            if src.startswith('MYTL:'):                      # MYTL:<line,line,...>[dp<x>]
                body = src[5:].split('dp')
                lines = tuple(body[0].split(','))
                dp = float(body[1]) if len(body) > 1 else 10.0
            else:
                lines = ('ws3r', 'ws5r', 'ws10r') if src.startswith('MYT3') else ('ws3r', 'ws10r', 'ws15r', 'ws30r')
                dp = float(src.split('dp')[1]) if 'dp' in src else 10.0
            for k in ('1min', '3min'):
                d = D.load(k)
                d['_k'] = k
                out[k] = norm(d, my_turn(d, lines, dp))
        else:
            raise SystemExit('unknown src ' + src)
    json.dump(out, open(os.path.join(OUT, src + '.json'), 'w'))
    print(src, {k: len(v) for k, v in out.items()})


if __name__ == '__main__':
    os.chdir(ROOT + '/agent01/r4')
    build(sys.argv[1])
