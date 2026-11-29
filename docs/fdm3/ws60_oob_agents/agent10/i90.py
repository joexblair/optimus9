"""idea 90: idea 81 plus the HIS 1129 '50-crossed' condition read causally on ws60r at the prediction row: a trough
(over77) is kept only when ws60r has been under 50 at some row since its last cross over 77; a peak (under23) only
when ws60r has been over 50 since its last cross under 23 (h10y.recross on the whole fence)."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import h10z as Z
from i80 import med

N = 90
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..77 predicts over77 when ws60r\'s latest 60-min seam step '
        'was up by at least the table median AND ws60r has been under 50 at some row since its last cross over 77; peak '
        'mirror (step down by the median or more, ws60r over 50 since its last cross under 23) -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('cross rule on the trigger. Seam step as idea 81 (median 6.824 / 6.710). ws60r crosses of 77 / 23 = every '
        'cross at the table rows; row 0 when none yet')
COND = 'idea 81 condition AND recross (ws60r crossed 50 since its last cross of the predicted kind\'s fence)'
YES = 'on BOTH tables: precision >= 0.96, events_predicted == 17 of 17, held >= 6 of 7 days'


def gen(d):
    i, k = Z.fast(d)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    m0 = X.infence(d, i) & (X.sg(k) * st >= med(d))
    i, k = i[m0], k[m0]
    m = Y.recross(d, i, k)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.96 and R[k]['events_predicted'] == 17
               and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_fence, yes)
