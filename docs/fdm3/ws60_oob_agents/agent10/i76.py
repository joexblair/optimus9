"""idea 76: the seam jump (HIS 1129) read as the step on ws15r's own 15-min seam row, on ws60r's far half (untested
line for the seam step; ws60r's was idea 55, ws30r's idea 56)."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import h10z as Z

N = 76
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws15r\'s step on its latest '
        '15-min seam row was up (> 0); peak mirror with ws60r in 50..77 and the step down (< 0) -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws60r']
RULE = ('cross rule on the trigger (known at the cross back over / under 50, value = min / max of the 2 h lookback after '
        'the previous extremum). Seam step = ws15r[s] - ws15r[s-1], s = latest row at or before t holding a 15-min seam')
COND = 'far half AND sign(ws15r seam step) toward the predicted side'
YES = ('on BOTH tables: precision >= base at level (every trigger extremum on the far half) + 0.10, events_predicted '
       '>= 8 of 17, held >= 5 of 7 days')


def gen(d):
    i, k = Z.fast(d)
    st = Y.seam_step(d, 'ws15r', 15)[i]
    m = X.far(d, i, k) & (X.sg(k) * st > 0)
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_far, X.lev_yes(0.10, 8, 5))
