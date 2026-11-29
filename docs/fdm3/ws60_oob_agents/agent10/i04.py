"""idea 4: the ws60r band. Trough known while 60 < ws60r <= 77 -> over77; peak known while 23 <= ws60r < 40 -> under23."""
import numpy as np
import h10 as H
from i02 import all_ex

N = 4
IDEA = ('a trough of ws3r..ws30r known while ws60r is in 60..77 predicts over77; a peak known while ws60r is in '
        '23..40 predicts under23')
RULE = 'cross rule (as idea 1): known at the cross back over / under 50, value from the 2 h lookback'
COND = 'trough: 60 < ws60r[known] <= 77 -> over77; peak: 23 <= ws60r[known] < 40 -> under23 (5 lines pooled)'
YES = ('on BOTH tables: precision >= base (every extremum of the 5 lines, idea 1) + 0.10, events_predicted >= 8, '
       'held on >= 5 of 7 days')


def band(d, i, k, lo_t=60, lo_p=40):
    w = d['ws60r'][i]
    return ((k == H.OVER) & (w > lo_t) & (w <= 77)) | ((k == H.UNDER) & (w >= 23) & (w < lo_p))


def gen(d):
    i, k, v, _ = all_ex(d)
    m = band(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, v, _ = all_ex(d)
    return i, k


def zone_rows(d, lo_t=60, lo_p=40):
    """every in-window row in the band, predicting the band's kind (a row-level reference, no extremum)."""
    iw = np.flatnonzero(d['in_window'])
    w = d['ws60r'][iw]
    a = iw[(w > lo_t) & (w <= 77)]; b = iw[(w >= 23) & (w < lo_p)]
    return np.r_[a, b], np.r_[np.full(len(a), H.OVER), np.full(len(b), H.UNDER)]


if __name__ == '__main__':
    H.run(N, IDEA, list(H.LINES5), RULE, COND, YES, gen, base, 'agent10/i04.py')
    for kk in ('1min', '3min'):
        d = H.load(kk)
        print(kk, 'row-level band reference:', H.fmt(H.score(d, *zone_rows(d))))
