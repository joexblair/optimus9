"""idea 50: ws15r's own position on the x axis. Inside idea 34's set, ws15r crossed over 50 MORE than 120 min before
the known row (an old ws15r stretch); peak mirror with its cross under 50."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig
from i34 import same3
from i44 import young

N = 50
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when the latest known extrema of '
        'ws10r, ws15r and ws30r are troughs and ws15r crossed over 50 more than 120 min before the known row; peak '
        'mirror with ws60r in 50..77 and ws15r\'s cross under 50')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50); latest known extremum at t = last one '
        'with known row <= t; ws15r cross over 50 = ws15r[r-1] <= 50 < ws15r[r], the latest such r <= t')
COND = ('idea 34 condition AND trough: t - (latest ws15r cross over 50) > 120 min -> over77; peak: t - (latest ws15r '
        'cross under 50) > 120 min -> under23')
YES = ('on BOTH tables: precision >= 0.95 AND precision >= base at level (every ws3r/ws5r/ws10r extremum on the far '
       'half) + 0.10, events_predicted >= 10 of 17, held >= 5 of 7 days')


def gen(d):
    i, k, r = trig(d)
    m = X.far(d, i, k) & same3(d, i, k) & ~young(d, i, k, line='ws15r')
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    m = X.far(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 10, 5, prec=0.95))
