"""idea 83 (50-crossed rules): other lines only: the idea-68 rule with the states read on the mean of ws15r and ws30r."""
import numpy as np
import h8, h8b, h8c, h8d
N = 83
IDEA = 'other lines only, combo ws10r + ws15r + ws30r: the idea-68 rule (majority of lag_oob, relative depth and stretch duration + the direction read) with the three states and the direction read taken on the row-by-row mean of ws15r and ws30r instead of ws30r alone; ws10r X50b extrema predict'
RULE = 'X50b on ws10r; m = (ws15r + ws30r) / 2 per row (rows <= t only); lag_oob(m, 77, 23), rel_depth(m) from X50b extrema of m, stretch_dur(m)'
COND = 'trough: maj3(m) == -1 and m[t] > m[loc]; peak: maj3(m) == +1 and m[t] < m[loc]; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.90 on both tables AND events_predicted >= 13/17 on both AND held >= 6/7 on both'
def m(tb):
    d = h8.get(tb)['d']
    if 'm1530' not in d:
        h8b.add_line(tb, 'm1530', (d['ws15r'] + d['ws30r']) / 2)
    return 'm1530'
f = lambda tb: h8d.dir_preds(tb, h8d.maj3(tb, m(tb)), ref=m(tb))
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = h8c.judge_vs({'1min': 0.90, '3min': 0.90}, 13, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws15r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i83.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
