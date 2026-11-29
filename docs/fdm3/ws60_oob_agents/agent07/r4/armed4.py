"""round 4: the armed-only reading (a call is kept only when its kind is armed at T: over77 when ws60r has been under 50
since its last cross over 77, under23 when it has been over 50 since its last cross under 23; agent01's rule) on the
six-line and five-line candidates, beside the full reading. FIX = C78 + C23 + C53 + T5 (the greedy fixed point of
grow4.py). Read only; prints markdown. python3 -B armed4.py"""
import sys
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r4')
import score4 as S4
S = S4.S
S4.SETS['FIX'] = ['C1', 'C16', 'C41c', 'T52', 'r1:C23', 'A03NEW1', 'T5']


def armed(d, i, kd):
    w = d['ws60r']
    c = np.flatnonzero((w[:-1] <= 77) & (w[1:] > 77)) + 1 if kd == 'over77' else np.flatnonzero((w[:-1] >= 23) & (w[1:] < 23)) + 1
    p = c[c <= i]; a = p[-1] if len(p) else 0
    seg = w[a:i + 1]
    return bool((seg < 50).any() if kd == 'over77' else (seg > 50).any())


print('| id | reading | 1min C/P | 3min C/P | events | gaps with a wrong 1min / 3min | lead17 1min / 3min | unarmed calls 1min / 3min |')
print('|---|---|---|---|---|---|---|---|')
for cid in ('C54', 'C78', 'FIX', 'C53', 'C65', 'C79'):
    for rd in ('all calls', 'armed only'):
        cell = {}
        for k in ('1min', '3min'):
            d, ev, idx, evi, evk = S.get(k)
            P = S4.preds(cid, k)
            un = [p for p in P if d['in_window'][p[0]] and np.searchsorted(evi, p[0], side='right') < len(evi) and not armed(d, *p)]
            Q = [p for p in P if armed(d, *p)] if rd == 'armed only' else P
            r = S.score(k, Q, sub=False); lf = r['per_event_lead_first']
            cell[k] = (r['C'], r['P'], r['ev'], r['dirty'], np.mean([lf.get(j, 0) for j in range(len(evi))]), len(un))
        a, b = cell['1min'], cell['3min']
        print('| %s | %s | %d/%d | %d/%d | %d / %d | %d / %d | %.1f / %.1f | %s |' % (
            cid, rd, a[0], a[1], b[0], b[1], a[2], b[2], a[3], b[3], a[4], b[4], '%d / %d' % (a[5], b[5]) if rd == 'all calls' else '0 / 0'))
