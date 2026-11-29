"""idea 18: beyond the far fence. ws60r < 23 + ws30r >= 65 + fast-line trough -> over77 (mirror ws60r > 77)."""
import numpy as np
import h10 as H
from i13 import fast_ex
from i09 import pos

N = 18
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is still under 23 predicts over77 when ws30r >= 65 '
        '(peak: ws60r still over 77, ws30r <= 35 -> under23)')
RULE = 'cross rule (as idea 1) for ws3r, ws5r, ws10r'
COND = 'trough: ws60r[t] < 23 AND ws30r[t] >= 65 -> over77; peak: ws60r[t] > 77 AND ws30r[t] <= 35 -> under23'
YES = ('on BOTH tables: precision >= base (every fast-line extremum known with ws60r beyond the far fence: trough '
       'ws60r < 23, peak ws60r > 77) + 0.10, events_predicted >= 5, held >= 4 of 7 days')


def beyond(d, i, k):
    w = d['ws60r'][i]
    return ((k == H.OVER) & (w < 23)) | ((k == H.UNDER) & (w > 77))


def gen(d):
    i, k, v = fast_ex(d)
    m = beyond(d, i, k) & pos(d, i, k, lines=('ws30r',))
    return i[m], k[m]


def base(d):
    i, k, v = fast_ex(d)
    m = beyond(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i18.py',
          yes_fn=lambda R: H.std_yes(R, lift=0.10, min_ev=5, min_days=4))
