"""round 3 (agent05): C65's calls from agent01's own r2/new2.py NEW['NEW1'], run in my scratch copy (A05_TREE).

python3 -B r3_c65.py  -> prints '@@JSON@@' + {'1min': {'ts0', 'n', 'P'}, '3min': {...}} (the r2_build.py format)
agent01's r2/get2.py C41c and get2.py B41 must have been run in the copy first (they write the copy's agent01/r2/preds).
"""
import contextlib
import io
import json
import os
import sys

sys.dont_write_bytecode = True
TREE = os.environ['A05_TREE']
A1 = os.path.join(TREE, 'agent01')
os.chdir(os.path.join(A1, 'r2'))
with contextlib.redirect_stdout(io.StringIO()):
    sys.argv = ['new2.py']
    sys.path[:] = [x for x in sys.path if 'agent05' not in x]   # my own h5.py would shadow agent01's
    for p in (A1 + '/r2', A1, A1 + '/r1', TREE):
        sys.path.append(p)
    import new2
    import score2 as S
out = {}
for k in ('1min', '3min'):
    d = S.dget(k)
    d['k'] = k
    P = new2.NEW['NEW1'](d)
    kn = {'trough': 'over77', 'peak': 'under23', 'over77': 'over77', 'under23': 'under23', 1: 'over77', -1: 'under23'}
    out[k] = {'ts0': int(d['ts_ms'][0]), 'n': int(len(d['ts_ms'])),
              'P': sorted(set((int(a), kn[b if isinstance(b, str) else int(b)]) for a, b in P))}
print('@@JSON@@' + json.dumps(out))
