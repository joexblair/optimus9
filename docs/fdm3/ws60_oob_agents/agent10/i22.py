"""idea 22: idea 21 with a 1 h hold of ws30r above 50 in place of the full 2 h."""
import numpy as np
import h10 as H
from i19 import ctx
from i13 import roll

N = 22
IDEA = ('fast-line (ws3r/ws5r/ws10r) extremum + ws60r inside 23..77 + ws30r >= 65 at the known row AND ws30r above 50 '
        'for the whole last 1 h (half of idea 21\'s 2 h hold); peak mirror')
RULE = 'cross rule (as idea 1) for ws3r, ws5r, ws10r; ws30r 1 h = min (max) of ws30r over rows t-1h..t'
COND = ('23 <= ws60r[t] <= 77 AND trough: ws30r[t] >= 65 AND min(ws30r[t-1h..t]) > 50 -> over77; '
        'peak: ws30r[t] <= 35 AND max(ws30r[t-1h..t]) < 50 -> under23')
YES = ('on BOTH tables: precision >= 0.95 AND fresh median lead >= 185 min (idea 21: 174.0; idea 19 base: 204.5 / '
       '204.0) AND events_predicted >= 18')


def gen(d):
    i, k, v = ctx(d)
    h = d['lb'] // 2
    lo = roll(d['ws30r'], h, np.nanmin)[i]; hi = roll(d['ws30r'], h, np.nanmax)[i]
    m = ((k == H.OVER) & (lo > 50)) | ((k == H.UNDER) & (hi < 50))
    return i[m], k[m]


def base(d):
    i, k, v = ctx(d)
    return i, k


def yes(R):
    return all(R[k]['precision'] >= 0.95 and (R[k]['fresh_median_lead_min'] or 0) >= 185
               and R[k]['events_predicted'] >= 18 for k in ('1min', '3min'))


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i22.py', yes_fn=yes)
