"""idea 52: idea 26 (ws60r beyond the far fence) with the trigger extremum known by the turn rule (10 points off its
running extremum since the cross of 50) instead of at the cross back over / under 50. Event 12 had ws60r under 23 for
19 min only, too short for a cross-rule trough; the turn rule knows extrema earlier."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y

N = 52
IDEA = ('a trough of ws3r/ws5r/ws10r known by the turn rule (dp 10) while ws60r is under 23 predicts over77; a peak '
        'known by the turn rule while ws60r is over 77 predicts under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('turn rule, dp 10: a stretch below 50 (cross under 50 .. next cross over 50) finds a trough, KNOWN at the first '
        'row that is 10 points above the running min since the cross under 50, or at the cross back over 50 if that '
        'comes first; value = min of the 2 h lookback ending at the known row, rows after the previous extremum; peak '
        'mirror')
COND = 'trough: ws60r[t] < 23 -> over77; peak: ws60r[t] > 77 -> under23 (t = known row)'
YES = ('on BOTH tables: precision >= 0.99, events_predicted >= 15 of 17 (idea 26 has 14), held >= 6 of 7 days, '
       'median lead >= 550 min')


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST, rule='turn')
    m = X.beyond(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST, rule='turn')
    return i, k


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= 0.99 and R[k]['events_predicted'] >= 15
               and R[k]['days_held'] >= 6 and R[k]['median_lead_min'] >= 550 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
