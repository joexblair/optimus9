"""idea 37: idea 34 with the ws10r, ws15r and ws30r extrema known by the turn rule (10 points off the running
extremum since the cross of 50) instead of at the cross back over 50 - the same state, known earlier."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig

N = 37
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when the latest known extrema of '
        'ws10r, ws15r and ws30r are troughs, each known by the turn rule (10 points up from its running min since '
        'its cross under 50); peak mirror with ws60r in 50..77')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('trigger: cross rule for ws3r/ws5r/ws10r. ws10r/ws15r/ws30r state: turn rule dp 10 - a trough is known at the '
        'first row 10 points above the running min since the cross under 50 (or at the cross back over 50 if that '
        'comes first), value = min of the 2 h lookback after the previous extremum; peak mirror')
COND = ('trough: 23 <= ws60r[t] < 50 AND latest turn-rule extremum of ws10r, ws15r, ws30r at t are troughs -> over77; '
        'peak mirror: 50 < ws60r[t] <= 77, all three latest are peaks -> under23')
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum known with ws60r on that far half) '
       '+ 0.10, events_predicted >= 8 of 17, held >= 5 of 7 days, AND median lead > idea 34\'s (238 / 237 min)')
ST = {}


def tstates(d):
    if d['k'] not in ST:
        ST[d['k']] = {ln: H.state(d, H.extrema(d, ln, 'turn')) for ln in ('ws10r', 'ws15r', 'ws30r')}
    return ST[d['k']]


def gen(d):
    i, k, r = trig(d)
    S = tstates(d)
    m = X.far(d, i, k)
    for ln in ('ws10r', 'ws15r', 'ws30r'):
        m &= S[ln]['kind'][i] == k
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    m = X.far(d, i, k)
    return i[m], k[m]


def yes(R):
    f = X.lev_yes(0.10, 8, 5)
    return f(R) and R['1min']['median_lead_min'] > 238 and R['3min']['median_lead_min'] > 237


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
