"""idea 98: the x-axis order of ideas 92 and 97 together: ws15r AND ws30r each crossed 50 toward the predicted side
after ws60r's latest cross of 50 away from it, far half."""
import numpy as np
import h10 as H
import h10x as X
import h10z as Z
from i97 import order

N = 98
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when the latest cross over 50 of '
        'ws15r AND of ws30r are both at later rows than ws60r\'s latest cross under 50; peak mirror on 50..77 -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = 'cross rule on the trigger. Latest cross rows of ws15r, ws30r and ws60r at or before t'
COND = 'far half AND order(ws15r) AND order(ws30r)'
YES = ('on BOTH tables: precision >= idea 92\'s + 0.05 (0.755 / 0.828), events_predicted >= 12 of 17, held >= 6 of 7 '
       'days')


def gen(d):
    i, k = Z.fast(d)
    m = X.far(d, i, k) & order(d, i, k, 'ws15r') & order(d, i, k, 'ws30r')
    return i[m], k[m]


def yes(R):
    th = {'1min': 0.755, '3min': 0.828}
    return all(R[k]['precision'] is not None and R[k]['precision'] >= th[k] and R[k]['events_predicted'] >= 12
               and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_far, yes)
