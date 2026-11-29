"""idea 67: the ws60r seam step alone, over the whole fence (23..77, both halves, no re-cross condition)."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y

N = 67
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..77 predicts over77 when ws60r\'s step on its latest '
        '60-min seam row was up (> 0); peak mirror: step down (< 0) -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('cross rule on the trigger (known at the cross back over / under 50). Seam step = ws60r[s] - ws60r[s-1], s = '
        'the latest row at or before t holding a 60-min seam')
COND = 'trough: 23 <= ws60r[t] <= 77 AND seam step > 0 -> over77; peak: 23 <= ws60r[t] <= 77 AND seam step < 0 -> under23'
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum with ws60r in 23..77) + 0.15, '
       'events_predicted >= 15 of 17, held >= 6 of 7 days')


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    m = X.infence(d, i) & (X.sg(k) * st > 0)
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    m = X.infence(d, i)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= R['base'][k]['precision_at_level'] + 0.15
               and R[k]['events_predicted'] >= 15 and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
