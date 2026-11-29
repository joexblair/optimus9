"""idea 56: HIS 1129 seam jump read as the step ON the seam: the sign of ws30r's step at its latest 30-min seam row
(the new hour bar's first read minus the previous row), on the far half."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y

N = 56
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws30r\'s step on its latest '
        '30-min seam row was up (> 0); peak mirror: ws60r in 50..77 and the step was down (< 0) -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws30r', 'ws60r']
RULE = ('cross rule on the trigger (known at the cross back over / under 50, row = argmin / argmax of the 2 h lookback '
        'after the previous extremum). Seam step = ws30r[s] - ws30r[s-1], s = the latest row at or before t that holds '
        'a 30-min seam (D.seam_in_row(d, 30))')
COND = 'trough: 23 <= ws60r[t] < 50 AND seam step > 0 -> over77; peak: 50 < ws60r[t] <= 77 AND seam step < 0 -> under23'
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum on the far half) + 0.10, '
       'events_predicted >= 8 of 17, held >= 5 of 7 days')


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    st = Y.seam_step(d, 'ws30r', 30)[i]
    m = X.far(d, i, k) & (X.sg(k) * st > 0)
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    m = X.far(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 8, 5))
