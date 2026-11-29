"""idea 36: idea 32's line positioning (trigger, ws10r and ws15r troughs within 120 min, ws30r latest a trough) with
ws60r anywhere inside 23..77 instead of only its far half."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig
from i33 import cond

N = 36
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is inside 23..77 predicts over77 when the latest known extrema '
        'of ws10r, ws15r and ws30r are troughs and the trigger, ws10r and ws15r trough rows lie within 120 min of '
        'each other; peak mirror')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50, row = argmin / argmax of the 2 h '
        'lookback after the previous extremum); latest known extremum at t = last one with known row <= t')
COND = ('23 <= ws60r[t] <= 77 AND trough: latest extremum of ws10r, ws15r, ws30r are troughs AND max - min of the '
        'trigger, ws10r and ws15r trough rows <= 120 min -> over77; peak mirror')
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum known with ws60r inside 23..77) + '
       '0.10 AND precision >= 0.95, events_predicted >= 10 of 17, held >= 5 of 7 days')


def gen(d):
    i, k, r = trig(d)
    m = X.infence(d, i) & cond(d, i, k, r)
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    m = X.infence(d, i)
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 10, 5, prec=0.95))
