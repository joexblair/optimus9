"""idea 81: idea 80's seam-step size rule on the whole fence (ws60r 23..77), as idea 67 was for idea 55."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import h10z as Z
from i80 import med

N = 81
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..77 predicts over77 when ws60r\'s step on its latest '
        '60-min seam row was up by at least the table\'s median absolute 60-min seam step; peak mirror (step down by at '
        'least the median) -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('cross rule on the trigger. Seam step = ws60r[s] - ws60r[s-1], s = latest row at or before t holding a 60-min '
        'seam. Median = median |step| over every 60-min seam row of the table (6.824 / 6.710)')
COND = '23 <= ws60r[t] <= 77 AND sign(step) toward AND |step| >= median'
YES = ('on BOTH tables: precision >= 0.93, events_predicted == 17 of 17, held >= 6 of 7 days (idea 67: 0.831 / 0.814, '
       '17 events)')


def gen(d):
    i, k = Z.fast(d)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    m = X.infence(d, i) & (X.sg(k) * st >= med(d))
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.93 and R[k]['events_predicted'] == 17
               and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_fence, yes)
