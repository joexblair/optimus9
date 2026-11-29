"""idea 13: depth of ws30r's 2 h trough. ws30r back above 50 after a deep trough (2 h lookback min <= 20)."""
import numpy as np
import h10 as H
from i02 import all_ex
from i11 import infence

N = 13
IDEA = ('with ws60r inside 23..77 and ws30r on the predicted side of 50, a trough of ws3r/ws5r/ws10r predicts over77 '
        'when ws30r\'s trough (the min of its 2 h lookback) is <= 20 (peak mirror: ws30r < 50, its 2 h max >= 80)')
RULE = ('fast-line extremum: cross rule (as idea 1) for ws3r, ws5r, ws10r. ws30r trough = min of ws30r over the 2 h '
        'lookback ending at the known row t (rows t-2h..t), known at t')
COND = ('23 <= ws60r[t] <= 77 AND trough: ws30r[t] > 50 AND min(ws30r[t-2h..t]) <= 20 -> over77; '
        'peak: ws30r[t] < 50 AND max(ws30r[t-2h..t]) >= 80 -> under23')
YES = ('on BOTH tables: precision >= base (same without the depth condition) + 0.10, events_predicted >= 8, '
       'held >= 5 of 7 days')
FAST = ('ws3r', 'ws5r', 'ws10r')


def roll(x, lb, fn):
    from numpy.lib.stride_tricks import sliding_window_view as sw
    pad = np.r_[np.full(lb, np.nan), x]
    win = sw(pad, lb + 1)
    return fn(win, axis=1)


def fast_ex(d, rule='cross'):
    I, K, V = [], [], []
    for ln in FAST:
        e = H.extrema(d, ln, rule)
        I.append(e['known']); K.append(e['kind']); V.append(e['val'])
    return np.concatenate(I), np.concatenate(K), np.concatenate(V)


def basem(d, i, k):
    sg = np.where(k == H.OVER, 1, -1)
    return infence(d, i) & (sg * (d['ws30r'][i] - 50) > 0)


def gen(d):
    i, k, v = fast_ex(d)
    lo = roll(d['ws30r'], d['lb'], np.nanmin)[i]; hi = roll(d['ws30r'], d['lb'], np.nanmax)[i]
    m = basem(d, i, k) & (((k == H.OVER) & (lo <= 20)) | ((k == H.UNDER) & (hi >= 80)))
    return i[m], k[m]


def base(d):
    i, k, v = fast_ex(d)
    m = basem(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i13.py')
