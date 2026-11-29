"""idea 68: idea 67 (ws60r seam step over the whole fence) plus idea 34's line states (ws10r, ws15r, ws30r latest
known extrema the predicted kind): idea 59 extended from the far half to the whole fence, with no re-cross
condition."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
from i34 import same3

N = 68
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..77 predicts over77 when ws60r\'s latest 60-min seam '
        'step was up AND the latest known extrema of ws10r, ws15r and ws30r are troughs; peak mirror -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50); latest known extremum at t = last one '
        'with known row <= t. Seam step = ws60r[s] - ws60r[s-1], s = latest row at or before t holding a 60-min seam')
COND = 'idea 67 condition AND idea 34 line states'
YES = ('on BOTH tables: precision >= 0.97, events_predicted >= 16 of 17, held >= 6 of 7 days (idea 59 on the far half: '
       '1.000, 15 events)')


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    m = X.infence(d, i) & (X.sg(k) * st > 0) & same3(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    m = X.infence(d, i)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.97 and R[k]['events_predicted'] >= 16
               and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
