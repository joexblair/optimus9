"""idea 39: idea 32 with ws10r taken out of the span: only the trigger trough and ws15r's latest trough must lie
within 120 min of each other on the x axis (ws10r, ws15r, ws30r latest extrema still troughs), ws60r far half."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig, aligned
from i34 import same3

N = 39
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when the latest known extrema of '
        'ws10r, ws15r and ws30r are troughs and the trigger trough row and ws15r\'s trough row lie within 120 min of '
        'each other; peak mirror with ws60r in 50..77')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50, row = argmin / argmax of the 2 h '
        'lookback after the previous extremum); latest known extremum at t = last one with known row <= t')
COND = ('trough: 23 <= ws60r[t] < 50 AND latest extremum of ws10r, ws15r, ws30r are troughs AND |trigger trough row - '
        'ws15r trough row| <= 120 min -> over77; peak mirror: 50 < ws60r[t] <= 77')
YES = ('on BOTH tables: precision >= 0.97 AND precision >= base at level (every ws3r/ws5r/ws10r extremum on the far '
       'half) + 0.10, events_predicted >= 10 of 17 (idea 32 had 8 / 9), held >= 5 of 7 days')


def gen(d):
    i, k, r = trig(d)
    m = X.far(d, i, k) & same3(d, i, k) & aligned(d, i, k, r, span_min=120, lines=('ws15r',))
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    m = X.far(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 10, 5, prec=0.97))
