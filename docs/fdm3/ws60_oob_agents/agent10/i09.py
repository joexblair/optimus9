"""idea 9: far half + ws15r and ws30r both well on the predicted side (>= 65 for over77, <= 35 for under23)."""
import numpy as np
import h10 as H
from i02 import all_ex
from i07 import far

N = 9
IDEA = ('a trough known while ws60r is in 23..50 predicts over77 when ws15r and ws30r are both >= 65 at the known '
        'row (peak: ws60r 50..77, ws15r and ws30r both <= 35 -> under23); no ws60r direction condition')
RULE = 'cross rule (as idea 1) for ws3r..ws30r'
COND = ('trough: 23 <= ws60r[t] < 50 AND ws15r[t] >= 65 AND ws30r[t] >= 65 -> over77; '
        'peak: 50 < ws60r[t] <= 77 AND ws15r[t] <= 35 AND ws30r[t] <= 35 -> under23')
YES = ('on BOTH tables: precision >= base (every extremum known on the far half, idea 7 base) + 0.10, '
       'events_predicted >= 8, held on >= 5 of 7 days')


def pos(d, i, k, lines=('ws15r', 'ws30r'), th=15):
    sg = np.where(k == H.OVER, 1, -1)
    m = np.ones(len(i), bool)
    for ln in lines:
        m &= sg * (d[ln][i] - 50) >= th
    return m


def gen(d):
    i, k, v, _ = all_ex(d)
    m = far(d, i, k) & pos(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, v, _ = all_ex(d)
    m = far(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i09.py')
