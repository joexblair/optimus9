"""idea 32: idea 31 with ws30r's trough row taken out of the span: ws10r, ws15r and ws30r latest extrema are troughs,
and only the trigger, ws10r and ws15r trough rows must lie within 120 min of each other."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig, aligned, states

N = 32
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when the latest known extrema of '
        'ws10r, ws15r and ws30r are troughs and the trigger, ws10r and ws15r trough rows lie within 120 min of each '
        'other (ws30r\'s trough row may be anywhere); peak mirror with ws60r in 50..77')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50, row = argmin / argmax of the 2 h '
        'lookback after the previous extremum); latest known extremum at t = last one with known row <= t')
COND = ('trough: 23 <= ws60r[t] < 50 AND latest extremum of ws10r, ws15r, ws30r are troughs AND max - min of the '
        'trigger, ws10r and ws15r trough rows <= 120 min -> over77; peak mirror: 50 < ws60r[t] <= 77')
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum known with ws60r on that far half) '
       '+ 0.10, events_predicted >= 8 of 17, held >= 5 of 7 days')


def gen(d):
    i, k, r = trig(d)
    S = states(d)
    m = X.far(d, i, k) & aligned(d, i, k, r, span_min=120, lines=('ws10r', 'ws15r')) & (S['ws30r']['kind'][i] == k)
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    m = X.far(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 8, 5))
