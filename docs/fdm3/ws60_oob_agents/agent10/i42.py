"""idea 42: the combo of idea 26 (beyond the far fence) and idea 39 (far half, trigger and ws15r troughs within 120
min, ws10r/ws15r/ws30r latest troughs). A prediction is made when either holds."""
import numpy as np
import h10 as H
import h10x as X
from i30 import trig, aligned
from i34 import same3

N = 42
IDEA = ('a trough of ws3r/ws5r/ws10r predicts over77 when ws60r is under 23 (idea 26) OR when ws60r is in 23..50 and '
        'ws10r/ws15r/ws30r latest extrema are troughs with the trigger and ws15r trough rows within 120 min (idea 39); '
        'peak mirror')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50, row = argmin / argmax of the 2 h '
        'lookback after the previous extremum); latest known extremum at t = last one with known row <= t')
COND = ('trough: ws60r[t] < 23 OR (23 <= ws60r[t] < 50 AND latest ws10r/ws15r/ws30r extrema troughs AND |trigger '
        'row - ws15r trough row| <= 120 min) -> over77; peak mirror (ws60r > 77, or 50..77 with peaks)')
YES = ('on BOTH tables: precision >= 0.99, events_predicted >= 15 of 17 (idea 26 has 14), held >= 6 of 7 days, '
       'median lead >= 500 min')


def gen(d):
    i, k, r = trig(d)
    m = X.beyond(d, i, k) | (X.far(d, i, k) & same3(d, i, k) & aligned(d, i, k, r, span_min=120, lines=('ws15r',)))
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    return i, k


def yes(R):
    return all(R[k]['precision'] >= 0.99 and R[k]['events_predicted'] >= 15 and R[k]['days_held'] >= 6
               and R[k]['median_lead_min'] >= 500 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
