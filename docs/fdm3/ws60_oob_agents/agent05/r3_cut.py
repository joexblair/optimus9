"""round 3 (agent05): cut test of agent10's turn-rule fence part (i52.gen, and the same rule on ws3r ws10r ws15r
ws30r). The table is cut at 12 rows c per table; the calls the cut table gives at rows <= c must equal the full table's
calls at rows <= c. Run in my scratch copy (A05_TREE).  python3 -B r3_cut.py
"""
import io
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
TREE = os.environ['A05_TREE']
os.chdir(os.path.join(TREE, 'agent10'))
sys.path[:] = [x for x in sys.path if 'agent05' not in x]
sys.path.insert(0, os.path.join(TREE, 'agent10')); sys.path.insert(1, TREE)
_o = sys.stdout; sys.stdout = io.StringIO()
import h10  # noqa: E402
import h10x as X  # noqa: E402
import h10y as Y  # noqa: E402
import i52  # noqa: E402
sys.stdout = _o


def cut(d, c):
    n = len(d['ts_utc']); out = {}
    for k, v in d.items():
        out[k] = v[:c + 1] if hasattr(v, '__len__') and not isinstance(v, str) and len(v) == n else v
    if 'n' in out:
        out['n'] = c + 1
    return out


def g4(d):
    i, k, r, v, l = Y.ex_rows(d, ('ws3r', 'ws10r', 'ws15r', 'ws30r'), rule='turn')
    m = X.beyond(d, i, k)
    return i[m], k[m]


print('| builder | table | cuts | cuts with a changed call at rows <= c |')
print('|---|---|---|---|')
for name, f in (('i52.gen (ws3r ws5r ws10r)', i52.gen), ('turn rule on ws3r ws10r ws15r ws30r', g4)):
    for w in ('1min', '3min'):
        d = h10.load(w)
        i, k = f(d); full = set(zip(i.tolist(), k.tolist()))
        n = len(d['ts_utc']); bad = 0; cs = np.linspace(n * 0.1, n - 2, 12).astype(int)
        for c in cs:
            ic, kc = f(cut(d, int(c)))
            a = set((a_, b_) for a_, b_ in zip(ic.tolist(), kc.tolist()))
            b = set(p for p in full if p[0] <= c)
            bad += a != b
        print('| %s | %s | %d | %d |' % (name, w, len(cs), bad))
