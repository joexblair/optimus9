"""idea 3: the ws60r side at the known row. Trough while ws60r > 50 -> over77; peak while ws60r < 50 -> under23."""
import numpy as np
import h10 as H
from i02 import all_ex

N = 3
IDEA = ('a trough of ws3r..ws30r known while ws60r is above 50 predicts over77, a peak known while ws60r is below 50 '
        'predicts under23')
RULE = 'cross rule (as idea 1): known at the cross back over / under 50, value from the 2 h lookback'
COND = 'trough: ws60r[known row] > 50 -> over77; peak: ws60r[known row] < 50 -> under23 (5 lines pooled)'
YES = ('on BOTH tables: precision >= base (every extremum of the 5 lines, idea 1) + 0.10, events_predicted >= 8, '
       'held on >= 5 of 7 days')


def gen(d):
    i, k, v, _ = all_ex(d)
    w = d['ws60r'][i]
    m = ((k == H.OVER) & (w > 50)) | ((k == H.UNDER) & (w < 50))
    return i[m], k[m]


def base(d):
    i, k, v, _ = all_ex(d)
    return i, k


if __name__ == '__main__':
    H.run(N, IDEA, list(H.LINES5), RULE, COND, YES, gen, base, 'agent10/i03.py')
    for kk in ('1min', '3min'):
        d = H.load(kk)
        i, k, v, l = all_ex(d)
        w = d['ws60r'][i]
        cells = []
        for lo, hi in ((0, 23), (23, 40), (40, 50), (50, 60), (60, 77), (77, 101)):
            for kind, nm in ((H.OVER, 'T'), (H.UNDER, 'P')):
                m = (k == kind) & (w >= lo) & (w < hi)
                r = H.score(d, i[m], k[m])
                cells.append('%s w%d-%d:%d/%d f%d' % (nm, lo, hi, r['correct'], r['predictions'], r['fresh_predicted']))
        print(kk, ' | '.join(cells))
