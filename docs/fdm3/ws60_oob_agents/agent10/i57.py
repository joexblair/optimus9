"""idea 57: idea 51 (near half after ws60r re-crossed 50) plus idea 55's ws60r seam step: the near-half route kept
only when ws60r's step on its latest 60-min seam row points to the predicted side."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y

N = 57
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 50..77, with ws60r under 50 at some row since its last '
        'cross over 77, predicts over77 when ws60r\'s step on its latest 60-min seam row was up (> 0); peak mirror on '
        '23..50 (over 50 since the last cross under 23, step down < 0) -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('cross rule on the trigger (known at the cross back over / under 50). Seam step = ws60r[s] - ws60r[s-1], s = '
        'the latest row at or before t holding a 60-min seam')
COND = 'idea 51 condition AND sign(seam step) toward the predicted side'
YES = ('on BOTH tables: precision >= 0.97, events_predicted >= 14 of 17, held >= 6 of 7 days (idea 51: 0.930 / 0.924, '
       '17 events)')


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    m = Y.near(d, i, k) & Y.recross(d, i, k) & (X.sg(k) * st > 0)
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    m = Y.near(d, i, k)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.97 and R[k]['events_predicted'] >= 14
               and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
