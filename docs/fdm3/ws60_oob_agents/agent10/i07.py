"""idea 7: the far side. Trough known while ws60r is in 23..50 (its far half) and rising >= 5 over 30 min -> over77;
peak known while ws60r is in 50..77 and falling >= 5 -> under23."""
import numpy as np
import h10 as H
from i02 import all_ex
from i06 import toward

N = 7
IDEA = ('a trough known while ws60r is in 23..50 and has risen >= 5 points over the last 30 min predicts over77 '
        '(peak: ws60r in 50..77, fallen >= 5 -> under23)')
RULE = 'cross rule (as idea 1): known at the cross back over / under 50, value from the 2 h lookback'
COND = ('trough: 23 <= ws60r[t] < 50 AND ws60r[t] - ws60r[t-30min] >= 5 -> over77; '
        'peak: 50 < ws60r[t] <= 77 AND ws60r[t-30min] - ws60r[t] >= 5 -> under23')
YES = ('on BOTH tables: precision >= base (every extremum known with ws60r on that far half: trough 23..50, '
       'peak 50..77) + 0.10, events_predicted >= 8, held on >= 5 of 7 days')


def far(d, i, k):
    w = d['ws60r'][i]
    return ((k == H.OVER) & (w >= 23) & (w < 50)) | ((k == H.UNDER) & (w > 50) & (w <= 77))


def gen(d):
    i, k, v, _ = all_ex(d)
    m = far(d, i, k) & (toward(d, i, k) >= 5)
    return i[m], k[m]


def base(d):
    i, k, v, _ = all_ex(d)
    m = far(d, i, k)
    return i[m], k[m]


def rows_ref(d, lo, hi, kind, tw=5):
    """row-level reference: every in-window row with lo <= ws60r < hi moving >= tw toward kind's side over 30 min."""
    iw = np.flatnonzero(d['in_window'])
    w = d['ws60r'][iw]
    kk = np.full(len(iw), kind)
    m = (w >= lo) & (w < hi) & (toward(d, iw, kk) >= tw)
    return iw[m], kk[m]


if __name__ == '__main__':
    H.run(N, IDEA, list(H.LINES5), RULE, COND, YES, gen, base, 'agent10/i07.py')
    for kk in ('1min', '3min'):
        d = H.load(kk)
        a = rows_ref(d, 23, 50, H.OVER); b = rows_ref(d, 50.0001, 77.0001, H.UNDER)
        print(kk, 'row ref (no extremum):', H.fmt(H.score(d, np.r_[a[0], b[0]], np.r_[a[1], b[1]])))
        i, k, v, l = all_ex(d)
        m0 = far(d, i, k) & (toward(d, i, k) >= 5)
        print(kk, ' '.join('%s:%d/%d' % (ln, *(lambda r: (r['correct'], r['predictions']))(H.score(d, i[m0 & (l == j)], k[m0 & (l == j)]))) for j, ln in enumerate(H.LINES5)))
