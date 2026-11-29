"""idea 45: the complement of idea 44 inside idea 34's set: ws30r crossed over 50 MORE than 120 min before the known
row (an old ws30r stretch). NOTE written before the run: its precision is already implied by ideas 34 and 44 (34 - 44
= 34/34 on 1-min, 20/20 on 3-min), so the yes_if tests what is not known: events, days held and lead."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig
from i34 import same3
from i44 import young

N = 45
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when the latest known extrema of '
        'ws10r, ws15r and ws30r are troughs and ws30r crossed over 50 MORE than 120 min before the known row; peak '
        'mirror with ws60r in 50..77 (precision implied by ideas 34 and 44 before the run: 34/34, 20/20)')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50); latest known extremum at t = last one '
        'with known row <= t; ws30r cross over 50 = ws30r[r-1] <= 50 < ws30r[r], the latest such r <= t')
COND = ('idea 34 condition AND trough: t - (latest ws30r cross over 50) > 120 min -> over77; peak: t - (latest ws30r '
        'cross under 50) > 120 min -> under23')
YES = ('on BOTH tables: precision >= 0.97, events_predicted >= 10 of 17, held >= 5 of 7 days, median lead >= idea 39 '
       '(258 on 1-min, 247.5 on 3-min)')
L39 = {'1min': 258.0, '3min': 247.5}


def gen(d):
    i, k, r = trig(d)
    m = X.far(d, i, k) & same3(d, i, k) & ~young(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    m = X.far(d, i, k)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.97 and R[k]['events_predicted'] >= 10
               and R[k]['days_held'] >= 5 and R[k]['median_lead_min'] >= L39[k] for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
