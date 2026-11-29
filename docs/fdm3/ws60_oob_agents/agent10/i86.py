"""idea 86: idea 81 with the seam step carried: ANY ws60r 60-min seam step toward the predicted side of at least the
table median since ws60r's latest cross of 23 or 77 (either direction), not only the latest seam step. Aimed at the
lead."""
import numpy as np
import h10 as H
import h10x as X
import h10z as Z
from i80 import med

N = 86
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..77 predicts over77 when, since ws60r\'s latest cross of '
        '23 or 77 (either direction), at least one ws60r 60-min seam step was up by the table median or more; peak '
        'mirror (a step down by the median or more) -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('cross rule on the trigger. Seam steps = ws60r[s] - ws60r[s-1] over the 60-min seam rows s from ws60r\'s '
        'latest cross of 23 or 77 to t. Median 6.824 / 6.710 (idea 80)')
COND = '23 <= ws60r[t] <= 77 AND max toward-step since the fence cross >= median'
YES = ('on BOTH tables: precision >= 0.93, events_predicted == 17 of 17, held >= 6 of 7 days, median lead >= 260 min '
       '(idea 81: 237 / 237)')


def gen(d):
    i, k = Z.fast(d)
    m0 = X.infence(d, i)
    i, k = i[m0], k[m0]
    a = Z.fence_cross_row(d)[i]
    ms = Z.max_step_since(d, 'ws60r', 60, i, k, a)
    m = ms >= med(d)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.93 and R[k]['events_predicted'] == 17
               and R[k]['days_held'] >= 6 and R[k]['median_lead_min'] >= 260 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_fence, yes)
