"""round 3: the two no-line controls (every in-window row; agent07/r1/score1.py) scored at the event-gap level, beside
the voted ids, and Fisher's exact test of 17/17 against 16/17 clean gaps. Read only. python3 -B ctrl3.py"""
import sys
from math import comb
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r1')
import score1 as S
for k in ('1min', '3min'):
    d, ev, idx, evi, evk = S.get(k)
    w = d['ws60r']; win = np.flatnonzero(d['in_window'])
    ordp, lvl = [], []
    for i in win:
        lj = int(np.searchsorted(evi, i, side='right')) - 1
        if lj >= 0:
            ordp.append((int(i), 'under23' if evk[lj] == 'over77' else 'over77'))
        if w[i] < 23:
            lvl.append((int(i), 'over77'))
        elif w[i] > 77:
            lvl.append((int(i), 'under23'))
    for name, P in (('opposite of the last event, every row', ordp), ('ws60r < 23 -> over77, > 77 -> under23, every row', lvl)):
        r = S.score(k, P, sub=False)
        print('| %s | %s | %d/%d | %d/17 | %d | %.3f | %d |' % (name, k, r['C'], r['P'], r['ev'], r['clean'], r['clean_lb'], r['dirty']))
# Fisher exact, two-sided, clean gaps 17/17 vs 16/17
a, b, c, dd = 17, 0, 16, 1
n1, n2, m1 = a + b, c + dd, a + c
N = n1 + n2
pm = lambda x: comb(n1, x) * comb(n2, m1 - x) / comb(N, m1)
p0 = pm(a)
p2 = sum(pm(x) for x in range(max(0, m1 - n2), min(n1, m1) + 1) if pm(x) <= p0 + 1e-12)
print('Fisher exact 17/17 vs 16/17 clean gaps: two-sided p = %.3f, one-sided p = %.3f' % (p2, sum(pm(x) for x in range(a, min(n1, m1) + 1))))
print('Wilson 95%% lower bound: 17/17 = %.3f, 16/17 = %.3f, 15/17 = %.3f' % (S.wilson_lb(17, 17), S.wilson_lb(16, 17), S.wilson_lb(15, 17)))


def fisher2(a, b, c, dd):
    n1, n2, m1 = a + b, c + dd, a + c
    N = n1 + n2
    pm = lambda x: comb(n1, x) * comb(n2, m1 - x) / comb(N, m1)  # noqa: E731
    p0 = pm(a)
    return sum(pm(x) for x in range(max(0, m1 - n2), min(n1, m1) + 1) if pm(x) <= p0 + 1e-12)


for (x, y) in ((17, 16), (17, 15), (16, 15)):
    print('Fisher exact two-sided, clean gaps %d/17 vs %d/17: p = %.3f' % (x, y, fisher2(x, 17 - x, y, 17 - y)))
