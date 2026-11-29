"""idea 19: idea 12 (ws60r in-fence, ws30r >= 65) + the fast-line trough itself is shallow (>= 30; peak <= 70)."""
import numpy as np
import h10 as H
from i13 import fast_ex
from i09 import pos
from i11 import infence

N = 19
IDEA = ('in idea 12\'s set (ws60r inside 23..77, ws30r >= 65 / <= 35) restricted to the fast lines, the fast-line '
        'extremum is shallow: trough value >= 30 -> over77, peak value <= 70 -> under23')
RULE = 'cross rule (as idea 1) for ws3r, ws5r, ws10r; value = min (max) of the 2 h lookback after the previous extremum'
COND = ('23 <= ws60r[t] <= 77 AND trough: ws30r[t] >= 65 AND trough value >= 30 -> over77; '
        'peak: ws30r[t] <= 35 AND peak value <= 70 -> under23')
YES = ('on BOTH tables: precision >= base (idea 12 set on ws3r/ws5r/ws10r, no depth condition) + 0.04 AND '
       'events_predicted >= base events_predicted - 2')


def ctx(d):
    i, k, v = fast_ex(d)
    m = infence(d, i) & pos(d, i, k, lines=('ws30r',))
    return i[m], k[m], v[m]


def gen(d):
    i, k, v = ctx(d)
    m = ((k == H.OVER) & (v >= 30)) | ((k == H.UNDER) & (v <= 70))
    return i[m], k[m]


def base(d):
    i, k, v = ctx(d)
    return i, k


def yes(R):
    return all(R[k]['precision'] >= R['base'][k]['precision'] + 0.04
               and R[k]['events_predicted'] >= R['base'][k]['events_predicted'] - 2 for k in ('1min', '3min'))


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i19.py', yes_fn=yes)
    for kk in ('1min', '3min'):
        d = H.load(kk)
        i, k, v = ctx(d)
        dep = np.where(k == H.OVER, v, 100 - v)
        c = []
        for a, b in ((0, 10), (10, 20), (20, 30), (30, 40), (40, 51)):
            m = (dep >= a) & (dep < b); r = H.score(d, i[m], k[m])
            c.append('val%d-%d:%d/%d ev%d' % (a, b, r['correct'], r['predictions'], r['events_predicted']))
        print(kk, ' | '.join(c))
