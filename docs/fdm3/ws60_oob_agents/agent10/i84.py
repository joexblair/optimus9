"""idea 84: the depth of ws30r's latest trough against its previous trough (a higher trough) on the far half; peak
mirror (a lower peak)."""
import numpy as np
import h10 as H
import h10x as X
import h10z as Z

N = 84
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws30r\'s latest known trough '
        'is higher than its previous known trough; peak mirror on 50..77 when ws30r\'s latest known peak is lower than '
        'its previous known peak -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line. ws30r latest / previous trough = the last two ws30r troughs with known row <= t '
        '(values = min of the 2 h lookback after the previous extremum)')
COND = 'far half AND ws30r latest trough > previous trough (peak: latest peak < previous peak)'
YES = ('on BOTH tables: precision >= base at level (every trigger extremum on the far half) + 0.10, events_predicted '
       '>= 8 of 17, held >= 5 of 7 days')


def gen(d):
    i, k = Z.fast(d)
    t0, t1 = Z.prev_of_kind(d, 'ws30r', H.OVER)
    p0, p1 = Z.prev_of_kind(d, 'ws30r', H.UNDER)
    m = X.far(d, i, k) & (((k == H.OVER) & (t0[i] > t1[i])) | ((k == H.UNDER) & (p0[i] < p1[i])))
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_far, X.lev_yes(0.10, 8, 5))
