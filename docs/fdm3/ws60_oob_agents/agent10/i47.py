"""idea 47: idea 46's line positioning on ws60r's NEAR half, where the predicted kind is still open. A fast-line
trough known while ws60r is in 50..77 and ws60r has been under 50 since the last ws60r cross over 77 (so an over77
can count) predicts over77 under idea 46's condition. Peak mirror: ws60r in 23..50, over 50 since the last cross under
23."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig, aligned
from i34 import same3
from i44 import young

N = 47
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 50..77, with ws60r under 50 at some row since its last '
        'cross over 77, predicts over77 when ws10r/ws15r/ws30r latest extrema are troughs AND (trigger and ws15r '
        'trough rows within 120 min OR ws30r crossed over 50 more than 120 min before); peak mirror on 23..50')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50, row = argmin / argmax of the 2 h '
        'lookback after the previous extremum); latest known extremum at t = last one with known row <= t. ws60r '
        'cross over 77 = ws60r[r-1] <= 77 < ws60r[r], every such cross, the latest r <= t')
COND = ('trough: 50 < ws60r[t] <= 77 AND min(ws60r[last cross over 77 .. t]) < 50 AND idea 46 positioning -> over77; '
        'peak: 23 <= ws60r[t] < 50 AND max(ws60r[last cross under 23 .. t]) > 50 AND idea 46 positioning -> under23')
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum on the near half with the same '
       'ws60r re-cross of 50) + 0.10 AND precision >= 0.90, events_predicted >= 5 of 17, held >= 4 of 7 days')


def recross(d, i, k):
    w = d['ws60r']
    n = len(w)
    c77 = np.flatnonzero((w[:-1] <= 77) & (w[1:] > 77)) + 1
    c23 = np.flatnonzero((w[:-1] >= 23) & (w[1:] < 23)) + 1
    out = np.zeros(len(i), bool)
    for j, (t, kk) in enumerate(zip(i, k)):
        c = c77 if kk == H.OVER else c23
        p = c[c <= t]
        a = p[-1] if len(p) else 0
        seg = w[a:t + 1]
        out[j] = (seg < 50).any() if kk == H.OVER else (seg > 50).any()
    return out


def near(d, i, k):
    w = d['ws60r'][i]
    return ((k == H.OVER) & (w > 50) & (w <= 77)) | ((k == H.UNDER) & (w >= 23) & (w < 50))


def gen(d):
    i, k, r = trig(d)
    m = near(d, i, k) & recross(d, i, k) & same3(d, i, k) & (aligned(d, i, k, r, span_min=120, lines=('ws15r',))
                                                              | ~young(d, i, k))
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    m = near(d, i, k) & recross(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 5, 4, prec=0.90))
