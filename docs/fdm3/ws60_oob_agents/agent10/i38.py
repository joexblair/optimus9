"""idea 38: idea 34 with all five lines: ws3r, ws5r, ws10r, ws15r and ws30r latest known extrema are all troughs
(peak mirror), ws60r far half."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig

N = 38
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when the latest known extrema of '
        'all five lines (ws3r, ws5r, ws10r, ws15r, ws30r) are troughs; peak mirror with ws60r in 50..77')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50, row = argmin / argmax of the 2 h '
        'lookback after the previous extremum); latest known extremum at t = last one with known row <= t')
COND = ('trough: 23 <= ws60r[t] < 50 AND latest extremum of each of the five lines at t is a trough -> over77; peak '
        'mirror: 50 < ws60r[t] <= 77, all five latest are peaks -> under23')
YES = ('on BOTH tables: precision >= idea 34 precision on that table + 0.05 (0.868 / 0.891), events_predicted >= 12 '
       'of 17, held >= 5 of 7 days')
P34 = {'1min': 0.8675, '3min': 0.8909}
ST = {}


def st5(d):
    if d['k'] not in ST:
        ST[d['k']] = {ln: H.state(d, H.extrema(d, ln)) for ln in H.LINES5}
    return ST[d['k']]


def all5(d, i, k):
    S = st5(d)
    m = np.ones(len(i), bool)
    for ln in H.LINES5:
        m &= S[ln]['kind'][i] == k
    return m


def gen(d):
    i, k, r = trig(d)
    m = X.far(d, i, k) & all5(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    m = X.far(d, i, k)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= P34[k] + 0.05 and R[k]['events_predicted'] >= 12
               and R[k]['days_held'] >= 5 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
