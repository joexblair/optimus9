"""idea 44: a line's own position on the x axis. Inside idea 34's set, ws30r's latest cross over 50 is within 120 min
(the 2 h lookback) before the known row t (peak mirror: its cross under 50)."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig
from i34 import same3

N = 44
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when the latest known extrema of '
        'ws10r, ws15r and ws30r are troughs and ws30r crossed over 50 no more than 120 min before the known row; peak '
        'mirror with ws60r in 50..77 and ws30r\'s cross under 50')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50); latest known extremum at t = last one '
        'with known row <= t; ws30r cross over 50 = ws30r[r-1] <= 50 < ws30r[r], the latest such r <= t')
COND = ('idea 34 condition AND trough: t - (latest ws30r cross over 50) <= 120 min -> over77; peak: t - (latest ws30r '
        'cross under 50) <= 120 min -> under23')
YES = ('on BOTH tables: precision >= idea 34 precision on that table + 0.05 (0.868 / 0.891), events_predicted >= 12 '
       'of 17, held >= 5 of 7 days')
P34 = {'1min': 0.8675, '3min': 0.8909}


def young(d, i, k, line='ws30r', mins=120):
    up = X.last_cross_row(d, line, True)[i]; dn = X.last_cross_row(d, line, False)[i]
    c = np.where(k == H.OVER, up, dn)
    return (c >= 0) & ((i - c) * d['step'] <= mins)


def gen(d):
    i, k, r = trig(d)
    m = X.far(d, i, k) & same3(d, i, k) & young(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    m = X.far(d, i, k)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= P34[k] + 0.05 and R[k]['events_predicted'] >= 12
               and R[k]['days_held'] >= 5 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
