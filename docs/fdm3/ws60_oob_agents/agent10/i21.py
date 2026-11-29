"""idea 21: both ws30r conditions together: ws30r >= 65 at t AND ws30r above 50 for the whole 2 h lookback."""
import numpy as np
import h10 as H
from i19 import ctx
from i15 import side2h

N = 21
IDEA = ('fast-line (ws3r/ws5r/ws10r) extremum + ws60r inside 23..77 + ws30r >= 65 at the known row AND ws30r above 50 '
        'for the whole 2 h lookback (peak mirror: ws30r <= 35 and below 50 for 2 h)')
RULE = 'cross rule (as idea 1) for ws3r, ws5r, ws10r; ws30r 2 h = min (max) of ws30r over rows t-2h..t'
COND = ('23 <= ws60r[t] <= 77 AND trough: ws30r[t] >= 65 AND min(ws30r[t-2h..t]) > 50 -> over77; '
        'peak: ws30r[t] <= 35 AND max(ws30r[t-2h..t]) < 50 -> under23')
YES = ('on BOTH tables: precision >= 0.95 AND episode precision (correct episodes / episodes) >= 0.90 AND '
       'events_predicted >= 18')


def gen(d):
    i, k, v = ctx(d)
    m = side2h(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, v = ctx(d)
    return i, k


def yes(R):
    return all(R[k]['precision'] >= 0.95 and R[k]['episodes'][0] / R[k]['episodes'][1] >= 0.90
               and R[k]['events_predicted'] >= 18 for k in ('1min', '3min'))


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i21.py', yes_fn=yes)
