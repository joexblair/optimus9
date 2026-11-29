"""idea 78: steered by 76 / 77 (the ws15r and ws10r seam steps TOWARD were under base): idea 55 (far half + ws60r seam
step toward) kept only when ws15r's latest 15-min seam step points AWAY from the predicted side."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import h10z as Z

N = 78
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws60r\'s step on its latest '
        '60-min seam row was up (> 0) AND ws15r\'s step on its latest 15-min seam row was down (< 0); peak mirror on '
        '50..77 (ws60r step down, ws15r step up) -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws60r']
RULE = ('cross rule on the trigger. Seam step = x[s] - x[s-1], s = latest row at or before t holding a seam of the '
        'line\'s own TF (60 min for ws60r, 15 min for ws15r)')
COND = 'far half AND ws60r seam step toward AND ws15r seam step away'
YES = ('on BOTH tables: precision >= idea 55\'s precision + 0.05 (0.842 / 0.814), events_predicted >= 12 of 17, held '
       '>= 6 of 7 days')


def gen(d):
    i, k = Z.fast(d)
    s60 = Y.seam_step(d, 'ws60r', 60)[i]
    s15 = Y.seam_step(d, 'ws15r', 15)[i]
    m = X.far(d, i, k) & (X.sg(k) * s60 > 0) & (X.sg(k) * s15 < 0)
    return i[m], k[m]


def yes(R):
    th = {'1min': 0.792 + 0.05, '3min': 0.764 + 0.05}
    return all(R[k]['precision'] is not None and R[k]['precision'] >= th[k] and R[k]['events_predicted'] >= 12
               and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_far, yes)
