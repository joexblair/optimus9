"""idea 80: the size of ws60r's latest 60-min seam step: toward the predicted side AND at least the median absolute
seam step of ws60r on that table (the knob is anchored to the table's own seam-step median, HIS 1129 seam jump)."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import h10z as Z
import sys; sys.path.insert(0, H.ROOT); import data as D

N = 80
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws60r\'s step on its latest '
        '60-min seam row was up by at least the median absolute 60-min seam step of ws60r on that table; peak mirror on '
        '50..77 (step down by at least the median) -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('cross rule on the trigger. Seam step = ws60r[s] - ws60r[s-1], s = latest row at or before t holding a 60-min '
        'seam. Median = median |step| over every 60-min seam row of the table (one constant per table)')
COND = 'far half AND sign(step) toward AND |step| >= median |seam step|'
YES = ('on BOTH tables: precision >= idea 55\'s precision + 0.05 (0.842 / 0.814), events_predicted >= 12 of 17, held '
       '>= 6 of 7 days')


def med(d):
    s = np.flatnonzero(np.asarray(D.seam_in_row(d, 60), bool)); s = s[s > 0]
    return float(np.median(np.abs(d['ws60r'][s] - d['ws60r'][s - 1])))


def gen(d):
    i, k = Z.fast(d)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    m = X.far(d, i, k) & (X.sg(k) * st >= med(d))
    return i[m], k[m]


def yes(R):
    th = {'1min': 0.842, '3min': 0.814}
    return all(R[k]['precision'] is not None and R[k]['precision'] >= th[k] and R[k]['events_predicted'] >= 12
               and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    for k in ('1min', '3min'):
        print(k, 'median |ws60r seam step|', round(med(H.load(k)), 3))
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_far, yes)
