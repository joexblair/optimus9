"""idea 91: the full-range combo of ws60r's own reads with a ws3r/ws5r/ws10r trigger: idea 26 (ws60r beyond the far
fence) OR idea 90 (in fence: seam step >= median toward + 50 crossed since the last cross of the predicted fence).
NOTE written before the run: the two parts are disjoint (ws60r < 23 against 23..77 for a trough); 26 has 0 wrong and
90 has 6 / 2, so 425/431 and 299/301 are implied; the lead per event is the longer of the two (not computed before)."""
import numpy as np
import h10 as H
import h10x as X
import h10z as Z
import i90

N = 91
IDEA = ('a trough of ws3r/ws5r/ws10r predicts over77 when ws60r is under 23 at the known row, OR when ws60r is in 23..77 '
        'with its latest 60-min seam step up by the table median or more and ws60r under 50 at some row since its last '
        'cross over 77; peak mirror -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = 'cross rule on the trigger (as ideas 26 and 90). Seam step as idea 81 (median 6.824 / 6.710)'
COND = 'idea 26 condition OR idea 90 condition'
YES = ('on BOTH tables: precision >= 0.98, events_predicted == 17 of 17, held 7 of 7 days, median lead >= 450 min '
       '(precision implied before the run; lead not computed)')


def gen(d):
    i, k = Z.fast(d)
    m = X.beyond(d, i, k)
    return X.union((i[m], k[m]), i90.gen(d))


def base(d):
    return Z.fast(d)


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.98 and R[k]['events_predicted'] == 17
               and R[k]['days_held'] == 7 and R[k]['median_lead_min'] >= 450 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
