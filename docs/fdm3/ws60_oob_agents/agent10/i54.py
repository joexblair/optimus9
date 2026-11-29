"""idea 54: a single line. Idea 52 rule with ws30r as the only trigger line (turn rule, dp 10), beyond the far
fence."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y

N = 54
IDEA = ('a single line: a ws30r trough known by the turn rule (dp 10) while ws60r is under 23 predicts over77; a ws30r '
        'peak known by the turn rule while ws60r is over 77 predicts under23')
LINES = ['ws30r', 'ws60r']
RULE = ('turn rule, dp 10, on ws30r: trough KNOWN at the first row 10 points above the running min since the cross '
        'under 50, or at the cross back over 50 if first; value = min of the 2 h lookback, rows after the previous '
        'extremum; peak mirror')
COND = 'trough: ws60r[t] < 23 -> over77; peak: ws60r[t] > 77 -> under23 (t = known row)'
YES = ('on BOTH tables: precision >= 0.99, events_predicted >= 14 of 17, held >= 6 of 7 days, median lead >= 500 min')


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, ('ws30r',), rule='turn')
    m = X.beyond(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, ('ws30r',), rule='turn')
    return i, k


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.99 and R[k]['events_predicted'] >= 14
               and R[k]['days_held'] >= 6 and R[k]['median_lead_min'] >= 500 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
