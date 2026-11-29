"""idea 6: mid band (ws60r 40..60) + ws60r moved >= 5 points toward the predicted side over the last 30 min."""
import numpy as np
import h10 as H
from i02 import all_ex
from i05 import mid

N = 6
IDEA = ('with ws60r in 40..60 at the known row, an extremum of ws3r..ws30r predicts when ws60r has moved >= 5 points '
        'toward the predicted side over the last 30 min (up for a trough, down for a peak)')
RULE = 'cross rule (as idea 1): known at the cross back over / under 50, value from the 2 h lookback'
COND = ('40 <= ws60r[t] <= 60 AND trough: ws60r[t] - ws60r[t - 30 min] >= 5 -> over77; '
        'peak: ws60r[t - 30 min] - ws60r[t] >= 5 -> under23 (t = known row)')
YES = ('on BOTH tables: precision >= base (every extremum known with ws60r in 40..60, idea 5 base) + 0.10, '
       'events_predicted >= 8, held on >= 5 of 7 days')


def toward(d, i, k, mins=30):
    back = mins // d['step']
    sl = d['ws60r'][i] - d['ws60r'][np.maximum(i - back, 0)]
    return np.where(k == H.OVER, sl, -sl)


def gen(d):
    i, k, v, _ = all_ex(d)
    m = mid(d, i) & (toward(d, i, k) >= 5)
    return i[m], k[m]


def base(d):
    i, k, v, _ = all_ex(d)
    m = mid(d, i)
    return i[m], k[m]


if __name__ == '__main__':
    H.run(N, IDEA, list(H.LINES5), RULE, COND, YES, gen, base, 'agent10/i06.py')
