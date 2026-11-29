"""idea 48: full-coverage combo. Idea 42 (beyond the far fence OR far half with idea 39's positioning) OR idea 47
(near half after ws60r re-crossed 50, with idea 46's positioning). NOTE written before the run: idea 47 is the only
part that reaches events 0 and 2, so 17 of 17 events and a precision >= 0.99 are implied by ideas 42 and 47; the entry
records the combo's own counts, lead and days."""
import numpy as np
import h10 as H
import h10x as X
import i42
import i47

N = 48
IDEA = ('the combo of idea 42 (ws60r under 23, or ws60r 23..50 with idea 39 positioning) and idea 47 (ws60r 50..77 '
        'after a re-cross of 50 since the last over 77, with idea 46 positioning) for a ws3r/ws5r/ws10r trough -> '
        'over77; peak mirror (counts implied by ideas 42 and 47 before the run)')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line (known at the cross back over / under 50, row = argmin / argmax of the 2 h '
        'lookback after the previous extremum); latest known extremum at t = last one with known row <= t')
COND = 'idea 42 condition OR idea 47 condition (each as in its own entry)'
YES = ('on BOTH tables: precision >= 0.99, events_predicted == 17 of 17, held >= 6 of 7 days, median lead >= 500 min '
       '(implied before the run: expected yes)')


def gen(d):
    return X.union(i42.gen(d), i47.gen(d))


def base(d):
    return i42.base(d)


def yes(R):
    return all(R[k]['precision'] >= 0.99 and R[k]['events_predicted'] == 17 and R[k]['days_held'] >= 6
               and R[k]['median_lead_min'] >= 500 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
