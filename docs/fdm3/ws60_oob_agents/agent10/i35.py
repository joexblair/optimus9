"""idea 35: depth of ws30r's last trough inside idea 34's set: ws30r's latest known trough value >= 30 (a shallow
trough) -> over77; peak mirror: ws30r's latest peak value <= 70."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig, states
from i34 import same3

N = 35
IDEA = ('in idea 34\'s set (fast-line trough, ws10r/ws15r/ws30r latest extrema troughs, ws60r in 23..50), the depth '
        'of ws30r\'s latest trough: value >= 30 -> over77; peak mirror: ws30r latest peak value <= 70 -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line; ws30r trough value = min of ws30r over the 2 h lookback ending at its cross back '
        'over 50, after its previous extremum; known at that cross')
COND = 'idea 34 condition AND trough: ws30r latest trough value >= 30 -> over77; peak: ws30r latest peak value <= 70'
YES = ('on BOTH tables: precision >= idea 34 precision on that table + 0.05 (0.868 + 0.05 on 1-min, 0.891 + 0.05 on '
       '3-min), events_predicted >= 12 of 17, held >= 5 of 7 days')
P34 = {'1min': 0.8675, '3min': 0.8909}


def gen(d):
    i, k, r = trig(d)
    S = states(d)
    v = S['ws30r']['val'][i]
    m = X.far(d, i, k) & same3(d, i, k) & (((k == H.OVER) & (v >= 30)) | ((k == H.UNDER) & (v <= 70)))
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    m = X.far(d, i, k)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= P34[k] + 0.05 and R[k]['events_predicted'] >= 12
               and R[k]['days_held'] >= 5 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
