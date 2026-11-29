"""idea 33: idea 32's line positioning with NO ws60r condition (the other lines only)."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig, aligned, states

N = 33
IDEA = ('a trough of ws3r/ws5r/ws10r predicts over77 when the latest known extrema of ws10r, ws15r and ws30r are '
        'troughs and the trigger, ws10r and ws15r trough rows lie within 120 min of each other; peak mirror; no '
        'ws60r condition')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r']
RULE = ('cross rule for every line (known at the cross back over / under 50, row = argmin / argmax of the 2 h '
        'lookback after the previous extremum); latest known extremum at t = last one with known row <= t')
COND = ('trough: latest extremum of ws10r, ws15r, ws30r are troughs AND max - min of the trigger, ws10r and ws15r '
        'trough rows <= 120 min -> over77; peak mirror')
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum) + 0.10, events_predicted >= 8 '
       'of 17, held >= 5 of 7 days')


def cond(d, i, k, r):
    S = states(d)
    return aligned(d, i, k, r, span_min=120, lines=('ws10r', 'ws15r')) & (S['ws30r']['kind'][i] == k)


def gen(d):
    i, k, r = trig(d)
    m = cond(d, i, k, r)
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    return i, k


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 8, 5))
