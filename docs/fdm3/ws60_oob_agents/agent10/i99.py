"""idea 99: idea 92's x-axis order (ws30r crossed toward after ws60r crossed away) plus idea 55's ws60r seam step sign
toward, far half: two ws60r-relative cues aimed at precision with the ~293 min lead of both."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import h10z as Z
import i92

N = 99
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws30r\'s latest cross over 50 '
        'is later than ws60r\'s latest cross under 50 AND ws60r\'s latest 60-min seam step was up (> 0); peak mirror on '
        '50..77 -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws30r', 'ws60r']
RULE = ('cross rule on the trigger. Latest cross rows of ws30r and ws60r at or before t. Seam step = ws60r[s] - '
        'ws60r[s-1], s = latest 60-min seam row at or before t')
COND = 'idea 92 condition AND sg * ws60r seam step > 0'
YES = 'on BOTH tables: precision >= 0.90, events_predicted >= 13 of 17, held >= 6 of 7 days, median lead >= 280 min'


def gen(d):
    i, k = i92.gen(d)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    m = X.sg(k) * st > 0
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.90 and R[k]['events_predicted'] >= 13
               and R[k]['days_held'] >= 6 and R[k]['median_lead_min'] >= 280 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_far, yes)
