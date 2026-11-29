"""idea 94: his seam-jump words read as the settled move: ws60r's move from the last read before its latest 60-min seam
to the end of the 5-10 min window after that seam, toward the predicted side by at least the table median |60-min seam
step| (idea 80's knob), far half."""
import numpy as np
import h10 as H
import h10x as X
import h10z as Z
from i80 import med

N = 94
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws60r\'s move from the row '
        'before its latest 60-min seam to the last row 5-10 min after that seam was up by at least the table median '
        '|60-min seam step|; peak mirror on 50..77 -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('cross rule on the trigger. Post-seam move known at the last row with 5 <= minutes since the seam <= 10 '
        '(D.minutes_since_seam), carried until the next window completes. Median 6.824 / 6.710 (idea 80)')
COND = 'far half AND sg * post-seam move >= median'
YES = ('on BOTH tables: precision >= idea 80\'s (0.954 / 0.967), events_predicted >= 15 of 17, held >= 6 of 7 days')


def gen(d):
    i, k = Z.fast(d)
    mv = Z.post_seam_move(d, 'ws60r', 60)[i]
    m = X.far(d, i, k) & (X.sg(k) * mv >= med(d))
    return i[m], k[m]


def yes(R):
    th = {'1min': 0.9535, '3min': 0.9672}
    return all(R[k]['precision'] is not None and R[k]['precision'] >= th[k] and R[k]['events_predicted'] >= 15
               and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    for k in ('1min', '3min'):
        d = H.load(k)
        v = Z.post_seam_move(d, 'ws60r', 60)
        print(k, 'post-seam move known rows', int(np.isfinite(v).sum()), 'median |move|', round(float(np.nanmedian(np.abs(v))), 3))
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, Z.base_far, yes)
