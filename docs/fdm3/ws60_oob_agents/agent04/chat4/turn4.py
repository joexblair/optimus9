"""Chat round 4 (agent04): two checks on the turn-rule fence part (agent10 h10y.ex_rows(d, lines, rule='turn', dp) filtered
by h10x.beyond), run from agent10's own code. builtins.open refuses writes outside agent04/.
  dp:  build the part at dp 5, 7.5, 10, 12.5, 15, 20 on T3 (ws3r ws5r ws10r), T4 (ws3r ws10r ws15r ws30r) and
       T5 (all five lines) -> chat4/preds/T<n>dp<dp>.json
  cut: causality. The table is cut after row c (every per-row array sliced to rows <= c) at 20 rows c spread over the
       window; the part is rebuilt on the cut table. Bar (set before the run): the calls at rows <= c are the same as
       on the full table, at every cut, both tables, T5 (which holds T3's and T4's lines).
Run: python3 -B turn4.py dp ; python3 -B turn4.py cut"""
import builtins
import io
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
MINE = os.path.join(ROOT, 'agent04')
HERE = os.path.dirname(os.path.abspath(__file__))
_open = builtins.open


def guarded(f, mode='r', *a, **kw):
    if any(c in mode for c in 'wax+') and not os.path.abspath(str(f)).startswith(MINE + '/'):
        raise PermissionError('agent04 turn4: write refused outside agent04/: %s' % f)
    return _open(f, mode, *a, **kw)


builtins.open = guarded
os.chdir(HERE)
A = os.path.join(ROOT, 'agent10'); sys.path[:0] = [A, ROOT]
_o = sys.stdout; sys.stdout = io.StringIO()
import h10 as H, h10x as X, h10y as Y  # noqa: E402
sys.stdout = _o
SETS = {'T3': ('ws3r', 'ws5r', 'ws10r'), 'T4': ('ws3r', 'ws10r', 'ws15r', 'ws30r'),
        'T5': ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')}
DPS = (5.0, 7.5, 10.0, 12.5, 15.0, 20.0)


def load(k):
    _o = sys.stdout; sys.stdout = io.StringIO()
    try:
        return H.load(k)
    finally:
        sys.stdout = _o


def part(d, lines, dp):
    i, kk, r, v, l = Y.ex_rows(d, lines, rule='turn', dp=dp)
    m = X.beyond(d, i, kk)
    return sorted(set(zip(i[m].tolist(), kk[m].tolist())))


def nm(kk):
    return 'over77' if kk == H.OVER else 'under23'


def dp():
    for name, lines in SETS.items():
        for q in DPS:
            got = {}
            for k in ('1min', '3min'):
                d = load(k); ts = d['ts_utc']
                got[k] = [[str(ts[i]), nm(kk), None] for i, kk in part(d, lines, q)]
                i, kk, r, v, l = Y.ex_rows(d, lines, rule='turn', dp=q)
                got['b' + k] = [[str(ts[a]), nm(b), None] for a, b in zip(i.tolist(), kk.tolist())]
            json.dump(got, _open(os.path.join(HERE, 'preds', '%sdp%g.json' % (name, q)), 'w'))
            print(name, q, {k: len(v) for k, v in got.items()})


def cut():
    print('| table | cut row c (ts_utc) | calls at rows <= c, full table | same calls on the cut table | identical |')
    print('|---|---|---|---|---|')
    bad = 0
    for k in ('1min', '3min'):
        d = load(k); n = len(d['ws60r'])
        full = part(d, SETS['T5'], 10.0)
        w = np.flatnonzero(d['in_window'])
        for c in np.linspace(w[0] + 30, n - 2, 20).astype(int):
            dc = {}
            for key, val in d.items():
                if isinstance(val, np.ndarray) and val.shape[:1] == (n,):
                    dc[key] = val[:c + 1]
                elif isinstance(val, list) and len(val) == n:
                    dc[key] = val[:c + 1]
                else:
                    dc[key] = val
            got = part(dc, SETS['T5'], 10.0)
            ref = [p for p in full if p[0] <= c]
            ok = got == ref
            bad += not ok
            print('| %s | %d (%s) | %d | %d | %s |' % (k, c, d['ts_utc'][c], len(ref), len(got), 'yes' if ok else 'NO'))
    print('\ncuts that differ: %d of 40' % bad)


if __name__ == '__main__':
    {'dp': dp, 'cut': cut}[sys.argv[1]]()
