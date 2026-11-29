"""idea 83: the depth of ws30r's latest extremum of the OPPOSITE kind (untested): a trough predicts over77 when
ws30r's latest known peak went over 77; a peak predicts under23 when ws30r's latest known trough went under 23. Far
half."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import h10z as Z

N = 83
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws30r\'s latest known peak is '
        '> 77; peak mirror on 50..77 when ws30r\'s latest known trough is < 23 -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50, value = max / min of the 2 h lookback '
        'after the previous extremum). ws30r latest peak = the last ws30r peak with known row <= t')
COND = 'far half AND ws30r latest peak > 77 (trough) / latest trough < 23 (peak)'
YES = ('on BOTH tables: precision >= base at level (every trigger extremum on the far half) + 0.10, events_predicted '
       '>= 8 of 17, held >= 5 of 7 days')


def gen(d):
    i, k = Z.fast(d)
    pv = Y.latest_of_kind(d, 'ws30r', H.UNDER)[0][i]
    tv = Y.latest_of_kind(d, 'ws30r', H.OVER)[0][i]
    m = X.far(d, i, k) & (((k == H.OVER) & (pv > 77)) | ((k == H.UNDER) & (tv < 23)))
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_far, X.lev_yes(0.10, 8, 5))
