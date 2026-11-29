"""round 2: which calls are of a kind that is NOT armed at T (a "repeat" call: the next counted ws60r-to-oob of that
kind needs ws60r to cross 50 first). over77 is armed at T when ws60r has been under 50 at some row since its last cross
over 77 (every cross, rows <= T; armed before the first cross); under23 is armed when ws60r has been over 50 since its
last cross under 23 (agent01's arming, h5.arm_filter). Counts per candidate part, both tables, and the candidates with
every unarmed call dropped. Read only. python3 armed.py"""
import sys
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r2')
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r1')
import score2 as S2
import score1 as S
S2.SETS['NEW1'] = ['A01NEW2', 'C41c']


def armed(d):
    w = d['ws60r']; n = len(w)
    a = {'over77': np.zeros(n, bool), 'under23': np.zeros(n, bool)}
    seen_lo, seen_hi = True, True        # armed before the first cross of each kind
    for t in range(n):
        if t and w[t - 1] <= 77 < w[t]:
            seen_lo = False
        if t and w[t - 1] >= 23 > w[t]:
            seen_hi = False
        if w[t] < 50:
            seen_lo = True
        if w[t] > 50:
            seen_hi = True
        a['over77'][t] = seen_lo; a['under23'][t] = seen_hi
    return a


if __name__ == '__main__':
    for k in ('1min', '3min'):
        d, ev, idx, evi, evk = S.get(k)
        A = armed(d)
        print('\n', k)
        print('| part / candidate | calls | unarmed calls | unarmed correct | unarmed rows (in window) |')
        print('|---|---|---|---|---|')
        for c in ('C1', 'C16', 'C41c', 'A01NEW2', 'A03NEW1', 'C47', 'C56', 'C12', 'C54', 'NEW1'):
            P = [p for p in S2.preds(c, k) if d['in_window'][p[0]] and np.searchsorted(evi, p[0], side='right') < len(evi)]
            U = [p for p in P if not A[p[1]][p[0]]]
            ok = [p for p in U if evk[int(np.searchsorted(evi, p[0], side='right'))] == p[1]]
            print('| %s | %d | %d | %d | %s |' % (c, len(P), len(U), len(ok), ', '.join('%s %s' % (d['ts_utc'][i], kd) for i, kd in U[:6])))
        print('| candidate, unarmed calls dropped | C/P | events | median lead | lead17 | gaps with a wrong |')
        print('|---|---|---|---|---|---|')
        for c in ('C54', 'NEW1', 'C55', 'C53', 'C47', 'C56', 'C12'):
            P = [p for p in S2.preds(c, k) if A[p[1]][p[0]]]
            r = S2.extra(k, P)
            print('| %s armed | %d/%d | %d/17 | %s | %s | %d |' % (c, r['C'], r['P'], r['ev'], r['lead_first'], r['lead17'], r['dirty']))
