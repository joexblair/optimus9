"""idea 60: idea 59 with ws10r and ws15r dropped from the line states: far half + ws60r seam step toward the
predicted side + ws30r's latest known extremum the predicted kind."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
from i34 import same3

N = 60
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws60r\'s step on its latest '
        '60-min seam row was up AND ws30r\'s latest known extremum is a trough; peak mirror on 50..77 -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50); latest known extremum at t = last one '
        'with known row <= t. Seam step = ws60r[s] - ws60r[s-1], s = latest row at or before t holding a 60-min seam')
COND = 'idea 55 condition AND ws30r latest known extremum the predicted kind'
YES = ('on BOTH tables: precision >= 0.97, events_predicted >= 15 of 17, held >= 6 of 7 days, median lead >= 260 min '
       '(idea 59: 1.000, 15 events, 237 / 237)')


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    m = X.far(d, i, k) & (X.sg(k) * st > 0) & same3(d, i, k, lines=('ws30r',))
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    m = X.far(d, i, k)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.97 and R[k]['events_predicted'] >= 15
               and R[k]['days_held'] >= 6 and R[k]['median_lead_min'] >= 260 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
