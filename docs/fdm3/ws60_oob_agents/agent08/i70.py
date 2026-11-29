"""idea 70 (50-crossed rules): other lines only: ws30r relative depth AND duration agree (no lag_oob) + the idea-57 direction read."""
import numpy as np
import h8, h8b, h8c, i60
N = 70
IDEA = 'other lines only, combo ws10r + ws30r: the ws30r state is set when its relative depth (last trough vs last peak) and its stretch duration (below vs above 50) agree, without lag_oob (which held events 10-01 06:00 and 10-01 22:00 on the peak side, seen in a listing of the ws10r extrema in those gaps run before this entry); a ws10r trough predicts over77 under that state when ws30r is higher at the known row than at the trough row; a peak mirrors it'
RULE = 'X50b on ws10r; ws30r rel_depth (X50b 2 h values) and stretch_dur'
COND = 'trough: rel_depth == stretch_dur == -1 and ws30r[t] > ws30r[loc]; peak: both == +1 and ws30r[t] < ws30r[loc]; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.90 on both tables AND events_predicted >= 13/17 on both AND held >= 6/7 on both'
def st(tb, ref='ws30r'):
    a = h8c.rel_depth(tb, ref); c = h8c.stretch_dur(tb, ref)
    return np.where(a == c, a, 0)
f = lambda tb: i60.f(tb, ('ws10r',), st)
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = h8c.judge_vs({'1min': 0.90, '3min': 0.90}, 13, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i70.py')
