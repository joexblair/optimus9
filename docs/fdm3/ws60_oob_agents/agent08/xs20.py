"""agent08 chat round 6: C47's base at level from its author's own base rows (agent10 i58.base = i52.base, every
turn-rule extremum of ws3r ws5r ws10r, OR every cross-rule extremum of ws3r ws5r ws10r), scored by my D.base_at_level
helper (xs3.base) against my fresh C47 rows (capt6/C47.json). Until now my tables printed agent10's 0.5322 / 0.5465.
yes_if, set before the run: my base equals agent10's to 3 decimals on both tables.
python3 -B xs20.py
"""
import contextlib
import io
import sys

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import cap  # noqa: E402,F401  (open() guard)
from cap import T, into, pack  # noqa: E402
import xs  # noqa: E402
from xs3 import base  # noqa: E402
from xs7 import P  # noqa: E402

AUTH = {'1min': 0.5322, '3min': 0.5465}
into('agent10')
import h10 as H  # noqa: E402
import i58  # noqa: E402

print('| table | C47 C/P | base rows correct / n (agent10 i58.base) | base at level (mine) | above50 (correct, n) | below50 (correct, n) | agent10 | equal to 3 dp |')
print('|---|---|---|---|---|---|---|---|')
for k in T:
    with contextlib.redirect_stdout(io.StringIO()):
        d = H.load(k)
        bi, bk = i58.base(d)
    brows = pack(zip(bi.tolist(), bk.tolist()))
    pr = [tuple(q) for q in P('C47', 'capt6')[k]]
    r = xs.score(k, pr)
    rate, per, bc, bn = base(k, brows, pr)
    print('| %s | %d/%d | %d/%d | %.4f | %s | %s | %.4f | %s |' % (
        k, r['C'], r['P'], bc, bn, rate, per[1], per[0], AUTH[k], 'yes' if round(rate, 3) == round(AUTH[k], 3) else 'no'))


# the same base rows, read per cell (kind x ws60r level), weighted by C47's own predictions per cell (agent10 h10.at_level)
import numpy as np  # noqa: E402
print()
print('| table | per-cell base (kind x level), my rows | agent10 | equal to 3 dp |')
print('|---|---|---|---|')
for k in T:
    with contextlib.redirect_stdout(io.StringIO()):
        d = H.load(k)
        bi, bk = i58.base(d)
    dd, E, K = xs.get(k)
    def lab(rows):
        out = []
        for t, s in sorted(set(rows)):
            if not dd['in_window'][t]:
                continue
            j = int(np.searchsorted(E, t, side='right'))
            if j < len(E):
                out.append((t, s, K[j] == s, dd['ws60r'][t] > 50))
        return out
    B = lab(pack(zip(bi.tolist(), bk.tolist())))
    I = lab([tuple(q) for q in P('C47', 'capt6')[k]])
    tot = 0.0
    for s in ('over77', 'under23'):
        for L in (True, False):
            b = [ok for t, ss, ok, lv in B if ss == s and lv == L]
            ni = sum(1 for t, ss, ok, lv in I if ss == s and lv == L)
            if ni:
                tot += ni * (sum(b) / len(b))
    rate = tot / len(I)
    print('| %s | %.4f | %.4f | %s |' % (k, rate, AUTH[k], 'yes' if round(rate, 3) == round(AUTH[k], 3) else 'no'))
