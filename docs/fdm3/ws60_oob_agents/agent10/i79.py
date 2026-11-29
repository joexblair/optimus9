"""idea 79: ws60r's last TWO 60-min seam steps both toward the predicted side, far half (idea 55 used only the latest
one)."""
import numpy as np
import h10 as H
import h10x as X
import h10z as Z

N = 79
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws60r\'s steps on BOTH of its '
        'latest two 60-min seam rows were up (> 0); peak mirror on 50..77 (both steps down) -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('cross rule on the trigger. Seam steps = ws60r[s] - ws60r[s-1] for the latest two rows s at or before t that '
        'hold a 60-min seam')
COND = 'far half AND both latest ws60r seam steps toward the predicted side'
YES = ('on BOTH tables: precision >= idea 55\'s precision + 0.05 (0.842 / 0.814), events_predicted >= 12 of 17, held '
       '>= 6 of 7 days')


def gen(d):
    i, k = Z.fast(d)
    s = Z.seam_steps(d, 'ws60r', 60, 2)[i]
    g = X.sg(k)
    m = X.far(d, i, k) & (g * s[:, 0] > 0) & (g * s[:, 1] > 0)
    return i[m], k[m]


def yes(R):
    th = {'1min': 0.842, '3min': 0.814}
    return all(R[k]['precision'] is not None and R[k]['precision'] >= th[k] and R[k]['events_predicted'] >= 12
               and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_far, yes)
