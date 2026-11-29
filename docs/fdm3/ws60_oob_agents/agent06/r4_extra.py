"""Chat round 4 (agent06): base at ws60r level and days held for NEW2 = C56 + T1 and NEW3 = C12 + T3a, and for C56 / C12.

Base rows (only the known row and the kind decide a base row's outcome): every agent10 cross-rule extremum of the
trigger lines (known at the cross back over / under 50: the same known rows as agent03's R1 and agent10's cross rule)
plus every turn-rule extremum (dp 10) of the turn part's lines. Same kind as the extremum (trough -> over77).
D.base_at_level splits by ws60r above / below 50 at the known row, weighted by the candidate's own calls.
A day is held when that day's precision is above that day's base at level.
Run: python3 -B r4_extra.py > r4_extra.txt
"""
import glob
import io
import json
import sys

import numpy as np

sys.dont_write_bytecode = True
ME = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06'
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, ME)
import r1_score as S  # noqa: E402

sys.path.insert(1, ROOT + '/agent10')
_o = sys.stdout; sys.stdout = io.StringIO()
import h10  # noqa: E402
import h10y as Y  # noqa: E402
import data as D  # noqa: E402
sys.stdout = _o
T = ('1min', '3min')
P = {}
for f in sorted(glob.glob(ME + '/r4/preds_*.json')):
    P.update(json.load(open(f)))
U = lambda *m: {k: sorted({tuple(p) for x in m for p in x[k]}) for k in T}  # noqa: E731
CANDS = {'C56': (P['C56'], ('ws3r',), ()), 'NEW2 = C56 + T1': (U(P['C56'], P['T1']), ('ws3r',), ('ws3r',)),
         'C12': (P['C12'], ('ws3r',), ()),
         'NEW3 = C12 + T3a': (U(P['C12'], P['T3a']), ('ws3r',), ('ws3r', 'ws15r', 'ws30r'))}
print('| id | table | C/P | base rows scored | base C/P | above 50 | below 50 | base at level | days held | per day: precision vs base |')
print('|---|---|---|---|---|---|---|---|---|---|')
for cid, (L, cross_lines, turn_lines) in CANDS.items():
    for k in T:
        _o = sys.stdout; sys.stdout = io.StringIO()
        d10 = h10.load(k)
        sys.stdout = _o
        rows = set()
        if cross_lines:
            i, kk, r, v, l = Y.ex_rows(d10, cross_lines, rule='cross')
            rows |= {(int(a), int(b)) for a, b in zip(i, kk)}
        if turn_lines:
            i, kk, r, v, l = Y.ex_rows(d10, turn_lines, rule='turn')
            rows |= {(int(a), int(b)) for a, b in zip(i, kk)}
        t = S.table(k)
        d, ei, ek = t['d'], t['ei'], t['ek']
        br, bo = [], []
        for r, kind in sorted(rows):
            s = str(d10['ts_utc'][r])
            rr = t['row'].get(s)
            if rr is None or not d['in_window'][rr]:
                continue
            j = int(np.searchsorted(ei, rr, side='right'))
            if j < len(ei):
                br.append(rr); bo.append(ek[j] == ('over77' if kind == 1 else 'under23'))
        sc = S.score(k, L[k])
        ir = [r for r, _, _, _ in sc['_rows']]
        lv, per = D.base_at_level(d, br, bo, ir)
        held, cells = 0, []
        br_a, bo_a = np.array(br), np.array(bo)
        for day in S.DAYS:
            c, n = sc['per_day'][day]
            ird = [r for r in ir if str(d['date'][r]) == day]
            m = np.array([str(d['date'][r]) == day for r in br])
            if not n:
                cells.append('%s -' % day)
                continue
            lvd, _ = D.base_at_level(d, br_a[m].tolist(), bo_a[m].tolist(), ird)
            held += (c / n) > lvd
            cells.append('%s %.3f vs %.3f' % (day, c / n, lvd))
        print('| %s | %s | %d/%d | %d | %d/%d | %d/%d | %d/%d | %.3f | %d/7 | %s |' % (
            cid, k, sc['C'], sc['P'], len(br), sum(bo), len(bo), per[1][0], per[1][1], per[0][0], per[0][1], lv, held,
            '; '.join(cells)))
