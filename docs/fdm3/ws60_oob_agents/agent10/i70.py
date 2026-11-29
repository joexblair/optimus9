"""idea 70: ws60r's own position on the x axis: on the far half, the time since ws60r's last cross of 50 (its cross
under 50 for a trough, over 50 for a peak) is more than 120 min (the brief's 2 h lookback)."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y

N = 70
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws60r crossed under 50 more '
        'than 120 min before the known row; peak mirror on 50..77 (ws60r crossed over 50 more than 120 min before) '
        '-> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('cross rule on the trigger (known at the cross back over / under 50). ws60r cross under 50 = ws60r[r-1] >= 50 '
        '> ws60r[r], the latest such r <= t (over 50 mirror)')
COND = 'trough: 23 <= ws60r[t] < 50 AND t - (latest ws60r cross under 50) > 120 min -> over77; peak mirror'
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum on the far half) + 0.10, '
       'events_predicted >= 8 of 17, held >= 5 of 7 days')


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    dn = X.last_cross_row(d, 'ws60r', up=False)[i]; up = X.last_cross_row(d, 'ws60r', up=True)[i]
    c = np.where(k == H.OVER, dn, up)
    m = X.far(d, i, k) & (c >= 0) & ((i - c) * d['step'] > 120)
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    m = X.far(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 8, 5))
