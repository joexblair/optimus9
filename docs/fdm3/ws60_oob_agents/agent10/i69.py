"""idea 69: the order of the lines on the y axis (their levels at the known row), on the far half: for a trough,
ws15r above ws30r above ws60r; for a peak, ws15r below ws30r below ws60r. (A level order, a different reading from
his x-axis note.)"""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y

N = 69
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws15r[t] > ws30r[t] > '
        'ws60r[t]; peak mirror on 50..77 with ws15r[t] < ws30r[t] < ws60r[t] -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = 'cross rule on the trigger (known at the cross back over / under 50, row = argmin / argmax of the 2 h lookback)'
COND = 'trough: 23 <= ws60r[t] < 50 AND ws15r[t] > ws30r[t] > ws60r[t] -> over77; peak mirror'
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum on the far half) + 0.10, '
       'events_predicted >= 8 of 17, held >= 5 of 7 days')


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    s = X.sg(k)
    a, b, c = d['ws15r'][i], d['ws30r'][i], d['ws60r'][i]
    m = X.far(d, i, k) & (s * (a - b) > 0) & (s * (b - c) > 0)
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    m = X.far(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 8, 5))
