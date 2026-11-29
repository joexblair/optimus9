"""idea 73: the depth of ws60r's own last extremum (brief point 2). Inside the fence, a fast-line trough predicts
over77 when ws60r's latest known extremum (turn rule, dp 10) is a trough deeper than 23; a peak predicts under23 when
ws60r's latest known extremum is a peak above 77."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y

N = 73
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..77 predicts over77 when ws60r\'s latest known '
        'extremum (turn rule) is a trough with value < 23; peak mirror: ws60r\'s latest known extremum is a peak with '
        'value > 77 -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('trigger: cross rule (known at the cross back over / under 50). ws60r extremum: turn rule, dp 10 (known at the '
        'first row 10 points off the running min / max since its cross of 50, or at the cross back if first; value = '
        'min / max of the 2 h lookback, rows after the previous extremum); latest known at t = last with known row <= t')
COND = 'trough: 23 <= ws60r[t] <= 77 AND ws60r latest extremum a trough with value < 23 -> over77; peak mirror (> 77)'
YES = ('on BOTH tables: precision >= 0.97, events_predicted >= 12 of 17, held >= 6 of 7 days, median lead >= 400 min')

_S = {}


def w_state(d):
    if d['k'] not in _S:
        _S[d['k']] = H.state(d, H.extrema(d, 'ws60r', 'turn'))
    return _S[d['k']]


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    S = w_state(d)
    deep = np.where(k == H.OVER, S['val'][i] < 23, S['val'][i] > 77)
    m = X.infence(d, i) & (S['kind'][i] == k) & deep
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    m = X.infence(d, i)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.97 and R[k]['events_predicted'] >= 12
               and R[k]['days_held'] >= 6 and R[k]['median_lead_min'] >= 400 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
