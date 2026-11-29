"""idea 92: his note on positioning on the x axis, with respect to the other lines: on the far half, ws30r's latest
cross of 50 toward the predicted side came AFTER ws60r's latest cross of 50 away from it (trough: ws30r crossed over 50
after ws60r crossed under 50)."""
import numpy as np
import h10 as H
import h10x as X
import h10z as Z

N = 92
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws30r\'s latest cross over 50 '
        'is at a later row than ws60r\'s latest cross under 50; peak mirror on 50..77 (ws30r\'s latest cross under 50 '
        'later than ws60r\'s latest cross over 50) -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws30r', 'ws60r']
RULE = ('cross rule on the trigger. Latest cross rows of ws30r and ws60r at or before t (h10x.last_cross_row); a line '
        'with no cross yet has row -1')
COND = 'far half AND row(ws30r latest cross toward) > row(ws60r latest cross away)'
YES = ('on BOTH tables: precision >= base at level (every trigger extremum on the far half) + 0.10, events_predicted '
       '>= 8 of 17, held >= 5 of 7 days')


def gen(d):
    i, k = Z.fast(d)
    up30 = X.last_cross_row(d, 'ws30r', True)[i]; dn30 = X.last_cross_row(d, 'ws30r', False)[i]
    up60 = X.last_cross_row(d, 'ws60r', True)[i]; dn60 = X.last_cross_row(d, 'ws60r', False)[i]
    m = X.far(d, i, k) & (((k == H.OVER) & (up30 > dn60)) | ((k == H.UNDER) & (dn30 > up60)))
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_far, X.lev_yes(0.10, 8, 5))
