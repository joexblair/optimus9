"""idea 23: idea 22 (ws30r >= 65 + 1 h hold above 50) + ws15r on the predicted side of 50."""
import numpy as np
import h10 as H
from i19 import ctx
from i22 import gen as gen22

N = 23
IDEA = ('idea 22 (fast-line extremum, ws60r inside 23..77, ws30r >= 65, ws30r above 50 for the last 1 h) plus ws15r '
        'on the predicted side of 50 at the known row (> 50 for a trough, < 50 for a peak)')
RULE = 'cross rule (as idea 1) for ws3r, ws5r, ws10r; ws30r 1 h = min (max) of ws30r over rows t-1h..t'
COND = 'idea 22 condition AND trough: ws15r[t] > 50 -> over77; peak: ws15r[t] < 50 -> under23'
YES = 'on BOTH tables: precision >= 0.95 AND fresh median lead >= 195 min AND events_predicted >= 18'


def gen(d):
    i, k = gen22(d)
    sg = np.where(k == H.OVER, 1, -1)
    m = sg * (d['ws15r'][i] - 50) > 0
    return i[m], k[m]


def base(d):
    i, k, v = ctx(d)
    return i, k


def yes(R):
    return all(R[k]['precision'] >= 0.95 and (R[k]['fresh_median_lead_min'] or 0) >= 195
               and R[k]['events_predicted'] >= 18 for k in ('1min', '3min'))


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i23.py', yes_fn=yes)
