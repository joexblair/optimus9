"""idea 12: ws30r position alone (no ws15r), ws60r in-fence."""
import numpy as np
import h10 as H
from i02 import all_ex
from i09 import pos
from i11 import infence

N = 12
IDEA = ('with ws60r inside 23..77, any extremum of ws3r..ws30r predicts when ws30r alone is on the predicted side by '
        '>= 15 (>= 65 trough / over77, <= 35 peak / under23); ws15r is dropped from idea 11')
RULE = 'cross rule (as idea 1) for ws3r..ws30r'
COND = '23 <= ws60r[t] <= 77 AND trough: ws30r[t] >= 65 -> over77; peak: ws30r[t] <= 35 -> under23'
YES = ('on BOTH tables: precision >= idea 11 precision - 0.03 AND events_predicted >= idea 11 events_predicted + 3 '
       '(idea 11: 1min 0.9292 / 17, 3min 0.9429 / 16)')
REF = {'1min': (0.9292, 17), '3min': (0.9429, 16)}


def gen(d):
    i, k, v, _ = all_ex(d)
    m = infence(d, i) & pos(d, i, k, lines=('ws30r',))
    return i[m], k[m]


def base(d):
    i, k, v, _ = all_ex(d)
    m = infence(d, i)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= REF[k][0] - 0.03
               and R[k]['events_predicted'] >= REF[k][1] + 3 for k in REF)


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i12.py', yes_fn=yes)
