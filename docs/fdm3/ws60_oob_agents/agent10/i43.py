"""idea 43: HIS 1129 seam jump on ws30r. A fast-line trough known while ws60r is in 23..50 predicts over77 when ws30r
rose inside the 5-10 minutes after its latest 30-min seam (peak mirror: ws60r 50..77, ws30r fell there)."""
import numpy as np
import h10 as H
import h10x as X
from i41 import psd

N = 43
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws30r rose inside the 5-10 '
        'minutes after its latest 30-min seam (HIS 1129 seam jump); peak mirror: ws60r in 50..77 and ws30r fell there')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws30r', 'ws60r']
RULE = ('fast-line extremum: cross rule. ws30r post-seam direction: ws30r at the last row <= 10 min after its latest '
        'seam (hh:00 / hh:30) minus ws30r at the first row >= 5 min after it, known at that last row, carried forward '
        'until the next window completes')
COND = ('trough: 23 <= ws60r[t] < 50 AND latest ws30r post-seam direction > 0 -> over77; peak: 50 < ws60r[t] <= 77 '
        'AND latest ws30r post-seam direction < 0 -> under23')
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum on the far half) + 0.10, '
       'events_predicted >= 8 of 17, held >= 5 of 7 days')


def gen(d):
    i, k, v = X.fast_ex(d)
    m = X.far(d, i, k) & psd(d, i, k, 'ws30r', 30)
    return i[m], k[m]


def base(d):
    i, k, v = X.fast_ex(d)
    m = X.far(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 8, 5))
