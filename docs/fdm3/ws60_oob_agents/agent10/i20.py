"""idea 20: idea 19's base (fast-line extremum, ws60r in-fence, ws30r >= 65) + ws60r not moving away over 30 min."""
import numpy as np
import h10 as H
from i19 import ctx
from i06 import toward

N = 20
IDEA = ('fast-line (ws3r/ws5r/ws10r) extremum + ws60r inside 23..77 + ws30r >= 65 (<= 35 for a peak), and ws60r has '
        'not moved away from the predicted side over the last 30 min')
RULE = 'cross rule (as idea 1) for ws3r, ws5r, ws10r'
COND = ('23 <= ws60r[t] <= 77 AND trough: ws30r[t] >= 65 AND ws60r[t] - ws60r[t-30min] >= 0 -> over77; '
        'peak: ws30r[t] <= 35 AND ws60r[t-30min] - ws60r[t] >= 0 -> under23')
YES = ('on BOTH tables: precision >= base (idea 19 base, no ws60r direction) + 0.03 AND events_predicted >= base - 1 '
       'AND fresh median lead >= base fresh median lead - 15 min')


def gen(d):
    i, k, v = ctx(d)
    m = toward(d, i, k) >= 0
    return i[m], k[m]


def base(d):
    i, k, v = ctx(d)
    return i, k


def yes(R):
    for kk in ('1min', '3min'):
        r, b = R[kk], R['base'][kk]
        if not (r['precision'] >= b['precision'] + 0.03 and r['events_predicted'] >= b['events_predicted'] - 1
                and (r['fresh_median_lead_min'] or 0) >= b['fresh_median_lead_min'] - 15):
            return False
    return True


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i20.py', yes_fn=yes)
    for kk in ('1min', '3min'):
        d = H.load(kk)
        i, k = base(d)
        i = i[d['in_window'][i]]; k = k[d['in_window'][i]] if False else base(d)[1][d['in_window'][base(d)[0]]]
        ok = d['ev_k'][d['nxt'][i]] == k
        tw = toward(d, i, k)
        wr = sorted(set(d['nxt'][i[~ok]].tolist()))
        print(kk, 'wrong episodes', len(wr), 'event rows', ' '.join(d['ts_utc'][d['ev_i'][e]][5:16] for e in wr),
              '| toward30 ok mean %.1f wrong mean %.1f' % (tw[ok].mean(), tw[~ok].mean()))
