"""idea 51: the near half after a re-cross of 50, alone, against the near-half base with no re-cross condition.
NOTE written before the run: the idea's own counts are known from idea 47's base (174/187, 122/132, 17 events,
lead 130 / 129); its base here (every fast-line extremum on the near half) is not known."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y

N = 51
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 50..77 predicts over77 when ws60r has been under 50 at '
        'some row since its last cross over 77; peak mirror: ws60r in 23..50, over 50 at some row since its last '
        'cross under 23 -> under23 (idea 47 base, alone)')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('cross rule: a stretch below 50 finds a trough, known at the cross back over 50, row = argmin of the 2 h '
        'lookback after the previous extremum; peak mirror')
COND = ('trough: 50 < ws60r[t] <= 77 AND min(ws60r[last cross over 77 .. t]) < 50 -> over77; peak: 23 <= ws60r[t] '
        '< 50 AND max(ws60r[last cross under 23 .. t]) > 50 -> under23 (row 0 when there is no earlier cross)')
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum on the near half, no re-cross '
       'condition) + 0.10, events_predicted >= 8 of 17, held >= 5 of 7 days')


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    m = Y.near(d, i, k) & Y.recross(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    m = Y.near(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 8, 5))
