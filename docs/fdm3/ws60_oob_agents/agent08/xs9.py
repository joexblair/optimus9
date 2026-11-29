"""agent08 chat round 4: knob test (dp) and cut test for the turn part of S56 / S12 (xs8.py).
(a) dp in 5, 7.5, 10, 12.5, 15, 20: the union's C/P, events, wrong calls, lead17 (earliest), both tables.
(b) cut test: agent10's turn-rule extrema + the ws60r fence read on the table cut at row c (every array sliced to
    [:c+1]) must give the same (row, kind) calls at rows <= c as the full table; 12 cuts per table.
python3 -B xs9.py
"""
import io
import contextlib
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import cap  # noqa: E402,F401  (open() guard)
import xs  # noqa: E402
from xs7 import U, earliest, T  # noqa: E402

print('## (a) dp test')
print('| union | dp | 1min C/P | 3min C/P | events 1m / 3m | wrong 1m / 3m | lead17 1m / 3m |')
print('|---|---|---|---|---|---|---|')
for name, mem, L in (('S56', ('C48c4',), 'ws3r'), ('S12', ('C12',), 'ws3r,ws15r,ws30r')):
    for dp in ('5', '7.5', '10', '12.5', '15', '20'):
        add = 'TL:%s' % L if dp == '10' else 'TL:%s:%s' % (L, dp)
        u = U(*(mem + (add,)))
        rr = [xs.score(k, u[k]) for k in T]
        ll = [sum(earliest(k, u[k]).values()) / 17 for k in T]
        print('| %s | %s | %d/%d | %d/%d | %d / %d | %d / %d | %.1f / %.1f |' % (
            name, dp, rr[0]['C'], rr[0]['P'], rr[1]['C'], rr[1]['P'], rr[0]['ev_any'], rr[1]['ev_any'],
            rr[0]['P'] - rr[0]['C'], rr[1]['P'] - rr[1]['C'], ll[0], ll[1]))

print()
print('## (b) cut test, turn part (dp 10)')
cap.into('agent10')
with contextlib.redirect_stdout(io.StringIO()):
    import h10 as H
    import h10x as X
    import h10y as Y


def calls(d, lines):
    i, kk, r, v, l = Y.ex_rows(d, tuple(lines), rule='turn')
    m = X.beyond(d, i, kk)
    return set(zip(i[m].tolist(), kk[m].tolist()))


print('| lines | table | cuts | cuts with a changed call at rows <= c |')
print('|---|---|---|---|')
for lines in (('ws3r',), ('ws3r', 'ws15r', 'ws30r')):
    for k in T:
        with contextlib.redirect_stdout(io.StringIO()):
            d = H.load(k)
        n = len(d['ws60r'])
        full = calls(d, lines)
        cuts = np.linspace(n // 13, n - 2, 12).astype(int)
        bad = 0
        for c in cuts:
            d2 = {}
            for key, v in d.items():
                d2[key] = v[:c + 1] if isinstance(v, np.ndarray) and len(v) == n else v
            got = calls(d2, lines)
            want = set(p for p in full if p[0] <= c)
            bad += int(got != want)
        print('| %s | %s | %d | %d |' % (' '.join(lines), k, len(cuts), bad))
