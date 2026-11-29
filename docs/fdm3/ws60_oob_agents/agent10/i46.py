"""idea 46: the far-half combo of the two x-axis positions: idea 39 (trigger and ws15r troughs within 120 min) OR
idea 45 (ws30r stretch older than 120 min), both inside idea 34's set. NOTE written before the run: the counts are
implied by ideas 39 and 45 (both had no wrong prediction; union of their events = 13 on each table). The entry
records the combo with its own counts and per-day numbers."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig, aligned
from i34 import same3
from i44 import young

N = 46
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when the latest known extrema of '
        'ws10r, ws15r and ws30r are troughs AND (the trigger and ws15r trough rows lie within 120 min of each other OR '
        'ws30r crossed over 50 more than 120 min before the known row); peak mirror with ws60r in 50..77 '
        '(counts implied by ideas 39 and 45 before the run)')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50, row = argmin / argmax of the 2 h '
        'lookback after the previous extremum); latest known extremum at t = last one with known row <= t')
COND = ('23 <= ws60r[t] < 50 AND latest ws10r/ws15r/ws30r extrema troughs AND (|trigger row - ws15r trough row| <= '
        '120 min OR t - latest ws30r cross over 50 > 120 min) -> over77; peak mirror with ws60r in 50..77')
YES = ('on BOTH tables: precision >= 0.99, events_predicted >= 12 of 17, held >= 6 of 7 days (implied before the run: '
       'expected yes)')


def gen(d):
    i, k, r = trig(d)
    m = X.far(d, i, k) & same3(d, i, k) & (aligned(d, i, k, r, span_min=120, lines=('ws15r',)) | ~young(d, i, k))
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    m = X.far(d, i, k)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] >= 0.99 and R[k]['events_predicted'] >= 12 and R[k]['days_held'] >= 6
               for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
