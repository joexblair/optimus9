"""idea 25: the 1 h hold alone (ws30r above 50 for the last 1 h), no ws30r >= 65 level."""
import numpy as np
import h10 as H
from i13 import fast_ex, basem, roll

N = 25
IDEA = ('fast-line (ws3r/ws5r/ws10r) extremum + ws60r inside 23..77 + ws30r above 50 for the whole last 1 h '
        '(no ws30r level); peak mirror: ws30r below 50 for the last 1 h')
RULE = 'cross rule (as idea 1) for ws3r, ws5r, ws10r; ws30r 1 h = min (max) of ws30r over rows t-1h..t'
COND = ('23 <= ws60r[t] <= 77 AND trough: min(ws30r[t-1h..t]) > 50 -> over77; '
        'peak: max(ws30r[t-1h..t]) < 50 -> under23')
YES = 'on BOTH tables: precision >= 0.90 AND fresh median lead >= 215 min AND events_predicted >= 18'


def gen(d):
    i, k, v = fast_ex(d)
    h = d['lb'] // 2
    lo = roll(d['ws30r'], h, np.nanmin)[i]; hi = roll(d['ws30r'], h, np.nanmax)[i]
    m = basem(d, i, k) & (((k == H.OVER) & (lo > 50)) | ((k == H.UNDER) & (hi < 50)))
    return i[m], k[m]


def base(d):
    i, k, v = fast_ex(d)
    return i[basem(d, i, k)], k[basem(d, i, k)]


def yes(R):
    return all(R[k]['precision'] >= 0.90 and (R[k]['fresh_median_lead_min'] or 0) >= 215
               and R[k]['events_predicted'] >= 18 for k in ('1min', '3min'))


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i25.py', yes_fn=yes)
