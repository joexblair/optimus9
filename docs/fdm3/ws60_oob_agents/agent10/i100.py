"""idea 100: idea 91's full-range rule with ws10r alone as the trigger (ws3r alone was idea 95), to compare the single
trigger lines on reliability and lead."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import h10z as Z
from i80 import med

N = 100
IDEA = ('a ws10r trough predicts over77 when ws60r is under 23 at the known row, OR when ws60r is in 23..77 with its '
        'latest 60-min seam step up by the table median or more and ws60r under 50 at some row since its last cross '
        'over 77; ws10r peak mirror -> under23')
LINES = ['ws10r', 'ws60r']
RULE = 'cross rule on ws10r (known at its cross back over / under 50). Seam step as idea 81 (median 6.824 / 6.710)'
COND = 'beyond the far fence OR (in fence AND sg * seam step >= median AND recross)'
YES = 'on BOTH tables: precision >= 0.98, events_predicted >= 15 of 17, held 7 of 7 days, median lead >= 450 min'


def trig(d):
    i, k, r, v, l = Y.ex_rows(d, ('ws10r',))
    return i, k


def gen(d):
    i, k = trig(d)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    a = X.beyond(d, i, k)
    b = X.infence(d, i) & (X.sg(k) * st >= med(d))
    b[b] = Y.recross(d, i[b], k[b])
    m = a | b
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.98 and R[k]['events_predicted'] >= 15
               and R[k]['days_held'] == 7 and R[k]['median_lead_min'] >= 450 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, trig, yes)
