"""idea 58: full-coverage combo of idea 52 (turn-rule trigger beyond the far fence) and idea 57 (near half after a
ws60r re-cross of 50, ws60r seam step toward the predicted side). NOTE written before the run: idea 52 has 0 wrong and
idea 57 has 4 / 2 wrong (all at event 2); 52 reaches 15 events, 57 adds events 0 and 2; so 17 of 17 events and a
precision near 0.99 are implied. The cross-rule and turn-rule triggers are pooled; a (row, kind) pair counts once."""
import numpy as np
import h10 as H
import h10x as X
import i52
import i57

N = 58
IDEA = ('the combo of idea 52 (a ws3r/ws5r/ws10r trough known by the turn rule while ws60r is under 23) and idea 57 '
        '(a cross-rule ws3r/ws5r/ws10r trough while ws60r is in 50..77 after ws60r was under 50 since its last cross '
        'over 77, with ws60r\'s latest 60-min seam step up) -> over77; peak mirror (counts implied before the run)')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = 'idea 52: turn rule dp 10; idea 57: cross rule (each as in its own entry)'
COND = 'idea 52 condition OR idea 57 condition'
YES = ('on BOTH tables: precision >= 0.98, events_predicted == 17 of 17, held >= 6 of 7 days, median lead >= 500 min '
       '(implied before the run: expected yes)')


def gen(d):
    return X.union(i52.gen(d), i57.gen(d))


def base(d):
    a = i52.base(d)
    import h10y as Y
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    return X.union(a, (i, k))


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.98 and R[k]['events_predicted'] == 17
               and R[k]['days_held'] >= 6 and R[k]['median_lead_min'] >= 500 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
