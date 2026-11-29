"""idea 71: idea 70 (ws60r's stretch on its side of 50 older than 120 min, far half) plus idea 55's ws60r seam step
toward the predicted side."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import i70

N = 71
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws60r crossed under 50 more '
        'than 120 min before the known row AND ws60r\'s latest 60-min seam step was up; peak mirror on 50..77 -> '
        'under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('cross rule on the trigger (known at the cross back over / under 50). ws60r cross of 50 as in idea 70. Seam '
        'step = ws60r[s] - ws60r[s-1], s = latest row at or before t holding a 60-min seam')
COND = 'idea 70 condition AND seam step toward the predicted side'
YES = ('on BOTH tables: precision >= 0.95, events_predicted >= 12 of 17, held >= 6 of 7 days, median lead >= 280 min '
       '(idea 70: 0.715, 15 events, 304 / 303; idea 55: 0.792 / 0.764, 293 / 237)')


def gen(d):
    i, k = i70.gen(d)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    m = X.sg(k) * st > 0
    return i[m], k[m]


def base(d):
    return i70.base(d)


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.95 and R[k]['events_predicted'] >= 12
               and R[k]['days_held'] >= 6 and R[k]['median_lead_min'] >= 280 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
