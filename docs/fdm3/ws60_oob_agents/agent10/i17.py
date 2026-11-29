"""idea 17: ws15r position alone (>= 65 / <= 35), ws60r in-fence, fast-line extremum (ws3r/ws5r/ws10r)."""
import numpy as np
import h10 as H
from i13 import fast_ex
from i09 import pos
from i11 import infence

N = 17
IDEA = ('with ws60r inside 23..77, a trough of ws3r/ws5r/ws10r predicts over77 when ws15r alone is >= 65 at the '
        'known row (peak: ws15r <= 35 -> under23); the faster line in place of idea 12\'s ws30r')
RULE = 'cross rule (as idea 1) for ws3r, ws5r, ws10r'
COND = '23 <= ws60r[t] <= 77 AND trough: ws15r[t] >= 65 -> over77; peak: ws15r[t] <= 35 -> under23'
YES = ('on BOTH tables: median lead of the earliest correct prediction >= idea 12 + 15 min (1min 201.0, 3min 204.0) '
       'AND precision >= 0.85 AND events_predicted >= 15')
REF = {'1min': 201.0, '3min': 204.0}


def gen(d):
    i, k, v = fast_ex(d)
    m = infence(d, i) & pos(d, i, k, lines=('ws15r',))
    return i[m], k[m]


def base(d):
    i, k, v = fast_ex(d)
    m = infence(d, i)
    return i[m], k[m]


def yes(R):
    return all(R[k]['median_lead_min'] is not None and R[k]['median_lead_min'] >= REF[k] + 15
               and R[k]['precision'] >= 0.85 and R[k]['events_predicted'] >= 15 for k in REF)


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws15r'], RULE, COND, YES, gen, base, 'agent10/i17.py', yes_fn=yes)
