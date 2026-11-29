"""idea 40: order on the x axis instead of distance. Inside idea 34's set, the trigger trough sits at or after
ws15r's latest trough on the x axis (trigger row >= ws15r trough row), with no distance limit. Peak mirror."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig, states
from i34 import same3

N = 40
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when the latest known extrema of '
        'ws10r, ws15r and ws30r are troughs and the trigger trough row is at or after ws15r\'s trough row on the x '
        'axis (no distance limit); peak mirror with ws60r in 50..77')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50, row = argmin / argmax of the 2 h '
        'lookback after the previous extremum); latest known extremum at t = last one with known row <= t')
COND = ('trough: 23 <= ws60r[t] < 50 AND latest extremum of ws10r, ws15r, ws30r are troughs AND trigger trough row >= '
        'ws15r trough row -> over77; peak mirror: 50 < ws60r[t] <= 77, trigger peak row >= ws15r peak row')
YES = ('on BOTH tables: precision >= 0.95 AND precision >= base at level (every ws3r/ws5r/ws10r extremum on the far '
       'half) + 0.10, events_predicted >= 10 of 17, held >= 5 of 7 days')


def gen(d):
    i, k, r = trig(d)
    S = states(d)
    m = X.far(d, i, k) & same3(d, i, k) & (r >= S['ws15r']['row'][i])
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    m = X.far(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 10, 5, prec=0.95))
