"""idea 93: idea 92 (ws30r crossed toward after ws60r crossed away, far half) plus idea 70 (ws60r crossed 50 more than
120 min ago): two x-axis positions together, aimed at a ~300 min lead with more precision."""
import numpy as np
import h10 as H
import h10x as X
import h10z as Z
import i92

N = 93
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws30r\'s latest cross over 50 '
        'is later than ws60r\'s latest cross under 50 AND that ws60r cross is more than 120 min before the known row; '
        'peak mirror on 50..77 -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws30r', 'ws60r']
RULE = ('cross rule on the trigger. Latest cross rows of ws30r and ws60r at or before t. 120 min = the brief\'s 2 h '
        'lookback (as idea 70)')
COND = 'idea 92 condition AND (t - ws60r latest cross away) * step > 120 min'
YES = 'on BOTH tables: precision >= 0.85, events_predicted >= 12 of 17, held >= 6 of 7 days, median lead >= 290 min'


def gen(d):
    i, k = i92.gen(d)
    dn = X.last_cross_row(d, 'ws60r', up=False)[i]; up = X.last_cross_row(d, 'ws60r', up=True)[i]
    c = np.where(k == H.OVER, dn, up)
    m = (c >= 0) & ((i - c) * d['step'] > 120)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.85 and R[k]['events_predicted'] >= 12
               and R[k]['days_held'] >= 6 and R[k]['median_lead_min'] >= 290 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_far, yes)
