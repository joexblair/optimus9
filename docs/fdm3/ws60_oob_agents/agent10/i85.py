"""idea 85: idea 81 (whole fence, ws60r seam step toward >= median) plus ONE line state: ws30r's latest known
extremum is the predicted kind."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import h10z as Z
from i80 import med
from i34 import same3

N = 85
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..77 predicts over77 when ws60r\'s latest 60-min seam '
        'step was up by at least the table median AND ws30r\'s latest known extremum is a trough; peak mirror -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line; latest known extremum at t = last one with known row <= t. Seam step as idea 81 '
        '(median 6.824 / 6.710)')
COND = 'idea 81 condition AND ws30r latest extremum kind == predicted kind'
YES = 'on BOTH tables: precision >= 0.98, events_predicted >= 15 of 17, held >= 6 of 7 days'


def gen(d):
    i, k = Z.fast(d)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    m = X.infence(d, i) & (X.sg(k) * st >= med(d)) & same3(d, i, k, ('ws30r',))
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.98 and R[k]['events_predicted'] >= 15
               and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_fence, yes)
