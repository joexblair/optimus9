"""Chat round 2 (agent04), test R2-A: how much of each candidate's lead comes from calls made while the called kind
was NOT armed. Armed (HIS 1129 50-crossed rule read forward, rows at or before T, every cross on the table's rows; the
same definition as agent01 h5.armed): over77 is armed at T when ws60r has been under 50 at some row since its last cross
over 77 (or there is none yet); under23 is armed when ws60r has been over 50 at some row since its last cross under 23.
An unarmed call names a kind whose cross at the next row would not be a ws60r-to-oob. The scoring is unchanged (the
brief's standard reading); 'armed only' drops the unarmed calls and re-scores. Run: python3 -B armed2.py"""
import os, sys
import numpy as np
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'chat1')); sys.path.insert(0, HERE)
import score as S
import score2 as S2


def armed(w):
    n = len(w); ao, au = np.zeros(n, bool), np.zeros(n, bool); o_ok = u_ok = True
    for t in range(n):
        if t > 0 and w[t - 1] <= 77 < w[t]:
            o_ok = False
        if t > 0 and w[t - 1] >= 23 > w[t]:
            u_ok = False
        if w[t] < 50:
            o_ok = True
        if w[t] > 50:
            u_ok = True
        ao[t], au[t] = o_ok, u_ok
    return {'over77': ao, 'under23': au}


POOL = ['C1', 'C11', 'C12', 'C13', 'C46', 'C47', 'C51', 'C52', 'C53', 'C54', 'C55', 'C59', 'C61c', 'C41c', 'C58c']
print('| id | table | unarmed calls (correct / all) | events whose earliest correct call is unarmed | C/P armed only | events | clean | m17 all calls | m17 armed only | lead 2026-09-29 08:00:00 all / armed only |')
print('|---|---|---|---|---|---|---|---|---|---|')
for c in POOL:
    G = S2.g(c)
    for k in ('1min', '3min'):
        d, ev, evi, evk, idx = S.get(k); A = armed(d['ws60r'])
        R = S.resolve(k, G[k])
        un = [(r, kd, ok, j) for r, kd, ok, j in R if not A[kd][r]]
        Pa = [p for p in G[k] if A[p[1]][idx[p[0]]]]
        s0, s1 = S.score(k, G[k], []), S.score(k, Pa, [])
        first = {}
        for r, kd, ok, j in R:
            if ok and j not in first:
                first[j] = (r, kd)
        nun = sum(1 for j, (r, kd) in first.items() if not A[kd][r])
        e2 = list(s0['per_event'])[2]
        print('| %s | %s | %d / %d | %d | %d/%d | %d/17 | %d | %.1f | %.1f | %s / %s |' % (
            c, k, sum(x[2] for x in un), len(un), nun, s1['C'], s1['P'], s1['evp'], S2.clean(k, Pa), s0['m17'], s1['m17'],
            s0['per_event'][e2][1], s1['per_event'][e2][1]))
