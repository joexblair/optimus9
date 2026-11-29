"""idea 75: the in-fence full-coverage combo, with no beyond-the-far-fence state and no event history: idea 59 (far
half + ws60r seam step + ws10r/ws15r/ws30r line states) OR idea 57 (near half after a ws60r re-cross of 50 + seam
step). NOTE written before the run: the two parts are disjoint (ws60r 23..50 against 50..77 for a trough); 59 has 0
wrong, 57 has 4 / 2 (event 2); so 227/231 and 147/149, 17 of 17 events and a 1-min median lead of 237 are implied."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y
import i57
import i59

N = 75
IDEA = ('the combo of idea 59 (a ws3r/ws5r/ws10r trough while ws60r is in 23..50, ws60r\'s latest 60-min seam step up, '
        'ws10r/ws15r/ws30r latest extrema troughs) and idea 57 (a trough while ws60r is in 50..77 after ws60r was under '
        '50 since its last cross over 77, seam step up) -> over77; peak mirror (counts implied before the run)')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50); latest known extremum at t = last one '
        'with known row <= t. Seam step = ws60r[s] - ws60r[s-1], s = latest row at or before t holding a 60-min seam')
COND = 'idea 59 condition OR idea 57 condition'
YES = ('on BOTH tables: precision >= 0.98, events_predicted == 17 of 17, held >= 6 of 7 days, median lead >= 230 min '
       '(implied before the run: expected yes)')


def gen(d):
    return X.union(i59.gen(d), i57.gen(d))


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    m = X.infence(d, i)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.98 and R[k]['events_predicted'] == 17
               and R[k]['days_held'] >= 6 and R[k]['median_lead_min'] >= 230 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
