"""idea 72: is it the seam? Idea 67 with the ws60r seam step replaced by ws60r's change over the last 60 min
(ws60r[t] - ws60r[t - 60 min], sign), over the whole fence."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y

N = 72
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..77 predicts over77 when ws60r[t] - ws60r[t - 60 '
        'min] > 0; peak mirror (< 0) -> under23 (idea 67 with a 60-min change in place of the seam step)')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = 'cross rule on the trigger (known at the cross back over / under 50)'
COND = 'trough: 23 <= ws60r[t] <= 77 AND ws60r[t] - ws60r[t - 60 min] > 0 -> over77; peak: < 0 -> under23'
YES = ('on BOTH tables: precision >= idea 67 precision on that table + 0.03 (0.861 / 0.844) AND events_predicted >= 15 '
       'of 17 AND held >= 6 of 7 days (yes = the plain 60-min change beats the seam step)')
P67 = {'1min': 0.8309, '3min': 0.8136}


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    ch = X.toward(d, i, k, mins=60)
    m = X.infence(d, i) & (ch > 0)
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    m = X.infence(d, i)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= P67[k] + 0.03 and R[k]['events_predicted'] >= 15
               and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
