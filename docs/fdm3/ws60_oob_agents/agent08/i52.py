"""idea 52 (50-crossed rules): other lines only. The joint depth of several lines' last peak and trough (his brief item 2)."""
import numpy as np
import h8, h8b, h8c
N = 52
REF = ['ws10r', 'ws15r', 'ws30r']
IDEA = 'other lines only, threshold-free, the depth of multiple lines: any X50b trough of the five lines predicts over77 when, summed over ws10r ws15r ws30r, the depths of their last known troughs below 50 exceed the heights of their last known peaks above 50; a peak predicts under23 when the peaks are the larger'
RULE = 'X50b on each of the five lines; the last known trough / peak of ws10r, ws15r, ws30r = their X50b 2 h values, known at their own 50 cross'
COND = 'S[t] = sum over ws10r ws15r ws30r of (last peak - 50) - (50 - last trough); trough: S[t] < 0; peak: S[t] > 0; base = every X50b extremum of the five lines at ws60r level'
YES_IF = 'precision >= idea-35 precision (0.729 / 0.729) on both tables AND events_predicted >= 10/17 on both AND held >= 6/7 on both'
def st(tb, ref=REF):
    s = h8c.depth_sum(tb, ref)
    return np.where(np.isnan(s), 0, np.sign(s)).astype(int)
f = lambda tb, srcs=h8.SRC: h8c.preds_by_state(tb, st(tb), srcs)
b = lambda tb, srcs=h8.SRC: h8b.all_src(tb, srcs)
judge = h8c.judge_vs({'1min': 0.729, '3min': 0.729}, 10, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, judge, 'agent08/i52.py')
