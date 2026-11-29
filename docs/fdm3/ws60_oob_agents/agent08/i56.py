"""idea 56 (50-crossed rules): other lines only: the idea-55 agreed ws30r state on the extrema of all five lines."""
import h8, h8b, h8c, i55
N = 56
IDEA = 'other lines only: the idea-55 rule (both ws30r states agree: lag_oob and relative depth) on the X50b extrema of all five lines reaches more events than ws10r alone (11/17) and keeps precision >= 0.80'
RULE = 'X50b on each of the five lines; ws30r states lag_oob(77, 23) and rel_depth (X50b 2 h values)'
COND = 'trough: lag_oob(ws30r)[t] == -1 and rel_depth(ws30r)[t] == -1; peak: both == +1; base = every X50b extremum of the five lines at ws60r level'
YES_IF = 'precision >= 0.80 on both tables AND events_predicted >= 12/17 on both AND held >= 6/7 on both'
f = lambda tb, srcs=h8.SRC: h8c.preds_by_state(tb, i55.st(tb), srcs)
b = lambda tb, srcs=h8.SRC: h8b.all_src(tb, srcs)
judge = h8c.judge_vs({'1min': 0.80, '3min': 0.80}, 12, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, judge, 'agent08/i56.py')
