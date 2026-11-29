"""idea 49: depth of multiple lines' last troughs (brief item 2). Inside idea 34's set, the latest troughs of ws15r
AND ws30r are both >= 20 (neither line's last trough went under 20). Peak mirror: both latest peaks <= 80."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig, states
from i34 import same3

N = 49
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when the latest known extrema of '
        'ws10r, ws15r and ws30r are troughs and the latest troughs of ws15r and ws30r are both >= 20; peak mirror '
        'with ws60r in 50..77 and the ws15r and ws30r latest peaks both <= 80')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line: trough value = min of the line over the 2 h lookback ending at its cross back over '
        '50, after its previous extremum; known at that cross. Peak mirror')
COND = ('idea 34 condition AND trough: ws15r latest trough value >= 20 AND ws30r latest trough value >= 20 -> over77; '
        'peak: ws15r and ws30r latest peak values <= 80 -> under23')
YES = ('on BOTH tables: precision >= idea 34 precision on that table + 0.05 (0.868 / 0.891), events_predicted >= 12 '
       'of 17, held >= 5 of 7 days')
P34 = {'1min': 0.8675, '3min': 0.8909}


def gen(d):
    i, k, r = trig(d)
    S = states(d)
    a, b = S['ws15r']['val'][i], S['ws30r']['val'][i]
    dep = ((k == H.OVER) & (a >= 20) & (b >= 20)) | ((k == H.UNDER) & (a <= 80) & (b <= 80))
    m = X.far(d, i, k) & same3(d, i, k) & dep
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
