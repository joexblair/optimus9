"""agent08 chat round 4: dp test and cut test for NEW1 = C54 OR turn(ws3r ws5r ws10r ws15r ws30r) (agent05's U2).
python3 -B xs14.py"""
import io
import contextlib
import sys
import numpy as np
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import cap  # noqa: E402,F401
import xs  # noqa: E402
from xs7 import U, earliest, T  # noqa: E402
L = 'ws3r,ws5r,ws10r,ws15r,ws30r'
print('| dp | 1min C/P | 3min C/P | events 1m / 3m | wrong 1m / 3m | lead17 1m / 3m |')
print('|---|---|---|---|---|---|')
for dp in ('5', '7.5', '10', '12.5', '15', '20'):
    add = 'TL:%s' % L if dp == '10' else 'TL:%s:%s' % (L, dp)
    u = U('C1', 'C16', 'C41c', add)
    rr = [xs.score(k, u[k]) for k in T]; ll = [sum(earliest(k, u[k]).values()) / 17 for k in T]
    print('| %s | %d/%d | %d/%d | %d / %d | %d / %d | %.1f / %.1f |' % (dp, rr[0]['C'], rr[0]['P'], rr[1]['C'], rr[1]['P'],
          rr[0]['ev_any'], rr[1]['ev_any'], rr[0]['P'] - rr[0]['C'], rr[1]['P'] - rr[1]['C'], ll[0], ll[1]))
cap.into('agent10')
with contextlib.redirect_stdout(io.StringIO()):
    import h10 as H
    import h10x as X
    import h10y as Y
print()
print('| lines | table | cuts | cuts with a changed call at rows <= c |')
print('|---|---|---|---|')
for k in T:
    with contextlib.redirect_stdout(io.StringIO()):
        d = H.load(k)
    n = len(d['ws60r'])

    def calls(dd):
        i, kk, r, v, l = Y.ex_rows(dd, tuple(L.split(',')), rule='turn')
        m = X.beyond(dd, i, kk)
        return set(zip(i[m].tolist(), kk[m].tolist()))
    full = calls(d); bad = 0
    cuts = np.linspace(n // 13, n - 2, 12).astype(int)
    for c in cuts:
        d2 = {key: (v[:c + 1] if isinstance(v, np.ndarray) and len(v) == n else v) for key, v in d.items()}
        bad += int(calls(d2) != set(p for p in full if p[0] <= c))
    print('| %s | %s | %d | %d |' % (L.replace(',', ' '), k, len(cuts), bad))
