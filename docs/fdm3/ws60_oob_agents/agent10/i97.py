"""idea 97: idea 92's x-axis order with ws15r in place of ws30r: ws15r's latest cross of 50 toward the predicted side
came after ws60r's latest cross of 50 away from it, far half."""
import numpy as np
import h10 as H
import h10x as X
import h10z as Z

N = 97
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws15r\'s latest cross over 50 '
        'is at a later row than ws60r\'s latest cross under 50; peak mirror on 50..77 -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws60r']
RULE = 'cross rule on the trigger. Latest cross rows of ws15r and ws60r at or before t (h10x.last_cross_row)'
COND = 'far half AND row(ws15r latest cross toward) > row(ws60r latest cross away)'
YES = ('on BOTH tables: precision >= base at level (every trigger extremum on the far half) + 0.10, events_predicted '
       '>= 8 of 17, held >= 5 of 7 days')


def order(d, i, k, line):
    up = X.last_cross_row(d, line, True)[i]; dn = X.last_cross_row(d, line, False)[i]
    up60 = X.last_cross_row(d, 'ws60r', True)[i]; dn60 = X.last_cross_row(d, 'ws60r', False)[i]
    return ((k == H.OVER) & (up > dn60)) | ((k == H.UNDER) & (dn > up60))


def gen(d):
    i, k = Z.fast(d)
    m = X.far(d, i, k) & order(d, i, k, 'ws15r')
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_far, X.lev_yes(0.10, 8, 5))
