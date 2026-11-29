"""idea 5: in the mid band (ws60r 40..60) a SHALLOW extremum (trough >= 25, peak <= 75) predicts."""
import numpy as np
import h10 as H
from i02 import all_ex

N = 5
IDEA = ('with ws60r in 40..60 at the known row, a shallow extremum (trough value >= 25 -> over77, peak value <= 75 -> '
        'under23) of ws3r..ws30r predicts better than every extremum in that band')
RULE = 'cross rule (as idea 1): known at the cross back over / under 50, value from the 2 h lookback'
COND = '40 <= ws60r[known] <= 60 AND (trough value >= 25 -> over77 | peak value <= 75 -> under23)'
YES = ('on BOTH tables: precision >= base (every extremum known with ws60r in 40..60) + 0.10, events_predicted >= 8, '
       'held on >= 5 of 7 days')


def mid(d, i):
    w = d['ws60r'][i]
    return (w >= 40) & (w <= 60)


def gen(d):
    i, k, v, _ = all_ex(d)
    m = mid(d, i) & (((k == H.OVER) & (v >= 25)) | ((k == H.UNDER) & (v <= 75)))
    return i[m], k[m]


def base(d):
    i, k, v, _ = all_ex(d)
    m = mid(d, i)
    return i[m], k[m]


if __name__ == '__main__':
    H.run(N, IDEA, list(H.LINES5), RULE, COND, YES, gen, base, 'agent10/i05.py')
    for kk in ('1min', '3min'):
        d = H.load(kk)
        i, k, v, l = all_ex(d)
        m0 = mid(d, i)
        dep = np.where(k == H.OVER, 50 - v, v - 50)
        sl = d['ws60r'][i] - d['ws60r'][np.maximum(i - d['lb'] // 4, 0)]   # ws60r change over the last 30 min
        sgn = np.where(k == H.OVER, sl, -sl)                               # + = ws60r moving toward the predicted side
        c = []
        for lo, hi in ((0, 20), (20, 35), (35, 51)):
            m = m0 & (dep >= lo) & (dep < hi); r = H.score(d, i[m], k[m]); c.append('dep%d-%d:%d/%d' % (lo, hi, r['correct'], r['predictions']))
        for lo, hi in ((-99, -5), (-5, 0), (0, 5), (5, 99)):
            m = m0 & (sgn >= lo) & (sgn < hi); r = H.score(d, i[m], k[m]); c.append('toward30m%d..%d:%d/%d' % (lo, hi, r['correct'], r['predictions']))
        for j, ln in enumerate(H.LINES5):
            m = m0 & (l == j); r = H.score(d, i[m], k[m]); c.append('%s:%d/%d' % (ln, r['correct'], r['predictions']))
        print(kk, ' '.join(c))
