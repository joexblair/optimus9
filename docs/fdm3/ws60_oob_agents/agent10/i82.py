"""idea 82: idea 81 with the turn rule (dp 10) for the ws3r/ws5r/ws10r trigger, to see if an earlier-known extremum
moves the lead."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import h10z as Z
from i80 import med

N = 82
IDEA = ('idea 81 (whole fence, ws60r latest 60-min seam step toward >= the table median) with the trigger extremum '
        'found by the turn rule (dp 10) in place of the cross rule')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('turn rule (dp 10) on the trigger: known at the first row 10 points off the running min (max) since the cross '
        'of 50, or at the cross back if that comes first. Seam step as idea 81 (median 6.824 / 6.710)')
COND = '23 <= ws60r[t] <= 77 AND sign(step) toward AND |step| >= median'
YES = ('on BOTH tables: precision >= 0.93, events_predicted == 17 of 17, held >= 6 of 7 days, median lead >= 250 min '
       '(idea 81: 237 / 237)')


def gen(d):
    i, k = Z.fast(d, 'turn')
    st = Y.seam_step(d, 'ws60r', 60)[i]
    m = X.infence(d, i) & (X.sg(k) * st >= med(d))
    return i[m], k[m]


def base(d):
    i, k = Z.fast(d, 'turn')
    m = X.infence(d, i)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.93 and R[k]['events_predicted'] == 17
               and R[k]['days_held'] >= 6 and R[k]['median_lead_min'] >= 250 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
