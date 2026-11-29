"""idea 10: the ws15r + ws30r position condition alone, ws60r anywhere."""
import numpy as np
import h10 as H
from i02 import all_ex
from i09 import pos

N = 10
IDEA = ('any extremum of ws3r..ws30r predicts when ws15r and ws30r are both on the predicted side by >= 15 '
        '(>= 65 for a trough / over77, <= 35 for a peak / under23), with no ws60r condition')
RULE = 'cross rule (as idea 1) for ws3r..ws30r'
COND = 'trough: ws15r[t] >= 65 AND ws30r[t] >= 65 -> over77; peak: ws15r[t] <= 35 AND ws30r[t] <= 35 -> under23'
YES = ('on BOTH tables: precision >= base (every extremum, idea 1) + 0.10, events_predicted >= 8, held on >= 5 of '
       '7 days')


def gen(d):
    i, k, v, _ = all_ex(d)
    m = pos(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, v, _ = all_ex(d)
    return i, k


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i10.py')
    for kk in ('1min', '3min'):
        d = H.load(kk)
        i, k = gen(d)
        sg = np.where(k == H.OVER, 1, -1)
        w = sg * (d['ws60r'][i] - 50)          # ws60r relative to 50, + = on the predicted side
        c = []
        for lo, hi in ((-51, -27), (-27, -10), (-10, 0), (0, 10), (10, 27), (27, 51)):
            m = (w >= lo) & (w < hi); r = H.score(d, i[m], k[m])
            c.append('w60side%d..%d:%d/%d ev%d f%d lead%s' % (lo, hi, r['correct'], r['predictions'], r['events_predicted'], r['fresh_predicted'], r['median_lead_min']))
        print(kk, ' | '.join(c))
