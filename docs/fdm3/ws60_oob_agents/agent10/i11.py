"""idea 11: ws60r in-fence (23..77) + ws15r and ws30r both >= 65 (trough) / <= 35 (peak)."""
import numpy as np
import h10 as H
from i02 import all_ex
from i09 import pos

N = 11
IDEA = ('with ws60r inside 23..77, any extremum of ws3r..ws30r predicts when ws15r and ws30r are both on the '
        'predicted side by >= 15 (>= 65 for a trough / over77, <= 35 for a peak / under23)')
RULE = 'cross rule (as idea 1) for ws3r..ws30r'
COND = ('23 <= ws60r[t] <= 77 AND trough: ws15r[t] >= 65 AND ws30r[t] >= 65 -> over77; '
        'peak: ws15r[t] <= 35 AND ws30r[t] <= 35 -> under23')
YES = ('on BOTH tables: precision >= base (every extremum known with ws60r in 23..77) + 0.10, events_predicted >= 8, '
       'held on >= 5 of 7 days')


def infence(d, i):
    w = d['ws60r'][i]
    return (w >= 23) & (w <= 77)


def gen(d):
    i, k, v, _ = all_ex(d)
    m = infence(d, i) & pos(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, v, _ = all_ex(d)
    m = infence(d, i)
    return i[m], k[m]


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i11.py')
    for kk in ('1min', '3min'):
        d = H.load(kk)
        i, k, v, l = all_ex(d)
        m0 = infence(d, i) & pos(d, i, k)
        print(kk, ' '.join('%s:%d/%d ev%d lead%s' % (ln, *(lambda r: (r['correct'], r['predictions'], r['events_predicted'], r['median_lead_min']))(H.score(d, i[m0 & (l == j)], k[m0 & (l == j)]))) for j, ln in enumerate(H.LINES5)))
