"""idea 87: the size rule of idea 80 on ws30r's own 30-min seam: ws30r's latest seam step toward the predicted side
by at least ws30r's median |30-min seam step| on that table, far half (ws30r's sign alone was idea 56, no lift)."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import h10z as Z

N = 87
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws30r\'s step on its latest '
        '30-min seam row was up by at least the table median |ws30r 30-min seam step|; peak mirror on 50..77 -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws30r', 'ws60r']
RULE = ('cross rule on the trigger. Seam step = ws30r[s] - ws30r[s-1], s = latest row at or before t holding a 30-min '
        'seam; median = median |step| over every 30-min seam row of the table')
COND = 'far half AND sg * ws30r seam step >= median'
YES = ('on BOTH tables: precision >= base at level (every trigger extremum on the far half) + 0.10, events_predicted '
       '>= 8 of 17, held >= 5 of 7 days')


def gen(d):
    i, k = Z.fast(d)
    st = Y.seam_step(d, 'ws30r', 30)[i]
    m = X.far(d, i, k) & (X.sg(k) * st >= Z.seam_med(d, 'ws30r', 30))
    return i[m], k[m]


if __name__ == '__main__':
    for k in ('1min', '3min'):
        print(k, 'median |ws30r seam step|', round(Z.seam_med(H.load(k), 'ws30r', 30), 3))
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_far, X.lev_yes(0.10, 8, 5))
