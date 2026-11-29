"""idea 24: idea 21's condition with the fast-line extremum found by the turn rule (dp 10) in place of the cross rule."""
import numpy as np
import h10 as H
from i13 import fast_ex
from i09 import pos
from i11 import infence
from i15 import side2h

N = 24
IDEA = ('idea 21 (ws60r inside 23..77, ws30r >= 65, ws30r above 50 for the 2 h lookback) with the ws3r/ws5r/ws10r '
        'extremum known by the turn rule (10 points off its running extremum) instead of at the cross back over 50')
RULE = ('turn rule, dp 10, for ws3r, ws5r, ws10r: after a cross under 50 (row a), the trough is known at the first row '
        't where the line >= running min since a + 10 (or the cross back over 50 if first); value = min of the 2 h '
        'lookback ending at t, after the previous extremum. Peak mirror')
COND = ('23 <= ws60r[t] <= 77 AND trough: ws30r[t] >= 65 AND min(ws30r[t-2h..t]) > 50 -> over77; '
        'peak: ws30r[t] <= 35 AND max(ws30r[t-2h..t]) < 50 -> under23')
YES = ('on BOTH tables: precision >= 0.97 AND median lead (all predicted events) >= idea 21 + 5 min (1min 144.0, '
       '3min 154.5) AND events_predicted >= 20')
REF = {'1min': 144.0, '3min': 154.5}


def ctx_turn(d):
    i, k, v = fast_ex(d, 'turn')
    m = infence(d, i) & pos(d, i, k, lines=('ws30r',))
    return i[m], k[m], v[m]


def gen(d):
    i, k, v = ctx_turn(d)
    m = side2h(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, v = ctx_turn(d)
    return i, k


def yes(R):
    return all(R[k]['precision'] >= 0.97 and (R[k]['median_lead_min'] or 0) >= REF[k] + 5
               and R[k]['events_predicted'] >= 20 for k in REF)


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i24.py', yes_fn=yes)
