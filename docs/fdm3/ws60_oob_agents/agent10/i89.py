"""idea 89: idea 81's condition with ws30r alone as the trigger line (the slowest line on his list)."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import h10z as Z
from i80 import med

N = 89
IDEA = ('a ws30r trough known while ws60r is in 23..77 predicts over77 when ws60r\'s latest 60-min seam step was up by '
        'at least the table median; ws30r peak mirror -> under23')
LINES = ['ws30r', 'ws60r']
RULE = 'cross rule on ws30r (known at its cross back over / under 50). Seam step as idea 81 (median 6.824 / 6.710)'
COND = '23 <= ws60r[t] <= 77 AND sg * ws60r seam step >= median'
YES = 'on BOTH tables: precision >= 0.93, events_predicted >= 12 of 17, held >= 6 of 7 days'


def trig(d, rule='cross'):
    i, k, r, v, l = Y.ex_rows(d, ('ws30r',), rule)
    return i, k


def gen(d):
    i, k = trig(d)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    m = X.infence(d, i) & (X.sg(k) * st >= med(d))
    return i[m], k[m]


def base(d):
    i, k = trig(d)
    m = X.infence(d, i)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.93 and R[k]['events_predicted'] >= 12
               and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
