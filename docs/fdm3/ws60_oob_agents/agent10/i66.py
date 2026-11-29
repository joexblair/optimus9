"""idea 66: idea 59 with every extremum known by the turn rule (dp 10): the trigger and the ws10r/ws15r/ws30r line
states. Idea 37 (turn-rule states, no seam step) had a lead of 324 / 306 but 45/68; does the ws60r seam step keep the
precision while the turn rule moves the prediction earlier?"""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y

N = 66
IDEA = ('a trough of ws3r/ws5r/ws10r known by the turn rule while ws60r is in 23..50 predicts over77 when ws60r\'s '
        'latest 60-min seam step was up AND the latest turn-rule extrema of ws10r, ws15r and ws30r are troughs; peak '
        'mirror on 50..77 -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('turn rule, dp 10, for every line: trough KNOWN at the first row 10 points above the running min since the '
        'cross under 50, or at the cross back over 50 if first; value = min of the 2 h lookback, rows after the '
        'previous extremum; peak mirror. Latest known extremum at t = last one with known row <= t. Seam step = '
        'ws60r[s] - ws60r[s-1], s = latest row at or before t holding a 60-min seam')
COND = 'trough: 23 <= ws60r[t] < 50 AND seam step > 0 AND ws10r/ws15r/ws30r latest turn-rule extrema troughs; mirror'
YES = ('on BOTH tables: precision >= 0.97, events_predicted >= 12 of 17, held >= 6 of 7 days, median lead >= 280 min '
       '(idea 59: 1.000, 15 events, 237 / 237)')

_S = {}


def tstates(d):
    if d['k'] not in _S:
        _S[d['k']] = {ln: H.state(d, H.extrema(d, ln, 'turn')) for ln in ('ws10r', 'ws15r', 'ws30r')}
    return _S[d['k']]


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST, rule='turn')
    st = Y.seam_step(d, 'ws60r', 60)[i]
    S = tstates(d)
    m = X.far(d, i, k) & (X.sg(k) * st > 0)
    for ln in ('ws10r', 'ws15r', 'ws30r'):
        m &= S[ln]['kind'][i] == k
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST, rule='turn')
    m = X.far(d, i, k)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.97 and R[k]['events_predicted'] >= 12
               and R[k]['days_held'] >= 6 and R[k]['median_lead_min'] >= 280 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
