"""idea 15: ws30r stayed on the predicted side of 50 for the whole 2 h lookback."""
import numpy as np
import h10 as H
from i13 import fast_ex, basem, roll

N = 15
IDEA = ('with ws60r inside 23..77, a trough of ws3r/ws5r/ws10r predicts over77 when ws30r has stayed above 50 for '
        'the whole 2 h lookback (peak mirror: ws30r below 50 for the whole 2 h -> under23)')
RULE = ('fast-line extremum: cross rule (as idea 1) for ws3r, ws5r, ws10r. ws30r: min (max) of ws30r over the 2 h '
        'lookback ending at the known row t')
COND = ('23 <= ws60r[t] <= 77 AND trough: min(ws30r[t-2h..t]) > 50 -> over77; '
        'peak: max(ws30r[t-2h..t]) < 50 -> under23')
YES = ('on BOTH tables: precision >= base (idea 13 base: ws60r in-fence, ws30r on the predicted side of 50 at t, '
       'fast-line extremum) + 0.10, events_predicted >= 8, held >= 5 of 7 days')


def side2h(d, i, k, line='ws30r', lvl=50):
    lo = roll(d[line], d['lb'], np.nanmin)[i]; hi = roll(d[line], d['lb'], np.nanmax)[i]
    return ((k == H.OVER) & (lo > lvl)) | ((k == H.UNDER) & (hi < 100 - lvl))


def gen(d):
    i, k, v = fast_ex(d)
    m = basem(d, i, k) & side2h(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, v = fast_ex(d)
    return i[basem(d, i, k)], k[basem(d, i, k)]


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i15.py')
