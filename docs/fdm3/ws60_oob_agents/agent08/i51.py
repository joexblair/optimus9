"""idea 51 (50-crossed rules): other lines only. ws30r relative depth: its last trough deeper than its last peak is high."""
import h8, h8b, h8c
N = 51
IDEA = 'other lines only, threshold-free: any X50b trough of the five lines predicts over77 when ws30r last known trough is deeper below 50 than its last known peak is above 50; a peak predicts under23 when the ws30r last known peak is the further from 50'
RULE = 'X50b on each of the five lines (2 h lookback, known at the 50 cross); ws30r last trough / peak values = their X50b 2 h values, known at their own 50 cross'
COND = 'trough: rel_depth(ws30r)[t] == -1 (50 - last trough > last peak - 50); peak: rel_depth(ws30r)[t] == +1; base = every X50b extremum of the five lines at ws60r level'
YES_IF = 'precision >= idea-35 precision (0.729 / 0.729) on both tables AND events_predicted >= 10/17 on both AND held >= 6/7 on both'
f = lambda tb, srcs=h8.SRC, ref='ws30r': h8c.preds_by_state(tb, h8c.rel_depth(tb, ref), srcs)
b = lambda tb, srcs=h8.SRC: h8b.all_src(tb, srcs)
judge = h8c.judge_vs({'1min': 0.729, '3min': 0.729}, 10, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, judge, 'agent08/i51.py')
