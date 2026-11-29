"""idea 27: ws60r's own trough depth. A fast-line trough known while ws60r is below 50 and ws60r's running trough
since its last cross under 50 is under 23 -> over77 (peak mirror). Extends idea 26 from 'ws60r < 23 now' to 'ws60r
went under 23 and has not crossed 50 since'."""
import numpy as np
import h10 as H
import h10x as X

N = 27
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is below 50 predicts over77 when ws60r\'s own trough since its '
        'last cross under 50 (running min) is under 23; peak mirror: ws60r above 50 and its running peak since its '
        'last cross over 50 is over 77 -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('fast-line extremum: cross rule (known at the cross back over / under 50, value = min / max of the 2 h '
        'lookback after the previous extremum). ws60r trough: the running min of ws60r from its last cross under 50 '
        'to row t, known at t (peak: running max from its last cross over 50)')
COND = ('trough: ws60r[t] < 50 AND min(ws60r[last cross under 50 .. t]) < 23 -> over77; '
        'peak: ws60r[t] > 50 AND max(ws60r[last cross over 50 .. t]) > 77 -> under23')
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum) + 0.10 AND precision >= 0.98, '
       'events_predicted >= 15 of 17 (idea 26 had 14), held >= 5 of 7 days')


def w60deep(d, i, k, lo=23):
    s, st, ext = X.side_run(d, 'ws60r')
    return ((k == H.OVER) & (s[i] < 0) & (ext[i] < lo)) | ((k == H.UNDER) & (s[i] > 0) & (ext[i] > 100 - lo))


def gen(d):
    i, k, v = X.fast_ex(d)
    m = w60deep(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, v = X.fast_ex(d)
    return i, k


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 15, 5, prec=0.98))
