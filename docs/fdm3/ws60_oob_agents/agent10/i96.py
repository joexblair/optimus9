"""idea 96: idea 91 with the beyond-the-far-fence part found by the turn rule (dp 10) on the trigger (idea 52, which
reached event 12), the in-fence part unchanged (idea 90, cross rule)."""
import numpy as np
import h10 as H
import h10x as X
import h10z as Z
import i90

N = 96
IDEA = ('a ws3r/ws5r/ws10r trough found by the turn rule (dp 10) and known while ws60r is under 23 predicts over77, OR a '
        'cross-rule trough known with ws60r in 23..77, latest 60-min seam step up by the median or more and ws60r under '
        '50 since its last cross over 77; peak mirror -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('beyond part: turn rule (dp 10) on the trigger; in-fence part: cross rule (idea 90). Seam step median 6.824 / '
        '6.710')
COND = 'idea 52 condition OR idea 90 condition'
YES = ('on BOTH tables: precision >= 0.98, events_predicted == 17 of 17, held 7 of 7 days, median lead >= 480 min '
       '(idea 91: 477 / 465)')


def gen(d):
    i, k = Z.fast(d, 'turn')
    m = X.beyond(d, i, k)
    return X.union((i[m], k[m]), i90.gen(d))


def base(d):
    return X.union(Z.fast(d, 'turn'), Z.fast(d))


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.98 and R[k]['events_predicted'] == 17
               and R[k]['days_held'] == 7 and R[k]['median_lead_min'] >= 480 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
