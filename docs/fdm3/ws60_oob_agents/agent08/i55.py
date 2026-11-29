"""idea 55 (50-crossed rules): other lines only, combo ws10r + ws30r: both ws30r states must agree."""
import numpy as np
import h8, h8b, h8c
N = 55
SRCS = ['ws10r']
IDEA = 'other lines only, combo ws10r + ws30r: a ws10r X50b trough predicts over77 only when BOTH ws30r states say trough side: lag_oob(ws30r) == -1 (it crossed back over 50 after going under 23, idea 35) AND its last known trough is deeper than its last known peak is high (idea 51); a ws10r peak mirrors it'
RULE = 'X50b on ws10r; ws30r states lag_oob(77, 23) and rel_depth (X50b 2 h values)'
COND = 'trough: lag_oob(ws30r)[t] == -1 and rel_depth(ws30r)[t] == -1; peak: both == +1; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.85 on both tables AND events_predicted >= 11/17 on both AND held >= 6/7 on both'
def st(tb):
    a = h8b.lag_oob(tb, 'ws30r'); c = h8c.rel_depth(tb, 'ws30r')
    return np.where(a == c, a, 0)
f = lambda tb, srcs=SRCS: h8c.preds_by_state(tb, st(tb), srcs)
b = lambda tb, srcs=SRCS: h8b.all_src(tb, srcs)
judge = h8c.judge_vs({'1min': 0.85, '3min': 0.85}, 11, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i55.py')
