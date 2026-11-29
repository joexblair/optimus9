"""idea 14: the shallow side of idea 13. ws30r's 2 h lookback min >= 35 (trough) / max <= 65 (peak)."""
import numpy as np
import h10 as H
from i13 import fast_ex, basem, roll

N = 14
IDEA = ('with ws60r inside 23..77 and ws30r on the predicted side of 50, a trough of ws3r/ws5r/ws10r predicts over77 '
        'when ws30r\'s 2 h lookback min is >= 35 (a shallow ws30r trough); peak mirror: ws30r < 50, 2 h max <= 65')
RULE = ('fast-line extremum: cross rule (as idea 1) for ws3r, ws5r, ws10r. ws30r trough = min of ws30r over the 2 h '
        'lookback ending at the known row t, known at t')
COND = ('23 <= ws60r[t] <= 77 AND trough: ws30r[t] > 50 AND min(ws30r[t-2h..t]) >= 35 -> over77; '
        'peak: ws30r[t] < 50 AND max(ws30r[t-2h..t]) <= 65 -> under23')
YES = ('on BOTH tables: precision >= base (idea 13 base: same without the depth condition) + 0.08, '
       'events_predicted >= 8, held >= 5 of 7 days')


def gen(d):
    i, k, v = fast_ex(d)
    lo = roll(d['ws30r'], d['lb'], np.nanmin)[i]; hi = roll(d['ws30r'], d['lb'], np.nanmax)[i]
    m = basem(d, i, k) & (((k == H.OVER) & (lo >= 35)) | ((k == H.UNDER) & (hi <= 65)))
    return i[m], k[m]


def base(d):
    i, k, v = fast_ex(d)
    return i[basem(d, i, k)], k[basem(d, i, k)]


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i14.py',
          yes_fn=lambda R: H.std_yes(R, lift=0.08))
    for kk in ('1min', '3min'):
        d = H.load(kk)
        i, k, v = fast_ex(d); m = basem(d, i, k) & d['in_window'][i] & (d['nxt'][i] >= 0); i, k = i[m], k[m]
        lo = roll(d['ws30r'], d['lb'], np.nanmin)[i]; hi = roll(d['ws30r'], d['lb'], np.nanmax)[i]
        dep = np.where(k == H.OVER, lo, 100 - hi)    # the far reach of ws30r's 2 h extremum, 0 = deepest
        c = []
        for a, b in ((0, 10), (10, 20), (20, 30), (30, 40), (40, 50), (50, 101)):
            mm = (dep >= a) & (dep < b); r = H.score(d, i[mm], k[mm])
            c.append('2hreach%d-%d:%d/%d ev%d f%d' % (a, b, r['correct'], r['predictions'], r['events_predicted'], r['fresh_predicted']))
        print(kk, ' | '.join(c))
