"""idea 68 (50-crossed rules): other lines only: majority (2 of 3) of the ws30r states + the idea-57 direction read."""
import numpy as np
import h8, h8b, h8c, i60
N = 68
IDEA = 'other lines only, combo ws10r + ws30r: the ws30r state is the majority (2 of 3) of lag_oob (depth past 77 / 23 over the stretch), relative depth (last trough vs last peak) and stretch duration (below vs above 50); a ws10r X50b trough predicts over77 when the majority says trough side AND ws30r is higher at the known row than at the trough row (idea-57 read); a peak mirrors it'
RULE = 'X50b on ws10r; ws30r states lag_oob(77, 23), rel_depth (X50b 2 h values), stretch_dur'
COND = 'trough: lag_oob + rel_depth + stretch_dur <= -1 (at least 2 of 3 are -1) and ws30r[t] > ws30r[loc]; peak: sum >= +1 and ws30r[t] < ws30r[loc]; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.90 on both tables AND events_predicted >= 13/17 on both AND held >= 6/7 on both'
def maj(tb, ref='ws30r'):
    s = h8b.lag_oob(tb, ref) + h8c.rel_depth(tb, ref) + h8c.stretch_dur(tb, ref)
    return np.where(s <= -1, -1, np.where(s >= 1, 1, 0))
f = lambda tb: i60.f(tb, ('ws10r',), maj)
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = h8c.judge_vs({'1min': 0.90, '3min': 0.90}, 13, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i68.py')
