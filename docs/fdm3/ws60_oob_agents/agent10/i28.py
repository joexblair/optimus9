"""idea 28: the kind of the last ws60r-to-oob. A fast-line trough predicts over77 when the last ws60r-to-oob (at a
row <= t) was an under23; a peak predicts under23 when the last one was an over77."""
import numpy as np
import h10 as H
import h10x as X

N = 28
IDEA = ('a trough of ws3r/ws5r/ws10r predicts over77 when the last ws60r-to-oob before it was an under23; a peak '
        'predicts under23 when the last ws60r-to-oob was an over77 (no level condition)')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('fast-line extremum: cross rule (known at the cross back over / under 50, value from the 2 h lookback after '
        'the previous extremum). Last ws60r-to-oob = data.py events() (50-crossed) at a row <= t')
COND = 'trough: last ws60r-to-oob at row <= t is under23 -> over77; peak: last is over77 -> under23'
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum) + 0.10 AND precision >= 0.95, '
       'events_predicted >= 15 of 17, held >= 5 of 7 days')


def gen(d):
    i, k, v = X.fast_ex(d)
    m = d['last_ev'][i] == -k
    return i[m], k[m]


def base(d):
    i, k, v = X.fast_ex(d)
    return i, k


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 15, 5, prec=0.95))
