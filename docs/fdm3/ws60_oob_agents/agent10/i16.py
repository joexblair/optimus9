"""idea 16: the ws30r extremum itself (turn rule, 10 points), known while ws60r in-fence and ws15r >= 65 / <= 35."""
import numpy as np
import h10 as H
from i11 import infence
from i09 import pos

N = 16
IDEA = ('a ws30r trough (known when ws30r is 10 points up from its running min since its cross under 50) predicts '
        'over77 when ws60r is inside 23..77 and ws15r >= 65 at the known row (peak mirror: ws15r <= 35 -> under23)')
RULE = ('turn rule, dp 10: after ws30r crosses under 50 (row a), the trough is known at the first row t where '
        'ws30r >= running min since a + 10 (or at the cross back over 50 if that comes first); value = min of the 2 h '
        'lookback ending at t. Peak mirror')
COND = '23 <= ws60r[t] <= 77 AND trough: ws15r[t] >= 65 -> over77; peak: ws15r[t] <= 35 -> under23'
YES = ('on BOTH tables: precision >= base (every ws30r turn-rule extremum known with ws60r in 23..77) + 0.10, '
       'events_predicted >= 8, held >= 5 of 7 days')


def gen(d):
    e = H.extrema(d, 'ws30r', 'turn', 10)
    i, k = e['known'], e['kind']
    m = infence(d, i) & pos(d, i, k, lines=('ws15r',))
    return i[m], k[m]


def base(d):
    e = H.extrema(d, 'ws30r', 'turn', 10)
    i, k = e['known'], e['kind']
    m = infence(d, i)
    return i[m], k[m]


if __name__ == '__main__':
    H.run(N, IDEA, ['ws15r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i16.py')
